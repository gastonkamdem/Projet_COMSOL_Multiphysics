"""Courbes (post-traitement Python) : contrainte de la section critique et ouverture du crochet en fonction de l'effort."""
import json, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, os
d = json.load(open('post.json'))
COL = {'rond': '#f47230', 'trapeze': '#257de0'}; NOM = {'rond': 'problème (rond Ø70)', 'trapeze': 'solution (trapèze 64/32×80)'}
LS = {'contact': '-', 'force': '--'}; MODE = {'contact': 'barre Ø80 en contact', 'force': 'force répartie'}
plt.rcParams.update({'font.size': 12, 'axes.spines.top': False, 'axes.spines.right': False})
def base(ax, xl, yl):
    ax.set_xlabel(xl); ax.set_ylabel(yl); ax.grid(color='#e0e0e0', lw=0.8); ax.set_axisbelow(True)
# 1. contrainte de von Mises maximale dans la section critique (flanc côté tige)
fig, ax = plt.subplots(figsize=(9, 5.5))
for case, r in d.items():
    k, m = case.split('_'); n = r['kmax'] + 1
    ax.plot(r['F'][:n], r['Scrit'][:n], LS[m], color=COL[k], lw=2, marker='o', ms=4, label=f"{NOM[k]} – {MODE[m]}")
ax.axhline(550, color='#666666', lw=1.2); ax.text(140, 525, 'Re = 550 MPa', color='#666666')
for x, t in ((98.1, 'CMU 10 t'), (196.2, 'épreuve 2 × CMU')):
    ax.axvline(x, color='#999999', lw=0.8, ls=':'); ax.text(x, 625, t, color='#666666', ha='center')
base(ax, 'effort sur le crochet (kN)', 'von Mises max, section critique (MPa)'); ax.legend(frameon=False, fontsize=10, loc='lower right', bbox_to_anchor=(0.9, 0.02))
fig.tight_layout(); fig.savefig('figs/croc_courbe_contrainte.png', dpi=130)
# 2. ouverture du crochet (variation de la distance pointe - col) : charge puis décharge
fig, ax = plt.subplots(figsize=(9, 5.5))
for case, r in d.items():
    k, m = case.split('_')
    ax.plot(r['dO'], r['F'], LS[m], color=COL[k], lw=2, marker='o', ms=4, label=f"{NOM[k]} – {MODE[m]}")
base(ax, "augmentation de l'ouverture du crochet (mm)", 'effort (kN)'); ax.legend(frameon=False, fontsize=10, loc='upper left')
fig.tight_layout(); fig.savefig('figs/croc_courbe_ouverture.png', dpi=130)
