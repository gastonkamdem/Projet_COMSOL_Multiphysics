"""E04 : figures et animation du châssis de motopompe, à partir des images et données exportées de COMSOL.
Usage : python E04_figures.py dossier_exports_COMSOL dossier_sortie"""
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
im = lambda f, cr=(0, 0, 1600, 1000): Image.open(f"{src}/{f}.png").convert("RGB").crop(cr)
jet = matplotlib.colormaps["jet"]
r = np.genfromtxt(f"{out}/E04_reponse.csv", delimiter=",", names=True)
mo = np.genfromtxt(f"{out}/E04_modes.csv", delimiter=",", names=True)
f, vP, vS = r["f_Hz"], r["v_probleme_mm_s"], r["v_solution_mm_s"]
v = lambda fx, y: float(np.interp(fx, f, y))
fN, fmax = 24.5, 27.0
fr = lambda x, n: f"{x:.{n}f}".replace(".", ",")

def ann(ax, t, p, q, c, fs=11):
    ax.annotate(t, p, q, fontsize=fs, fontweight="bold", color=c, bbox=box(c), arrowprops=arr(c), annotation_clip=False)

# 1. Problème / solution à la résonance (27 Hz = 1620 tr/min)
fig, axs = plt.subplots(1, 2, figsize=(22, 8.6), dpi=100)
for ax, k, t, c in ((axs[0], "P", f"PROBLÈME : châssis sans traverses, {v(fmax, vP):.0f} mm/s", ROUGE),
                    (axs[1], "S", f"SOLUTION : traverses sous les pattes + raidisseur central, {fr(v(fmax, vS), 2)} mm/s", VERT)):
    ax.imshow(im(f"D27_{k}", (0, 0, 1600, 950))); ax.axis("off"); ax.set_title(t, color=c, fontsize=14, fontweight="bold", loc="left")
    ann(ax, "moteur 30 kW\n(210 kg, balourd G6.3)", (1150, 330), (1250, 80), GRIS); ann(ax, "pompe (160 kg)", (380, 230), (80, 80), GRIS)
ann(axs[0], "la tôle sous le moteur\nfait le « tambour » :\n0,4 mm d'amplitude", (850, 560), (150, 800), ROUGE)
ann(axs[1], "tôle tenue par les traverses :\nplus de 1 000 fois moins de vibration", (850, 560), (150, 800), VERT)
cax = fig.add_axes([0.955, 0.15, 0.01, 0.65])
fig.colorbar(matplotlib.cm.ScalarMappable(matplotlib.colors.Normalize(0, 50), jet), cax=cax).set_label("vitesse vibratoire efficace (mm/s)")
fig.text(0.01, 0.02, "Calcul COMSOL (coque, domaine fréquentiel) à la vitesse de service imposée par le constructeur : 1 620 tr/min (27 Hz), identique dans les deux cas. Déformée amplifiée × 150. "
         "Moteur et pompe dessinés en gris : ils suivent le déplacement moyen de leur emprise.", fontsize=12)
fig.subplots_adjust(left=0.005, right=0.95, top=0.93, bottom=0.07, wspace=0.02); fig.savefig(f"{out}/E04_probleme_solution.png"); plt.close(fig)

# 2. Réponse en fréquence et critère ISO 10816-3
fig, ax = plt.subplots(figsize=(12, 6.4), dpi=130)
for a, b, c, t in ((0, 1.4, "#d5f5e3", "A : machine neuve"), (1.4, 2.8, "#e9f7ef", "B : service illimité"), (2.8, 4.5, "#fcf3cf", "C : service limité"), (4.5, 1000, "#f5b7b1", "D : dommages")):
    ax.axhspan(max(a, 3e-4), b, color=c, zorder=0); ax.text(5.4, (max(a, 0.01) * b) ** 0.5 if b < 1000 else 30, t, fontsize=9, color=GRIS, va="center")
ax.semilogy(f, vP, color=ROUGE, lw=2.2, label="Problème", zorder=3); ax.semilogy(f, vS, color=VERT, lw=2.2, label="Solution", zorder=3)
for i in range(2):
    ax.axvline(mo["f_probleme_Hz"][i], color=ROUGE, ls=":", lw=1); ax.text(mo["f_probleme_Hz"][i] + 0.3, 0.004, f"mode {i+1} : {fr(mo['f_probleme_Hz'][i], 1)} Hz", color=ROUGE, fontsize=8.5, rotation=90)
