"""E02 : graphes de la bride boulonnée (données COMSOL exportées)."""
import sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

src, out = sys.argv[1], sys.argv[2]
bal = np.genfromtxt(f"{src}/E02_balayage.csv", delimiter=",", names=True)
prof = np.genfromtxt(f"{src}/E02_profil_joint.csv", delimiter=",", names=True)

CA, CB, GRIS, TXT = "#257de0", "#f47230", "#8a8a8a", "#2b2b2b"
QSMIN = 15.0
plt.rcParams.update({"font.size": 11, "axes.edgecolor": "#bbbbbb", "axes.labelcolor": TXT,
                     "xtick.color": TXT, "ytick.color": TXT, "axes.spines.top": False,
                     "axes.spines.right": False})

A = bal["dB_mm"] > -0.15
B = ~A

# 1. Contrainte moyenne du joint en fonction de la pression
fig, ax = plt.subplots(figsize=(9, 5.2), dpi=130)
ax.grid(axis="y", color="#e6e6e6", lw=0.8)
ax.axvspan(0, 16, color="#f3f3f3", zorder=0)
ax.plot(bal["p_bar"][A], bal["Qg_MPa"][A], "-o", color=CA, lw=2, ms=6, mec="white", mew=1.5,
        label="Cas A : 100 N·m, filetage sec (F = 21,4 kN)")
ax.plot(bal["p_bar"][B], bal["Qg_MPa"][B], "-o", color=CB, lw=2, ms=6, mec="white", mew=1.5,
        label="Cas B : 100 N·m, filetage lubrifié (F = 41,5 kN)")
ax.axhline(QSMIN, color=GRIS, ls="--", lw=1.4)
ax.text(40.5, QSMIN + 0.6, r"$Q_{S,min}$ = 15 MPa", ha="right", color=TXT)
pA = (bal["Qg_MPa"][A][0] - QSMIN) / ((bal["Qg_MPa"][A][0] - bal["Qg_MPa"][A][-1]) / 40)
ax.plot([pA], [QSMIN], "o", ms=9, mfc="white", mec=CA, mew=2)
ax.annotate(f"fuite à {pA:.0f} bar", (pA, QSMIN), (pA + 2.5, QSMIN - 4.5), color=TXT,
            arrowprops=dict(arrowstyle="-", color=TXT, lw=0.8))
for pv, lab in ((16, "service\n16 bar"), (24, "épreuve\n24 bar")):
    ax.axvline(pv, color=GRIS, lw=0.8, ls=":")
    ax.text(pv, 36.2, lab, ha="center", va="top", fontsize=9.5, color=TXT)
ax.set_xlim(0, 40.5); ax.set_ylim(0, 36.5)
ax.set_xlabel("Pression intérieure p (bar)")
ax.set_ylabel("Contrainte moyenne du joint Q (MPa)")
ax.set_title("Serrage résiduel du joint pendant la mise en pression", loc="left", color=TXT)
ax.legend(loc="lower left", frameon=False)
fig.tight_layout(); fig.savefig(f"{out}/E02_serrage_vs_pression.png"); plt.close(fig)

# 2. Profil radial de la contrainte du joint, entre deux vis
r = prof["r_mm"]
fig, ax = plt.subplots(figsize=(9, 5.2), dpi=130)
ax.grid(axis="y", color="#e6e6e6", lw=0.8)
ax.plot(r, prof["sol1"], color=CA, lw=1.4, ls="--", label="Cas A, serrage seul (0 bar)")
ax.plot(r, prof["sol5"], color=CA, lw=2.2, label="Cas A, en service (16 bar)")
ax.plot(r, prof["sol12"], color=CB, lw=1.4, ls="--", label="Cas B, serrage seul (0 bar)")
ax.plot(r, prof["sol16"], color=CB, lw=2.2, label="Cas B, en service (16 bar)")
ax.axhline(QSMIN, color=GRIS, ls="--", lw=1.4)
ax.text(57.8, QSMIN + 0.7, r"$Q_{S,min}$ = 15 MPa", color=TXT)
ax.fill_between(r, 0, QSMIN, where=prof["sol5"] < QSMIN, color=CA, alpha=0.10, lw=0)
ax.text(62, 4, "zone du joint\nnon étanche (cas A)", color=TXT, fontsize=9.5)
ax.set_xlim(57.5, 81); ax.set_ylim(0, 50)
ax.set_xlabel("Rayon sur le joint r (mm) : bord intérieur à gauche, bord extérieur à droite")
ax.set_ylabel(r"Contrainte du joint $\sigma_g$ (MPa)")
ax.set_title("Répartition de la contrainte sur la largeur du joint (entre deux vis)", loc="left", color=TXT)
ax.legend(loc="upper left", frameon=False, fontsize=10)
fig.tight_layout(); fig.savefig(f"{out}/E02_profil_joint.png"); plt.close(fig)
print("pA", pA)
