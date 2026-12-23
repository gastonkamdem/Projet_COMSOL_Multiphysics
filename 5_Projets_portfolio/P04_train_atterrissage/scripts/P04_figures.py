"""P04 : figures du train d'atterrissage (images COMSOL + séries temporelles exportées).
Usage : python P04_figures.py <dossier images brutes> <dossier comsol (csv)> <dossier results>"""
import sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap, Normalize
from matplotlib.patches import Rectangle, FancyArrow
from PIL import Image

RAW, CSV, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
RED, GREEN, ORANGE, BLUE = "#c62828", "#1b8a3a", "#e08a00", "#1f4fbf"
W = 4000 * 9.80665
traffic = LinearSegmentedColormap.from_list("traffic", ["#006400", "#7fd400", "#ffff00", "#ff8c00", "#d00000"])
cases = [("Problème : orifice Ø 28 mm (sous-amorti)", RED, 0), ("Orifice Ø 14 mm (sur-amorti)", ORANGE, 1), ("Solution : aiguille de dosage Ø 20 → 14 mm", GREEN, 2)]
D = {k: np.genfromtxt(f"{CSV}/serie_{k}.csv", delimiter=",", names=True) for k in range(3)}


def img(name, crop=None):
    im = Image.open(f"{RAW}/{name}").convert("RGB")
    return np.asarray(im.crop(crop) if crop else im)


def label(ax, txt, xy, xytext, color, fs=10):
    ax.annotate(txt, xy=xy, xytext=xytext, fontsize=fs, color="white", weight="bold", ha="center", va="center",
                bbox=dict(boxstyle="round,pad=0.3", fc=color, ec="none"), arrowprops=dict(arrowstyle="-|>", color=color, lw=2))


# ---------- 1. Ce qui change ----------
fig = plt.figure(figsize=(15, 9))
gs = fig.add_gridspec(1, 3, width_ratios=[1, 1, 1.25])
for j, (suf, title, col) in enumerate([("pb", "PROBLÈME", RED), ("sol", "SOLUTION", GREEN)]):
    a = fig.add_subplot(gs[0, j]); a.imshow(img(f"raw_coupe_{suf}.png", (250, 0, 650, 1100))); a.axis("off")
    a.set_title(title, fontsize=16, weight="bold", color=col)
    label(a, "Fût (azote + huile)", (80, 200), (210, 60), "#555555")
    label(a, "Tige coulissante", (110, 900), (230, 1020), "#555555")
    if suf == "pb":
        label(a, "Diaphragme percé Ø 28 mm\n(passage constant)", (200, 478), (200, 640), BLUE)
    else:
        label(a, "Même diaphragme Ø 28 mm", (200, 478), (200, 690), BLUE)
        label(a, "Aiguille conique fixée au fût :\nØ 19,6 → 24,2 mm", (200, 300), (200, 150), GREEN)
s = np.linspace(0, 350, 200)
ax = fig.add_subplot(gs[0, 2])
ax.plot(s, np.full_like(s, 28), color=RED, lw=2.5, label="Problème : trou libre Ø 28 mm")
ax.plot(s, np.full_like(s, 14), color=ORANGE, lw=2, ls="--", label="Variante : trou Ø 14 mm")
ax.plot(s, 20 - 6 * np.clip(s, 0, 300) / 300, color=GREEN, lw=2.5, label="Solution : Ø 28 mm + aiguille")
ax.set_xlabel("Course de l'amortisseur (mm)"); ax.set_ylabel("Diamètre de passage équivalent de l'huile (mm)")
ax.set_ylim(0, 32); ax.legend(); ax.spines[["top", "right"]].set_visible(False)
ax.set_title("Le passage de l'huile se referme au fil de la course")
fig.suptitle("Ce qui change : même avion, même vitesse d'impact (3,05 m/s), même jambe, même azote — seule la loi de passage de l'huile change", fontsize=12)
fig.tight_layout(); fig.savefig(f"{OUT}/P04_ce_qui_change.png", dpi=110); plt.close(fig)

