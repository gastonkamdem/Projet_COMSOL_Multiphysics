"""États de la solution aux MÊMES niveaux de vent que chaque image du pylône d'origine (calcul meme_vent.comm)."""
import json, numpy as np
from sections import SEC, props
geo = json.load(open('pylone_geo.json')); eg = geo['elem_group']; ne = len(eg)
A = np.array([props(*SEC[g])['A'] for g in eg]); Wel = np.array([props(*SEC[g])['I']/(SEC[g][0]-props(*SEC[g])['e']) for g in eg])
def read(f, keys):
    rows = [l.split(';') for l in open(f) if ';' in l]; h = [c.strip() for c in rows[0]]; idx = {k: h.index(k) for k in keys}
    return [{k: r[i].strip() for k, i in idx.items()} for r in rows[1:]]
D = read('mv_depl.csv', ['INST', 'NUME_ORDRE', 'NOEUD', 'DX', 'DY', 'DZ']); S = read('mv_efge.csv', ['NUME_ORDRE', 'MAILLE', 'N', 'MFY', 'MFZ'])
out = {}
for r in D:
    o = int(r['NUME_ORDRE']); f = out.setdefault(o, {'inst': float(r['INST']), 'U': {}, 's': np.zeros(ne)})
    f['U'][int(r['NOEUD'])] = [float(r['DX']), float(r['DY']), float(r['DZ'])]
for r in S:
    o = int(r['NUME_ORDRE']); i = int(r['MAILLE']) - 1
    s = abs(float(r['N']))/A[i] + (abs(float(r['MFY'])) + abs(float(r['MFZ'])))/Wel[i]
    if o in out: out[o]['s'][i] = max(out[o]['s'][i], s)
fr = [dict(phase='statique', inst=v['inst'], eta=v['inst'], V=10*v['inst']**0.5, U=v['U'], s=v['s'].tolist()) for k, v in sorted(out.items())]
json.dump({'frames': fr}, open('frames_meme_vent.json', 'w'))
print(len(fr), 'états ; V max %.1f m/s ; sigma max %.0f MPa' % (fr[-1]['V'], max(fr[-1]['s'])))