ax.axvline(fmax, color=BLEU, ls="--", lw=1.6); ax.text(fmax - 0.4, 0.004, "vitesse de service 1 620 tr/min (imposée)", fontsize=8.5, rotation=90, ha="right", color=BLEU)
ax.annotate(f"{v(fmax, vP):.0f} mm/s à 27 Hz", (fmax, v(fmax, vP)), (34, 60), fontsize=10, fontweight="bold", color=ROUGE, arrowprops=arr(ROUGE))
ax.annotate(f"solution : {fr(v(fmax, vS), 2)} mm/s\n(1er mode à {mo['f_solution_Hz'][0]:.0f} Hz)", (fmax, v(fmax, vS)), (36, 0.012), fontsize=10, fontweight="bold", color=VERT, arrowprops=arr(VERT))
ax.set_xlim(5, 60); ax.set_ylim(3e-4, 1000); ax.set_xlabel("fréquence d'excitation = fréquence de rotation (Hz)"); ax.set_ylabel("vitesse vibratoire efficace maxi du châssis (mm/s)")
ax.text(59.5, 2e-3, "zones ISO 10816-3, groupe 2 (15 à 300 kW), massif rigide", fontsize=8, ha="right", color=GRIS)
ax.set_title("À la vitesse de service, le châssis d'origine est en résonance ; le châssis renforcé n'a plus de pic", loc="left")
ax.legend(frameon=False, loc="upper right"); ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout(); fig.savefig(f"{out}/E04_reponse.png"); plt.close(fig)

# 3. Modes propres
fig, axs = plt.subplots(1, 3, figsize=(24, 6.2), dpi=100)
for ax, k, t, c in ((axs[0], "Mode1_P", f"Problème, mode 1 : {fr(mo['f_probleme_Hz'][0], 1)} Hz\ntôle sous le moteur (tambour)", ROUGE),
                    (axs[1], "Mode2_P", f"Problème, mode 2 : {fr(mo['f_probleme_Hz'][1], 1)} Hz\ntôle sous la pompe", ROUGE),
                    (axs[2], "Mode1_S", f"Solution, mode 1 : {mo['f_solution_Hz'][0]:.0f} Hz\npanneau local, loin de toute excitation", VERT)):
    ax.imshow(im(k, (0, 0, 1600, 950))); ax.axis("off"); ax.set_title(t, color=c, fontsize=13, fontweight="bold", loc="left")
fig.text(0.01, 0.02, "Déformées modales normalisées (couleur : amplitude relative). Excitations : 1× rotation = 27 Hz ; 2× rotation = 54 Hz.", fontsize=12)
fig.subplots_adjust(left=0.005, right=0.995, top=0.86, bottom=0.07, wspace=0.02); fig.savefig(f"{out}/E04_modes.png"); plt.close(fig)

# 4. Structure vue de dessous (épaisseurs)
fig, axs = plt.subplots(1, 2, figsize=(22, 8.4), dpi=100)
for ax, k, t, c in ((axs[0], "T_P", "PROBLÈME : 2 longerons + 2 traverses d'extrémité", ROUGE), (axs[1], "T_S", "SOLUTION : + 4 traverses sous les pattes + raidisseur central", VERT)):
    ax.imshow(im(k)); ax.axis("off"); ax.set_title(t, color=c, fontsize=14, fontweight="bold", loc="left")
ann(axs[1], "traverses en tôle de 10 mm\n(hauteur 160 mm) sous le moteur", (1150, 420), (1100, 80), GRIS)
ann(axs[1], "traverses sous la pompe", (620, 640), (250, 900), GRIS); ann(axs[1], "raidisseur longitudinal central", (850, 560), (950, 930), GRIS)
cax = fig.add_axes([0.955, 0.15, 0.01, 0.65])
fig.colorbar(matplotlib.cm.ScalarMappable(matplotlib.colors.Normalize(6, 12), matplotlib.colormaps["cividis"]), cax=cax).set_label("épaisseur de tôle (mm)")
fig.text(0.01, 0.02, "Vue de dessous, tôle de dessus 10 mm, âmes 8 mm, semelles 10 mm. Mêmes longerons, même tôle, mêmes ancrages dans les deux cas.", fontsize=12)
fig.subplots_adjust(left=0.005, right=0.95, top=0.93, bottom=0.07, wspace=0.02); fig.savefig(f"{out}/E04_structure.png"); plt.close(fig)

