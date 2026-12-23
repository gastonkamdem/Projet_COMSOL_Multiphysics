"""E16 : animations commentées de la paire pignon/roue (modèle complet avec contact).
Usage : python anim_pair.py dossier_images csv_400Nm variante sortie"""
import sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, __import__("os").path.dirname(__file__))
from sens import sens_vue_ensemble, sens_zoom

img_dir, csv400, V, out = sys.argv[1:5]
K = 1.25 * 1.10 * 1.20
SFE = 1000.0                      # limite de fatigue en pied (MPa), acier cémenté non grenaillé
RA2 = {"A": 63.0, "C": 62.1}[V]
A_ENT = 90.1
TH0 = {"A": -21.0, "C": -18.0}[V]
FISS = {"A": (-2.75, 26.6), "C": (-3.0, 27.4)}[V]     # raccordement tendu, repère de la dent
TITLE = {"A": "Denture d'origine (A) : outil à petit rayon, sans déport",
         "C": "Denture optimisée (C) : rayon de pied adouci et déport + 0,3"}[V]
d = np.genfromtxt(csv400, delimiter=",", names=True)
TH, SIG, SH = d["angle_pignon_deg"], d["contrainte_pied_MPa"], d["part_de_charge"]

FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"; FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
f22, f17, f15, f13 = (ImageFont.truetype(FB, 22), ImageFont.truetype(FB, 17), ImageFont.truetype(FR, 15),
                      ImageFont.truetype(FR, 13))
jet = matplotlib.colormaps["jet"]

def mapping(a):
    nw = np.where(a.min(2) < 240)
    x0, x1, y0 = nw[1].min(), nw[1].max(), nw[0].min()
    s = (x1 - x0) / (2 * RA2); cx = (x0 + x1) / 2
    return lambda X, Y: (cx + s * X, y0 + s * (A_ENT + RA2 - Y)), s

def rot(xr, yr, th):
    t = np.radians(th)
    return xr * np.cos(t) - yr * np.sin(t), xr * np.sin(t) + yr * np.cos(t)

def chart(i):
    fig, ax = plt.subplots(figsize=(6.1, 2.0), dpi=100)
    ax.plot(TH, SIG, "-o", color="#257de0", ms=4, lw=1.8)
    ax.plot([TH[i]], [SIG[i]], "o", ms=11, mfc="none", mec="#c0392b", mew=2.5)
    lim = SFE / (1.5 * K)
    ax.axhline(lim, color="#8a8a8a", ls="--", lw=1.2)
    ax.text(TH.max(), lim + 8, f"admissible {lim:.0f} MPa", ha="right", fontsize=8)
    ax.set_xlabel("rotation du pignon (°)", fontsize=8); ax.set_ylabel("MPa", fontsize=8)
    ax.set_title("Contrainte au pied de la dent étudiée pendant l'engrènement", fontsize=9, loc="left")
    ax.tick_params(labelsize=8); ax.spines[["top", "right"]].set_visible(False)
    ax.set_ylim(0, max(520, SIG.max() * 1.15)); fig.tight_layout()
    fig.canvas.draw(); im = Image.frombuffer("RGBA", fig.canvas.get_width_height(), fig.canvas.buffer_rgba()).convert("RGB")
    plt.close(fig); return im

