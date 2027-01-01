"""Pylône 500 kV double terne, conception propre (mm). Ligne suivant Y, consoles suivant ±X, vent suivant +X.
Sortie : pylone.mail (Aster), pylone_geo.json (barres, longueurs de flambement, points d'accrochage)."""
import json, math
NSUB = 4                                    # éléments par barre (capture du flambement)
nodes, elems = {}, []                       # elems : (n1, n2, groupe, id_barre)
members = []                                # (groupe, longueur)
def nid(p):
    k = tuple(round(c, 1) for c in p)
    if k not in nodes: nodes[k] = len(nodes) + 1
    return nodes[k]
def bar(a, b, g, n=NSUB):
    L = math.dist(a, b); mid = len(members); members.append((g, L))
    prev = nid(a)
    for k in range(1, n+1):
        p = [a[i] + (b[i]-a[i])*k/n for i in range(3)]; q = nid(p); elems.append((prev, q, g, mid)); prev = q
def xbar(a, b, c, d, g):                    # croix de Saint-André : deux barres reliées au croisement (milieu)
    m = [(a[i]+b[i]+c[i]+d[i])/4 for i in range(3)]
    bar(a, m, g, 2); bar(m, b, g, 2); bar(c, m, g, 2); bar(m, d, g, 2)
def hw(z):                                  # demi-largeur du fût
    if z <= 36000: return 6000 - 3000*z/36000
    if z <= 60000: return 3000
    return 3000 - 2000*(z-60000)/6000
Z = [0, 4000, 8000, 12000, 16000, 20000, 24000, 28000, 32000, 36000, 40000, 44000, 48000, 52000, 56000, 60000, 63000, 66000]
def corners(z): w = hw(z); return [(w, -w, z), (w, w, z), (-w, w, z), (-w, -w, z)]
def leg_g(z): return 'MONT_A' if z < 20000 else ('MONT_B' if z < 36000 else 'MONT_C')
def br_g(z): return 'DIAG_A' if z < 20000 else ('DIAG_B' if z < 36000 else 'DIAG_C')
for k in range(len(Z)-1):
    z0, z1 = Z[k], Z[k+1]; c0, c1 = corners(z0), corners(z1)
    for i in range(4): bar(c0[i], c1[i], leg_g(z0))                          # montants
    for i in range(4):                                                          # croix sur les 4 faces
        j = (i+1) % 4; xbar(c0[i], c1[j], c0[j], c1[i], br_g(z0) if z1 <= 60000 else 'POINTE')
        if z1 <= 20000:                  # RENFORT : maintien des montants à mi-panneau (vers le croisement de la croix)
            m = [(c0[i][q]+c1[j][q]+c0[j][q]+c1[i][q])/4 for q in range(3)]
            for leg in (i, j):
                pm = [(c0[leg][q]+c1[leg][q])/2 for q in range(3)]; bar(pm, m, 'REDOND', 2)
for z in Z[1:]:
    c = corners(z)
    if z < 36000 and z != 20000: continue                                       # fût en croix : pas de ceinture
    g = 'HORIZ_A' if z <= 36000 else ('HORIZ_C' if z <= 60000 else 'POINTE')
    for i in range(4): bar(c[i], c[(i+1) % 4], g)                                # ceintures
    if z in (20000, 36000, 40000, 44000, 48000, 52000, 56000, 60000): xbar(c[0], c[2], c[1], c[3], 'DIAPH')   # diaphragmes
# consoles : membrure haute au niveau za, membrure basse partant de za-4 m, pointe à L ; trois niveaux, deux côtés
ARMS = [(40000, 11000), (48000, 13000), (56000, 11000)]
tips = []
for za, L in ARMS:
    for s in (1, -1):
        w = 3000; tip = (s*L, 0.0, za); tips.append({'z': za, 'x': s*L})
        tA, tB = (s*w, -w, za), (s*w, w, za); bA, bB = (s*w, -w, za-4000), (s*w, w, za-4000)
        tipA = tipB = (s*L, 0.0, za)       # les 4 membrures convergent au nœud d'accrochage
        n = 4
        def lerp(p, q, t): return tuple(p[i] + (q[i]-p[i])*t for i in range(3))
        pts = {}
        for key, p, q in (('tA', tA, tipA), ('tB', tB, tipB), ('bA', bA, tipA), ('bB', bB, tipB)):
            pts[key] = [lerp(p, q, t/n) for t in range(n+1)]
            for t in range(n): bar(pts[key][t], pts[key][t+1], 'CONS_M', 2)
        for t in range(1, n):
            for side in ('A', 'B'):
                bar(pts['b'+side][t], pts['t'+side][t], 'CONS_T', 2)                     # montants
                bar(pts['b'+side][t-1], pts['t'+side][t], 'CONS_T', 2)                   # diagonales
            bar(pts['tA'][t], pts['tB'][t], 'CONS_T', 2); bar(pts['bA'][t], pts['bB'][t], 'CONS_T', 2)
            bar(pts['tA'][t-1], pts['tB'][t], 'CONS_T', 2)
        bar(pts['bA'][n-1], tipA, 'CONS_T', 2) if False else None
# chevalet de câble de garde au sommet : consoles de 4 m
gw = []
for s in (1, -1):
    tip = (s*4500, 0.0, 66000); gw.append(tip)
    for y in (-1000, 1000):
        bar((s*1000, y, 66000), tip, 'POINTE', 2); bar((s*2000, 2*y, 63000), tip, 'POINTE', 2)
inv = {v: k for k, v in nodes.items()}
def find(p): return nodes[tuple(round(c, 1) for c in p)]
base = [find(c) for c in corners(0)]
tipn = [find((t['x'], 0.0, t['z'])) for t in tips]
gwn = [find(p) for p in gw]
top = find((1000, -1000, 66000))
groups = sorted({e[2] for e in elems})
with open('pylone.mail', 'w') as f:
    f.write('TITRE\npylone 500 kV\nFINSF\nCOOR_3D\n')
    for n in range(1, len(nodes)+1): x, y, z = inv[n]; f.write(f'N{n} {x:.1f} {y:.1f} {z:.1f}\n')
    f.write('FINSF\nSEG2\n')
    for i, (a, b, g, m) in enumerate(elems, 1): f.write(f'M{i} N{a} N{b}\n')
    f.write('FINSF\n')
    for g in groups:
        ids = [f'M{i}' for i, e in enumerate(elems, 1) if e[2] == g]
        f.write(f'GROUP_MA\n{g}\n' + '\n'.join(' '.join(ids[j:j+10]) for j in range(0, len(ids), 10)) + '\nFINSF\n')
    for g, l in [('BASE', base), ('SOMMET', [top])] + [(f'PH{i+1}', [n]) for i, n in enumerate(tipn)] + [(f'GW{i+1}', [n]) for i, n in enumerate(gwn)]:
        f.write(f'GROUP_NO\n{g}\n' + ' '.join(f'N{n}' for n in l) + '\nFINSF\n')
    f.write('FIN\n')
json.dump({'elem_member': [e[3] for e in elems], 'elem_group': [e[2] for e in elems], 'members': members,
           'tips': tips, 'gw': gw, 'arms': ARMS}, open('pylone_geo.json', 'w'))
print(len(nodes), 'nœuds', len(elems), 'éléments', len(members), 'barres', {g: sum(1 for e in elems if e[2] == g) for g in groups})
