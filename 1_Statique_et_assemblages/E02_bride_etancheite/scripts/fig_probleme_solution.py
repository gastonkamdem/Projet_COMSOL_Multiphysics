"""E02 : figure problème / solution dans les mêmes conditions (16 bar).
Usage : python fig_probleme_solution.py dossier_resultats sortie.png"""
import sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from PIL import Image

U, out = sys.argv[1], sys.argv[2]
JA = Image.open(f"{U}/frames/J_1_05.png").convert("RGB").crop((240, 160, 770, 735))
JO = Image.open(f"{U}/frames/JO_1_05.png").convert("RGB").crop((240, 160, 770, 735))
crop = (250, 560, 1500, 1500)
SA = Image.open(f"{U}/E02_coupe_A_reel_raw.png").convert("RGB").crop(crop)
SO = Image.open(f"{U}/E02_coupe_O_reel_raw.png").convert("RGB").crop(crop)
fig = plt.figure(figsize=(17, 16), dpi=100)
box = dict(boxstyle="round,pad=0.25", fc="white", ec="none", alpha=0.9)
LA = [("Tube", (790, 800), (450, 760)), ("Bride plate", (900, 1380), (450, 1200)), ("Joint large", (900, 1458), (450, 1440)),
      ("Écrou", (1100, 1260), (1300, 1120)), ("Vis M16 (tige)", (1055, 1420), (1300, 1400))]
LO = [("Tube", (790, 800), (450, 760)), ("Collerette", (850, 1240), (450, 1080)), ("Bride", (900, 1380), (450, 1250)),
      ("Joint étroit Ø140 × Ø162", (960, 1460), (450, 1440)), ("Écrou (identique)", (1100, 1260), (1300, 1120)),
      ("Vis M16 (identique)", (1080, 1420), (1300, 1400))]
JL = {0: [("Tube DN100", (265, 90), (40, 40)), ("Bride plate", (480, 420), (430, 530)), ("Écrous des 8 vis M16", (155, 270), (10, 200)),
          ("Joint Ø115 × Ø162", (415, 385), (380, 200)), ("Noir : joint trop peu serré", (300, 480), (20, 560))],
      1: [("Tube DN100", (265, 90), (40, 40)), ("Bride à collerette", (480, 420), (380, 530)), ("Écrous des 8 vis M16", (155, 270), (10, 200)),
          ("Joint Ø140 × Ø162", (432, 385), (380, 200))]}
fig.text(0.02, 0.988, "Mêmes conditions : 16 bar, même précharge 21,4 kN par vis, mêmes vis M16 8.8, mêmes écrous, même tube, même perçage",
         fontsize=15, va="top")
cols = [("PROBLÈME : bride plate, joint large\nvis 8.8, 100 N·m sur filetage sec", "#c0392b", JA, SA,
         "Joint : 15,2 MPa en moyenne ; bord intérieur noir\n(sous 15 MPa) : l'eau entre, FUITE dès 18 bar",
         "Tube : 216 MPa au raccordement (86 % de Re).\nVis : 287 MPa en fibre extrême (45 % de Re)."),
        ("SOLUTION : collerette, joint étroit déplacé vers les vis\nmêmes vis et écrous, 52 N·m sur filetage lubrifié", "#1e8449", JO, SO,
         "Joint : 30,7 MPa en moyenne (mini 25 MPa), aucune zone noire :\nÉTANCHE au-delà de 40 bar",
         "Tube et collerette : 118 MPa (47 % de Re), soit − 45 %.\nVis : 257 MPa en fibre extrême (40 % de Re), soit − 10 %.")]
for k, (t, c, J, S, cap1, cap2) in enumerate(cols):
    x0 = 0.02 + k * 0.46
    fig.text(x0, 0.945, t, fontsize=17, color=c, fontweight="bold", va="top")
    ax = fig.add_axes([x0, 0.54, 0.40, 0.33]); ax.imshow(J); ax.axis("off")
    for txt, p, t2 in JL[k]:
        ax.annotate(txt, p, t2, fontsize=10, fontweight="bold", bbox=box, va="center", arrowprops=dict(arrowstyle="-", lw=1),
                    annotation_clip=False)
    ax.set_title("① Étanchéité : serrage du joint, vu de dessous", fontsize=13, loc="left")
    fig.text(x0, 0.53, cap1, fontsize=13, color=c, va="top", fontweight="bold")
    fig.text(x0, 0.455, "② Résistance : contrainte dans l'acier, coupe à l'échelle réelle", fontsize=13, va="top")
    fig.text(x0, 0.43, cap2, fontsize=12.5, color=c, va="top", fontweight="bold")
    ax = fig.add_axes([x0, 0.01, 0.44, 0.36]); ax.imshow(S); ax.axis("off")
    for txt, (px, py), (tx, ty) in (LA if k == 0 else LO):
        ax.annotate(txt, (px - crop[0], py - crop[1]), (tx - crop[0], ty - crop[1]), fontsize=10, fontweight="bold",
                    bbox=box, va="center", arrowprops=dict(arrowstyle="-", lw=1))
cax = fig.add_axes([0.93, 0.59, 0.012, 0.24])
cb = fig.colorbar(matplotlib.cm.ScalarMappable(matplotlib.colors.Normalize(15, 50), matplotlib.colormaps["jet"]), cax=cax)
cb.set_label("serrage du joint (MPa) ; noir : < 15 MPa")
cax = fig.add_axes([0.93, 0.06, 0.012, 0.24])
cb = fig.colorbar(matplotlib.cm.ScalarMappable(matplotlib.colors.Normalize(0, 400), matplotlib.colormaps["jet"]), cax=cax)
cb.set_label("von Mises (MPa)")
fig.savefig(out)
