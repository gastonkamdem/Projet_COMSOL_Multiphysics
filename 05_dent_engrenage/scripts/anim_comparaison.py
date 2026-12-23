"""E16 : animation de comparaison côte à côte, denture d'origine (A) et denture optimisée (C).
Les positions des deux dentures sont mises en correspondance par leur avancement dans l'engrènement.
Usage : python anim_comparaison.py dossier_images dossier_csv sortie"""
import sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, __import__("os").path.dirname(__file__))
from sens import sens_zoom, ROUGE, BLEU

img_dir, csv_dir, out = sys.argv[1:4]
K = 1.25 * 1.10 * 1.20
LIM = 1000 / (1.5 * K)
CFG = {"A": dict(ra2=63.0, th0=-21.0, col="#c0392b", tit="AVANT : denture d'origine"),
       "C": dict(ra2=62.1, th0=-18.0, col="#1e8449", tit="APRÈS : denture optimisée")}
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"; FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
f24, f18, f15, f13 = (ImageFont.truetype(FB, 24), ImageFont.truetype(FB, 18), ImageFont.truetype(FR, 15),
                      ImageFont.truetype(FR, 13))
jet = matplotlib.colormaps["jet"]


def load(v):
    d = np.genfromtxt(f"{csv_dir}/E16_paire_{v}_400Nm.csv", delimiter=",", names=True)
    d = d[d["part_de_charge"] > 0.05]
    th = d["angle_pignon_deg"]
    return th, d["contrainte_pied_MPa"], d["part_de_charge"], (th - th.min()) / (th.max() - th.min())


D = {v: load(v) for v in "AC"}


def zoom(v, th):
    k = int(round((th - CFG[v]["th0"]) / 2.25))
    raw = Image.open(f"{img_dir}/{v}_{k:02d}.png").convert("RGB"); a = np.asarray(raw)
    nw = np.where(a.min(2) < 240); x0, x1, y0 = nw[1].min(), nw[1].max(), nw[0].min()
    ra2 = CFG[v]["ra2"]; s = (x1 - x0) / (2 * ra2); cx = (x0 + x1) / 2
    t = np.radians(th); X, Y = -29.0 * np.sin(t), 29.0 * np.cos(t)
    zx, zy = cx + s * X, y0 + s * (90.1 + ra2 - Y); hw = 7.5 * s
    return raw.crop((int(zx - hw), int(zy - hw), int(zx + hw), int(zy + hw))).resize((520, 520))


def chart(pA, pC):
    fig, ax = plt.subplots(figsize=(10.6, 2.3), dpi=100)
    for v, p, lab in (("A", pA, "avant"), ("C", pC, "après")):
        th, sg, sh, u = D[v]
        ax.plot(100 * u, sg, "-o", color=CFG[v]["col"], ms=4, lw=2, label=lab)
        ax.plot([100 * u[p]], [sg[p]], "o", ms=12, mfc="none", mec=CFG[v]["col"], mew=2.5)
    ax.axhline(LIM, color="#8a8a8a", ls="--", lw=1.2); ax.text(100, LIM + 10, f"admissible {LIM:.0f} MPa", ha="right", fontsize=9)
    ax.set_xlabel("avancement de la dent dans l'engrènement (%)", fontsize=9); ax.set_ylabel("MPa", fontsize=9)
    ax.set_title("Contrainte au pied de la dent étudiée", fontsize=10, loc="left")
    ax.set_ylim(0, 600); ax.tick_params(labelsize=8); ax.spines[["top", "right"]].set_visible(False)
    ax.legend(loc="upper left", fontsize=9, frameon=False); fig.tight_layout()
    fig.canvas.draw(); im = Image.frombuffer("RGBA", fig.canvas.get_width_height(), fig.canvas.buffer_rgba()).convert("RGB")
    plt.close(fig); return im


