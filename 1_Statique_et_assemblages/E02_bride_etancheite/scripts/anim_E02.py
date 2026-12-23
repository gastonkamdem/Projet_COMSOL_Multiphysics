"""Animation E02 : mise en pression, problème (bride plate, filetage sec) et solution optimisée.
Usage : python anim_E02.py dossier_images balayage_probleme.csv balayage_solution.csv sortie"""
import sys
import numpy as np
import matplotlib
from PIL import Image, ImageDraw, ImageFont

src, csvA, csvO, out = sys.argv[1:5]
QA = np.genfromtxt(csvA, delimiter=",", names=True)["Qg_MPa"][:11]
QO = np.genfromtxt(csvO, delimiter=",", names=True)["Qg_MPa"]
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
f26, f18, f16, f14, f13 = (ImageFont.truetype(FB, 26), ImageFont.truetype(FB, 18),
                           ImageFont.truetype(FR, 16), ImageFont.truetype(FR, 14), ImageFont.truetype(FR, 13))
QS = 15.0
f13b = ImageFont.truetype(FB, 13)
W, H = 1240, 860
from matplotlib.colors import LinearSegmentedColormap
TRAF = LinearSegmentedColormap.from_list("feu", ["#6e0a14", "#dc3c36", "#e69e38", "#e7d738", "#96c31e", "#28aa08", "#006e00"])

def panel(cas, lv):
    im = Image.open(f"{src}/{'TA' if cas == 1 else 'TO'}_{lv:02d}.png").convert("RGB").crop((240, 160, 770, 735))
    return im.resize((560, int(560 * im.height / im.width)))


# Étiquettes des pièces : (texte, point visé, coin haut-gauche du texte) en pixels de l'image recadrée (avant mise à l'échelle)
ETIQ = {1: [("TUBE DN100", (265, 90), (10, 20), "#555555"),
            ("écrou M16", (155, 270), (5, 175), "#555555"),
            ("bord intérieur ROUGE :\njoint desserré, l'eau passe", (145, 395), (5, 270), "#c0392b"),
            ("JOINT LARGE\nØ115 × Ø162", (100, 405), (5, 500), "#c0392b"),
            ("BRIDE PLATE", (470, 470), (380, 540), "#c0392b")],
        2: [("TUBE DN100", (265, 90), (10, 20), "#555555"),
            ("même écrou M16", (155, 270), (5, 175), "#555555"),
            ("tout VERT :\njoint serré partout", (440, 365), (350, 235), "#1e8449"),
            ("JOINT ÉTROIT Ø140 × Ø162\ncontre les vis", (100, 390), (5, 500), "#1e8449"),
            ("BRIDE À COLLERETTE", (470, 470), (330, 540), "#1e8449")]}

def etiquette(d, x0, y0, sc, txt, p, t, col):
    """Cadre blanc bordé de couleur + trait vers la pièce."""
    px, py = x0 + p[0] * sc, y0 + p[1] * sc
    tx, ty = x0 + t[0] * sc, y0 + t[1] * sc
    bb = d.multiline_textbbox((tx, ty), txt, font=f13b, spacing=2)
    box = (bb[0] - 5, bb[1] - 4, bb[2] + 5, bb[3] + 4)
    cx, cy = (box[0] + box[2]) / 2, (box[1] + box[3]) / 2
    ax = min(max(px, box[0]), box[2]); ay = min(max(py, box[1]), box[3])
    d.line((ax, ay, px, py), fill=col, width=2)
    d.ellipse((px - 4, py - 4, px + 4, py + 4), fill=col)
    d.rounded_rectangle(box, 5, fill="white", outline=col, width=2)
    d.multiline_text((tx, ty), txt, font=f13b, fill=col, spacing=2)

def gauge(d, x, y, w, q, ok):
    """Jauge horizontale : contrainte moyenne du joint Q comparée à Q_S,min."""
    qmax = 40.0
    d.rectangle((x, y, x + w, y + 22), fill="#eeeeee")
    d.rectangle((x, y, x + w * min(q, qmax) / qmax, y + 22), fill="#1e8449" if q >= 1.1 * QS else ("#d68910" if ok else "#c0392b"))
    xs = x + w * QS / qmax
    d.line((xs, y - 6, xs, y + 28), fill="#2b2b2b", width=2)
    d.text((xs - 52, y + 30), "Q_S,min = 15 MPa", font=f13, fill="#2b2b2b")
    d.text((x, y - 24), f"Contrainte moyenne du joint : Q = {q:4.1f} MPa", font=f16, fill="#2b2b2b")

frames, durs = [], []
for lv in range(1, 12):
    img = Image.new("RGB", (W, H), "white")
    d = ImageDraw.Draw(img)
    p = 4 * (lv - 1)
    d.text((24, 16), "E02 : bride DN100 PN16, 8 vis M16, joint fibre 2 mm (vue de dessous)", font=f26, fill="#111")
    d.text((24, 52), "Couleur : serrage du joint (MPa). Rouge : joint trop peu serré, l'eau passe (< 15 MPa). Vert : joint bien serré",
           font=f14, fill="#444")
    d.text((W / 2 - 150, 82), f"Pression intérieure : {p:2d} bar", font=f26, fill="#c0392b" if p >= 16 else "#111")
    for k, (cas, titre, sous) in enumerate(((1, "PROBLÈME : bride PLATE, joint LARGE",
                                             "joint Ø115 × Ø162 ; vis M16, 100 N·m à sec : 21,4 kN"),
                                            (2, "SOLUTION : bride À COLLERETTE, joint ÉTROIT",
                                             "joint Ø140 × Ø162 ; mêmes vis, 100 N·m à sec : 21,4 kN"))):
        x0 = 30 + k * 600
        d.text((x0, 128), titre, font=f18, fill="#c0392b" if cas == 1 else "#1e8449")
        d.text((x0, 152), sous, font=f14, fill="#555")
        img.paste(panel(cas, lv), (x0, 175))
        for txt, pp, tt, col in ETIQ[cas]:
            etiquette(d, x0, 175, 560 / 530, txt, pp, tt, col)
        q = (QA if cas == 1 else QO)[lv - 1]
        ok = q >= QS
        gauge(d, x0 + 10, 790, 520, q, ok)
        if not ok:
            verdict, col = "FUITE", "#c0392b"
        elif q < 1.1 * QS:
            verdict, col = "LIMITE", "#d68910"
        else:
            verdict, col = "ÉTANCHE", "#1e8449"
        d.rounded_rectangle((x0 + 400, 180, x0 + 545, 218), 8, fill=col)
        d.text((x0 + 412, 186), verdict, font=f18, fill="white")
    # barre de couleur (même table que COMSOL : rouge = fuite, vert = étanche, 5 à 35 MPa)
    bx, by, bh = 1190, 260, 300
    for j in range(bh):
        c = TRAF(1 - j / bh)
        d.line((bx, by + j, bx + 18, by + j), fill=tuple(int(255 * v) for v in c[:3]))
    for v in (5, 15, 25, 35):
        yy = by + bh - bh * (v - 5) / 30
        d.text((bx - 30, yy - 8), f"{v}", font=f13, fill="#2b2b2b")
    d.line((bx - 4, by + bh - bh * 10 / 30, bx + 22, by + bh - bh * 10 / 30), fill="black", width=2)
    d.text((bx - 30, by - 26), "MPa", font=f13, fill="#2b2b2b")
    frames.append(img)
    durs.append(2200 if lv in (5, 11) else 650)

frames[0].save(out + ".gif", save_all=True, append_images=frames[1:], duration=durs, loop=0)
frames[4].save(out + "_16bar.png")
