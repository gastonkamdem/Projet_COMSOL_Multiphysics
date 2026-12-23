"""P01 : figures du cadre de vélo à partir des images exportées de COMSOL.
Usage : python P01_figures.py dossier_images_COMSOL dossier_sortie vmP vmS"""
import sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from PIL import Image

src, out = sys.argv[1], sys.argv[2]
vmP, vmS = float(sys.argv[3]), float(sys.argv[4])
ROUGE, VERT, GRIS = "#c0392b", "#1e8449", "#444444"
box = lambda c: dict(boxstyle="round,pad=0.3", fc="white", ec=c, lw=1.5)
arr = lambda c: dict(arrowstyle="-|>", color=c, lw=1.6)
im = lambda f: Image.open(f"{src}/{f}.png").convert("RGB")
def ann(ax, t, p, q, c, fs=11):
    ax.annotate(t, p, q, fontsize=fs, fontweight="bold", color=c, bbox=box(c), arrowprops=arr(c), annotation_clip=False)
fr = lambda x: f"{x:.0f}".replace(".", ",")
Re = 276.0

# 1. Ce qui change (géométrie, avant les résultats)
fig, axs = plt.subplots(1, 2, figsize=(20, 7.6), dpi=100)
for ax, k, t, c in ((axs[0], "P", "PROBLÈME : haubans soudés en bord du tube de selle", ROUGE), (axs[1], "S", "SOLUTION : haubans recentrés + manchon de renfort", VERT)):
    ax.imshow(im(f"G_noeud_{k}")); ax.axis("off"); ax.set_title(t, color=c, fontsize=14, fontweight="bold", loc="left")
ann(axs[0], "hauban tangent au tube de selle :\nsoudure sur une arête vive", (925, 525), (60, 880), ROUGE)
ann(axs[1], "hauban recentré de 7 mm :\nil pénètre franchement le tube", (838, 600), (60, 880), VERT)
ann(axs[1], "manchon de renfort\n2,5 mm sur 85 mm", (1050, 725), (1150, 940), VERT)
fig.text(0.01, 0.02, "Géométrie COMSOL du nœud de selle. Tout le reste du cadre (tubes, aluminium, efforts, appuis) est identique.", fontsize=12)
fig.subplots_adjust(left=0.005, right=0.995, top=0.93, bottom=0.07, wspace=0.02); fig.savefig(f"{out}/P01_ce_qui_change.png"); plt.close(fig)

# 2. Problème / solution : von Mises, cadre entier + zoom
jet = matplotlib.colormaps["jet"]
fig, axs = plt.subplots(2, 2, figsize=(20, 13), dpi=100)
for j, (k, t, c, vm) in enumerate((("P", "PROBLÈME", ROUGE, vmP), ("S", "SOLUTION", VERT, vmS))):
    axs[0, j].imshow(im(f"V_iso_{k}")); axs[0, j].set_title(f"{t} : maxi {fr(vm)} MPa, sécurité n = {Re/vm:.2f}".replace(".", ","), color=c, fontsize=14, fontweight="bold", loc="left")
    axs[1, j].imshow(im(f"V_noeud_{k}")); axs[1, j].set_title(f"{t} : zoom sur le nœud de selle", color=c, fontsize=13, loc="left")
    [a.axis("off") for a in axs[:, j]]
ann(axs[1, 0], "pic au pied du hauban :\nau-delà de Re", (888, 488), (60, 880), ROUGE)
ann(axs[1, 1], "effort réparti\nsur le manchon", (840, 590), (60, 880), VERT)
cax = fig.add_axes([0.955, 0.25, 0.01, 0.5])
fig.colorbar(matplotlib.cm.ScalarMappable(matplotlib.colors.Normalize(0, 200), jet), cax=cax).set_label("Contrainte de von Mises (MPa)")
fig.text(0.01, 0.015, "Calcul COMSOL (mécanique du solide, 3D) : selle 1200 N, pédalier 1100 N, guidon 400 N. Échelle 0 à 200 MPa : le rouge sature au-delà. Re = 276 MPa (6061-T6).", fontsize=12)
fig.subplots_adjust(left=0.005, right=0.95, top=0.96, bottom=0.04, wspace=0.02, hspace=0.06); fig.savefig(f"{out}/P01_probleme_solution.png"); plt.close(fig)

# 3. Déplacement, maillage, conditions aux limites
fig, axs = plt.subplots(1, 2, figsize=(20, 7.6), dpi=100)
axs[0].imshow(im("D_iso_P")); axs[1].imshow(im("M_noeud_S")); [a.axis("off") for a in axs]
axs[0].set_title("Déformée (× 200) : 0,39 mm maxi au nœud de selle", fontsize=13, loc="left")
axs[1].set_title("Maillage tétraédrique : 2 à 3 éléments dans l'épaisseur des tubes", fontsize=13, loc="left")
fig.subplots_adjust(left=0.005, right=0.995, top=0.93, bottom=0.02, wspace=0.02); fig.savefig(f"{out}/P01_deformee_maillage.png"); plt.close(fig)

# 4. Conditions aux limites
fig, ax = plt.subplots(figsize=(16, 10), dpi=100)
ax.imshow(im("CL_P")); ax.axis("off")
ann(ax, "① pattes arrière : axe de roue serré\n(encastrement)", (237, 700), (40, 900), ROUGE)
ann(ax, "② fourche : appui vertical et latéral,\nlibre dans l'axe du vélo", (1375, 412), (1050, 600), "#8e44ad")
ann(ax, "③ selle : 1200 N", (612, 125), (250, 60), "#1f4fd8")
ann(ax, "④ guidon : 400 N", (1312, 200), (1350, 60), "#1f4fd8")
ann(ax, "⑤ pédalier : 1100 N\n(550 N par côté)", (812, 637), (700, 900), "#1f4fd8")
fig.subplots_adjust(left=0, right=1, top=1, bottom=0); fig.savefig(f"{out}/P01_conditions_limites.png"); plt.close(fig)
