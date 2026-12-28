"""E04 v2 : figures et animations (problème : traverses côté pompe ; solution : mêmes traverses sous le moteur).
Usage : python E04_figures_v2.py dossier_exports_COMSOL fichier_reponse.csv dossier_sortie"""
import sys
import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from PIL import Image, ImageDraw, ImageFont
src, rep, out = sys.argv[1:4]
ROUGE, VERT, GRIS, BLEU, ORANGE = "#c0392b", "#1e8449", "#444444", "#1f4fd8", "#d68910"
box = lambda c: dict(boxstyle="round,pad=0.3", fc="white", ec=c, lw=1.6)
arr = lambda c: dict(arrowstyle="-|>", color=c, lw=1.6)
im = lambda f, cr=(0, 0, 1600, 950): Image.open(f"{src}/{f}.png").convert("RGB").crop(cr)
jet = matplotlib.colormaps["jet"]
r = np.genfromtxt(rep, delimiter=";", names=True)
f, vP, vS, vS2 = r["f_Hz"], r["P_pompe"], r["S1_moteur"], r["S2_moteur_central"]
v = lambda y: float(np.interp(27.0, f, y))
fr = lambda x, n: f"{x:.{n}f}".replace(".", ",")
fP, fS, fS2 = 30.33, 35.07, 99.18          # premiers modes calculés par COMSOL
def ann(ax, t, p, q, c, fs=12):
    ax.annotate(t, p, q, fontsize=fs, fontweight="bold", color=c, bbox=box(c), arrowprops=arr(c), annotation_clip=False)

# 1. Ce qui change (3D) : problème à gauche, solution à droite
fig, axs = plt.subplots(2, 2, figsize=(20, 13), dpi=100)
for i, (k, t) in enumerate((("G", "vue de dessus, tôle transparente"), ("GB", "vue de dessous"))):
    for j, (c, tt, col) in enumerate((("P", "PROBLÈME", ROUGE), ("S", "SOLUTION", VERT))):
        a = axs[i, j]; a.imshow(im(f"{k}_{c}")); a.axis("off"); a.set_title(f"{tt} : {t}", color=col, fontsize=15, fontweight="bold", loc="left")
ann(axs[0, 0], "2 traverses sous la POMPE\n(10 mm, hauteur 160 mm)", (500, 560), (40, 80), ROUGE)
ann(axs[0, 0], "rien sous le MOTEUR\n(210 kg + balourd)", (1050, 640), (1050, 860), ROUGE)
ann(axs[0, 1], "les 2 mêmes traverses,\ndéplacées sous les pattes du MOTEUR", (1150, 640), (980, 80), VERT)
ann(axs[1, 0], "traverses côté pompe", (420, 700), (60, 880), ROUGE)
ann(axs[1, 1], "traverses côté moteur", (950, 640), (1050, 880), VERT)
fig.text(0.01, 0.012, "Géométrie COMSOL. Même tôle de 10 mm, mêmes longerons, mêmes ancrages, même masse de châssis (169 kg) : seule la position des 2 traverses (vert) change.", fontsize=13)
fig.subplots_adjust(left=0.005, right=0.995, top=0.96, bottom=0.05, wspace=0.02, hspace=0.08); fig.savefig(f"{out}/E04_ce_qui_change.png"); plt.close(fig)

# 2. Résultat du modèle initial seul (27 Hz)
def carte(ax, k, t, col):
    ax.imshow(im(f"D27_{k}")); ax.axis("off"); ax.set_title(t, color=col, fontsize=15, fontweight="bold", loc="left")
    ann(ax, "moteur 30 kW\n(210 kg, balourd G6.3)", (1150, 330), (1250, 70), GRIS); ann(ax, "pompe (160 kg)", (380, 230), (60, 70), GRIS)
