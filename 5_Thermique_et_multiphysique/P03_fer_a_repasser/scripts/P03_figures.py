"""P03 : annotation des images exportées par COMSOL (géométrie « ce qui change », maillage et conditions aux limites).
Usage : python P03_figures.py <dossier images brutes> <dossier results>"""
import sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap, Normalize
from PIL import Image, ImageOps, ImageDraw

RAW, OUT = sys.argv[1], sys.argv[2]
RED, GREEN, BLUE = "#c62828", "#1b8a3a", "#1f4fbf"
rainbow = LinearSegmentedColormap.from_list("rl", ["#4646d8", "#78c8ee", "#9fe0c0", "#e2e28c", "#eea05c", "#d63a3a"])

def load(name, crop=None, flip=False):
    im = Image.open(f"{RAW}/{name}").convert("RGB")
    if flip:
        im = ImageOps.mirror(im)
    return np.asarray(im.crop(crop) if crop else im)


def label(ax, txt, xy, xytext, color, fs=10):
    ax.annotate(txt, xy=xy, xytext=xytext, fontsize=fs, color="white", weight="bold", ha="center", va="center",
                bbox=dict(boxstyle="round,pad=0.3", fc=color, ec="none"),
                arrowprops=dict(arrowstyle="-|>", color=color, lw=2))


# pixel (image vue de dessus, 1400x800) <- coordonnées mm
def px(x, y, x0=362.0, s=2.616):
    return x0 + s * x, 376 - s * y


CT, CI, CF = (300, 170, 1080, 590), (230, 230, 1080, 760), (320, 170, 1080, 590)
# ---------- 1. Ce qui change ----------
fig, axs = plt.subplots(2, 2, figsize=(15, 9.6))
for j, (suf, title, col) in enumerate([("pb", "PROBLÈME", RED), ("sol", "SOLUTION", GREEN)]):
    axs[0, j].imshow(load(f"raw_geo_vI_{suf}.png", CI)); axs[0, j].axis("off")
    axs[0, j].set_title(title, fontsize=16, weight="bold", color=col)
    axs[1, j].imshow(load(f"raw_geo_vT_{suf}.png", CT)); axs[1, j].axis("off")
o = np.array([CT[0], CT[1]])
a = axs[1, 0]
label(a, "Résistance courte : s'arrête à x = 152 mm", np.array(px(140, 20)) - o, (380, 30), RED)
label(a, "Pointe sans chauffe (100 mm)", np.array(px(215, 0)) - o, (600, 330), RED)
label(a, "Thermostat à l'arrière", np.array(px(30, 0)) - o, (170, 330), BLUE)
a.text(10, 400, "Semelle 4 mm, 2 000 W sous 230 V", fontsize=11, weight="bold", color=RED)
a = axs[1, 1]
label(a, "Résistance allongée jusqu'à x = 197 mm\n(même 2 000 W sous 230 V)", np.array(px(165, 25)) - o, (380, 25), GREEN)
label(a, "Thermostat au centre (x = 140 mm)", np.array(px(140, 0)) - o, (330, 330), BLUE)
a.text(10, 400, "Semelle 6 mm (+157 g)", fontsize=11, weight="bold", color=GREEN)
label(axs[0, 0], "Fil chauffant (rouge)\ndans son bossage", (330, 210), (180, 60), RED)
label(axs[0, 1], "Fil chauffant (rouge)\ndans son bossage", (330, 210), (180, 60), GREEN)
fig.suptitle("Ce qui change : même puissance (2 000 W, 230 V), même consigne (200 °C), même tissu — on modifie la semelle, le tracé de la résistance et la place du thermostat", fontsize=12)
fig.tight_layout(); fig.savefig(f"{OUT}/P03_ce_qui_change.png", dpi=110); plt.close(fig)

# ---------- 5. Maillage et conditions aux limites ----------
fig, axs = plt.subplots(1, 2, figsize=(15, 5.4))
axs[0].imshow(load("raw_mesh.png", CI)); axs[0].axis("off"); axs[0].set_title("Maillage : 10 100 tétraèdres", fontsize=12)
axs[1].imshow(load("raw_geo_vI_pb.png", CI)); axs[1].axis("off"); axs[1].set_title("Conditions aux limites", fontsize=12)
a = axs[1]
label(a, "① 230 V × √(taux de marche)\nentre les deux bornes", (180, 170), (140, 40), RED)
label(a, "② Thermostat : moyenne\nde T sur la pastille = 200 °C", (243, 229), (250, 450), BLUE)
label(a, "③ Face de repassage :\ntissu humide h = 250 W/m²K", (480, 385), (690, 480), "#b07a2a")
label(a, "④ Autres faces : air h = 10 W/m²K\n+ rayonnement ε = 0,3", (600, 120), (650, 30), "#555555")
fig.tight_layout(); fig.savefig(f"{OUT}/P03_maillage_conditions.png", dpi=110); plt.close(fig)

# ---------- 6. Animation de la chauffe ----------
frames = []
for k in list(range(0, 23, 2)):
    a = Image.open(f"{RAW}/anim_pb_{k}.png").convert("RGB"); a = ImageOps.mirror(a).crop(CF)
    b = Image.open(f"{RAW}/anim_sol_{k}.png").convert("RGB"); b = ImageOps.mirror(b).crop(CF)
    w, h = a.size
    f = Image.new("RGB", (2 * w, h + 40), "white"); f.paste(a, (0, 40)); f.paste(b, (w, 40))
    f = f.resize((w, (h + 40) // 2)); d = ImageDraw.Draw(f)
    d.text((10, 4), f"PROBLEME   t = {2*k} s", fill=(198, 40, 40)); d.text((f.size[0] // 2 + 10, 4), f"SOLUTION   t = {2*k} s", fill=(27, 138, 58))
    frames.append(f)
frames += [frames[-1]] * 4
frames[0].save(f"{OUT}/P03_chauffe.gif", save_all=True, append_images=frames[1:], duration=350, loop=0)
print("figures OK")
