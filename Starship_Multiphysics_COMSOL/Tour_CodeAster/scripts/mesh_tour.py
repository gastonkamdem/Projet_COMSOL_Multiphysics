"""Maillage poutres de la tour de lancement (échelle réelle, mm), reprise de la tour du modèle COMSOL Starship (×100).
Sortie : tour.mail (format Aster) + tour_elems.json (pour le post-traitement)."""
import json, math
S = 100.0                      # échelle maquette -> réel
Z0 = -200.0                    # pied de tour dans le modèle (mm maquette) -> sol réel z = 0
XL, XR, YB = 85*S, 195*S, 55*S # axes des montants (réel, mm)
levels = [(-200 + k*(1385/14)) for k in range(15)]   # 15 niveaux de traverses (maquette)
Zs = [round((z - Z0)*S, 3) for z in levels]           # 0 ... 138 500 mm
nodes = {}; elems = []; groups = {}
def nid(p):
    key = tuple(round(c, 3) for c in p)
    if key not in nodes: nodes[key] = len(nodes) + 1
    return nodes[key]
def seg(a, b, g, nsub=1):
    pa = [a[i] for i in range(3)]; pb = [b[i] for i in range(3)]
    prev = nid(pa)
    for k in range(1, nsub + 1):
        p = [pa[i] + (pb[i]-pa[i])*k/nsub for i in range(3)]
        n = nid(p); elems.append((prev, n, g)); prev = n
corners = [(XL, -YB), (XR, -YB), (XR, YB), (XL, YB)]
# montants (subdivisés à chaque niveau, 4 éléments par étage)
for (x, y) in corners:
    for k in range(14): seg((x, y, Zs[k]), (x, y, Zs[k+1]), 'MONTANT', 4)
# traverses à chaque niveau
for k in range(15):
    for i in range(4):
        (x1, y1), (x2, y2) = corners[i], corners[(i+1) % 4]
        seg((x1, y1, Zs[k]), (x2, y2, Zs[k]), 'TRAVERSE', 4)
# diagonales en croix sur chaque face et chaque étage (croisement non connecté -> 2 éléments chacune)
for k in range(14):
    for i in range(4):
        (x1, y1), (x2, y2) = corners[i], corners[(i+1) % 4]
        seg((x1, y1, Zs[k]), (x2, y2, Zs[k+1]), 'DIAGONALE', 2)
        seg((x2, y2, Zs[k]), (x1, y1, Zs[k+1]), 'DIAGONALE', 2)
# plateforme sommitale : diagonales horizontales
seg((XL, -YB, Zs[14]), (XR, YB, Zs[14]), 'TRAVERSE', 4); seg((XR, -YB, Zs[14]), (XL, YB, Zs[14]), 'TRAVERSE', 4)
# bras de levage (chopsticks) : 2 bras, longerons haut/bas + 5 montants, encastrés sur la face x = XL
zc_hi, zc_lo = (1120 - Z0)*S, (1088 - Z0)*S
xs = [-47.916666*S, -17.708333*S, 12.5*S, 42.708333*S, 72.916666*S, XL]
for ys in (-52*S, 52*S):
    for zz in (zc_hi, zc_lo):
        for a, b in zip(xs[:-1], xs[1:]): seg((a, ys, zz), (b, ys, zz), 'BRAS', 2)
    for xv in xs[:-1]: seg((xv, ys, zc_lo), (xv, ys, zc_hi), 'BRAS', 2)
    # chariot : liaison rigide bras -> montants (tronçons courts vers les deux montants de la face)
    for zz in (zc_hi, zc_lo): seg((XL, ys, zz), (XL, math.copysign(YB, ys), zz), 'CHARIOT', 1)
# bras QD (alimentation) à 72 m : poutre console depuis la face x = XL
zq = (722 - Z0)*S
seg((46*S, -30*S, zq), (XL, -30*S, zq), 'BRAS_QD', 4)
seg((XL, -30*S, zq), (XL, -YB, zq), 'CHARIOT', 1)
# les liaisons chariot arrivent sur des points des montants : il faut qu'ils soient des nœuds des montants
# -> on insère ces cotes comme niveaux supplémentaires en re-subdivisant les montants
extra = sorted({zc_hi, zc_lo, zq})
nodes.clear(); elems.clear()
def zsplit(z0, z1, n):
    pts = [z0 + (z1-z0)*k/n for k in range(n+1)]
    for e in extra:
        if z0 < e < z1 and all(abs(e-p) > 1 for p in pts): pts.append(e)
    return sorted(pts)
