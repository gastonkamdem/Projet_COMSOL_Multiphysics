"""P03 : figures du fer à repasser à partir des images exportées par COMSOL.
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

# Résultats COMSOL (régime de repassage régulé, consigne 200 °C)
R = dict(Tmax=(285.3, 218.7), Tmin=(107.6, 158.9), Tmoy=(220.9, 195.1), bande=(25.4, 79.0), roussi=(51.1, 0.0),
         P=(1312, 1143), tcut=(36.3, 42.2), Tcut=(323, 229), masse=(338, 495))
t = np.arange(0, 82, 2)
Ts = {"pb": [20.0,20.7,24.5,30.7,38.7,47.9,57.7,68.2,79.1,90.3,101.7,113.3,125.0,137.0,149.0,161.1,173.4,185.8,197.9,210.1,222.2,234.4,246.5,258.6,270.7,282.7,294.5,306.2,317.8,329.4,340.9,352.4,363.8,374.9,385.8,396.6,407.3,417.9,428.3,438.6,448.8],
      "sol": [20.0,21.3,26.6,34.4,43.1,52.3,61.7,71.1,80.6,90.1,99.5,108.9,118.3,127.7,136.8,146.0,155.2,164.4,173.3,182.0,190.6,199.3,208.0,216.7,225.4,234.0,242.7,251.1,259.3,267.4,275.6,283.7,291.9,300.1,308.2,316.4,324.2,331.8,339.4,347.1,354.7]}
Tmx = {"pb": [20.0,44.5,66.8,86.3,104.4,122.1,139.3,156.1,172.4,188.4,204.1,219.6,234.8,249.7,264.4,278.8,292.9,306.7,320.4,333.9,347.2,360.3,373.2,385.8,398.2,410.5,422.7,434.6,446.4,458.0,469.4,480.6,491.6,502.6,513.3,523.9,534.4,544.7,554.8,564.8,574.6],
       "sol": [20.0,34.1,47.9,59.6,70.4,80.5,90.5,100.2,109.9,119.4,128.8,138.1,147.4,156.8,165.9,175.1,184.3,193.5,202.5,211.1,219.8,228.5,237.1,245.8,254.5,263.2,271.9,280.4,288.6,296.8,305.0,313.2,321.4,329.6,337.8,346.0,353.9,361.5,369.2,376.9,384.6]}
Tmn = {"pb": [20.0,20.0,20.0,20.2,20.8,21.8,23.3,25.2,27.7,30.5,33.7,37.4,41.5,45.9,50.8,56.1,61.8,67.9,74.1,80.7,87.5,94.5,101.9,109.6,117.5,125.5,133.5,141.7,150.1,158.6,167.3,176.2,185.3,194.1,202.9,211.8,220.7,229.7,238.7,247.8,256.8],
       "sol": [20.0,20.1,21.2,24.1,27.9,33.0,38.4,44.3,50.6,57.1,64.2,71.4,78.5,85.6,93.0,100.5,108.0,115.4,123.0,130.6,138.1,145.7,153.3,160.9,168.5,176.1,183.7,191.2,198.6,206.0,213.5,220.9,228.4,235.8,243.2,250.7,257.9,265.0,272.2,279.3,286.4]}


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

# ---------- 2. Problème / solution : face de repassage ----------
fig = plt.figure(figsize=(15, 5.8))
gs = fig.add_gridspec(1, 3, width_ratios=[1, 1, 0.04])
for j, (suf, title, col) in enumerate([("pb", "PROBLÈME", RED), ("sol", "SOLUTION", GREEN)]):
    a = fig.add_subplot(gs[0, j]); a.imshow(load(f"raw_face_{suf}.png", CF, flip=True)); a.axis("off")
    a.set_title(f"{title} — {R['Tmin'][j]:.0f} à {R['Tmax'][j]:.0f} °C".replace(".", ","), fontsize=15, weight="bold", color=col)
    if suf == "pb":
        label(a, "285 °C : le tissu roussit\n(51 % de la surface > 230 °C)", (330, 75), (250, 15), RED)
        label(a, "Pointe : 108 °C\nne repasse pas", (660, 210), (610, 380), BLUE)
    else:
        label(a, "Maxi 219 °C, aucune zone > 230 °C", (530, 160), (330, 15), GREEN)
        label(a, "79 % de la semelle entre 180 et 220 °C", (380, 210), (330, 390), GREEN)
cb = fig.colorbar(plt.cm.ScalarMappable(Normalize(100, 300), rainbow), cax=fig.add_subplot(gs[0, 2]))
cb.set_label("Température de la face de repassage (°C)")
fig.suptitle("Face de repassage en régime établi, thermostat réglé sur coton (200 °C), tissu humide (h = 250 W/m²K)", fontsize=12)
fig.tight_layout(); fig.savefig(f"{OUT}/P03_probleme_solution.png", dpi=110); plt.close(fig)

# ---------- 3. Chauffe ----------
fig, ax = plt.subplots(figsize=(11, 5))
for suf, col, lab in [("pb", RED, "Problème"), ("sol", GREEN, "Solution")]:
    ax.plot(t, Tmx[suf], color=col, lw=2, label=f"{lab} : face, maxi")
    ax.plot(t, Tmn[suf], color=col, lw=2, ls="--", label=f"{lab} : face, mini")
    ax.plot(t, Ts[suf], color=col, lw=1, ls=":", label=f"{lab} : thermostat")
for j, (col, tc, Tc) in enumerate([(RED, 36.3, 323), (GREEN, 42.2, 229)]):
    ax.axvline(tc, color=col, lw=1, alpha=.6)
    ax.annotate(f"coupure à {tc:.0f} s\nface maxi {Tc} °C", (tc, Tc), xytext=(tc + 6, Tc + 40 - 70 * j), color=col,
                arrowprops=dict(arrowstyle="->", color=col))
ax.axhspan(230, 600, color=RED, alpha=.06); ax.text(2, 560, "zone de roussissement (> 230 °C)", color=RED)
ax.set_xlim(0, 80); ax.set_ylim(0, 600); ax.set_xlabel("Temps depuis la mise sous tension (s)"); ax.set_ylabel("Température (°C)")
ax.legend(fontsize=8, ncol=2, loc="lower right"); ax.spines[["top", "right"]].set_visible(False)
ax.set_title("Chauffe sur le repose-fer, pleine puissance jusqu'à la première coupure du thermostat")
fig.tight_layout(); fig.savefig(f"{OUT}/P03_chauffe.png", dpi=110); plt.close(fig)

# ---------- 4. Bilan ----------
fig, axs = plt.subplots(1, 3, figsize=(15, 4.3))
x = np.arange(3)
axs[0].bar(x - .2, [R["Tmax"][0], R["Tmoy"][0], R["Tmin"][0]], .4, color=RED, label="Problème")
axs[0].bar(x + .2, [R["Tmax"][1], R["Tmoy"][1], R["Tmin"][1]], .4, color=GREEN, label="Solution")
axs[0].axhspan(180, 220, color="#1b8a3a", alpha=.12); axs[0].axhline(230, color=RED, ls="--", lw=1)
axs[0].set_xticks(x, ["Maxi", "Moyenne", "Mini"]); axs[0].set_ylabel("°C"); axs[0].legend(loc="upper right"); axs[0].set_title("Face de repassage (bande verte : 180-220 °C)")
axs[1].bar([0, 1], R["bande"], color=[RED, GREEN]); axs[1].set_xticks([0, 1], ["Problème", "Solution"]); axs[1].set_ylabel("% de la surface"); axs[1].set_title("Surface utile (180 à 220 °C)")
for i, v in enumerate(R["bande"]):
    axs[1].text(i, v + 1.5, f"{v:.0f} %", ha="center")
axs[2].bar([0, 1], R["P"], color=[RED, GREEN]); axs[2].set_xticks([0, 1], ["Problème", "Solution"]); axs[2].set_ylabel("W"); axs[2].set_title("Puissance moyenne consommée")
for i, v in enumerate(R["P"]):
    axs[2].text(i, v + 20, f"{v} W", ha="center")
for a in axs:
    a.spines[["top", "right"]].set_visible(False)
fig.tight_layout(); fig.savefig(f"{OUT}/P03_bilan.png", dpi=110); plt.close(fig)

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
