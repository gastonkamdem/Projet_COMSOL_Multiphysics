"""Rendu 3D (logiciel) de l'hélicoptère à partir du maillage gmsh et des champs exportés de COMSOL.
Vues : 'esth' (esthétique bleu nuit / noir / métal), 'mesh' (maillage), 'sim' (déformée x10 + von Mises, échelle log commune).
Ciel nuageux défilant, rotor principal 4 pales et rotor anticouple 2 pales en rotation continue (sens unique)."""
import numpy as np, cv2, gmsh, json, math, sys
G_SURF = {}

def load_mesh(msh):
    gmsh.initialize(); gmsh.option.setNumber('General.Terminal', 0); gmsh.open(msh)
    tags, xyz, _ = gmsh.model.mesh.getNodes(); xyz = xyz.reshape(-1, 3)
    idx = np.zeros(int(tags.max()) + 1, int); idx[tags.astype(int)] = np.arange(len(tags))
    tris, grp = [], []
    names = {}
    for d, pg in gmsh.model.getPhysicalGroups(2):
        nm = gmsh.model.getPhysicalName(2, pg)
        for s in gmsh.model.getEntitiesForPhysicalGroup(2, pg):
            et, _, nt = gmsh.model.mesh.getElements(2, s)
            for e, n in zip(et, nt):
                if e != 2: continue
                tt = idx[n.astype(int)].reshape(-1, 3); tris.append(tt); grp += [nm] * len(tt)
    gmsh.finalize()
    return xyz, np.vstack(tris), np.array(grp)

# couleurs "esthétiques" par groupe (BGR 0-255) et transparence
DARK = (70, 38, 18); BLACK = (28, 28, 30); METAL = (175, 170, 165); STEEL = (140, 135, 130)
def esth_color(g):
    if g in ('verriere', 'vitre_menton', 'vitre_porte_av', 'vitre_porte_ar'): return (120, 90, 60), 0.30
    if g in ('peau', 'porte_av', 'porte_ar', 'poutre_queue', 'capotage', 'derive', 'stabilisateur'): return DARK, 1.0
    if g in ('encadrement_portes', 'encadrement_verriere', 'patins'): return BLACK, 1.0
    if g in ('mat_rotor', 'conge_mat', 'moyeu_rotor', 'palier_superieur', 'moyeu_anticouple', 'boite_renvoi_90', 'arbre_queue', 'arbre_anticouple'): return METAL, 1.0
    if g in ('pales_anticouple',): return (40, 40, 40), 1.0
    if g in ('sieges_pilotes', 'sieges_passagers'): return (40, 40, 45), 1.0
    return STEEL, 1.0

class Cam:
    def __init__(s, az, el, tgt, dist, W, H, f=1.0):
        s.W, s.H = W, H; a, e = math.radians(az), math.radians(el)
        fwd = -np.array([math.cos(e) * math.cos(a), math.cos(e) * math.sin(a), math.sin(e)])
        s.eye = np.array(tgt) - fwd * dist
        right = np.cross(fwd, [0, 0, 1]); right /= np.linalg.norm(right); up = np.cross(right, fwd)
        s.R = np.vstack([right, up, fwd]); s.f = f * W
    def proj(s, P):
        q = (P - s.eye) @ s.R.T
        z = q[:, 2]; x = s.W / 2 + s.f * q[:, 0] / z; y = s.H / 2 - s.f * q[:, 1] / z
        return np.stack([x, y], 1), z

