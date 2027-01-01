"""Vitesse de vent critique par vérification des barres (EN 1993-1-1, flambement des cornières autour de l'axe faible v).
Efforts = efforts Code_Aster poids + s x efforts Code_Aster vent de référence (10 m/s), s = (V/10)^2 (élasticité linéaire)."""
import json, math, numpy as np
from sections import SEC, props
geo = json.load(open('pylone_geo.json')); em = np.array(geo['elem_member']); eg = geo['elem_group']; members = geo['members']
fy = 355.0; eps = math.sqrt(235/fy)
def rd(f):
    rows = [l for l in open(f) if ';' in l]; h = [c.strip() for c in rows[0].split(';')]
    out = {}
    for r in rows[1:]:
        d = dict(zip(h, [c.strip() for c in r.split(';')])); i = int(d['MAILLE'])-1
        out.setdefault(i, []).append([float(d['N']), float(d['MFY']), float(d['MFZ'])])
    return np.array([out[i][:2] for i in range(len(out))])          # (ne, 2 noeuds, 3)
G, W = rd('efge_poids.csv'), rd('efge_vent10.csv')
ne = len(eg)
A = np.array([props(*SEC[g])['A'] for g in eg]); P = [props(*SEC[g]) for g in eg]
Wel = np.array([p['I']/(SEC[g][0]-p['e']) for p, g in zip(P, eg)])
chi = np.zeros(ne); lam = np.zeros(ne)
for i in range(ne):
    L = members[em[i]][1]; l = L/P[i]['iv']/(93.9*eps); phi = 0.5*(1+0.34*(l-0.2)+l*l)
    chi[i] = min(1.0, 1/(phi+math.sqrt(phi*phi-l*l))); lam[i] = l
def util(s):
    E = G + s*W; N = E[:, :, 0]; M = np.abs(E[:, :, 1]) + np.abs(E[:, :, 2])
    u = np.where(N < 0, -N/(chi[:, None]*A[:, None]*fy), N/(A[:, None]*fy)) + M/(Wel[:, None]*fy)
    return u.max(axis=1)
lo, hi = 0.0, 400.0
for _ in range(60):
    mid = (lo+hi)/2
    if util(mid).max() < 1: lo = mid
    else: hi = mid
s = lo; V = 10*math.sqrt(s); u = util(s); i = int(u.argmax())
print(f"Vent critique (1re barre à 100 %) : V = {V:.1f} m/s = {V*3.6:.0f} km/h (s = {s:.1f})")
print(f"  barre critique : groupe {eg[i]}, élément {i+1}, lambda_v = {lam[i]:.2f}, chi = {chi[i]:.3f}, longueur {members[em[i]][1]/1000:.2f} m")
for V2 in (30, 35, 40, 45):
    uu = util((V2/10)**2); j = int(uu.argmax()); print(f"  V = {V2} m/s : taux max {uu.max():.2f} ({eg[j]})")
order = np.argsort(-u)[:8]
print('  barres les plus chargées à V critique :', [(eg[k], k+1, round(float(u[k]), 2)) for k in order])
json.dump({'Vcrit': V, 's': s, 'elem': i+1, 'group': eg[i]}, open('vcrit.json', 'w'))
uu = util((40/10)**2)
print('taux max par famille à 40 m/s :', {g: round(float(max(uu[k] for k in range(ne) if eg[k] == g)), 2) for g in SEC if g in eg})
