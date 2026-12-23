"""E02 : graphes problème / solution (données COMSOL exportées).
Usage : python graphes_E02.py dossier_resultats sortie"""
import sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

src, out = sys.argv[1], sys.argv[2]
bal = np.genfromtxt(f"{src}/E02_balayage.csv", delimiter=",", names=True)
opt = np.genfromtxt(f"{src}/E02_opt_balayage.csv", delimiter=",", names=True)
prof = np.genfromtxt(f"{src}/E02_profil_joint.csv", delimiter=",", names=True)
popt = np.genfromtxt(f"{src}/E02_opt_profil_joint.csv", delimiter=",", names=True)
CP, CS, GRIS, TXT = "#c0392b", "#1e8449", "#8a8a8a", "#2b2b2b"   # rouge : problème, vert : solution
QSMIN = 15.0
plt.rcParams.update({"font.size": 11, "axes.edgecolor": "#bbbbbb", "axes.labelcolor": TXT, "xtick.color": TXT,
                     "ytick.color": TXT, "axes.spines.top": False, "axes.spines.right": False})
A = bal["dB_mm"] > -0.15

# 1. Serrage moyen du joint en fonction de la pression
fig, ax = plt.subplots(figsize=(9, 5.2), dpi=130)
ax.grid(axis="y", color="#e6e6e6", lw=0.8)
ax.plot(bal["p_bar"][A], bal["Qg_MPa"][A], "-o", color=CP, lw=2, ms=6, mec="white", mew=1.5,
        label="Problème : bride plate, joint large, 100 N·m à sec")
ax.plot(opt["p_bar"], opt["Qg_MPa"], "-o", color=CS, lw=2, ms=6, mec="white", mew=1.5,
        label="Solution : collerette, joint Ø140 × Ø162, mêmes vis, 52 N·m lubrifié")
ax.axhline(QSMIN, color=GRIS, ls="--", lw=1.4)
ax.text(40.5, QSMIN + 0.6, r"$Q_{S,min}$ = 15 MPa", ha="right", color=TXT)
pA = (bal["Qg_MPa"][A][0] - QSMIN) / ((bal["Qg_MPa"][A][0] - bal["Qg_MPa"][A][-1]) / 40)
ax.plot([pA], [QSMIN], "o", ms=9, mfc="white", mec=CP, mew=2)
ax.annotate(f"fuite à {pA:.0f} bar", (pA, QSMIN), (pA + 2.5, QSMIN - 4.5), color=TXT,
            arrowprops=dict(arrowstyle="-", color=TXT, lw=0.8))
for pv, lab in ((16, "service\n16 bar"), (24, "épreuve\n24 bar")):
    ax.axvline(pv, color=GRIS, lw=0.8, ls=":")
    ax.text(pv, 37.2, lab, ha="center", va="top", fontsize=9.5, color=TXT)
ax.set_xlim(0, 40.5); ax.set_ylim(0, 37.5)
ax.set_xlabel("Pression intérieure p (bar)"); ax.set_ylabel("Serrage moyen du joint Q (MPa)")
ax.set_title("Serrage du joint pendant la mise en pression, même précharge 21,4 kN", loc="left", color=TXT)
ax.legend(loc="lower left", frameon=False)
fig.tight_layout(); fig.savefig(f"{out}/E02_serrage_vs_pression.png"); plt.close(fig)

# 2. Profil radial du serrage du joint, entre deux vis
fig, ax = plt.subplots(figsize=(9, 5.2), dpi=130)
ax.grid(axis="y", color="#e6e6e6", lw=0.8)
ax.plot(prof["r_mm"], prof["sol1"], color=CP, lw=1.4, ls="--", label="Problème, serrage seul (0 bar)")
ax.plot(prof["r_mm"], prof["sol5"], color=CP, lw=2.2, label="Problème, en service (16 bar)")
ax.plot(popt["r_mm"], popt["sol1"], color=CS, lw=1.4, ls="--", label="Solution, serrage seul (0 bar)")
ax.plot(popt["r_mm"], popt["sol5"], color=CS, lw=2.2, label="Solution, en service (16 bar)")
ax.axhline(QSMIN, color=GRIS, ls="--", lw=1.4)
ax.text(57.8, QSMIN + 0.7, r"$Q_{S,min}$ = 15 MPa", color=TXT)
ax.fill_between(prof["r_mm"], 0, QSMIN, where=prof["sol5"] < QSMIN, color=CP, alpha=0.10, lw=0)
ax.text(60, 4, "problème : zone du joint\nnon étanche", color=TXT, fontsize=9.5)
ax.set_xlim(57.5, 81); ax.set_ylim(0, 50)
ax.set_xlabel("Rayon sur le joint r (mm) : bord intérieur à gauche")
ax.set_ylabel(r"Serrage du joint $\sigma_g$ (MPa)")
ax.set_title("Serrage sur la largeur du joint (entre deux vis)", loc="left", color=TXT)
ax.legend(loc="upper right", frameon=False, fontsize=10)
fig.tight_layout(); fig.savefig(f"{out}/E02_profil_joint.png"); plt.close(fig)
print("pA", pA)