def barre(fig):
    cax = fig.add_axes([0.955, 0.15, 0.01, 0.65])
    cb = fig.colorbar(matplotlib.cm.ScalarMappable(matplotlib.colors.Normalize(0, 4.5), jet), cax=cax); cb.set_label("vitesse vibratoire efficace (mm/s)")
    cb.set_ticks([0, 1.4, 2.8, 4.5]); cb.set_ticklabels(["0", "1,4 (A/B)", "2,8 (B/C)", "4,5 (C/D)"])
fig, ax = plt.subplots(figsize=(13, 8.4), dpi=100)
carte(ax, "P", f"Modèle initial à 1 620 tr/min : {fr(v(vP), 1)} mm/s (zone C)", ROUGE)
ann(ax, "la tôle sous le moteur\nn'est tenue par rien :\nelle vibre (« tambour »)", (900, 600), (120, 780), ROUGE)
barre(fig); fig.text(0.01, 0.02, "Calcul COMSOL (coque, domaine fréquentiel) à 27 Hz. Déformée amplifiée. Échelle = zones ISO 10816-3.", fontsize=12)
fig.subplots_adjust(left=0.005, right=0.94, top=0.93, bottom=0.07); fig.savefig(f"{out}/E04_resultat_initial.png"); plt.close(fig)

# 3. Comparaison à 27 Hz, même échelle
fig, axs = plt.subplots(1, 2, figsize=(22, 8.6), dpi=100)
carte(axs[0], "P", f"PROBLÈME : traverses côté pompe, {fr(v(vP), 1)} mm/s", ROUGE)
carte(axs[1], "S", f"SOLUTION : traverses sous le moteur, {fr(v(vS), 2)} mm/s", VERT)
ann(axs[0], "tôle sous le moteur libre :\nzone C (service limité)", (900, 600), (120, 790), ROUGE)
ann(axs[1], "tôle tenue sous le moteur :\nzone A (machine neuve)", (900, 600), (120, 790), VERT)
barre(fig); fig.text(0.01, 0.02, "Calcul COMSOL à la vitesse imposée par le constructeur (1 620 tr/min = 27 Hz), identique dans les deux cas. Même masse de châssis.", fontsize=12)
fig.subplots_adjust(left=0.005, right=0.95, top=0.93, bottom=0.07, wspace=0.02); fig.savefig(f"{out}/E04_probleme_solution.png"); plt.close(fig)

# 4. Réponse en fréquence
fig, ax = plt.subplots(figsize=(12, 6.4), dpi=130)
for a, b, c, t in ((3e-4, 1.4, "#d5f5e3", "A : machine neuve"), (1.4, 2.8, "#e9f7ef", "B : service illimité"), (2.8, 4.5, "#fcf3cf", "C : service limité"), (4.5, 1000, "#f5b7b1", "D : dommages")):
    ax.axhspan(a, b, color=c, zorder=0); ax.text(5.4, (max(a, 0.01) * b) ** 0.5 if b < 1000 else 40, t, fontsize=9, color=GRIS, va="center")
