"""E12 : figure des maillages COMSOL (domaine fluide), problème à gauche, solution à droite.
Usage : python E12_fig_maillages.py dossier_images sortie.png
Images COMSOL : maillage_E12P_mesh1.png, maillage_E12S_mesh1.png (maillage fin, stationnaire),
maillage_E12P_mesh2.png, maillage_E12S_mesh2.png (maillage allégé, instationnaire), plan de symétrie, même échelle."""
import sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from PIL import Image, ImageOps

src, out = sys.argv[1], sys.argv[2]
crop = (600, 380, 1600, 1333)                      # coude et départ des deux tubes droits
ROUGE, VERT = "#c0392b", "#1e8449"
fig, axs = plt.subplots(2, 2, figsize=(16, 15.5), dpi=100)
lignes = [("mesh1", "Maillage fin, calcul stationnaire : P 183 685 / S 162 252 éléments"),
          ("mesh2", "Maillage allégé, calcul instationnaire (démarrage) : P 21 180 / S 28 382 éléments")]
for i, (msh, titre) in enumerate(lignes):
    for j, (cas, nom, c) in enumerate((("E12P", "PROBLÈME : Ø16, coude vif", ROUGE), ("E12S", "SOLUTION : Ø25, coude R = 2D", VERT))):
        im = ImageOps.mirror(Image.open(f"{src}/maillage_{cas}_{msh}.png").convert("RGB")).crop(crop)
        ax = axs[i, j]; ax.imshow(im); ax.axis("off")
        ax.set_title(nom, color=c, fontsize=15, fontweight="bold", loc="left")
    fig.text(0.02, 0.975 - i * 0.475, titre, fontsize=14, fontweight="bold", va="top")
box = dict(boxstyle="round,pad=0.3", fc="white", ec="#555", lw=1.5)
axs[0, 0].annotate("couches de prismes le long de la paroi :\ncouche limite, où naît le frottement", (400, 928), (60, 450),
                   fontsize=11.5, fontweight="bold", bbox=box, arrowprops=dict(arrowstyle="-|>", lw=1.6))
axs[0, 0].annotate("mailles resserrées\ndans le coude vif", (815, 865), (480, 250), fontsize=11.5, fontweight="bold", bbox=box,
                   arrowprops=dict(arrowstyle="-|>", lw=1.6))
axs[1, 0].annotate("pas de couches de prismes :\nfonctions de paroi seules", (400, 928), (60, 450), fontsize=11.5,
                   fontweight="bold", bbox=box, arrowprops=dict(arrowstyle="-|>", lw=1.6))
fig.text(0.02, 0.012, "Seul le fluide (l'huile) est maillé ; le tube d'acier n'est pas maillé : sa paroi intérieure est la "
         "condition aux limites « Paroi » (non-glissement).\nVue : plan de symétrie du demi-tube, même échelle de longueur.",
         fontsize=12.5)
fig.subplots_adjust(left=0.02, right=0.98, top=0.935, bottom=0.06, hspace=0.16, wspace=0.04)
fig.savefig(out)
