"""E16 : graphes du modèle complet pignon/roue (contrainte en pied et partage de charge).
Usage : python graphes_paire.py dossier_csv_400Nm dossier_images sortie"""
import sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from PIL import Image

src, img, out = sys.argv[1:4]
K = 1.25 * 1.10 * 1.20
LIM = 1000 / (1.5 * K)
COL = {"A": "#c0392b", "C": "#1e8449"}   # rouge : avant (problème), vert : après (solution)
LAB = {"A": "A : denture d'origine", "C": "C : denture optimisée"}
plt.rcParams.update({"font.size": 11, "axes.spines.top": False, "axes.spines.right": False,
                     "axes.edgecolor": "#bbbbbb", "text.color": "#2b2b2b", "axes.labelcolor": "#2b2b2b"})
D = {v: np.genfromtxt(f"{src}/E16_paire_{v}_400Nm.csv", delimiter=",", names=True) for v in "AC"}

# 1. contrainte au pied de la dent étudiée
fig, ax = plt.subplots(figsize=(9.5, 5.2), dpi=130)
ax.grid(axis="y", color="#e6e6e6", lw=0.8)
for v, d in D.items():
    ok = d["part_de_charge"] > 0.05
    ax.plot(d["angle_pignon_deg"][ok], d["contrainte_pied_MPa"][ok], "-o", color=COL[v], lw=2, ms=6,
            mec="white", mew=1.2, label=LAB[v])
    i = np.argmax(d["contrainte_pied_MPa"])
    ax.annotate(f"{d['contrainte_pied_MPa'][i]:.0f} MPa", (d["angle_pignon_deg"][i], d["contrainte_pied_MPa"][i]),
                (8, 6), textcoords="offset points", fontsize=10)
ax.axhline(LIM, color="#8a8a8a", ls="--", lw=1.4)
ax.text(12, LIM + 8, f"admissible : {LIM:.0f} MPa", ha="right", fontsize=10)
ax.set_xlabel("Rotation du pignon (°) : la dent étudiée entre en prise à gauche et sort à droite")
ax.set_ylabel("Contrainte de traction au pied (MPa)")
ax.set_title("Contrainte au pied de la dent étudiée pendant l'engrènement (400 N·m)", loc="left")
ax.set_ylim(0, 600); ax.legend(loc="upper right", frameon=False)
fig.tight_layout(); fig.savefig(f"{out}/E16_contrainte_engrenement.png"); plt.close(fig)

# 2. partage de la charge calculé par le contact
fig, ax = plt.subplots(figsize=(9.5, 4.6), dpi=130)
ax.grid(axis="y", color="#e6e6e6", lw=0.8)
for v, d in D.items():
    ok = d["part_de_charge"] > 0.05
    ax.plot(d["angle_pignon_deg"][ok], 100 * d["part_de_charge"][ok], "-o", color=COL[v], lw=2, ms=6,
            mec="white", mew=1.2, label=LAB[v])
ax.axhline(50, color="#8a8a8a", ls=":", lw=1.2); ax.axhline(100, color="#8a8a8a", ls=":", lw=1.2)
ax.text(-20, 103, "une seule dent en prise", fontsize=9.5); ax.text(-20, 53, "deux dents, partage égal", fontsize=9.5)
ax.set_ylim(0, 115)
ax.set_xlabel("Rotation du pignon (°)")
ax.set_ylabel("Part de l'effort portée\npar la dent étudiée (%)")
ax.set_title("Partage de la charge entre les dents, calculé par le contact", loc="left")
ax.legend(loc="lower center", frameon=False)
fig.tight_layout(); fig.savefig(f"{out}/E16_partage_charge.png"); plt.close(fig)
print("ok")
