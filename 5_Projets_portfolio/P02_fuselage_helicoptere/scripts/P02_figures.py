"""P02 : assemblage des figures à partir des images exportées par COMSOL.

Usage : python P02_figures.py <dossier des images brutes> <dossier results>
Images brutes : raw_*_pb.png (problème), raw_*_sol.png (solution), anim_*_k.png.
"""
import sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap, Normalize
from matplotlib.patches import Circle
from PIL import Image

RAW, OUT = sys.argv[1], sys.argv[2]
RED, GREEN, BLUE = "#c62828", "#1b8a3a", "#1f4fbf"

# ---------- 1. Résultats mesurés dans COMSOL ----------
R = {  # problème, solution
    "FI porte": (10.7, 0.73),
    "FI jonction poutre": (3.01, 0.92),
    "FI fixation BTP": (1.16, 0.60),
    "Déplacement maxi (mm)": (138, 56),
    "Flèche latérale poutre (mm)": (50.4, 33.2),
    "Rotation de la poutre (°)": (0.91, 0.39),
    "Masse structure (kg)": (104.1, 109.5),
}


def img(name, box=None):
    im = Image.open(f"{RAW}/{name}").convert("RGB")
    if box:
        im = im.crop(box)
    return np.asarray(im)


def label(ax, txt, xy, xytext, color):
    ax.annotate(txt, xy=xy, xytext=xytext, fontsize=10, color="white", weight="bold",
                ha="center", va="center",
                bbox=dict(boxstyle="round,pad=0.3", fc=color, ec="none"),
                arrowprops=dict(arrowstyle="-|>", color=color, lw=2))


traffic = LinearSegmentedColormap.from_list("traffic", ["#006400", "#7fd400", "#ffff00", "#ff8c00", "#d00000"])

# ---------- 2. Ce qui change (avant les résultats) ----------
fig, axs = plt.subplots(2, 2, figsize=(15, 9.5))
crop_z, crop_r = (0, 20, 1300, 680), (170, 270, 1230, 540)
for j, (suf, title, col) in enumerate([("pb", "PROBLÈME", RED), ("sol", "SOLUTION", GREEN)]):
    a = axs[0, j]
    a.imshow(img(f"raw_Z_vZ_{suf}.png", crop_z)); a.axis("off")
    a.set_title(title, fontsize=16, weight="bold", color=col)
    b = axs[1, j]
    b.imshow(img(f"raw_Z_vR_{suf}.png", crop_r)); b.axis("off")
ax = axs[0, 0]
label(ax, "Coins de porte R 20 mm", (628, 248), (560, 90), RED)
label(ax, "Peau 8 plis [0/90/0/90]s\npartout (2 mm)", (420, 420), (260, 560), RED)
label(ax, "Plancher sandwich\n(identique)", (800, 470), (1000, 600), "#8a6d3b")
ax = axs[0, 1]
label(ax, "Coins de porte R 150 mm", (650, 230), (560, 90), GREEN)
label(ax, "Encadrement de porte\n+4 plis ±45° (vert)", (1030, 330), (1150, 120), GREEN)
label(ax, "Jonction poutre de queue\n+4 plis ±45°", (300, 420), (250, 610), GREEN)
label(ax, "Peau [0/45/-45/90]s\n(8 plis, même masse)", (480, 300), (700, 620), "#555555")
ax = axs[1, 0]
label(ax, "Fixation BTP", (285, 75), (150, 250), BLUE)
ax = axs[1, 1]
label(ax, "Couronne BTP +4 plis", (285, 75), (150, 250), GREEN)
label(ax, "Jonction +4 plis", (455, 150), (650, 260), GREEN)
fig.suptitle("Ce qui change : même fuselage, même porte, mêmes charges — on change l'empilement et on renforce localement",
             fontsize=13)
fig.tight_layout()
fig.savefig(f"{OUT}/P02_ce_qui_change.png", dpi=110)
plt.close(fig)