ax.semilogy(f, vP, color=ROUGE, lw=2.2, label="Problème : 2 traverses côté pompe (169 kg)", zorder=3)
ax.semilogy(f, vS, color=VERT, lw=2.2, label="Solution : 2 traverses sous le moteur (169 kg)", zorder=3)
ax.semilogy(f, vS2, color=ORANGE, lw=1.6, ls="--", label="Variante : + raidisseur central (189 kg)", zorder=3)
ax.axvline(27, color=BLEU, ls="--", lw=1.6); ax.text(26.6, 0.004, "vitesse de service 1 620 tr/min (imposée)", fontsize=8.5, rotation=90, ha="right", color=BLEU)
ax.axvspan(27, 27 * 1.2, color=BLEU, alpha=0.06); ax.text(27.3, 300, "marge\n+20 %", fontsize=8.5, color=BLEU)
ax.annotate(f"mode 1 : {fr(fP, 1)} Hz\n(marge 12 % seulement)", (fP, 54.3), (11, 250), fontsize=10, fontweight="bold", color=ROUGE, arrowprops=arr(ROUGE))
ax.annotate(f"{fr(v(vP), 1)} mm/s à 27 Hz", (27, v(vP)), (13, 25), fontsize=10, fontweight="bold", color=ROUGE, arrowprops=arr(ROUGE))
ax.annotate(f"{fr(v(vS), 2)} mm/s\n(mode 1 : {fr(fS, 1)} Hz, marge 30 %)", (27, v(vS)), (40, 0.03), fontsize=10, fontweight="bold", color=VERT, arrowprops=arr(VERT))
ax.set_xlim(5, 60); ax.set_ylim(3e-4, 1000); ax.set_xlabel("fréquence d'excitation = fréquence de rotation (Hz)"); ax.set_ylabel("vitesse vibratoire efficace maxi du châssis (mm/s)")
ax.text(59.5, 1e-3, "zones ISO 10816-3, groupe 2 (15 à 300 kW), massif rigide", fontsize=8, ha="right", color=GRIS)
ax.set_title("Mêmes traverses, même masse : placées sous la source (le moteur), elles divisent la vibration par 17", loc="left", fontsize=11)
ax.legend(frameon=False, loc="upper right", fontsize=9); ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout(); fig.savefig(f"{out}/E04_reponse.png"); plt.close(fig)

# 5. Animations (un tour d'arbre à 27 Hz)
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"; FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
f20, f16, f12 = ImageFont.truetype(FB, 20), ImageFont.truetype(FB, 16), ImageFont.truetype(FR, 13)
def legende(dr, x, y, h=320):
    for i in range(h): dr.line((x, y + i, x + 18, y + i), fill=tuple(int(255 * q) for q in jet(1 - i / h)[:3]))
    for q, t in ((0, "0"), (1.4, "1,4"), (2.8, "2,8"), (4.5, "4,5 mm/s")): dr.text((x + 24, y + h - h * q / 4.5 - 7), t, font=f12, fill="#333")
def frame(c, k, w): return Image.open(f"{src}/frames/{c}{k:02d}.png").convert("RGB").crop((0, 0, 1600, 950)).resize((w, int(w * 950 / 1600)))
seqA, seqB = [], []
for k in range(1, 25):
    a = Image.new("RGB", (1100, 700), "white"); d = ImageDraw.Draw(a)
    d.text((15, 10), "Modèle initial : motopompe à 1 620 tr/min, un tour d'arbre (calcul COMSOL)", font=f20, fill="#111")
    d.text((15, 42), f"Traverses côté pompe : {fr(v(vP), 1)} mm/s (zone C). Déformée amplifiée.", font=f16, fill=ROUGE)
    a.paste(frame("P", k, 960), (10, 80)); legende(d, 990, 200); seqA.append(a)
    b = Image.new("RGB", (1360, 520), "white"); d = ImageDraw.Draw(b)
    d.text((15, 10), "Même motopompe, même vitesse 1 620 tr/min, même masse de châssis : seule la position des traverses change", font=f16, fill="#111")
    for j, (c, t, col) in enumerate((("P", f"PROBLÈME : côté pompe, {fr(v(vP), 1)} mm/s", ROUGE), ("S", f"SOLUTION : sous le moteur, {fr(v(vS), 2)} mm/s", VERT))):
        x = 10 + j * 640; b.paste(frame(c, k, 620), (x, 90)); d.text((x, 60), t, font=f16, fill=col)
    legende(d, 1290, 130); seqB.append(b)
seqA[0].save(f"{out}/E04_vibration_initial.gif", save_all=True, append_images=seqA[1:], duration=70, loop=0)
seqB[0].save(f"{out}/E04_vibration.gif", save_all=True, append_images=seqB[1:], duration=70, loop=0)
print("ok")