frames, durs = [], []
grid = np.linspace(0, 1, 14)
for g in grid:
    pA = int(np.argmin(np.abs(D["A"][3] - g))); pC = int(np.argmin(np.abs(D["C"][3] - g)))
    W, H = 1180, 1080
    DY = 110
    img = Image.new("RGB", (W, H), "white"); dr = ImageDraw.Draw(img)
    dr.text((20, 12), "E16 : comparaison avant / après optimisation de la denture", font=f24, fill="#111")
    dr.text((20, 48), "Zoom sur la dent étudiée au même moment de l'engrènement. Couleur : traction de 0 à 500 MPa.",
            font=f15, fill="#444")
    dr.rounded_rectangle((20, 76, 1160, 176), 8, fill="#f2f6fb", outline="#1f4e9c")
    dr.text((32, 82), "Toutes choses égales par ailleurs : seule la forme de la denture change", font=f18, fill="#1f4e9c")
    for j, l in enumerate(("Identique : couple 400 N·m, entraxe 90,1 mm, acier 18CrNiMo7-6, module 3, 20 et 40 dents, largeur 30 mm,",
                           "maillage 0,1 mm, mêmes conditions aux limites, même sens de rotation, dent comparée au même instant de son engrènement.",
                           "Modifié : rayon de tête de l'outil de taillage (0,3 → 1,14 mm) et déport (0 → + 0,3 pignon, − 0,3 roue).")):
        dr.text((32, 110 + 20 * j), l, font=f15, fill="#111")
    for k, (v, p) in enumerate((("A", pA), ("C", pC))):
        th, sg, sh, u = D[v]; x0 = 20 + k * 560
        dr.text((x0, 80 + DY), CFG[v]["tit"], font=f18, fill=CFG[v]["col"])
        img.paste(zoom(v, th[p]), (x0, 110 + DY))
        dr.rectangle((x0, 110 + DY, x0 + 520, 630 + DY), outline="#444")
        dr.rounded_rectangle((x0 + 8, 118 + DY, x0 + 250, 146 + DY), 5, fill="white")
        dr.text((x0 + 14, 121 + DY), "roue menée  ↻ sens horaire", font=f15, fill=BLEU)
        dr.rounded_rectangle((x0 + 8, 594 + DY, x0 + 330, 622 + DY), 5, fill="white")
        dr.text((x0 + 14, 597 + DY), "pignon moteur  ↺ sens trigonométrique", font=f15, fill=ROUGE)
        sf = 1000 / (K * sg[p])
        etat = "seule en prise" if sh[p] > 0.85 else f"porte {sh[p] * 100:.0f} % de l'effort"
        dr.text((x0, 640 + DY), f"Dent {etat}", font=f15, fill="#111")
        dr.text((x0, 664 + DY), f"Contrainte au pied : {sg[p]:4.0f} MPa   S_F = {sf:4.2f}"
                + ("  (insuffisant)" if sf < 1.5 else "  (conforme)"), font=f15, fill=CFG[v]["col"] if sf < 1.5 or v == "C" else "#111")
    bx, by, bh = 1135, 130 + DY, 380
    for j in range(bh):
        c = jet(1 - j / bh); dr.line((bx, by + j, bx + 16, by + j), fill=tuple(int(255 * t) for t in c[:3]))
    for val in (0, 250, 500):
        dr.text((bx - 8, by + bh - bh * val / 500 + 4 if val == 0 else by + bh - bh * val / 500 - 18), f"{val}", font=f13, fill="#111")
    img.paste(chart(pA, pC), (20, 700 + DY))
    frames.append(img)
    peak = sh[p] > 0.85
    durs.append(1800 if D["A"][2][pA] > 0.95 or D["C"][2][pC] > 0.95 else 800)
frames[0].save(out + ".gif", save_all=True, append_images=frames[1:], duration=durs, loop=0)
i = int(np.argmax([D["A"][1][int(np.argmin(np.abs(D["A"][3] - g)))] for g in grid]))
frames[i].save(out + "_pic.png")
print("ok", len(frames))