for (x, y) in corners:
    for k in range(14):
        p = zsplit(Zs[k], Zs[k+1], 4)
        for a, b in zip(p[:-1], p[1:]): seg((x, y, a), (x, y, b), 'MONTANT', 1)
for k in range(15):
    for i in range(4):
        (x1, y1), (x2, y2) = corners[i], corners[(i+1) % 4]
        seg((x1, y1, Zs[k]), (x2, y2, Zs[k]), 'TRAVERSE', 8)
for k in range(14):
    for i in range(4):
        (x1, y1), (x2, y2) = corners[i], corners[(i+1) % 4]
        seg((x1, y1, Zs[k]), (x2, y2, Zs[k+1]), 'DIAGONALE', 8)
        seg((x2, y2, Zs[k]), (x1, y1, Zs[k+1]), 'DIAGONALE', 8)
seg((XL, -YB, Zs[14]), (XR, YB, Zs[14]), 'TRAVERSE', 8); seg((XR, -YB, Zs[14]), (XL, YB, Zs[14]), 'TRAVERSE', 8)
for ys in (-52*S, 52*S):
    for zz in (zc_hi, zc_lo):
        for a, b in zip(xs[:-1], xs[1:]): seg((a, ys, zz), (b, ys, zz), 'BRAS', 2)
    for xv in xs[:-1]: seg((xv, ys, zc_lo), (xv, ys, zc_hi), 'BRAS', 2)
    for zz in (zc_hi, zc_lo): seg((XL, ys, zz), (XL, math.copysign(YB, ys), zz), 'CHARIOT', 1)
seg((46*S, -30*S, zq), (XL, -30*S, zq), 'BRAS_QD', 4)
seg((XL, -30*S, zq), (XL, -YB, zq), 'CHARIOT', 1)
inv = {v: k for k, v in nodes.items()}
base = [n for p, n in nodes.items() if abs(p[2]) < 1e-6 and (p[0], p[1]) in [(float(a), float(b)) for a, b in corners]]
tip_chop = [n for p, n in nodes.items() if abs(p[0] - xs[0]) < 1 and abs(p[2] - zc_lo) < 1]
top = [n for p, n in nodes.items() if abs(p[2] - Zs[14]) < 1e-6 and (p[0], p[1]) in [(float(a), float(b)) for a, b in corners]]
qd_tip = [n for p, n in nodes.items() if abs(p[0] - 46*S) < 1 and abs(p[2] - zq) < 1]
with open('tour.mail', 'w') as f:
    f.write('TITRE\ntour de lancement\nFINSF\nCOOR_3D\n')
    for n in range(1, len(nodes)+1): x, y, z = inv[n]; f.write(f'N{n} {x:.3f} {y:.3f} {z:.3f}\n')
    f.write('FINSF\nSEG2\n')
    for i, (a, b, g) in enumerate(elems, 1): f.write(f'M{i} N{a} N{b}\n')
    f.write('FINSF\n')
    for g in sorted({e[2] for e in elems}):
        ids = [f'M{i}' for i, e in enumerate(elems, 1) if e[2] == g]
        f.write(f'GROUP_MA\n{g}\n'); [f.write(' '.join(ids[j:j+10]) + '\n') for j in range(0, len(ids), 10)]; f.write('FINSF\n')
    for g, l in (('BASE', base), ('SOMMET', top), ('BOUT_BRAS', tip_chop), ('BOUT_QD', qd_tip)):
        f.write(f'GROUP_NO\n{g}\n' + ' '.join(f'N{n}' for n in l) + '\nFINSF\n')
    f.write('FIN\n')
print(len(nodes), 'noeuds', len(elems), 'elements', {g: sum(1 for e in elems if e[2] == g) for g in sorted({e[2] for e in elems})}, 'base', len(base), 'sommet', len(top), 'bras', tip_chop, 'qd', qd_tip, 'H', Zs[14], 'zbras', zc_lo, zc_hi, 'zqd', zq)
json.dump({'Zs': Zs, 'zc': [zc_lo, zc_hi], 'zq': zq, 'XL': XL, 'XR': XR, 'YB': YB}, open('tour_geo.json', 'w'))