frames, durs = [], []
for i, th in enumerate(TH):
    k = int(round((th - TH0) / 2.25))
    try:
        raw = Image.open(f"{img_dir}/{V}_{k:02d}.png").convert("RGB")
    except FileNotFoundError:
        continue
    a = np.asarray(raw); f, s = mapping(a)
    W, H = 1280, 760
    img = Image.new("RGB", (W, H), "white"); dr = ImageDraw.Draw(img)
    dr.text((20, 12), "E16 : pignon de 20 dents entraîné par le moteur (400 N·m), roue de 40 dents", font=f22, fill="#111")
    dr.text((20, 44), TITLE, font=f17, fill="#c0392b" if V == "A" else "#1e8449")
    # vue d'ensemble
    full = raw.resize((int(raw.width * 0.16), int(raw.height * 0.16)))
    img.paste(full, (20, 80))
    cxp, cyp = f(*rot(0, 29, th)); cxp, cyp = 20 + cxp * 0.16, 80 + cyp * 0.16
    dr.ellipse((cxp - 22, cyp - 22, cxp + 22, cyp + 22), outline="#c0392b", width=3)
    dr.text((cxp + 26, cyp + 10), "dent étudiée", font=f15, fill="#c0392b")
    dr.text((20, 90), "roue menée\n(40 dents)", font=f15, fill="#111")
    dr.text((20, 80 + full.height - 60), "pignon moteur\n(20 dents)", font=f15, fill="#111")
    # sens de rotation : pignon moteur trigonométrique, roue menée horaire
    (px0, py0), (wx0, wy0) = f(0, 0), f(0, A_ENT)
    sens_vue_ensemble(dr, (20 + px0 * 0.16, 80 + py0 * 0.16), (20 + wx0 * 0.16, 80 + wy0 * 0.16),
                      43 * s * 0.16, 71 * s * 0.16, f15)
    # zoom sur la dent étudiée
    zx, zy = f(*rot(0, 29.0, th)); hw = 7.5 * s
    z = raw.crop((int(zx - hw), int(zy - hw), int(zx + hw), int(zy + hw))).resize((560, 560))
    X0, Y0 = 560, 80
    img.paste(z, (X0, Y0))
    dr.rectangle((X0, Y0, X0 + 560, Y0 + 560), outline="#444", width=1)
    px, py = f(*rot(*FISS, th)); qx = X0 + (px - (zx - hw)) / (2 * hw) * 560; qy = Y0 + (py - (zy - hw)) / (2 * hw) * 560
    bx0, by0 = X0 + 14, Y0 + 470
    dr.line((qx, qy, bx0 + 120, by0), fill="#111", width=3)
    dr.rounded_rectangle((bx0, by0, bx0 + 250, by0 + 52), 6, fill="white", outline="#111")
    dr.text((bx0 + 8, by0 + 6), "pied de dent tendu :\nla fissure démarre ici", font=f15, fill="#111")
    tx, ty = f(*rot(0, 31.0, th)); tx = X0 + (tx - (zx - hw)) / (2 * hw) * 560; ty = Y0 + (ty - (zy - hw)) / (2 * hw) * 560
    dr.rounded_rectangle((X0 + 330, Y0 + 470, X0 + 548, Y0 + 522), 6, fill="white", outline="#c0392b")
    dr.text((X0 + 338, Y0 + 476), "dent étudiée\n(pignon)", font=f15, fill="#c0392b")
    dr.line((tx, ty, X0 + 400, Y0 + 470), fill="#c0392b", width=3)
    dr.rounded_rectangle((X0 + 380, Y0 + 30, X0 + 548, Y0 + 58), 6, fill="white")
    dr.text((X0 + 388, Y0 + 34), "dents de la roue", font=f15, fill="#111")
    dr.text((X0 + 8, Y0 + 6), "zoom sur la dent étudiée", font=f15, fill="#111")
    sens_zoom(dr, X0 + 260, 646, f13, ImageFont.truetype(FB, 13))
    # étape de l'engrènement
    sh = SH[i]
    if sh < 0.05:
        msg, col = "La dent étudiée n'est pas encore en prise", "#555"
    elif sh > 0.85:
        msg, col = "UNE SEULE dent en prise : elle porte presque tout l'effort", "#c0392b"
    else:
        msg, col = f"Deux dents en prise : la dent étudiée porte {sh * 100:.0f} % de l'effort", "#111"
    dr.text((20, 652), msg, font=f17, fill=col)
    sf = SFE / (K * SIG[i]) if SIG[i] > 1 else np.inf
    dr.text((20, 682), f"Contrainte au pied : {SIG[i]:4.0f} MPa      Sécurité en fatigue S_F = "
            + ("> 5" if sf > 5 else f"{sf:4.2f}") + "  (minimum 1,5)", font=f15, fill="#111")
    img.paste(chart(i), (20, 540 - 190 + 0)) if False else None
    ch = chart(i); img.paste(ch, (W - ch.width - 10 - 0, H - ch.height - 0)) if False else None
    # barre de couleur
    bx, by, bh = 1150, 100, 400
    for j in range(bh):
        c = jet(1 - j / bh); dr.line((bx, by + j, bx + 18, by + j), fill=tuple(int(255 * t) for t in c[:3]))
    for val in (0, 100, 200, 300, 400, 500):
        dr.text((bx + 24, by + bh - bh * val / 500 - 7), f"{val}", font=f13, fill="#111")
    dr.text((bx - 10, by - 40), "traction\n(MPa)", font=f13, fill="#111")
    frames.append((img, ch)); durs.append(2500 if sh > 0.85 and SIG[i] == SIG.max() else 900)

# mise en page finale : graphe sous la vue d'ensemble
final = []
for img, ch in frames:
    canvas = Image.new("RGB", (1280, 920), "white")
    canvas.paste(img, (0, 0))
    canvas.paste(ch, (20, 712))
    final.append(canvas)
final[0].save(out + ".gif", save_all=True, append_images=final[1:], duration=durs, loop=0)
imax = int(np.argmax([SIG[i] for i in range(len(final))]))
final[imax].save(out + "_max.png")
print("frames", len(final))