# ---------- 2. Résultat dynamique ----------
fig, axs = plt.subplots(1, 3, figsize=(16, 5))
for name, col, k in cases:
    d = D[k]
    axs[0].plot(d["t"], d["Ft"] / W, color=col, lw=2, label=name)
    axs[1].plot(d["t"], d["s"], color=col, lw=2)
    i = np.argmax(d["x1"]); axs[2].plot(d["x1"][:i], d["Ft"][:i] / W, color=col, lw=2)
axs[1].axhline(350, color="k", ls="--", lw=1); axs[1].text(0.32, 355, "butée : course maxi 350 mm", fontsize=9)
axs[0].annotate("talonnage : 2,68 g", (0.226, 2.68), (0.36, 2.75), color=RED, arrowprops=dict(arrowstyle="->", color=RED))
axs[0].annotate("pic d'impact : 2,35 g", (0.067, 2.35), (0.13, 2.85), color=ORANGE, arrowprops=dict(arrowstyle="->", color=ORANGE))
axs[0].annotate("palier : 1,54 g", (0.125, 1.54), (0.25, 1.0), color=GREEN, arrowprops=dict(arrowstyle="->", color=GREEN))
axs[0].set(xlabel="Temps (s)", ylabel="Effort au sol / poids", title="Facteur de charge au sol", xlim=(0, 0.6), ylim=(0, 3.2))
axs[1].set(xlabel="Temps (s)", ylabel="Course (mm)", title="Enfoncement de l'amortisseur", xlim=(0, 0.6), ylim=(0, 380))
axs[2].set(xlabel="Déplacement de l'avion (mm)", ylabel="Effort au sol / poids", title="Diagramme effort-course (aire = énergie absorbée)", ylim=(0, 3.2))
axs[1].legend(*axs[0].get_legend_handles_labels(), fontsize=8, loc="lower center")
for a in axs:
    a.spines[["top", "right"]].set_visible(False)
fig.tight_layout(); fig.savefig(f"{OUT}/P04_dynamique.png", dpi=110); plt.close(fig)

# ---------- 3. Contraintes dans la jambe ----------
fig = plt.figure(figsize=(15, 8.5))
gs = fig.add_gridspec(1, 5, width_ratios=[0.55, 1, 0.55, 1, 0.06])
for j, (suf, title, col, F, smax, sax) in enumerate([("pb", "PROBLÈME", RED, "105 kN", "1 085", "859"), ("sol", "SOLUTION", GREEN, "60,5 kN", "623", "494")]):
    a = fig.add_subplot(gs[0, 2 * j]); a.imshow(img(f"raw_S_vS_{suf}.png", (200, 0, 700, 1100))); a.axis("off")
    b = fig.add_subplot(gs[0, 2 * j + 1]); b.imshow(img(f"raw_S_vZ_{suf}.png", (300, 0, 1300, 850))); b.axis("off")
    b.set_title(f"{title} — effort vertical {F}", fontsize=14, weight="bold", color=col)
    if suf == "pb":
        label(b, f"Raccord fusée / tige : {sax} MPa\n= limite d'élasticité (860 MPa)", (360, 460), (330, 760), RED)
        label(a, f"Maxi {smax} MPa\n(palier bas du fût)", (95, 745), (300, 900), RED)
    else:
        label(b, f"Raccord fusée / tige : {sax} MPa", (360, 460), (330, 760), GREEN)
        label(a, f"Maxi {smax} MPa\n(marge 1,38)", (95, 745), (300, 900), GREEN)
cb = fig.colorbar(plt.cm.ScalarMappable(Normalize(0, 860), traffic), cax=fig.add_subplot(gs[0, 4]))
cb.set_label("Contrainte de von Mises (MPa) — rouge : limite d'élasticité 860 MPa atteinte")
fig.suptitle("Jambe en acier 40NiCrMo7, même géométrie : effort vertical maxi de l'étude dynamique + traînée de mise en rotation de la roue (25 %)", fontsize=12)
fig.tight_layout(); fig.savefig(f"{OUT}/P04_probleme_solution.png", dpi=110); plt.close(fig)

