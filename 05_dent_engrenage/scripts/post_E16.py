"""E16 : graphes, images légendées et animation de la dent d'engrenage."""
import sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from PIL import Image, ImageDraw, ImageFont

U, G, out = sys.argv[1:4]           # résultats COMSOL, profils, sortie
d = np.genfromtxt(f"{U}/E16_contrainte_pied.csv", delimiter=",", names=True, dtype=None, encoding=None)
K = 1.25 * 1.10 * 1.20               # K_A K_v K_Fbeta
SADM = 1000 / (1.5 * K)              # admissible sans grenaillage (S_F = 1,5)
SADM_G = 1200 / (1.5 * K)            # admissible avec grenaillage
COL = {"A": "#257de0", "B": "#f47230", "C": "#00b894"}
LAB = {"A": "A : outil à petit rayon de tête (0,1 m), x = 0",
       "B": "B : rayon de tête 0,38 m, x = 0",
       "C": "C : rayon 0,38 m et déport x = + 0,3"}
TXT = "#2b2b2b"
plt.rcParams.update({"font.size": 11, "axes.spines.top": False, "axes.spines.right": False,
                     "axes.edgecolor": "#bbbbbb", "text.color": TXT, "axes.labelcolor": TXT})

# 1. contrainte en pied le long de l'engrènement
fig, ax = plt.subplots(figsize=(9.5, 5.4), dpi=130)
ax.grid(axis="y", color="#e6e6e6", lw=0.8)
for v in "ABC":
    s = d[d["variant"] == v][:-1]
    ax.plot(s["r0_mm"], s["sroot_MPa"], "-o", color=COL[v], lw=2, ms=5, mec="white", mew=1.2, label=LAB[v])
    hp = s[s["share"] == 1][-1]
    ax.annotate(f"{hp['sroot_MPa']:.0f} MPa", (hp["r0_mm"], hp["sroot_MPa"]), (6, 6),
                textcoords="offset points", fontsize=10, color=TXT)
ax.axhline(SADM, color="#8a8a8a", ls="--", lw=1.4)
ax.text(33.45, SADM - 22, f"admissible, acier non grenaillé : {SADM:.0f} MPa", ha="right", fontsize=10)
ax.axhline(SADM_G, color="#8a8a8a", ls=":", lw=1.4)
ax.text(33.45, SADM_G + 8, f"admissible, pied grenaillé : {SADM_G:.0f} MPa", ha="right", fontsize=10)
ax.axvspan(29.387, 30.457, color="#f1f1f1", zorder=0)
ax.text(29.92, 120, "une seule dent\nen prise (A, B)", ha="center", fontsize=9.5)
ax.text(28.9, 120, "deux dents\nen prise", ha="center", fontsize=9.5)
ax.text(31.9, 120, "deux dents\nen prise", ha="center", fontsize=9.5)
ax.set_xlim(28.2, 33.5); ax.set_ylim(100, 640)
ax.set_xlabel("Rayon du point de contact sur le pignon (mm) : du pied vers la tête")
ax.set_ylabel("Contrainte maximale de traction en pied (MPa)")
ax.set_title("Contrainte en pied de dent pendant un engrènement (couple 400 N·m)", loc="left")
ax.legend(loc="upper left", frameon=False, fontsize=10)
fig.tight_layout(); fig.savefig(f"{out}/E16_contrainte_engrenement.png"); plt.close(fig)

# 2. profils des trois dentures
fig, ax = plt.subplots(figsize=(7, 6.2), dpi=130)
for v in "ABC":
    a = np.loadtxt(f"{G}/{v}.txt"); a = np.vstack([a, a[:1]])
    ax.plot(a[:, 0], a[:, 1], color=COL[v], lw=1.6, label=LAB[v])
ax.set_aspect("equal"); ax.set_xlim(-1, 7.5); ax.set_ylim(24.5, 31.5)
ax.annotate("raccordement à petit rayon (A)", (3.1, 26.15), (3.6, 25.0), fontsize=10,
            arrowprops=dict(arrowstyle="-", lw=0.8))
ax.annotate("pied plus épais (C)", (2.95, 28.0), (3.9, 29.2), fontsize=10,
            arrowprops=dict(arrowstyle="-", lw=0.8))
ax.set_xlabel("x (mm)"); ax.set_ylabel("y (mm)")
ax.set_title("Profil du pied de dent selon l'outil de taillage", loc="left")
ax.legend(loc="upper right", frameon=False, fontsize=9)
fig.tight_layout(); fig.savefig(f"{out}/E16_profils.png"); plt.close(fig)

# 3. zooms sur le pied de dent (A et C) avec barre de couleur
def zoom(path):
    return Image.open(path).convert("RGB").crop((1450, 300, 2350, 1200))
