"""E03b : figures et animation de la cuve 3D, à partir des images exportées de COMSOL (Coque, von Mises maxi des deux faces).
Usage : python E03b_figures.py dossier_images_COMSOL dossier_sortie"""
import sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from PIL import Image, ImageDraw, ImageFont

src, out = sys.argv[1], sys.argv[2]
ROUGE, VERT, GRIS, BLEU = "#c0392b", "#1e8449", "#444444", "#1f4fd8"
box = lambda c: dict(boxstyle="round,pad=0.3", fc="white", ec=c, lw=1.5)
arr = lambda c: dict(arrowstyle="-|>", color=c, lw=1.6)
jet = matplotlib.colormaps["jet"]
crop = (150, 50, 1650, 1050)
im = lambda f: Image.open(f"{src}/{f}.png").convert("RGB")
def annote(ax, L, dx=crop[0], dy=crop[1]):
    for t, p, q, c in L:
        ax.annotate(t, (p[0] - dx, p[1] - dy), (q[0] - dx, q[1] - dy), fontsize=11, fontweight="bold", color=c, bbox=box(c),
                    arrowprops=arr(c), va="center", annotation_clip=False)

# 1. Vue d'ensemble problème / solution
fig, axs = plt.subplots(1, 2, figsize=(22, 8.8), dpi=100)
LP = [("trou d'homme DN500\nnon renforcé : 916 MPa", (1150, 440), (1350, 170), ROUGE), ("piquage DN150 : 430", (660, 250), (380, 110), ROUGE),
      ("DN80 : 376", (480, 195), (170, 230), ROUGE), ("latéral DN50 : 305", (1110, 710), (1290, 820), ROUGE),
      ("vidange DN100 : 365", (810, 700), (560, 960), ROUGE), ("cornes des berceaux : 301", (1150, 800), (1330, 960), ROUGE),
      ("raccord fond / virole : 199", (1300, 500), (1400, 640), GRIS), ("virole : 118", (800, 450), (620, 560), GRIS), ("brides boulonnées\n(16 goujons au trou d'homme)", (1180, 245), (880, 125), GRIS)]
LS = [("plaque de renfort\n+ col 20 mm : 240", (1150, 440), (1390, 190), VERT), ("renfort : 159", (660, 250), (380, 110), VERT),
      ("renfort : 161", (480, 195), (170, 230), VERT), ("renfort : 168", (1110, 710), (1290, 820), VERT),
      ("renfort : 157", (810, 700), (560, 960), VERT), ("plaques d'appui : 166", (1150, 800), (1330, 960), VERT),
      ("fond : 196 (inchangé)", (1300, 500), (1400, 640), GRIS), ("virole : 114", (800, 450), (620, 560), GRIS), ("brides : 77 (223 avant)", (1180, 245), (880, 125), GRIS)]
for ax, f, L, t, c in ((axs[0], "V_vIso_P", LP, "PROBLÈME : piquages et berceaux soudés directement sur la tôle de 6 mm", ROUGE),
                       (axs[1], "V_vIso_S", LS, "SOLUTION : plaques de renfort, cols épaissis, plaques d'appui", VERT)):
    ax.imshow(im(f).crop(crop)); ax.axis("off"); ax.set_title(t, color=c, fontsize=14, fontweight="bold", loc="left"); annote(ax, L)
cax = fig.add_axes([0.955, 0.15, 0.01, 0.65])
fig.colorbar(matplotlib.cm.ScalarMappable(matplotlib.colors.Normalize(0, 250), jet), cax=cax).set_label("Contrainte de von Mises (MPa)")
fig.text(0.01, 0.02, "Calcul COMSOL (coque), épreuve hydraulique 14,3 bar + poids de l'eau et de l'acier. Valeurs : von Mises maxi (MPa) des deux faces de la tôle. "
         "Échelle 0 à 250 MPa : le rouge sature au-delà ; Re = 265 MPa.", fontsize=12)
fig.subplots_adjust(left=0.005, right=0.95, top=0.93, bottom=0.07, wspace=0.02); fig.savefig(f"{out}/E03b_probleme_solution.png"); plt.close(fig)

# 2. Zooms : trou d'homme, berceau, piquage
fig, axs = plt.subplots(3, 2, figsize=(16, 16), dpi=100)
for i, (v, t) in enumerate((("vTH", "① Trou d'homme DN500"), ("vB", "② Berceau (vu de dessous)"), ("vPQ", "③ Piquage d'entrée DN150"))):
    for j, (c, col) in enumerate((("P", ROUGE), ("S", VERT))):
        ax = axs[i, j]; ax.imshow(im(f"V_{v}_{c}")); ax.axis("off")
        ax.set_title(f"{t} : {'PROBLÈME' if c == 'P' else 'SOLUTION'}", color=col, fontsize=13, fontweight="bold", loc="left")
