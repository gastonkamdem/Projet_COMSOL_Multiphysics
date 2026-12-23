"""E12 : conditions aux limites telles que sélectionnées dans COMSOL (faces en bleu), problème et solution.
Usage : python E12_fig_CL.py dossier_images sortie.png  (images CL_E12P_*.png, CL_E12S_*.png exportées de COMSOL)"""
import sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from PIL import Image

src, out = sys.argv[1], sys.argv[2]
ETAPES = [("entree", "① Entrée", "Écoulement turbulent > Entrée\nécoulement pleinement développé, vitesse moyenne U0"),
          ("sortie", "② Sortie", "Écoulement turbulent > Sortie\npression 0, suppression du refoulement"),
          ("paroi", "③ Paroi", "Paroi (par défaut)\nnon-glissement, fonctions de paroi"),
          ("symetrie", "④ Symétrie", "Écoulement turbulent > Symétrie\nplan de coupe du demi-tube")]
fig, axs = plt.subplots(2, 4, figsize=(20, 11.5), dpi=100)
for i, (cas, nom, c) in enumerate((("E12P", "PROBLÈME : Ø16, coude vif", "#c0392b"), ("E12S", "SOLUTION : Ø25, coude R = 2D", "#1e8449"))):
    fig.text(0.01, 0.95 - i * 0.47, nom, color=c, fontsize=16, fontweight="bold")
    for j, (f, t, n) in enumerate(ETAPES):
        ax = axs[i, j]; ax.imshow(Image.open(f"{src}/CL_{cas}_{f}.png").convert("RGB").crop((60, 60, 840, 840))); ax.axis("off")
        if i == 0:
            ax.set_title(f"{t}\n{n}", fontsize=11.5, loc="left")
fig.text(0.01, 0.01, "En bleu : faces sélectionnées pour chaque condition aux limites, dans le modèle COMSOL. "
         "Mêmes conditions pour le problème et la solution.", fontsize=13)
fig.subplots_adjust(left=0.01, right=0.99, top=0.86, bottom=0.05, hspace=0.12, wspace=0.03)
fig.savefig(out)
