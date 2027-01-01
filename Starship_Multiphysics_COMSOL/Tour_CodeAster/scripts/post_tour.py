"""Post-traitement des résultats Code_Aster de la tour : contraintes maximales et flambement (EN 1993-1-1).
Entrées : sipm_*.csv et efge_*.csv exportés par Code_Aster ; tour.mail ; sections de tour.comm."""
import csv, math, re, json
fy, E = 355.0, 210000.0
eps = math.sqrt(235/fy)
txt = open('tour.mail').read()
fam = {}
for gm in re.finditer(r'GROUP_MA\n(\w+)\n(.*?)FINSF', txt, flags=re.S):
    if re.fullmatch(r'C\d\d', gm.group(1)): continue
    for e in gm.group(2).split(): fam[int(e[1:])] = gm.group(1)
def tube(D, t): A = math.pi*(D-t)*t; I = math.pi/64*(D**4-(D-2*t)**4); return A, I, I/(D/2)
def box(H, t): A = H**2-(H-2*t)**2; I = (H**4-(H-2*t)**4)/12; return A, I, I/(H/2)
sec = {'MONTANT': box(1000, 40)+(9893.0, 0.34), 'TRAVERSE': tube(610, 20)+(11000.0, 0.21),
       'DIAGONALE': tube(406, 16)+(0.5*14794.2, 0.21), 'BRAS': box(600, 25)+(3000.0, 0.34), 'BRAS_QD': box(600, 25)+(3900.0, 0.34)}
def chi(A, I, Lcr, alpha):       # EN 1993-1-1 §6.3.1.2
    lam = Lcr/math.sqrt(I/A)/(93.9*eps); phi = 0.5*(1+alpha*(lam-0.2)+lam**2)
    return min(1.0, 1/(phi+math.sqrt(max(phi**2-lam**2, 0)))), lam
def read(f):
    rows = [l for l in open(f) if ';' in l]; h = [c.strip() for c in rows[0].split(';')]
    return [dict(zip(h, [c.strip() for c in r.split(';')])) for r in rows[1:]]
out = {}
for cas in ('poids', 'vent'):
    S = read(f'sipm_{cas}.csv'); F = read(f'efge_{cas}.csv')
    smax = {}; util = {}; nmin = {}
    for r in S:
        g = fam[int(r['MAILLE'])]; v = max(abs(float(r['SIXXMIN'])), abs(float(r['SIXXMAX'])))
        if v > smax.get(g, (0,))[0]: smax[g] = (v, int(r['MAILLE']), float(r['COOR_Z']))
    for r in F:
        g = fam[int(r['MAILLE'])]
        if g not in sec: continue
        A, I, W, Lcr, al = sec[g]; N = float(r['N']); M = math.hypot(float(r['MFY']), float(r['MFZ'])) if g in ('TRAVERSE', 'DIAGONALE') else abs(float(r['MFY']))+abs(float(r['MFZ']))
        c, lam = chi(A, I, Lcr, al)
        u = (max(-N, 0)/(c*A*fy) if N < 0 else N/(A*fy)) + M/(W*fy)      # interaction simplifiée N + M
        if u > util.get(g, (0,))[0]: util[g] = (u, int(r['MAILLE']), float(r['COOR_Z']), N/1e6, c, lam)
        if N/1e6 < nmin.get(g, (0,))[0]: nmin[g] = (N/1e6, float(r['COOR_Z']))
    out[cas] = {g: {'sigma_max_MPa': round(smax[g][0], 1), 'z_m': round(smax[g][2]/1000, 1), 'taux_travail': round(util.get(g, (0,))[0], 3),
                    'N_compression_max_MN': round(nmin.get(g, (0,))[0], 2), 'chi': round(util.get(g, (0, 0, 0, 0, 1))[4], 3) if g in util else None,
                    'lambda_bar': round(util[g][5], 2) if g in util else None} for g in smax}
    print(cas.upper())
    for g, d in out[cas].items(): print(f'  {g:10s}', d)
json.dump(out, open('tour_resultats.json', 'w'), indent=1)