axs[0, 0].annotate("tôle de 6 mm découpée :\nla pression ne passe plus,\nla tôle fléchit autour du trou", (930, 620), (80, 950), fontsize=11, fontweight="bold", color=ROUGE, bbox=box(ROUGE), arrowprops=arr(ROUGE))
axs[0, 1].annotate("plaque de renfort 12 mm\n(Ø500 + 2 × 250 mm)\net col 20 mm", (700, 800), (80, 1050), fontsize=11, fontweight="bold", color=VERT, bbox=box(VERT), arrowprops=arr(VERT))
axs[1, 0].annotate("corne du berceau :\nla tôle s'appuie sur une arête", (500, 300), (900, 150), fontsize=11, fontweight="bold", color=ROUGE, bbox=box(ROUGE), arrowprops=arr(ROUGE))
axs[1, 1].annotate("plaque d'appui 8 mm\nentre tôle et berceau", (500, 300), (900, 150), fontsize=11, fontweight="bold", color=VERT, bbox=box(VERT), arrowprops=arr(VERT))
for a in (axs[0, 0], axs[2, 0]):
    a.annotate("bride + goujons et écrous", (1050, 110) if a is axs[0, 0] else (880, 60), (1250, 60) if a is axs[0, 0] else (1150, 200), fontsize=11, fontweight="bold", color=GRIS, bbox=box(GRIS), arrowprops=arr(GRIS))
cax = fig.add_axes([0.94, 0.3, 0.012, 0.4])
fig.colorbar(matplotlib.cm.ScalarMappable(matplotlib.colors.Normalize(0, 250), jet), cax=cax).set_label("von Mises (MPa)")
fig.subplots_adjust(left=0.01, right=0.92, top=0.97, bottom=0.01, hspace=0.08, wspace=0.03); fig.savefig(f"{out}/E03b_zooms.png"); plt.close(fig)

# 3. Épaisseurs (ce qui change entre problème et solution)
fig, axs = plt.subplots(1, 2, figsize=(22, 8.4), dpi=100)
for ax, f, t, c in ((axs[0], "E_P", "PROBLÈME : tôle de 6 mm partout, cols minces", ROUGE), (axs[1], "E_S", "SOLUTION : renforts locaux (même tôle de 6 mm ailleurs)", VERT)):
    ax.imshow(im(f).crop(crop)); ax.axis("off"); ax.set_title(t, color=c, fontsize=14, fontweight="bold", loc="left")
annote(axs[1], [("plaque de renfort 12 mm, col 20 mm", (1150, 440), (1300, 170), GRIS), ("plaques de renfort 8 à 10 mm\nautour des piquages", (660, 250), (300, 110), GRIS),
                ("plaques d'appui 8 mm", (1150, 800), (1330, 960), GRIS), ("berceaux 12 mm, brides 30 mm", (460, 700), (200, 960), GRIS)])
cax = fig.add_axes([0.955, 0.15, 0.01, 0.65])
fig.colorbar(matplotlib.cm.ScalarMappable(matplotlib.colors.Normalize(5, 25), matplotlib.colormaps["cividis"]), cax=cax).set_label("épaisseur de tôle (mm)")
fig.subplots_adjust(left=0.005, right=0.95, top=0.93, bottom=0.03, wspace=0.02); fig.savefig(f"{out}/E03b_epaisseurs.png"); plt.close(fig)

