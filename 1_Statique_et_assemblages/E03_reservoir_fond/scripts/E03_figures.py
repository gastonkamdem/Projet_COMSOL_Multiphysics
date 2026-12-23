"""E03 : figures, graphe et animation à partir des images et valeurs exportées de COMSOL.
Usage : python E03_figures.py dossier_images_COMSOL dossier_sortie
Images COMSOL : E03P_*.png / E03S_*.png (coupe, residuel, maillage, CL), frames/P01..P21.png et S01..S21.png
(révolution 3D de la coupe axisymétrique, von Mises 0 à 300 MPa, déformée × 40)."""
import sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from PIL import Image, ImageDraw, ImageFont

src, out = sys.argv[1], sys.argv[2]
ROUGE, VERT, GRIS = "#c0392b", "#1e8449", "#555555"
box = lambda c: dict(boxstyle="round,pad=0.3", fc="white", ec=c, lw=1.5)
arr = lambda c: dict(arrowstyle="-|>", color=c, lw=1.6)
d = np.genfromtxt(f"{out}/E03_epreuve.csv", delimiter=",", names=True, dtype=None, encoding="utf-8")

# 1. Comparaison problème / solution : coupe du fond à l'épreuve, puis déformation plastique après décharge
fig, axs = plt.subplots(2, 2, figsize=(14, 17), dpi=100)
for j, (c, nom, col) in enumerate((("P", "PROBLÈME : fond TORISPHÉRIQUE\n(tore r = 0,1 D), e = 6 mm", ROUGE),
                                   ("S", "SOLUTION : fond ELLIPTIQUE 2:1\nmême épaisseur e = 6 mm", VERT))):
    for i, f in enumerate(("coupe", "residuel")):
        ax = axs[i, j]; ax.imshow(Image.open(f"{src}/E03{c}_{f}.png").convert("RGB")); ax.axis("off")
    axs[0, j].set_title(nom, color=col, fontsize=15, fontweight="bold", loc="left")
axs[0, 0].annotate("TORE : 267 MPa,\nlimite élastique atteinte\n(462 MPa en élastique)", (690, 420), (40, 700), fontsize=12, fontweight="bold", color=ROUGE, bbox=box(ROUGE), arrowprops=arr(ROUGE))
axs[0, 0].annotate("CALOTTE", (230, 185), (60, 330), fontsize=12, fontweight="bold", color=GRIS, bbox=box(GRIS), arrowprops=arr(GRIS))
axs[0, 0].annotate("VIROLE : 104 MPa", (835, 1150), (420, 1150), fontsize=12, fontweight="bold", color=GRIS, bbox=box(GRIS), arrowprops=arr(GRIS))
axs[0, 1].annotate("FOND ELLIPTIQUE :\n181 MPa au plus\n(68 % de Re)", (700, 560), (40, 760), fontsize=12, fontweight="bold", color=VERT, bbox=box(VERT), arrowprops=arr(VERT))
axs[0, 1].annotate("VIROLE : 104 MPa", (835, 1150), (420, 1150), fontsize=12, fontweight="bold", color=GRIS, bbox=box(GRIS), arrowprops=arr(GRIS))
axs[1, 0].annotate("déformation PERMANENTE\njusqu'à 0,29 % dans le tore :\nle fond reste gonflé (0,7 mm)", (640, 380), (40, 760), fontsize=12, fontweight="bold", color=ROUGE, bbox=box(ROUGE), arrowprops=arr(ROUGE))
axs[1, 1].annotate("aucune déformation\npermanente", (700, 560), (40, 760), fontsize=12, fontweight="bold", color=VERT, bbox=box(VERT), arrowprops=arr(VERT))
fig.text(0.03, 0.99, "Mêmes conditions : épreuve hydraulique 14,3 bar, acier P265GH (Re = 265 MPa), virole Ø1000 × 6 mm, même épaisseur de fond",
         fontsize=13, va="top")
