"""Prépare les états à afficher (résultats Code_Aster) : déplacements + contrainte max par barre, pour chaque pas.
Contrainte affichée : sigma = |N|/A + (|MFY| + |MFZ|)/W (cornière, axes géométriques), plafonnée à fy pour la couleur."""
import re, json, numpy as np
from sections import SEC, props
geo = json.load(open('pylone_geo.json')); eg = geo['elem_group']; ne = len(eg)
A = np.array([props(*SEC[g])['A'] for g in eg]); Wel = np.array([props(*SEC[g])['I']/(SEC[g][0]-props(*SEC[g])['e']) for g in eg])
def read(f, keys):
    rows = [l.split(';') for l in open(f) if ';' in l]; h = [c.strip() for c in rows[0]]; idx = {k: h.index(k) for k in keys}
    return [{k: r[i].strip() for k, i in idx.items()} for r in rows[1:]]
def frames(fd, fs, phase):
    D = read(fd, ['INST', 'NUME_ORDRE', 'NOEUD', 'DX', 'DY', 'DZ']); S = read(fs, ['NUME_ORDRE', 'MAILLE', 'N', 'MFY', 'MFZ'])
    out = {}
    for r in D:
        o = int(r['NUME_ORDRE']); f = out.setdefault(o, {'inst': float(r['INST']), 'U': {}, 's': np.zeros(ne)})
        f['U'][int(r['NOEUD'])] = [float(r['DX']), float(r['DY']), float(r['DZ'])]
    for r in S:
        o = int(r['NUME_ORDRE']); i = int(r['MAILLE'])-1
        s = abs(float(r['N']))/A[i] + (abs(float(r['MFY'])) + abs(float(r['MFZ'])))/Wel[i]
        if o in out: out[o]['s'][i] = max(out[o]['s'][i], s)
    return [dict(phase=phase, inst=v['inst'], U=v['U'], s=v['s'].tolist()) for k, v in sorted(out.items())]
st = frames('ruine_s_depl.csv', 'ruine_s_efge.csv', 'statique'); dy = frames('ruine_d_depl.csv', 'ruine_d_efge.csv', 'dynamique')
eta = {}
for l in open('ruine.resu'):
    p = l.split()
    if len(p) == 3 and p[0].isdigit():
        try: eta[round(float(p[1]), 7)] = float(p[2])
        except ValueError: pass
for f in st: f['eta'] = eta.get(round(f['inst'], 7), None)
t0 = dy[0]['inst']; eta0 = max(v for v in eta.values())
for f in dy: f['eta'] = st[-1]['eta'] + 10.0*f['inst']/4.0          # FV(t) du fichier de commandes (temps absolu)
for f in st + dy: f['V'] = 10.0*max(f['eta'] or 0, 0)**0.5
json.dump({'frames': st + dy}, open('frames.json', 'w'))
print(len(st), 'statiques', len(dy), 'dynamiques ; V statique max %.1f ; V dyn %.1f -> %.1f m/s ; t dyn %.3f -> %.3f s' % (st[-1]['V'], dy[0]['V'], dy[-1]['V'], dy[0]['inst'], dy[-1]['inst']))
print('sigma max dernier pas', max(dy[-1]['s']), 'sommet DX', dy[-1]['U'][584][0])