def sky(W, H, t, seed=3):
    """Ciel dégradé + nuages qui défilent vers l'arrière (vol vers -x de l'écran)."""
    img = np.zeros((H, W, 3), np.float32)
    top = np.array([150, 95, 40], np.float32); bot = np.array([235, 215, 190], np.float32)
    g = np.linspace(0, 1, H)[:, None, None]; img[:] = top * (1 - g) + bot * g
    rng = np.random.default_rng(seed); cl = np.zeros((H // 4, W // 4), np.float32)
    for _ in range(9):
        cx = rng.uniform(-0.3, 1.3); cy = rng.uniform(0.05, 0.75); r = rng.uniform(0.025, 0.06); sp = rng.uniform(0.6, 1.4)
        x = ((cx + 1.6 * sp * t) % 1.6 - 0.3) * cl.shape[1]; y = cy * cl.shape[0]
        for k in range(6):
            cv2.circle(cl, (int(x + rng.uniform(-2, 2) * r * cl.shape[1]), int(y + rng.uniform(-0.5, 0.5) * r * cl.shape[1])), int(r * cl.shape[1] * rng.uniform(0.5, 1)), 1.0, -1)
    cl = cv2.GaussianBlur(cl, (0, 0), 6); cl = cv2.resize(cl, (W, H))[..., None]
    cl = np.clip(cl * 1.3, 0, 1)
    img = img * (1 - 0.85 * cl) + 250 * 0.85 * cl
    return img.astype(np.uint8)

LIGHT = np.array([0.4, -0.5, 0.75]); LIGHT /= np.linalg.norm(LIGHT)

def draw(img, cam, P, T, cols, alpha=None, edges=False, shade=True, edgecol=(25, 25, 25)):
    p2, z = cam.proj(P)
    tz = z[T].mean(1); ok = (z[T] > 0.1).all(1)
    order = np.argsort(-tz); order = order[ok[order]]
    n = np.cross(P[T[:, 1]] - P[T[:, 0]], P[T[:, 2]] - P[T[:, 0]]); n /= np.linalg.norm(n, axis=1)[:, None] + 1e-12
    lam = 0.45 + 0.55 * np.abs(n @ LIGHT) if shade else np.ones(len(T))
    pts = (p2[T] * 4).astype(np.int32)   # sous-pixel (shift=2)
    tr = alpha is not None and (alpha < 1).any()
    if tr: lay = img.copy(); msk = np.zeros(img.shape[:2], np.uint8); aval = float(alpha[alpha < 1].mean())
    for i in order:
        c = tuple(int(v) for v in cols[i] * lam[i])
        if tr and alpha[i] < 1:
            cv2.fillConvexPoly(lay, pts[i], c, cv2.LINE_8, 2); cv2.fillConvexPoly(msk, pts[i], 255, cv2.LINE_8, 2)
        else:
            if tr: cv2.fillConvexPoly(msk, pts[i], 0, cv2.LINE_8, 2)
            cv2.fillConvexPoly(img, pts[i], c, cv2.LINE_AA, 2)
            if edges: cv2.polylines(img, [pts[i]], True, edgecol, 1, cv2.LINE_AA, 2)
    if tr:
        a = (cv2.GaussianBlur(msk, (3, 3), 0).astype(np.float32) / 255 * aval)[..., None]
        img[:] = (img * (1 - a) + lay * a).astype(np.uint8)

def blade_tris(center, R0, R, chord, ang, axis='z', n=8, twist=0.0):
    """Pale plate (deux triangles par tronçon) dans le plan du rotor."""
    P, T = [], []
    for k in range(n + 1):
        r = R0 + (R - R0) * k / n; c = chord * (1.0 if k < n else 0.7)
        for s in (-0.5, 0.5):
            if axis == 'z':   # rotor principal : plan horizontal
                ca, sa = math.cos(ang), math.sin(ang)
                P.append([center[0] + r * ca - s * c * sa, center[1] + r * sa + s * c * ca, center[2]])
            else:             # rotor anticouple : plan vertical x-z
                ca, sa = math.cos(ang), math.sin(ang)
                P.append([center[0] + r * ca - s * c * sa, center[1], center[2] + r * sa + s * c * ca])
    for k in range(n):
        a = 2 * k; T += [[a, a + 1, a + 3], [a, a + 3, a + 2]]
    return np.array(P), np.array(T)