# ---------- 4. Maillage et conditions aux limites ----------
fig, axs = plt.subplots(1, 2, figsize=(12, 7))
axs[0].imshow(img("raw_mesh.png", (100, 0, 900, 900))); axs[0].axis("off"); axs[0].set_title("Maillage : 18 450 tétraèdres", fontsize=12)
axs[1].imshow(img("raw_BC.png", (200, 0, 700, 1100))); axs[1].axis("off"); axs[1].set_title("Conditions aux limites", fontsize=12)
label(axs[1], "① Encastrement :\nfixation à l'avion", (240, 20), (100, 120), BLUE)
label(axs[1], "② Effort de la roue :\nFv vers le haut + 0,25 Fv\nvers l'arrière", (450, 1010), (300, 800), RED)
label(axs[1], "Paliers du fût et de la tige\n(liaison collée)", (240, 640), (330, 480), "#555555")
fig.tight_layout(); fig.savefig(f"{OUT}/P04_maillage_conditions.png", dpi=110); plt.close(fig)

# ---------- 5. Bilan ----------
fig, axs = plt.subplots(1, 3, figsize=(15, 4.3))
lab = ["Ø 28 mm\n(problème)", "Ø 14 mm", "Aiguille\n(solution)"]; cols = [RED, ORANGE, GREEN]
for a, vals, t, yl in [(axs[0], [2.68, 2.35, 1.54], "Facteur de charge maxi", "g"), (axs[1], [38, 74, 87], "Rendement de l'amortisseur", "%"), (axs[2], [350, 258, 318], "Course maxi (butée à 350 mm)", "mm")]:
    a.bar(range(3), vals, color=cols); a.set_xticks(range(3), lab); a.set_title(t); a.set_ylabel(yl)
    for i, v in enumerate(vals):
        a.text(i, v * 1.02, f"{v:g}".replace(".", ","), ha="center")
    a.spines[["top", "right"]].set_visible(False)
axs[2].axhline(350, color="k", ls="--", lw=1)
fig.tight_layout(); fig.savefig(f"{OUT}/P04_bilan.png", dpi=110); plt.close(fig)

# ---------- 6. Animation ----------
from matplotlib.animation import FuncAnimation, PillowWriter
fig, axs = plt.subplots(1, 3, figsize=(13, 4.6), gridspec_kw=dict(width_ratios=[1, 1, 2]))
pb, so = D[0], D[2]
def draw(i):
    t = 0.01 * i
    for a in axs:
        a.cla()
    for a, d, col, title in [(axs[0], pb, RED, "PROBLÈME"), (axs[1], so, GREEN, "SOLUTION")]:
        k = np.searchsorted(d["t"], t); k = min(k, len(d["t"]) - 1)
        s = d["s"][k]; F = d["Ft"][k] / W
        a.add_patch(Rectangle((-0.3, 0.55), 0.6, 0.45, color="#9aa0a8"))
        a.add_patch(Rectangle((-0.22, 0.55 - 0.45 + s / 1000), 0.44, 0.45, color="#c9ced6"))
        yb = 0.10 + s / 1000
        a.add_patch(Rectangle((-0.5, yb - 0.08), 1.0, 0.08, color="#333"))
        a.arrow(0, yb - 0.5, 0, 0.12 * F, width=0.03, color=col)
        a.set_xlim(-0.6, 0.6); a.set_ylim(-0.5, 1.05); a.axis("off")
        a.set_title(f"{title}\n{F:.2f} g   course {s:.0f} mm".replace(".", ","), color=col, fontsize=11, weight="bold")
        if s >= 349:
            a.text(0, 0.0, "TALONNAGE", color=RED, ha="center", weight="bold")
    for d, col, lb in [(pb, RED, "Problème"), (D[1], ORANGE, "Ø 14 mm"), (so, GREEN, "Solution")]:
        k = np.searchsorted(d["t"], t)
        axs[2].plot(d["t"][:k], d["Ft"][:k] / W, color=col, lw=2, label=lb)
    axs[2].set(xlim=(0, 0.5), ylim=(0, 3), xlabel="Temps (s)", ylabel="Effort au sol / poids"); axs[2].legend(loc="upper right")
    axs[2].set_title(f"t = {t:.2f} s".replace(".", ","))
anim = FuncAnimation(fig, draw, frames=51, interval=120)
anim.save(f"{OUT}/P04_atterrissage.gif", writer=PillowWriter(fps=8), dpi=70)
print("figures OK")
