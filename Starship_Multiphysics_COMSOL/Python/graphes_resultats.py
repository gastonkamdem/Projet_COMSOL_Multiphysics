"""Graphes temporels tirés des résultats exportés de COMSOL (dossier Data/).

- trajectoire_montee_SH.txt      : altitude, vitesse, facteur de charge (modèle de vol 0D)
- statique_vol_15_instants.txt   : contraintes calculées par COMSOL à 15 instants de la montée
- dynamique_allumage.txt         : réponse temporelle COMSOL à l'allumage sur le pas de tir
"""
import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

D = "../Data/"; F = "../Figures/"
plt.rcParams.update({"font.size": 11, "axes.grid": True, "grid.alpha": .3, "axes.spines.top": False, "axes.spines.right": False})
C = ["#2a6fdb", "#e8590c", "#2f9e44", "#ae3ec9", "#495057"]

# 1. Trajectoire
t, h, v, a, m, fr, Dr, n = np.loadtxt(D + "trajectoire_montee_SH.txt", comments="%", unpack=True)
fig, ax = plt.subplots(1, 3, figsize=(15, 4.2))
ax[0].plot(t, h / 1e3, color=C[0], lw=2); ax[0].set(xlabel="t (s)", ylabel="altitude (km)", title="Altitude")
ax[1].plot(t, v * 3.6, color=C[1], lw=2); ax[1].set(xlabel="t (s)", ylabel="vitesse (km/h)", title="Vitesse")
ax[2].plot(t, n, color=C[2], lw=2); ax[2].set(xlabel="t (s)", ylabel="n = (T-D)/(m g0)", title="Facteur de charge axial")
fig.suptitle("Montée de Super Heavy + Starship jusqu'à l'extinction du booster (modèle de vol 0D)")
fig.tight_layout(); fig.savefig(F + "graphe_trajectoire.png", dpi=150); plt.close(fig)

# 2. Contraintes en vol (COMSOL)
d = np.loadtxt(D + "statique_vol_15_instants.txt", comments="%")
tv = d[:, 0]; vm = d[:, 2:8]
lab = ["LOX Super Heavy (z=200 mm)", "CH4 Super Heavy (z=530 mm)", "LOX Starship (z=800 mm)", "CH4 Starship (z=930 mm)", "Anneau de séparation (z=690 mm)"]
fig, ax = plt.subplots(figsize=(10, 5.2))
for k in range(5):
    ax.plot(tv, vm[:, k], "o-", color=C[k], lw=2, ms=5, label=lab[k])
ax.axhline(1000, color="k", ls="--", lw=1); ax.text(2, 965, "≈ limite d'élasticité du 304L écroui à froid", fontsize=9)
ax.set(xlabel="temps de vol réel (s)", ylabel="σ von Mises membranaire (MPa)", title="Contraintes calculées par COMSOL pendant la montée (paroi 4 mm, pressurisation 4 bar)")
ax.legend(fontsize=9, loc="upper center", ncol=2, frameon=False); ax.set_ylim(350, 1250); fig.tight_layout(); fig.savefig(F + "graphe_contraintes_vol.png", dpi=150); plt.close(fig)

# 3. Allumage sur le pas de tir (COMSOL, temporel)
try:
    g = np.loadtxt(D + "dynamique_allumage.txt", comments="%")
    fig, ax = plt.subplots(1, 2, figsize=(13, 4.4))
    ax[0].plot(g[:, 1], g[:, 2], color=C[1], lw=2); ax[0].set(xlabel="temps réel depuis l'allumage (s)", ylabel="σ von Mises (MPa)", title="Jupe arrière entre poussée et bras de maintien (z = 15 mm)")
    ax[0].axvspan(0, 2, color=C[1], alpha=.08); ax[0].text(0.1, 20, "montée en poussée 0 → 100 %", fontsize=9)
    ax[0].annotate("poussée = poids :\ninversion compression → traction", xy=(1.25, 30), xytext=(2.3, 120), fontsize=9, arrowprops=dict(arrowstyle="->"))
    ax[1].plot(g[:, 1], g[:, 6] * 100, color=C[0], lw=2); ax[1].set(xlabel="temps réel depuis l'allumage (s)", ylabel="déplacement du nez (mm, échelle réelle)", title="Oscillation axiale du lanceur")
    fig.tight_layout(); fig.savefig(F + "graphe_dynamique_allumage.png", dpi=150); plt.close(fig)
except OSError:
    pass
print("ok")