fig = plt.figure(figsize=(12, 5.6), dpi=130)
for k, (v, tit) in enumerate((("A", "A : denture d'origine"), ("C", "C : denture corrigée"))):
    ax = fig.add_axes([0.02 + k * 0.45, 0.04, 0.43, 0.84]); ax.imshow(zoom(f"{U}/E16_zoom_{v}_raw.png")); ax.axis("off")
    s = d[(d["variant"] == v) & (d["share"] == 1)][-1]["sroot_MPa"]
    ax.set_title(f"{tit} : {s:.0f} MPa en pied", fontsize=13, loc="left")
    ax.text(700, 80, "effort de la\nroue menée", fontsize=11, ha="center")
cax = fig.add_axes([0.93, 0.12, 0.018, 0.7])
cb = fig.colorbar(matplotlib.cm.ScalarMappable(matplotlib.colors.Normalize(0, 600), matplotlib.colormaps["jet"]), cax=cax)
cb.set_label("1re contrainte principale (MPa)")
fig.savefig(f"{out}/E16_zoom_pied_A_C.png"); plt.close(fig)

# 4. maillage
im = Image.open(f"{U}/E16_maillage_zoom_raw.png").convert("RGB").crop((1450, 300, 2350, 1200))
fig = plt.figure(figsize=(6, 6), dpi=130); ax = fig.add_axes([0, 0, 1, 0.92]); ax.imshow(im); ax.axis("off")
ax.set_title("Maillage du pied de dent : triangles de 0,04 mm en surface", fontsize=12, loc="left")
fig.savefig(f"{out}/E16_maillage.png"); plt.close(fig)

# 5. animation A / C
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"; FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
f24, f17, f15, f13 = (ImageFont.truetype(FB, 24), ImageFont.truetype(FB, 17), ImageFont.truetype(FR, 15),
                      ImageFont.truetype(FR, 13))
jet = matplotlib.colormaps["jet"]
frames, durs = [], []
sA = d[d["variant"] == "A"]; sC = d[d["variant"] == "C"]
for i in range(17):
    img = Image.new("RGB", (1240, 600), "white"); dr = ImageDraw.Draw(img)
    dr.text((24, 14), "E16 : pignon z = 20, module 3, couple 400 N·m : la charge parcourt le flanc", font=f24, fill="#111")
    dr.text((24, 48), "Couleur : 1re contrainte principale (traction) de 0 à 600 MPa. Flèche : effort de la dent de la roue.",
            font=f13, fill="#444")
    single = sA["share"][i] == 1
    dr.text((24, 74), "Une seule dent en prise : toute la charge sur la dent" if single else
            "Deux dents en prise : la charge est partagée", font=f17, fill="#c0392b" if single else "#111")
    for k, (s, v, tit) in enumerate(((sA, "A", "A : denture d'origine (outil à petit rayon)"),
                                     (sC, "C", "C : denture corrigée + pied grenaillé"))):
        x0 = 20 + k * 610
        fr = Image.open(f"{U}/frames/G_{v}_{i + 1:02d}.png").convert("RGB").crop((60, 10, 1140, 600))
        fr = fr.resize((590, int(590 * fr.height / fr.width)))
        img.paste(fr, (x0, 140))
        dr.text((x0, 108), tit, font=f15, fill="#111")
        sv = s["sroot_MPa"][i]; sfe = 1000 if v == "A" else 1200
        sf = sfe / (K * sv); ok = sf >= 1.5
        y = 520; w = 560; smax = 3.0
        dr.text((x0, y - 26), f"Contrainte en pied : {sv:4.0f} MPa    sécurité en fatigue : S_F = {sf:4.2f}", font=f15, fill="#111")
        dr.rectangle((x0, y, x0 + w, y + 20), fill="#eeeeee")
        dr.rectangle((x0, y, x0 + w * min(sf, smax) / smax, y + 20), fill="#257de0" if ok else "#c0392b")
        for sx, lab in ((1.0, "rupture"), (1.5, "mini 1,5")):
            xa = x0 + w * sx / smax
            dr.line((xa, y - 6, xa, y + 26), fill="#111", width=2)
            dr.text((xa - 25, y + 28), lab, font=f13, fill="#111")
    bx, by, bh = 1205, 170, 260
    for j in range(bh):
        c = jet(1 - j / bh); dr.line((bx, by + j, bx + 16, by + j), fill=tuple(int(255 * t) for t in c[:3]))
    for val in (0, 200, 400, 600):
        dr.text((bx - 32, by + bh - bh * val / 600 - 7), f"{val}", font=f13, fill="#111")
    frames.append(img); durs.append(1600 if i in (9,) else 450)
frames[0].save(f"{out}/E16_engrenement.gif", save_all=True, append_images=frames[1:], duration=durs, loop=0)
frames[9].save(f"{out}/E16_engrenement_HPSTC.png")
print("ok")
