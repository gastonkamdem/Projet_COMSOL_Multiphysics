"""Post-traitement des 4 calculs : effort transmis (réaction à l'œil x 2), contrainte maximale de la section critique
(côté tige, à la hauteur du centre du bec), déformation plastique, ouverture de la pointe ; courbes en Python."""
import numpy as np, json, re, sys
def table(resu, intit):
    rows = [l.split() for l in open(resu) if l.startswith(intit)]
    return rows
out = {}
for case in sys.argv[1:]:
    d = np.load(f'{case}.npz'); P = d['xyz']; t = d['t_DEPL']
    reac = table(f'{case}.resu', 'REAC_OEIL'); F = np.array([2 * float(r[5]) for r in reac]) / 1e3        # kN, modèle complet
    crit = (P[:, 0] < -40) & (np.abs(P[:, 1]) < 45)            # section critique : flanc côté tige, autour de y = 0
    tip = np.hypot(P[:, 0] - 95, P[:, 1]) < 36                 # pointe du bec
    vm = d['SIEQ_NOEU'][:, :, 0]; p = d['VARI_NOEU'][:, :, 0]; U = d['DEPL']
    S = np.nanmax(vm[:, crit], axis=1); Sall = np.nanmax(vm, axis=1)
    ouv = np.nanmean(U[:, tip, :], axis=1)                     # déplacement moyen de la pointe (mm)
    e = np.array([154.5, -164.5]) / np.hypot(154.5, 164.5)    # direction col -> pointe : variation de l'ouverture
    dO = ouv[:, 0] * e[0] + ouv[:, 1] * e[1]
    k = int(np.argmax(F))
    out[case] = dict(t=t.tolist(), F=F.tolist(), Scrit=S.tolist(), Smax=Sall.tolist(), pmax=np.nanmax(p, axis=1).tolist(),
                     tipx=ouv[:, 0].tolist(), tipy=ouv[:, 1].tolist(), dO=dO.tolist(), kmax=k)
    print(f'{case:18s} Fmax {F[k]:6.1f} kN | sigma crit {S[k]:5.0f} MPa | max {Sall[k]:5.0f} | p max {np.nanmax(p[k])*100:.3f} % '
          f'| p resid {np.nanmax(p[-1])*100:.3f} % | ouverture +{dO[k]:.2f} mm, résiduelle +{dO[-1]:.3f} mm')
json.dump(out, open('post.json', 'w'))