# ---------- 3. Problème / solution : indice de rupture ----------
fig = plt.figure(figsize=(15, 14))
gs = fig.add_gridspec(3, 3, width_ratios=[1, 1, 0.04], height_ratios=[1, 0.8, 0.55])
for j, (suf, title, col, fi) in enumerate([("pb", "PROBLÈME", RED, "FI maxi 10,7"), ("sol", "SOLUTION", GREEN, "FI maxi 0,92")]):
    a = fig.add_subplot(gs[0, j]); a.imshow(img(f"raw_FI_vZ_{suf}.png", crop_z)); a.axis("off")
    a.set_title(f"{title} — {fi}", fontsize=15, weight="bold", color=col)
    z = fig.add_subplot(gs[1, j]); z.imshow(img(f"raw_FI_vC_{suf}.png", (300, 80, 1300, 640))); z.axis("off")
    z.set_title("Zoom sur le coin avant-haut de la porte", fontsize=11)
    b = fig.add_subplot(gs[2, j]); b.imshow(img(f"raw_FI_vR_{suf}.png", crop_r)); b.axis("off")
    if suf == "pb":
        for (x, y) in [(628, 248), (995, 205)]:
            a.add_patch(Circle((x, y), 45, fill=False, ec=RED, lw=3))
        label(a, "Coins de porte : FI = 10,7\nrupture des plis", (628, 248), (420, 80), RED)
        label(a, "Jonction : FI = 3,01", (215, 330), (220, 600), RED)
        z.add_patch(Circle((550, 245), 60, fill=False, ec=RED, lw=3))
        label(z, "Coin R 20 mm : pic de rupture", (550, 245), (300, 470), RED)
        label(z, "Linteau surchargé", (380, 215), (250, 60), "#d07000")
        b.add_patch(Circle((462, 85), 40, fill=False, ec=RED, lw=3))
        label(b, "Jonction poutre : FI = 3,01", (462, 85), (650, 220), RED)
        label(b, "Bord de la fixation BTP : FI = 1,16", (285, 55), (250, 220), RED)
    else:
        label(a, "Coins de porte : FI = 0,73", (650, 230), (420, 80), GREEN)
        label(a, "Jonction : FI = 0,92", (215, 330), (220, 600), GREEN)
        label(z, "Coin R 150 mm + doubleur : FI < 0,75", (550, 300), (400, 480), GREEN)
        label(b, "Jonction : FI = 0,92", (462, 85), (650, 220), GREEN)
        label(b, "Fixation BTP : FI = 0,60", (285, 55), (250, 220), GREEN)
cax = fig.add_subplot(gs[:, 2])
cb = fig.colorbar(plt.cm.ScalarMappable(Normalize(0, 1), traffic), cax=cax)
cb.set_label("Indice de rupture Azzi-Tsai-Hill (≥ 1 : rupture du pli)", fontsize=12)
fig.suptitle("Facteur de charge 3,5 g + 1 200 kg de charge utile + poussée du rotor de queue 2 500 N", fontsize=13)
fig.tight_layout()
fig.savefig(f"{OUT}/P02_probleme_solution.png", dpi=110)
plt.close(fig)

# ---------- 4. Déformée ----------
crop_d = (150, 260, 1300, 530)
fig = plt.figure(figsize=(15, 4.8))
gs = fig.add_gridspec(1, 3, width_ratios=[1, 1, 0.03])
cm = LinearSegmentedColormap.from_list("rainbowlight", ["#3a3aff", "#3fb5ff", "#45f08a", "#f5f545", "#ff4a3a"])
for j, (suf, title, col, u) in enumerate([("pb", "PROBLÈME", RED, "138 mm"), ("sol", "SOLUTION", GREEN, "56 mm")]):
    a = fig.add_subplot(gs[0, j]); a.imshow(img(f"raw_U_vD_{suf}.png", crop_d)); a.axis("off")
    a.set_title(f"{title} — déplacement maxi {u} (déformée × 5)", fontsize=13, weight="bold", color=col)
cb = fig.colorbar(plt.cm.ScalarMappable(Normalize(0, 140), cm), cax=fig.add_subplot(gs[0, 2]))
cb.set_label("Déplacement (mm)")
fig.tight_layout(); fig.savefig(f"{OUT}/P02_deformee.png", dpi=110); plt.close(fig)

