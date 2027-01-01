"""Maillage avec défauts initiaux (EN 1993-1-1 §5.3) :
- défaut de rectitude de chaque barre : flèche sinusoïdale e0 = L/200 (courbe b, analyse plastique), dans l'axe local y ;
- faux aplomb global : phi = 1/200 x alpha_h x alpha_m = 1/378, dans le sens du vent (+X)."""
import re, math, json
txt = open('pylone.mail').read(); geo = json.load(open('pylone_geo.json'))
cb = txt[txt.index('COOR_3D'):txt.index('FINSF', txt.index('COOR_3D'))]
co = {int(m.group(1)): [float(m.group(2)), float(m.group(3)), float(m.group(4))] for m in re.finditer(r'^N(\d+) (\S+) (\S+) (\S+)$', cb, flags=re.M)}
sb = txt[txt.index('SEG2'):txt.index('FINSF', txt.index('SEG2'))]
el = [(int(m.group(2)), int(m.group(3))) for m in re.finditer(r'^M(\d+) N(\d+) N(\d+)$', sb, flags=re.M)]
em = geo['elem_member']
mem = {}
for i, (a, b) in enumerate(el): mem.setdefault(em[i], []).append((a, b))
new = {n: list(p) for n, p in co.items()}
use = {}
for a, b in el: use[a] = use.get(a, 0)+1; use[b] = use.get(b, 0)+1
for m, segs in mem.items():
    chain = [segs[0][0]] + [s[1] for s in segs]               # nœuds ordonnés de la barre
    if len(chain) < 3: continue
    A, B = co[chain[0]], co[chain[-1]]; L = math.dist(A, B); t = [(B[i]-A[i])/L for i in range(3)]
    if abs(t[2]) > 0.9999: y = [0.0, 1.0, 0.0]
    else:
        y = [-t[1], t[0], 0.0]; ny = math.hypot(y[0], y[1]); y = [c/ny for c in y]
    e0 = L/200.0
    for k, n in enumerate(chain[1:-1], 1):
        if use[n] != 2: continue                                # nœud partagé (croisement) : non déplacé
        s = math.dist(A, co[n])/L; d = e0*math.sin(math.pi*s)
        for i in range(3): new[n][i] += d*y[i]
phi = 1/200*max(2/3, min(1.0, 2/math.sqrt(66.0)))*math.sqrt(0.5*(1+1/4))
for n in new: new[n][0] += phi*co[n][2]
head, rest = txt.split('COOR_3D\n', 1); rest = rest.split('FINSF\n', 1)[1]
body = ''.join(f'N{n} {new[n][0]:.3f} {new[n][1]:.3f} {new[n][2]:.3f}\n' for n in sorted(new))
open('pylone_imp.mail', 'w').write(head + 'COOR_3D\n' + body + 'FINSF\n' + rest)
print('faux aplomb 1/%.0f' % (1/phi), '; déplacement max du défaut en tête : %.0f mm' % (phi*66000))
