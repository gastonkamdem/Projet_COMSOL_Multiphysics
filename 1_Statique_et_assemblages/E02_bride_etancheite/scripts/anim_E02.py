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
W, H = 1240, 860
jet = matplotlib.colormaps["jet"]

def panel(cas, lv):
    im = Image.open(f"{src}/{'J_1' if cas == 1 else 'JO_1'}_{lv:02d}.png").convert("RGB").crop((240, 160, 770, 735))
    return im.resize((560, int(560 * im.height / im.width)))

def gauge(d, x, y, w, q, ok):
    """Jauge horizontale : contrainte moyenne du joint Q comparée à Q_S,min."""
    qmax = 40.0
    d.rectangle((x, y, x + w, y + 22), fill="#eeeeee")
    d.rectangle((x, y, x + w * min(q, qmax) / qmax, y + 22), fill="#257de0" if q >= 1.1 * QS else ("#d68910" if ok else "#c0392b"))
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
    d.text((24, 52), "Couleur : contrainte de compression du joint (MPa). Noir : joint trop peu serré, non étanche (σ < 15 MPa)",
           font=f14, fill="#444")
    d.text((W / 2 - 150, 82), f"Pression intérieure : {p:2d} bar", font=f26, fill="#c0392b" if p >= 16 else "#111")
    for k, (cas, titre, sous) in enumerate(((1, "PROBLÈME : bride plate, joint Ø115 × Ø162",
                                             "vis 8.8, 100 N·m à sec : 21,4 kN par vis"),
                                            (2, "SOLUTION : collerette, joint Ø115 × Ø140",
                                             "douilles d'allongement, 52 N·m lubrifié : 21,4 kN"))):
        x0 = 30 + k * 600
        d.text((x0, 128), titre, font=f18, fill="#c0392b" if cas == 1 else "#1e8449")
        d.text((x0, 152), sous, font=f14, fill="#555")
        img.paste(panel(cas, lv), (x0, 175))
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
    # barre de couleur
    bx, by, bh = 1190, 260, 300
    for j in range(int(bh * 35 / 50)):
        c = jet(1 - j / bh)
        d.line((bx, by + j, bx + 18, by + j), fill=tuple(int(255 * v) for v in c[:3]))
    for v in (15, 20, 30, 40, 50):
        yy = by + bh - bh * v / 50
        d.text((bx - 30, yy - 8), f"{v}", font=f13, fill="#2b2b2b")
    d.text((bx - 30, by - 26), "MPa", font=f13, fill="#2b2b2b")
    d.rectangle((bx, by + bh - 80, bx + 18, by + bh), fill="black")
    d.text((bx - 34, by + bh + 6), "< 15", font=f13, fill="#2b2b2b")
    frames.append(img)
    durs.append(2200 if lv in (5, 11) else 650)

frames[0].save(out + ".gif", save_all=True, append_images=frames[1:], duration=durs, loop=0)
frames[4].save(out + "_16bar.png")