# 5. Maillage et conditions aux limites
fig, axs = plt.subplots(1, 2, figsize=(22, 8.4), dpi=100)
axs[0].imshow(im("maillage_dessus")); axs[1].imshow(im("maillage_dessous")); [a.axis("off") for a in axs]
axs[0].set_title("Maillage du châssis : triangles de coque de 25 mm maxi", fontsize=13, loc="left"); axs[1].set_title("Vue de dessous (solution) : traverses maillées avec la tôle", fontsize=13, loc="left")
fig.text(0.01, 0.02, "Seule la surface moyenne des tôles est maillée (éléments de coque). Moteur et pompe ne sont pas maillés : ce sont des masses réparties sur leur emprise.", fontsize=12)
fig.subplots_adjust(left=0.005, right=0.995, top=0.93, bottom=0.07, wspace=0.02); fig.savefig(f"{out}/E04_maillage.png"); plt.close(fig)
fig, axs = plt.subplots(1, 2, figsize=(22, 8.4), dpi=100)
axs[0].imshow(im("CL_dessus")); axs[1].imshow(im("CL_dessous")); [a.axis("off") for a in axs]
axs[0].set_title("Vue de dessus", fontsize=13, loc="left"); axs[1].set_title("Vue de dessous", fontsize=13, loc="left")
fig.text(0.01, 0.02, "① Masse ajoutée du moteur (magenta, 210 kg) et balourd tournant.   ② Masse ajoutée de la pompe (jaune, 160 kg).   "
         "③ Encastrement des 4 pattes d'ancrage (rouge).", fontsize=12)
fig.subplots_adjust(left=0.005, right=0.995, top=0.93, bottom=0.07, wspace=0.02); fig.savefig(f"{out}/E04_conditions_limites.png"); plt.close(fig)

# 6. Animation : un tour d'arbre à 27 Hz, problème et solution côte à côte
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"; FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
f20, f15, f12 = ImageFont.truetype(FB, 20), ImageFont.truetype(FB, 15), ImageFont.truetype(FR, 12)
frames = []
for k in range(1, 25):
    img = Image.new("RGB", (1300, 500), "white"); dr = ImageDraw.Draw(img)
    dr.text((15, 8), "E04 : même motopompe, même vitesse de service 1 620 tr/min, un tour d'arbre (calcul COMSOL)", font=f20, fill="#111")
    dr.text((15, 36), "Couleur : vitesse vibratoire efficace, 0 à 50 mm/s. Déformée amplifiée × 150. Seule la structure du châssis change.", font=f12, fill="#444")
    for j, (c, t, col) in enumerate((("P", f"PROBLÈME : {v(fmax, vP):.0f} mm/s (résonance)", ROUGE), ("S", f"SOLUTION : {fr(v(fmax, vS), 2)} mm/s", VERT))):
        x = 10 + j * 630; img.paste(Image.open(f"{src}/frames/{c}{k:02d}.png").convert("RGB").crop((0, 0, 1200, 720)).resize((610, 366)), (x, 100))
        dr.text((x, 70), t, font=f15, fill=col)
    for i in range(300):
        dr.line((1270, 120 + i, 1286, 120 + i), fill=tuple(int(255 * q) for q in jet(1 - i / 300)[:3]))
    for q in (0, 25, 50):
        dr.text((1250, 120 + 300 - 300 * q / 50 - 7), f"{q}", font=f12, fill="#333")
    frames.append(img)
frames[0].save(f"{out}/E04_vibration.gif", save_all=True, append_images=frames[1:], duration=60, loop=0)

# 7. Ce qui change : géométrie 3D problème / solution (tôle de dessus transparente, pièces ajoutées en vert)
fig, axs = plt.subplots(2, 2, figsize=(20, 13), dpi=100)
for i, (v_, t) in enumerate((("G", "vue de dessus, tôle transparente"), ("GB", "vue de dessous"))):
    for j, (k, tt, c) in enumerate((("P", "PROBLÈME", ROUGE), ("S", "SOLUTION", VERT))):
        ax = axs[i, j]; ax.imshow(im(f"{v_}_{k}", (0, 0, 1600, 950))); ax.axis("off")
        ax.set_title(f"{tt} : {t}", color=c, fontsize=14, fontweight="bold", loc="left")
ann(axs[0, 0], "tôle de dessus 10 mm\nposée sur 2 longerons :\nportée libre de 700 mm", (800, 520), (40, 820), ROUGE)
ann(axs[0, 1], "4 traverses sous les pattes\ndu moteur et de la pompe", (1050, 420), (1050, 70), VERT)
ann(axs[1, 1], "raidisseur longitudinal central", (820, 600), (900, 900), VERT)
ann(axs[1, 0], "rien entre les longerons", (800, 560), (900, 900), ROUGE)
fig.text(0.01, 0.015, "Géométrie COMSOL. Gris : pièces identiques dans les deux cas (tôle 10 mm, longerons, semelles, ancrages, machine en blanc transparent). "
         "Vert : seules pièces ajoutées, tôles de 10 mm et 160 mm de haut (+ 55 kg).", fontsize=12)
fig.subplots_adjust(left=0.005, right=0.995, top=0.96, bottom=0.05, wspace=0.02, hspace=0.08); fig.savefig(f"{out}/E04_ce_qui_change.png"); plt.close(fig)
