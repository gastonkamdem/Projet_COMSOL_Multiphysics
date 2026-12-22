"""E02 : légendes sur les images COMSOL (modèle 3D, maillage, coupe déformée)."""
import sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from PIL import Image

src, out = sys.argv[1], sys.argv[2]
TXT = "#111111"
box = dict(boxstyle="round,pad=0.25", fc="white", ec="none", alpha=0.9)

def annotate(img, labels, path, crop, title=None, cbar=None):
    im = Image.open(img).convert("RGB").crop(crop)
    w, h = im.size
    fig = plt.figure(figsize=(w / 130, h / 130), dpi=130)
    ax = fig.add_axes([0, 0, 1, 1]); ax.imshow(im); ax.axis("off")
    for txt, (px, py), (tx, ty) in labels:
        ax.annotate(txt, (px - crop[0], py - crop[1]), (tx - crop[0], ty - crop[1]), fontsize=12,
                    fontweight="bold", color=TXT, bbox=box, ha="left", va="center",
                    arrowprops=dict(arrowstyle="-", color=TXT, lw=1))
    if title:
        ax.text(w * 0.45 if "von Mises" in title else 20, 30, title, fontsize=14, fontweight="bold", color=TXT, va="top")
    if cbar:
        lab, vmin, vmax = cbar
        cax = fig.add_axes([0.92, 0.25, 0.025, 0.5])
        cb = fig.colorbar(matplotlib.cm.ScalarMappable(matplotlib.colors.Normalize(vmin, vmax),
                          matplotlib.colormaps["jet"]), cax=cax)
        cb.set_label(lab, fontsize=11)
    fig.savefig(path); plt.close(fig)

annotate(f"{src}/E02_modele_3D_raw.png", [
    ("Tube DN100 (114,3 × 6)", (1150, 380), (1320, 330)),
    ("Bride plate PN16 (Ø220 × 20)", (730, 700), (180, 560)),
    ("Écrou + vis M16 (×8)", (765, 610), (180, 470)),
    ("Joint fibre 2 mm (coupe)", (1170, 748), (1320, 700)),
    ("Bride opposée (symétrie)", (1290, 800), (1320, 880)),
    ("Soudure d'angle", (1150, 640), (1320, 560)),
], f"{out}/E02_modele_3D.png", (150, 100, 1900, 1260), "Modèle 3D : assemblage boulonné (vue en coupe)")

annotate(f"{src}/E02_maillage_raw.png", [
    ("Joint : mailles de 1,2 mm", (820, 1120), (1000, 1180)),
    ("Vis : mailles de 2 mm", (905, 1000), (1050, 1000)),
    ("Bride et tube : mailles de 5 mm", (720, 600), (900, 500)),
], f"{out}/E02_maillage.png", (450, 100, 1500, 1200), "Secteur calculé : 1/16 de la bride (22,5°)")

annotate(f"{src}/E02_coupe_raw.png", [
    ("Tube", (820, 700), (900, 650)),
    ("Bride : elle pivote autour du joint", (900, 1290), (950, 1060)),
    ("Vis M16 : traction + flexion", (1080, 1400), (1240, 1250)),
    ("Bord intérieur du joint : décomprimé", (820, 1395), (300, 1450)),
    ("Raccordement tube/bride : flexion", (810, 1220), (230, 1120)),
], f"{out}/E02_coupe_deformee.png", (150, 550, 1850, 1500),
    "Cas A, 16 bar : contrainte de von Mises, déformée × 80", ("von Mises (MPa)", 0, 200))
print("ok")
