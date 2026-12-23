"""P05 : figures du tronçon de fuselage avec hublots, à partir des images exportées de COMSOL.
Usage : python P05_figures.py dossier_images_COMSOL dossier_sortie vmP vmS"""
import sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from PIL import Image

src, out = sys.argv[1], sys.argv[2]
vmP, vmS = float(sys.argv[3]), float(sys.argv[4])
ROUGE, VERT, GRIS, BLEU = "#c0392b", "#1e8449", "#444444", "#1f4fd8"
box = lambda c: dict(boxstyle="round,pad=0.3", fc="white", ec=c, lw=1.5)
arr = lambda c: dict(arrowstyle="-|>", color=c, lw=1.6)
im = lambda f: Image.open(f"{src}/{f}.png").convert("RGB")
def ann(ax, t, p, q, c, fs=11):
    ax.annotate(t, p, q, fontsize=fs, fontweight="bold", color=c, bbox=box(c), arrowprops=arr(c), annotation_clip=False)
Re = 345.0
jet = matplotlib.colormaps["jet"]

# 1. Ce qui change : épaisseur de la peau autour du hublot
fig, axs = plt.subplots(1, 2, figsize=(20, 7.6), dpi=100)
for ax, k, t, c in ((axs[0], "P", "PROBLÈME : coins de rayon 20 mm, peau de 1,6 mm partout", ROUGE), (axs[1], "S", "SOLUTION : coins de rayon 80 mm + cadre de hublot", VERT)):
    ax.imshow(im(f"T_vW_{k}")); ax.axis("off"); ax.set_title(t, color=c, fontsize=14, fontweight="bold", loc="left")
ann(axs[0], "coin presque vif (r = 20 mm)", (557, 157), (60, 920), ROUGE)
ann(axs[1], "cadre de hublot : peau portée à 5,6 mm\nsur 80 mm autour de l'ouverture", (1257, 143), (950, 920), VERT)
ann(axs[1], "coin arrondi r = 80 mm", (571, 171), (60, 920), VERT)
cax = fig.add_axes([0.955, 0.15, 0.01, 0.65])
fig.colorbar(matplotlib.cm.ScalarMappable(matplotlib.colors.Normalize(1.6, 5.6), matplotlib.colormaps["cividis"]), cax=cax).set_label("épaisseur de peau (mm)")
fig.text(0.01, 0.02, "Géométrie COMSOL vue de l'extérieur. Même hublot (230 × 330 mm), même peau, mêmes cadres et lisses, même pression dans les deux cas.", fontsize=12)
fig.subplots_adjust(left=0.005, right=0.95, top=0.93, bottom=0.07, wspace=0.02); fig.savefig(f"{out}/P05_ce_qui_change.png"); plt.close(fig)

# 2. Problème / solution
fig, axs = plt.subplots(2, 2, figsize=(20, 13), dpi=100)
for j, (k, t, c, vm) in enumerate((("P", "PROBLÈME", ROUGE, vmP), ("S", "SOLUTION", VERT, vmS))):
    axs[0, j].imshow(im(f"V_vW_{k}")); axs[0, j].set_title(f"{t} : von Mises maxi {vm:.0f} MPa (Re = 345)", color=c, fontsize=14, fontweight="bold", loc="left")
    axs[1, j].imshow(im(f"V_vIn_{k}")); axs[1, j].set_title(f"{t} : vue de l'intérieur, 3 hublots", color=c, fontsize=13, loc="left")
    [a.axis("off") for a in axs[:, j]]
ann(axs[0, 0], "coins : au-delà de Re", (557, 157), (60, 920), ROUGE)
ann(axs[0, 1], "contrainte étalée\nsur le cadre de hublot", (571, 171), (60, 920), VERT)
cax = fig.add_axes([0.955, 0.25, 0.01, 0.5])
fig.colorbar(matplotlib.cm.ScalarMappable(matplotlib.colors.Normalize(0, Re), jet), cax=cax).set_label("von Mises maxi des 2 faces (MPa)")
fig.text(0.01, 0.015, "Calcul COMSOL (coque, grandes déformations) : pression cabine 0,59 bar, effet de fond, effort de la vitre sur le bord du hublot. Rouge = Re 2024-T3.", fontsize=12)
fig.subplots_adjust(left=0.005, right=0.95, top=0.96, bottom=0.04, wspace=0.02, hspace=0.06); fig.savefig(f"{out}/P05_probleme_solution.png"); plt.close(fig)

# 3. Modèle complet et maillage
fig, axs = plt.subplots(1, 2, figsize=(20, 7.6), dpi=100)
axs[0].imshow(im("V_vIso_P")); axs[1].imshow(im("M_vW_P")); [a.axis("off") for a in axs]
axs[0].set_title("Tronçon complet : peau, 4 cadres, 24 lisses, 6 hublots", fontsize=13, loc="left")
axs[1].set_title("Maillage : triangles de coque, 4 mm au bord des hublots, 30 mm ailleurs", fontsize=13, loc="left")
fig.subplots_adjust(left=0.005, right=0.995, top=0.93, bottom=0.02, wspace=0.02); fig.savefig(f"{out}/P05_modele_maillage.png"); plt.close(fig)
