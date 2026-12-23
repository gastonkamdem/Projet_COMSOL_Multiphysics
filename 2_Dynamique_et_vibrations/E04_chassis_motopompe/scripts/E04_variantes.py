"""E04 : comparaison châssis creux / treillis / plaque pleine, en acier, fonte et aluminium (résultats COMSOL).
Usage : python E04_variantes.py dossier_images_COMSOL dossier_resultats"""
import sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from PIL import Image

src, out = sys.argv[1], sys.argv[2]
f1 = {("acier", "creux"): 27.02, ("acier", "treillis"): 124.14, ("fonte", "creux"): 19.63, ("fonte", "treillis"): 90.50, ("alu", "creux"): 15.98, ("alu", "treillis"): 75.45}
ms = {("acier", "creux"): 151.7, ("acier", "treillis"): 207.0, ("fonte", "creux"): 139.2, ("fonte", "treillis"): 189.8, ("alu", "creux"): 52.2, ("alu", "treillis"): 71.2}
v27 = {}
for l in open(f"{out}/E04_variantes_v27.csv").read().split("\n")[1:]:
    if l: a = l.split(","); v27[(a[0], a[1])] = float(a[2])
for l in open(f"{out}/E04_variantes_plein.csv").read().split("\n")[1:]:
    if l: a = l.split(","); f1[(a[0], "plein")] = float(a[2]); v27[(a[0], "plein")] = float(a[3]); ms[(a[0], "plein")] = float(a[4])
mats = [("acier", "acier S235"), ("fonte", "fonte GJL-250"), ("alu", "aluminium 6061")]
structs = [("creux", "creux sans traverses", "#c0392b"), ("treillis", "creux en treillis", "#1e8449"), ("plein", "plaque pleine", "#5d6d7e")]
prix = {"acier": 1.5, "fonte": 3.0, "alu": 5.0}

fig = plt.figure(figsize=(20, 13), dpi=100)
for i, (img, t) in enumerate((("G_P", "① CREUX SANS TRAVERSES"), ("G_S", "② CREUX EN TREILLIS"), ("Plein_G", "③ PLAQUE PLEINE"))):
    ax = fig.add_axes([0.005 + i * 0.333, 0.56, 0.325, 0.40]); ax.imshow(Image.open(f"{src}/{img}.png").convert("RGB").crop((100, 50, 1500, 950))); ax.axis("off")
    ax.set_title(t, fontsize=14, fontweight="bold", loc="left", color=structs[i][2])
x = np.arange(3); w = 0.26
for k, (key, lab, unit, logy) in enumerate((("f1", "1er mode propre (Hz)", "", False), ("v", "vibration à 1 620 tr/min (mm/s)", "", True), ("m", "masse du châssis (kg)", "", False))):
    ax = fig.add_axes([0.05 + k * 0.33, 0.07, 0.27, 0.40])
    for j, (s, sl, col) in enumerate(structs):
        vals = [(f1 if key == "f1" else v27 if key == "v" else ms)[(mt, s)] for mt, _ in mats]
        b = ax.bar(x + (j - 1) * w, vals, w, color=col, label=sl)
        for xi, vv in zip(x + (j - 1) * w, vals):
            txt = (f"{vv:.0f}" if vv >= 10 else f"{vv:.2f}".replace(".", ",") if vv >= 0.01 else f"{vv:.3f}".replace(".", ","))
            if key == "m": txt += f"\n≈ {vv * prix[mats[list(xi2 for xi2 in x + (j - 1) * w).index(xi)][0]]:.0f} €"
            ax.text(xi, vv * (1.15 if logy else 1.0) + (0 if logy else 15), txt, ha="center", fontsize=8.5, va="bottom")
    ax.set_xticks(x); ax.set_xticklabels([ml for _, ml in mats]); ax.set_title(lab, loc="left", fontsize=12)
    if logy: ax.set_yscale("log")
    if key == "f1":
        ax.axhspan(27 * 0.8, 27 * 1.2, color="#f5b7b1", alpha=0.6); ax.text(-0.45, 36, "zone à éviter : 27 Hz ± 20 %", fontsize=9, color="#c0392b", ha="left", fontweight="bold"); ax.set_ylim(0, 250)
    if key == "v":
        ax.axhline(4.5, color="#c0392b", ls="--", lw=1); ax.text(2.45, 5.2, "limite C/D ISO 10816-3", fontsize=8.5, color="#c0392b", ha="right")
    if key == "m": ax.set_ylim(0, 1550)
    ax.spines[["top", "right"]].set_visible(False)
    if k == 2: ax.legend(frameon=False, fontsize=10, loc="upper right")
fig.text(0.01, 0.012, "Calculs COMSOL : même moteur, même pompe, même balourd G6.3, même vitesse 1 620 tr/min, mêmes 4 ancrages. Coût : masse × prix matière indicatif "
         "(acier 1,5 ; fonte moulée 3 ; aluminium 5 €/kg), hors usinage et soudure.", fontsize=11)
fig.savefig(f"{out}/E04_variantes.png"); plt.close(fig)
