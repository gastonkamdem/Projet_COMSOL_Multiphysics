"""Images de l'animation finale : 3 vues (esthétique / maillage / simulation) pour le modèle initial et le modèle optimisé,
côte à côte, synchronisées, échelle de von Mises commune (log). Les champs viennent des exports COMSOL (dyn_<tag>.npz).
Usage : python3 frames.py OUTDIR"""
import numpy as np, cv2, math, sys, os, json, matplotlib
from scipy.spatial import cKDTree
from render import *
from PIL import Image, ImageDraw, ImageFont
OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/frames'; os.makedirs(OUT, exist_ok=True)
F = lambda s: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', s)
FB = lambda s: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', s)
CM = matplotlib.colormaps['jet']
VLO, VHI = 1.0, 600.0          # échelle commune de von Mises (MPa), logarithmique
XM, ZH, XT, YT, ZT, RT = 3.35, 2.89, 10.06, 0.33, 1.23, 0.83
OM, OMT = 410 / 60 * 2 * math.pi, 2200 / 60 * 2 * math.pi
SCALE = 3.0                    # amplification de la déformée

def cmap(v):
    s = np.clip((np.log10(np.maximum(v, VLO)) - math.log10(VLO)) / (math.log10(VHI) - math.log10(VLO)), 0, 1)
    return (CM(s)[:, :3][:, ::-1] * 255)

def model(tag, msh, npz):
    P, T, G = load_mesh(msh)
    D = np.load(npz) if npz and os.path.exists(npz) else None
    if D is not None:   # correspondance noeuds gmsh <-> points exportés COMSOL (mêmes coordonnées)
        d, j = cKDTree(D['xyz']).query(P); print(tag, 'écart max de correspondance', d.max())
        U = D['u'][:, j, :]; S = D['s'][:, j]; t = D['t']
    else:
        t = np.linspace(0, 0.0732, 13); U = np.zeros((len(t), len(P), 3)); S = np.zeros((len(t), len(P)))
    lay = npz.replace('dyn_', 'lay_') if npz else None
    if lay and os.path.exists(lay):     # peau, portes, encadrements (coque multicouche) : von Mises max dans l'épaisseur
        L = np.load(lay); skin = np.isin(G, ['peau', 'porte_av', 'porte_ar', 'encadrement_verriere', 'encadrement_portes'])
        nodes = np.unique(T[skin]); tr = cKDTree(L['xyz'])
        nb = tr.query_ball_point(P[nodes], 0.004)
        for kk in range(len(t)):
            Ls = L['s'][kk]; S[kk, nodes] = [Ls[ii].max() if len(ii) else 0 for ii in nb]
        print(tag, 'peau : von Mises max', L['s'].max())
    return dict(P=P, T=T, G=G, U=U, S=S, t=t)