fig.text(0.03, 0.965, "① À 14,3 bar : contrainte de von Mises dans l'épaisseur (coupe à l'échelle réelle, zoom sur le raccord fond / virole)", fontsize=13, va="top")
fig.text(0.03, 0.475, "② Après retour à 0 bar : déformation plastique résiduelle (%)", fontsize=13, va="top")
for y, (vmin, vmax, lab) in ((0.55, (0, 300, "von Mises (MPa)")), (0.09, (0, 0.3, "déformation plastique (%)"))):
    cax = fig.add_axes([0.94, y, 0.012, 0.3])
    fig.colorbar(matplotlib.cm.ScalarMappable(matplotlib.colors.Normalize(vmin, vmax), matplotlib.colormaps["jet"]), cax=cax).set_label(lab)
fig.subplots_adjust(left=0.02, right=0.92, top=0.895, bottom=0.02, hspace=0.14, wspace=0.05)
fig.savefig(f"{out}/E03_probleme_solution.png"); plt.close(fig)

# 2. Gonflement du fond pendant l'épreuve (montée et décharge)
fig, ax = plt.subplots(figsize=(9, 5.2), dpi=130)
for col, key, lab in ((ROUGE, "w_fond_probleme_mm", "Problème : fond torisphérique"), (VERT, "w_fond_solution_mm", "Solution : fond elliptique 2:1")):
    ax.plot(d["p_bar"], d[key], "-o", color=col, ms=4, lw=2, label=lab)
ax.annotate("décharge : le fond ne revient pas,\n0,7 mm de gonflement permanent", (0, 0.685), (2.5, 1.6), fontsize=10, arrowprops=dict(arrowstyle="-", lw=0.8))
ax.annotate("plastification du tore\nà partir de 8,6 bar", (8.58, 1.158), (8.8, 0.35), fontsize=10, arrowprops=dict(arrowstyle="-", lw=0.8))
ax.axvline(10, color="#999", ls=":", lw=1); ax.text(10.1, 2.45, "service\n10 bar", fontsize=9)
ax.set_xlabel("pression (bar)"); ax.set_ylabel("déplacement du sommet du fond (mm)"); ax.grid(color="#e6e6e6")
ax.spines[["top", "right"]].set_visible(False); ax.legend(frameon=False, loc="upper left")
ax.set_title("Gonflement du fond pendant l'épreuve à 14,3 bar puis décharge", loc="left")
fig.tight_layout(); fig.savefig(f"{out}/E03_gonflement.png"); plt.close(fig)

# 3. Maillages
fig, axs = plt.subplots(1, 2, figsize=(12, 8.6), dpi=100)
for ax, c, nom, col, n in ((axs[0], "P", "PROBLÈME : 5 779 quadrangles", ROUGE, 0), (axs[1], "S", "SOLUTION : 6 101 quadrangles", VERT, 1)):
    ax.imshow(Image.open(f"{src}/E03{c}_maillage.png").convert("RGB")); ax.axis("off"); ax.set_title(nom, color=col, fontsize=14, fontweight="bold", loc="left")
fig.text(0.02, 0.02, "Coupe axisymétrique : seule la paroi d'acier est maillée (quadrangles de 1,5 mm, 4 dans l'épaisseur de 6 mm) ; l'eau ne l'est pas,\n"
         "elle agit par la pression sur la paroi intérieure. Zoom sur le raccord fond / virole.", fontsize=11.5)
fig.subplots_adjust(left=0.01, right=0.99, top=0.94, bottom=0.1, wspace=0.03); fig.savefig(f"{out}/E03_maillage.png"); plt.close(fig)

# 4. Conditions aux limites
fig, axs = plt.subplots(1, 2, figsize=(10, 10.5), dpi=100)
for ax, c, nom, col in ((axs[0], "P", "PROBLÈME", ROUGE), (axs[1], "S", "SOLUTION", VERT)):
    ax.imshow(Image.open(f"{src}/E03{c}_CL.png").convert("RGB")); ax.axis("off"); ax.set_title(nom, color=col, fontsize=14, fontweight="bold")
    ax.annotate("① Pression d'épreuve\nsur la paroi intérieure", (530, 700), (190, 520), fontsize=11, fontweight="bold", color="#1f4fd8", bbox=box("#1f4fd8"), arrowprops=arr("#1f4fd8"))
    ax.annotate("② Appui plan :\nmilieu de la virole", (543, 1388), (230, 1250), fontsize=11, fontweight="bold", color="#c0392b", bbox=box("#c0392b"), arrowprops=arr("#c0392b"))
    ax.annotate("axe de révolution (r = 0)", (172, 900), (180, 950), fontsize=10, color=GRIS)
    ax.axvline(172, color=GRIS, ls="-.", lw=1)
