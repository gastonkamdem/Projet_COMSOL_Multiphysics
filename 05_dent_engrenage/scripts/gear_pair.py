"""Profils complets du pignon (z1) et de la roue (z2) taillés par outil-crémaillère, prêts pour COMSOL.
Le pignon est centré en (0, 0), une dent dirigée vers +y ; la roue est centrée en (0, a),
un creux dirigé vers le pignon. Points fins dans la zone d'engrènement, allégés ailleurs.
Usage : python gear_pair.py m z1 z2 x1 rho1 rho2 sortie_pignon sortie_roue"""
import sys
import numpy as np
from shapely.geometry import Polygon, Point, LineString
from shapely import affinity
from shapely.ops import unary_union

m = float(sys.argv[1]); z1, z2 = int(sys.argv[2]), int(sys.argv[3])
x1 = float(sys.argv[4]); rho1, rho2 = float(sys.argv[5]), float(sys.argv[6])
outP, outW = sys.argv[7], sys.argv[8]
alpha = np.radians(20.0); p = np.pi * m; ha0 = 1.25 * m

def tool(rho):
    T = []
    w = p / 4
    for k in range(-6, 7):
        uc = k * p; H = 4 * m
        poly = Polygon([(uc - (w - ha0 * np.tan(alpha)), -ha0), (uc + (w - ha0 * np.tan(alpha)), -ha0),
                        (uc + w + H * np.tan(alpha), H), (uc - w - H * np.tan(alpha), H)])
        if rho > 0:
            poly = poly.buffer(-rho * m, join_style=2).buffer(rho * m, resolution=64)
        T.append(poly)
    return unary_union(T)

def gear(z, x, rho):
    r = m * z / 2; ra = r + m * (1 + x)
    g = Point(0, 0).buffer(ra, resolution=4096)
    t = tool(rho)
    # on taille une dent en haut, puis on recopie par rotation
    for phi in np.linspace(-1.2 * 2 * np.pi / z * 3, 1.2 * 2 * np.pi / z * 3, 700):
        tt = affinity.rotate(affinity.translate(t, xoff=-r * phi, yoff=r + x * m), -phi, origin=(0, 0), use_radians=True)
        g = g.difference(tt)
    g = affinity.rotate(g, np.pi / z, origin=(0, 0), use_radians=True)
    # une dent propre (centrée en haut) puis recopie
    half = np.pi / z
    wedge = Polygon([(0, 0)] + [(2 * ra * np.sin(a), 2 * ra * np.cos(a)) for a in np.linspace(-half, half, 40)])
    tooth = g.intersection(wedge)
    full = unary_union([affinity.rotate(tooth, 2 * np.pi * k / z, origin=(0, 0), use_radians=True) for k in range(z)])
    full = full.buffer(1e-4).buffer(-1e-4)
    full = full.buffer(-0.25, resolution=32).buffer(0.25, resolution=32)   # arrondi des arêtes de tête (r = 0,25 mm)
    return full

def export(poly, center, window_dir, window_deg, out, tol_fine=0.0003, tol_coarse=0.01):
    xy = np.array(poly.exterior.coords)[:-1]
    ang = np.degrees(np.arctan2(xy[:, 0] - center[0], xy[:, 1] - center[1]))
    d = (ang - window_dir + 180) % 360 - 180
    inside = np.abs(d) < window_deg
    pts = []
    i0 = 0; n = len(xy)
    # parcours par tronçons homogènes
    runs = []
    cur = inside[0]; start = 0
    for i in range(1, n + 1):
        if i == n or inside[i] != cur:
            runs.append((cur, start, i)); start = i
            if i < n: cur = inside[i]
    for ins, a, b in runs:
        seg = xy[a:b]
        if len(seg) > 2:
            seg = np.array(LineString(seg).simplify(tol_fine if ins else tol_coarse).coords)
        pts.append(seg)
    pts = np.vstack(pts)
    np.savetxt(out, pts, fmt="%.5f")
    return len(pts)

a = m * (z1 + z2) / 2
P = gear(z1, x1, rho1)
W = gear(z2, -x1, rho2)
W = affinity.rotate(W, np.pi + np.pi / z2, origin=(0, 0), use_radians=True)
W = affinity.translate(W, 0, a)
nP = export(P, (0, 0), 0, 70, outP)
nW = export(W, (0, a), 180, 35, outW)
print(f"a={a} pignon {nP} points, roue {nW} points, chevauchement={P.intersection(W).area:.4f} mm2")