def rotor_loader(path='/home/claude/helico2/rotor.npz'):
    R = np.load(path)
    def get(t):
        az = math.degrees(OM * t); base = (az // 90) * 90; j = int(round((az - base) / 7.5)) % 12
        rot = math.radians(az - base - 7.5 * j) + math.radians(base)   # rotation complémentaire (pales identiques tous les 90°)
        P = R[f'P{j}'].copy(); c, s_ = math.cos(rot), math.sin(rot); dx, dy = P[:, 0] - XM, P[:, 1]
        P[:, 0] = XM + c * dx - s_ * dy; P[:, 1] = s_ * dx + c * dy
        V = R[f'V{j}']; return P, R[f'E{j}'], V[R[f'E{j}']].max(1)
    return get

def rotor_blades(t, P0, deform=None):
    """4 pales du rotor principal (rotation continue, sens unique) + 2 pales anticouple (déjà maillées, tournées autour de y)."""
    a = OM * t; BP, BT = [], []
    for b in range(4):
        p, tt = blade_tris((XM, 0, ZH), 0.26, 5.35, 0.30, a + b * math.pi / 2); BT.append(tt + sum(len(x) for x in BP)); BP.append(p)
    return np.vstack(BP), np.vstack(BT)

def spin_tail(P, G_nodes_mask, t):
    """Rotation des pales et du moyeu anticouple autour de l'axe y passant par (XT, ZT)."""
    a = OMT * t; c, s = math.cos(a), math.sin(a); Q = P.copy(); m = G_nodes_mask
    dx, dz = P[m, 0] - XT, P[m, 2] - ZT; Q[m, 0] = XT + c * dx - s * dz; Q[m, 2] = ZT + s * dx + c * dz
    return Q

def view(M, k, kind, cam, W, H, tsky):
    img = sky(W, H, tsky) if kind == 'esth' else np.full((H, W, 3), 255, np.uint8)
    P = M['P'] + (SCALE * M['U'][k] if kind == 'sim' else 0)
    tailmask = np.zeros(len(P), bool)
    for g in ('pales_anticouple', 'moyeu_anticouple'):
        tailmask[np.unique(M['T'][M['G'] == g])] = True
    P = spin_tail(P, tailmask, M['t'][k])
    BP, BT = rotor_blades(M['t'][k], P)
    T = M['T']; PP = np.vstack([P, BP]); TT = np.vstack([T, BT + len(P)])
    if kind == 'esth':
        cols = np.array([esth_color(g)[0] for g in M['G']], float); al = np.array([esth_color(g)[1] for g in M['G']])
        CC = np.vstack([cols, np.tile([40, 40, 44], (len(BT), 1))]); AA = np.concatenate([al, np.ones(len(BT))])
        draw(img, cam, PP, TT, CC, AA)
    elif kind == 'mesh':
        cols = np.tile([225, 222, 218], (len(T), 1)).astype(float)
        win = np.isin(M['G'], ['verriere', 'vitre_menton', 'vitre_porte_av', 'vitre_porte_ar'])
        cols[win] = (235, 220, 200)
        CC = np.vstack([cols, np.tile([120, 120, 120], (len(BT), 1))])
        AA = np.concatenate([np.ones(len(T)), np.full(len(BT), 0.25)])
        draw(img, cam, PP, TT, CC, AA, edges=True, edgecol=(120, 115, 110))
    else:
        sv = M['S'][k][T].mean(1); cols = cmap(sv)
        skin = np.isin(M['G'], ['peau', 'porte_av', 'porte_ar', 'encadrement_portes', 'encadrement_verriere', 'verriere', 'vitre_menton', 'vitre_porte_av', 'vitre_porte_ar', 'capotage'])
        cols[skin] = (200, 200, 200); al = np.where(skin, 0.18, 1.0)
        CC = np.vstack([cols, np.tile([120, 120, 120], (len(BT), 1))]); AA = np.concatenate([al, np.full(len(BT), 0.18)])
        draw(img, cam, PP, TT, CC, AA)
    return img

if __name__ == '__main__':
    I = model('I', '/home/claude/helico2/helico2_init.msh', '/home/claude/helico2/dyn_I.npz')
    O = model('O', '/home/claude/helico2/helico2_opt.msh', '/home/claude/helico2/dyn_O.npz')
    W, H = 760, 470
    cam = Cam(-128, 20, (4.9, 0, 1.25), 16.5, W, H, 0.95)
    camc = Cam(-112, 24, (3.6, 0, 1.4), 8.2, W, H, 0.95)       # vue rapprochée cabine/mât pour la simulation
    nk = len(I['t'])
    for k in range(nk):
        rows = []
        for kind, c in (('esth', cam), ('mesh', camc), ('sim', camc)):
            rows.append([view(M, k, kind, c, W, H, k / nk * 0.6) for M in (I, O)])
        np.save(f'{OUT}/raw_{k:02d}.npy', np.array([[r[0], r[1]] for r in rows], dtype=np.uint8))
        print('frame', k)

# ---------- style "bandes" (comme la première animation) : échelle commune, rouge saturé au-dessus de la borne haute
BANDS = [0, 10, 20, 35, 50, 75, 100, 130, 170, 220, 280]          # MPa
BCOL = [(130, 20, 30), (175, 50, 35), (200, 110, 40), (190, 150, 50), (160, 175, 70), (90, 190, 120),
        (40, 200, 230), (30, 150, 245), (25, 95, 235), (20, 40, 200), (30, 20, 150)]   # BGR : bleu foncé -> rouge foncé
def bandcol(v):
    i = np.clip(np.searchsorted(BANDS, v, side='right') - 1, 0, len(BCOL) - 1)
    return np.array(BCOL, float)[i]

def sim_view(M, k, cam, W, H, tsky, R=None, kr=None, cut=False):
    """Vue simulée sur fond de ciel : déformée amplifiée, von Mises en bandes (peau comprise), vitres transparentes,
    pales du rotor principal calculées (R = résultats du rotor) et rotor anticouple en rotation."""
    img = sky(W, H, tsky)
    P = M['P'] + SCALE * M['U'][k]
    tailmask = np.zeros(len(P), bool)
    for g in ('pales_anticouple', 'moyeu_anticouple'): tailmask[np.unique(M['T'][M['G'] == g])] = True
    P = spin_tail(P, tailmask, M['t'][k])
    T = M['T']; sv = M['S'][k][T].max(1); cols = bandcol(sv)
    win = np.isin(M['G'], ['verriere', 'vitre_menton', 'vitre_porte_av', 'vitre_porte_ar'])
    cols[win] = (235, 225, 215); al = np.where(win, 0.35, 1.0)
    if cut:   # coupe : peau, portes, capotage et vitres transparents pour voir la structure interne
        skin = np.isin(M['G'], ['peau', 'porte_av', 'porte_ar', 'encadrement_portes', 'encadrement_verriere', 'capotage', 'verriere', 'vitre_menton', 'vitre_porte_av', 'vitre_porte_ar'])
        cols[skin] = (235, 230, 225); al = np.where(skin, 0.15, 1.0)
    PP, TT, CC, AA = P, T, cols, al
    if R is not None:
        bp, bt, bs = R(kr)
        PP = np.vstack([P, bp]); TT = np.vstack([T, bt + len(P)]); CC = np.vstack([cols, bandcol(bs)]); AA = np.concatenate([al, np.full(len(bt), 0.15 if cut else 1.0)])
    draw(img, cam, PP, TT, CC, AA)
    return img