# ---------- 5. Maillage et conditions aux limites ----------
fig, axs = plt.subplots(1, 2, figsize=(15, 5.6))
axs[0].imshow(img("raw_mesh_vZ.png", crop_z)); axs[0].axis("off")
axs[0].set_title("Maillage : 20 100 triangles (coque), 4 mm aux bords de porte", fontsize=12)
axs[1].imshow(img("raw_BC_vD.png", (180, 230, 1300, 560))); axs[1].axis("off")
axs[1].set_title("Conditions aux limites", fontsize=12)
a = axs[1]
label(a, "① Encastrement :\nfixation BTP", (790, 60), (950, 20), BLUE)
label(a, "② 1 200 kg répartis\nsur le plancher", (770, 205), (980, 300), "#b07a2a")
label(a, "③ 2 500 N\nrotor de queue (y)", (40, 120), (160, 270), RED)
label(a, "④ Gravité × 3,5\nsur toute la structure", (560, 180), (500, 300), "#555555")
fig.tight_layout(); fig.savefig(f"{OUT}/P02_maillage_conditions.png", dpi=110); plt.close(fig)

# ---------- 6. Bilan chiffré ----------
fig, axs = plt.subplots(1, 3, figsize=(15, 4.4))
keys = ["FI porte", "FI jonction poutre", "FI fixation BTP"]
x = np.arange(len(keys))
axs[0].bar(x - 0.2, [R[k][0] for k in keys], 0.4, color=RED, label="Problème")
axs[0].bar(x + 0.2, [R[k][1] for k in keys], 0.4, color=GREEN, label="Solution")
axs[0].axhline(1, color="k", ls="--", lw=1); axs[0].text(2.45, 1.1, "rupture", ha="right")
axs[0].set_xticks(x, ["Coins de porte", "Jonction poutre", "Fixation BTP"]); axs[0].set_ylabel("Indice de rupture"); axs[0].legend()
k2 = ["Déplacement maxi (mm)", "Flèche latérale poutre (mm)"]
x = np.arange(2)
axs[1].bar(x - 0.2, [R[k][0] for k in k2], 0.4, color=RED); axs[1].bar(x + 0.2, [R[k][1] for k in k2], 0.4, color=GREEN)
axs[1].set_xticks(x, ["Encadrement de porte", "Bout de poutre (latéral)"]); axs[1].set_ylabel("mm")
axs[2].bar([0, 1], [R["Masse structure (kg)"][0], R["Masse structure (kg)"][1]], color=[RED, GREEN])
axs[2].set_xticks([0, 1], ["Problème", "Solution"]); axs[2].set_ylabel("kg"); axs[2].set_ylim(0, 130)
for i, v in enumerate(R["Masse structure (kg)"]):
    axs[2].text(i, v + 2, f"{v:.1f} kg", ha="center")
axs[2].set_title("Masse de la structure (+5,4 kg)")
for a in axs:
    a.spines[["top", "right"]].set_visible(False)
fig.tight_layout(); fig.savefig(f"{OUT}/P02_bilan.png", dpi=110); plt.close(fig)

# ---------- 7. Animation de la déformée ----------
frames = []
seq = list(range(7)) + list(range(5, 0, -1))
for k in seq:
    a = Image.open(f"{RAW}/anim_pb_{k}.png").convert("RGB").crop(crop_d)
    b = Image.open(f"{RAW}/anim_sol_{k}.png").convert("RGB").crop(crop_d)
    w, h = a.size
    f = Image.new("RGB", (2 * w, h + 40), "white")
    f.paste(a, (0, 40)); f.paste(b, (w, 40))
    frames.append(f.resize((w, (h + 40) // 2)))
from PIL import ImageDraw
for f in frames:
    d = ImageDraw.Draw(f)
    d.text((10, 5), "PROBLEME : 138 mm", fill=(198, 40, 40))
    d.text((f.size[0] // 2 + 10, 5), "SOLUTION : 56 mm", fill=(27, 138, 58))
frames[0].save(f"{OUT}/P02_deformation.gif", save_all=True, append_images=frames[1:], duration=180, loop=0)
print("figures OK")
