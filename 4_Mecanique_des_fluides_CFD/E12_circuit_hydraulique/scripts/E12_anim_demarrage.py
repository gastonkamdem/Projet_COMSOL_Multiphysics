"""E12 : animation du démarrage de la pompe (calcul COMSOL instationnaire), problème à gauche, solution à droite.
Usage : python E12_anim_demarrage.py dossier_images E12_demarrage.csv sortie
Images COMSOL : P01..P61.png (problème) et S01..S61.png (solution), une toutes les 5 ms de 0 à 0,3 s,
plan de symétrie coloré par la vitesse (0 à 15 m/s) et particules d'huile lâchées en continu à l'entrée.
Les images COMSOL sont vues depuis l'arrière du plan de symétrie : on les retourne (miroir exact du demi-tube)
pour que l'huile entre à gauche comme sur les autres figures."""
import sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from PIL import Image, ImageDraw, ImageFont, ImageOps

src, csv, out = sys.argv[1:4]
d = np.genfromtxt(csv, delimiter=",", names=True)
t, pP, pS = d["t_s"], d["p_entree_probleme_bar"], d["p_entree_solution_bar"]
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
f24, f17, f14, f13 = (ImageFont.truetype(FB, 24), ImageFont.truetype(FB, 17), ImageFont.truetype(FR, 14),
                      ImageFont.truetype(FB, 13))
ROUGE, VERT = "#c0392b", "#1e8449"
W, H, PW, PH = 1300, 1010, 620, 517

# 1. Courbe de pression à l'entrée, dessinée une fois (le curseur temps est ajouté à chaque image)
fig, ax = plt.subplots(figsize=(12.4, 2.6), dpi=100)
ax.plot(t * 1e3, pP, color=ROUGE, lw=2.2, label="Problème : Ø16, coude vif")
ax.plot(t * 1e3, pS, color=VERT, lw=2.2, label="Solution : Ø25, coude R = 2D")
ax.axvspan(0, 50, color="#eeeeee"); ax.text(25, 2.35, "ouverture\nde la vanne", ha="center", va="top", fontsize=9)
ax.set_xlim(0, 300); ax.set_ylim(0, 2.7); ax.grid(axis="y", color="#e6e6e6")
ax.set_xlabel("temps (ms)"); ax.set_ylabel("pression à l'entrée (bar)")
ax.spines[["top", "right"]].set_visible(False); ax.legend(loc="upper right", frameon=False)
fig.tight_layout(); fig.canvas.draw()
courbe = Image.frombuffer("RGBA", fig.canvas.get_width_height(), fig.canvas.buffer_rgba()).convert("RGB")
x0px, x1px = [ax.transData.transform((v, 0))[0] for v in (0, 300)]
plt.close(fig)
jet = matplotlib.colormaps["jet"]


def etiquette(dr, p, t_, txt, col):
    bb = dr.multiline_textbbox(t_, txt, font=f13, spacing=2)
    dr.line((min(max(p[0], bb[0]), bb[2]), min(max(p[1], bb[1]), bb[3]), *p), fill=col, width=2)
    dr.rounded_rectangle((bb[0] - 5, bb[1] - 4, bb[2] + 5, bb[3] + 4), 5, fill="white", outline=col, width=2)
    dr.multiline_text(t_, txt, font=f13, fill=col, spacing=2)


frames = []
for k in range(len(t)):
    img = Image.new("RGB", (W, H), "white"); dr = ImageDraw.Draw(img)
    dr.text((20, 12), "E12 : démarrage de la pompe, huile ISO VG 46 à 60 °C, 100 L/min (calcul instationnaire)", font=f24, fill="#111")
    dr.text((20, 46), "Couleur : vitesse de l'huile dans le plan de symétrie du tube. Points noirs : particules d'huile lâchées "
            "en continu à l'entrée.", font=f14, fill="#444")
    ouv = 100 * min(1.0, t[k] / 0.05)
    dr.text((20, 72), f"t = {1e3 * t[k]:5.0f} ms    débit : {100 * d['U_probleme_m_s'][k] / 8.289:3.0f} % du nominal",
            font=f17, fill="#111")
    for j, (lettre, titre, sous, col, p) in enumerate((
            ("P", "PROBLÈME : Ø16 mm, coude percé à angle vif", "vitesse établie 8,3 m/s", ROUGE, pP[k]),
            ("S", "SOLUTION : Ø25 mm, coude cintré R = 2D", "vitesse établie 3,4 m/s", VERT, pS[k]))):
        x = 20 + j * (PW + 30)
        dr.text((x, 104), titre, font=f17, fill=col); dr.text((x, 126), sous, font=f14, fill="#555")
        im = ImageOps.mirror(Image.open(f"{src}/{lettre}{k + 1:02d}.png").convert("RGB")).resize((PW, PH))
        img.paste(im, (x, 150))
        dr.rounded_rectangle((x + 230, 160, x + 480, 200), 8, fill="white", outline=col, width=2)
        dr.text((x + 240, 170), f"pression d'entrée : {p:4.2f} bar", font=f13, fill=col)
        dr.line((x + 40, 685, x + 200, 685), fill="#333", width=3); dr.polygon([(x + 200, 679), (x + 214, 685), (x + 200, 691)], fill="#333")
        dr.text((x + 40, 694), "huile entrante", font=f13, fill="#333")
        if t[k] >= 0.06:
            if lettre == "P":
                etiquette(dr, (x + 523, 560), (x + 230, 300), "décollement : zone morte (bleue)\nque l'huile contourne", ROUGE)
                etiquette(dr, (x + 555, 575), (x + 230, 400), "jet plaqué contre la paroi\nextérieure (rouge)", ROUGE)
            else:
                etiquette(dr, (x + 500, 560), (x + 120, 330), "écoulement guidé : les particules\nsuivent le coude sans décollement", VERT)
    # barre de couleur de la vitesse
    bx, by, bh = 1268, 230, 300
    for i in range(bh):
        dr.line((bx, by + i, bx + 16, by + i), fill=tuple(int(255 * v) for v in jet(1 - i / bh)[:3]))
    for v in (0, 5, 10, 15):
        dr.text((bx - 26, by + bh - bh * v / 15 - 8), f"{v}", font=f13, fill="#333")
    dr.text((bx - 34, by - 24), "m/s", font=f13, fill="#333")
    c = courbe.copy(); cd = ImageDraw.Draw(c)
    xc = x0px + (x1px - x0px) * t[k] / 0.3
    cd.line((xc, 10, xc, c.height - 40), fill="#111", width=2)
    img.paste(c, (20, 700 + 40))
    frames.append(img)

durs = [120] * len(frames); durs[-1] = 1800
frames[0].save(out + ".gif", save_all=True, append_images=frames[1:], duration=durs, loop=0)
frames[6].save(out + "_pic.png"); frames[-1].save(out + "_etabli.png")