# 4. Maillage et conditions aux limites
fig, axs = plt.subplots(1, 2, figsize=(22, 8.4), dpi=100)
axs[0].imshow(im("maillage_iso").crop(crop)); axs[1].imshow(im("maillage_TH")); [a.axis("off") for a in axs]
axs[0].set_title("Maillage : 57 688 triangles de coque (25 mm, resserrés aux raccords)", fontsize=13, loc="left")
axs[1].set_title("Détail au trou d'homme : la coque suit la ligne de raccord", fontsize=13, loc="left")
fig.text(0.01, 0.02, "Seule la surface moyenne des tôles est maillée (éléments de coque) ; l'épaisseur est une donnée de chaque face. L'eau n'est pas maillée : elle agit par sa pression.", fontsize=12)
fig.subplots_adjust(left=0.005, right=0.995, top=0.93, bottom=0.07, wspace=0.02); fig.savefig(f"{out}/E03b_maillage.png"); plt.close(fig)
fig, axs = plt.subplots(1, 2, figsize=(22, 8.4), dpi=100)
axs[0].imshow(im("CL_iso").crop(crop)); axs[1].imshow(im("CL_dessous").crop(crop)); [a.axis("off") for a in axs]
axs[0].annotate("① Pression 14,3 bar + eau\nsur toutes les faces mouillées (virole, fonds, cols)", (800, 400), (300, 120), fontsize=12, fontweight="bold", color=BLEU, bbox=box(BLEU), arrowprops=arr(BLEU), annotation_clip=False)
axs[1].set_title("Vue côté opposé (berceaux, vidange, piquage latéral)", fontsize=13, loc="left")
fig.text(0.01, 0.02, "② Semelle du berceau fixe (rouge) : déplacements bloqués.   ③ Semelle du berceau coulissant (orange) : glissement libre dans l'axe, pour laisser la cuve se dilater.   "
         "④ Poids de l'acier.", fontsize=12)
fig.subplots_adjust(left=0.005, right=0.995, top=0.93, bottom=0.07, wspace=0.02); fig.savefig(f"{out}/E03b_conditions_limites.png"); plt.close(fig)

# 5. Graphe par zone
z = np.genfromtxt(f"{out}/E03b_zones.csv", delimiter=",", names=True, dtype=None, encoding="utf-8")
z = z[:-1]
fig, ax = plt.subplots(figsize=(11, 6.5), dpi=130); yy = np.arange(len(z))
ax.barh(yy + 0.2, z["probleme_MPa"], 0.38, color=ROUGE, label="Problème"); ax.barh(yy - 0.2, z["solution_MPa"], 0.38, color=VERT, label="Solution")
ax.axvline(265, color="#222", ls="--", lw=1.2); ax.text(268, len(z) - 0.4, "Re = 265 MPa", fontsize=9)
ax.set_yticks(yy); ax.set_yticklabels(z["zone"], fontsize=9.5); ax.invert_yaxis(); ax.set_xlabel("von Mises maxi à l'épreuve (MPa)")
for i, (a, b) in enumerate(zip(z["probleme_MPa"], z["solution_MPa"])):
    ax.text(a + 8, i + 0.2, f"{a:.0f}", va="center", fontsize=8.5); ax.text(b + 8, i - 0.2, f"{b:.0f}", va="center", fontsize=8.5)
ax.spines[["top", "right"]].set_visible(False); ax.legend(frameon=False, loc="lower right")
ax.set_title("Contrainte maximale par zone : toutes les zones s'améliorent ou restent égales", loc="left")
fig.tight_layout(); fig.savefig(f"{out}/E03b_zones.png"); plt.close(fig)

# 6. Animation : tour complet de la cuve, problème et solution côte à côte
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"; FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
f20, f15, f12 = ImageFont.truetype(FB, 20), ImageFont.truetype(FB, 15), ImageFont.truetype(FR, 12)
frames = []
for k in range(1, 25):
    img = Image.new("RGB", (1300, 520), "white"); dr = ImageDraw.Draw(img)
    dr.text((15, 8), "E03b : cuve horizontale DN1000, épreuve 14,3 bar + poids de l'eau (calcul COMSOL, coque)", font=f20, fill="#111")
    dr.text((15, 36), "Couleur : von Mises maxi des deux faces, 0 à 250 MPa (Re = 265 MPa). La cuve tourne pour montrer les piquages, les berceaux et le dessous.", font=f12, fill="#444")
    for j, (c, t, col) in enumerate((("P", "PROBLÈME : sans renforts (maxi 916 MPa)", ROUGE), ("S", "SOLUTION : renforts et plaques d'appui (maxi 240 MPa)", VERT))):
        x = 10 + j * 630; img.paste(Image.open(f"{src}/frames/{c}{k:02d}.png").convert("RGB").crop((100, 100, 1100, 750)).resize((610, 397)), (x, 90))
        dr.text((x, 64), t, font=f15, fill=col)
    for i in range(300):
        dr.line((1270, 120 + i, 1286, 120 + i), fill=tuple(int(255 * v) for v in jet(1 - i / 300)[:3]))
    for v in (0, 125, 250):
        dr.text((1250, 120 + 300 - 300 * v / 250 - 7), f"{v}", font=f12, fill="#333")
    frames.append(img)
frames[0].save(f"{out}/E03b_tour.gif", save_all=True, append_images=frames[1:], duration=350, loop=0)