fig.subplots_adjust(left=0.01, right=0.99, top=0.95, bottom=0.01, wspace=0.03); fig.savefig(f"{out}/E03_conditions_limites.png"); plt.close(fig)

# 5. Animation : montée à 14,3 bar puis décharge, problème à gauche, solution à droite (images COMSOL tournées : réservoir couché)
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"; FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
f22, f16, f13 = ImageFont.truetype(FB, 22), ImageFont.truetype(FB, 16), ImageFont.truetype(FR, 13)
jet = matplotlib.colormaps["jet"]; frames = []
for k in range(21):
    img = Image.new("RGB", (1360, 760), "white"); dr = ImageDraw.Draw(img)
    p = d["p_bar"][k]; phase = "montée" if k <= 10 else "décharge"
    dr.text((20, 12), "E03 : réservoir DN1000, épreuve hydraulique à 14,3 bar puis décharge", font=f22, fill="#111")
    dr.text((20, 44), "Couleur : contrainte de von Mises (0 à 300 MPa ; Re = 265 MPa). Déformée amplifiée × 40. Coupe au quart pour voir la paroi.", font=f13, fill="#444")
    dr.text((20, 70), f"Pression : {p:5.2f} bar ({phase})", font=f16, fill=ROUGE if p > 8.5 else "#111")
    for j, (c, t, col, w, vm) in enumerate((("P", "PROBLÈME : fond torisphérique", ROUGE, d["w_fond_probleme_mm"][k], d["vm_max_probleme_MPa"][k]),
                                           ("S", "SOLUTION : fond elliptique 2:1", VERT, d["w_fond_solution_mm"][k], d["vm_max_solution_MPa"][k]))):
        x = 20 + j * 650
        im = Image.open(f"{src}/frames/{c}{k + 1:02d}.png").convert("RGB").rotate(-90, expand=True).crop((80, 230, 800, 830)).resize((620, 517))
        img.paste(im, (x, 130)); dr.text((x, 102), t, font=f16, fill=col)
        dr.text((x + 10, 660), f"sommet du fond : {w:4.2f} mm    contrainte maxi : {vm:3.0f} MPa", font=f13, fill=col)
        for (tx, ty, lab) in ((x + 160, 150, "VIROLE Ø1000 × 6"), (x + 420, 150, "TORE (raccord)" if c == "P" else "FOND ELLIPTIQUE"),
                              (x + 470, 560, "CALOTTE" if c == "P" else "")):
            if lab:
                bb = dr.textbbox((tx, ty), lab, font=f13); dr.rounded_rectangle((bb[0] - 4, bb[1] - 3, bb[2] + 4, bb[3] + 3), 4, fill="white", outline=col, width=2)
                dr.text((tx, ty), lab, font=f13, fill=col)
        if c == "P" and k >= 10:
            dr.text((x + 10, 685), "zone plastifiée : le fond garde une déformation permanente" if k > 10 else "tore plastifié", font=f13, fill=ROUGE)
    bx, by, bh = 1325, 200, 320
    for i in range(bh):
        dr.line((bx, by + i, bx + 16, by + i), fill=tuple(int(255 * v) for v in jet(1 - i / bh)[:3]))
    for v in (0, 100, 200, 300):
        dr.text((bx - 32, by + bh - bh * v / 300 - 8), f"{v}", font=f13, fill="#333")
    dr.text((bx - 36, by - 24), "MPa", font=f13, fill="#333")
    frames.append(img)
durs = [500] * 21; durs[10] = 1800; durs[20] = 2500
frames[0].save(f"{out}/E03_epreuve.gif", save_all=True, append_images=frames[1:], duration=durs, loop=0)
frames[10].save(f"/tmp/E03_anim_pic.png")
