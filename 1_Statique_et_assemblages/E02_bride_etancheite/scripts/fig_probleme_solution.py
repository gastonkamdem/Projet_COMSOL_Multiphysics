"""E02 : figure problème / solution dans les mêmes conditions (16 bar, 100 N·m à sec, mêmes vis et écrous).
Usage : python fig_probleme_solution.py dossier_resultats sortie.png
Images COMSOL utilisées : frames/TA_05.png, frames/TO_05.png (joint vu de dessous, 16 bar),
E02_coupe_A_pct.png, E02_coupe_O_pct.png (coupe à l'échelle réelle, contrainte en % de Re)."""
import sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from PIL import Image

U, out = sys.argv[1], sys.argv[2]
# 1. Table de couleur du joint : la même que dans COMSOL (Traffic inversée, 5 à 35 MPa)
TRAF = LinearSegmentedColormap.from_list("feu", ["#6e0a14", "#dc3c36", "#e69e38", "#e7d738", "#96c31e", "#28aa08", "#006e00"])
ROUGE, VERT = "#c0392b", "#1e8449"

# 2. Images COMSOL
JA = Image.open(f"{U}/frames/TA_05.png").convert("RGB").crop((240, 160, 770, 735))
JO = Image.open(f"{U}/frames/TO_05.png").convert("RGB").crop((240, 160, 770, 735))
crop = (1500, 2000, 2500, 2960)                      # zone bride / joint / vis de la coupe
SA = Image.open(f"{U}/E02_coupe_A_pct.png").convert("RGB").crop(crop)
SO = Image.open(f"{U}/E02_coupe_O_pct.png").convert("RGB").crop(crop)

# 3. Annotations : (texte, point visé, position du texte, couleur du cadre) en pixels de l'image recadrée
J = {0: [("TUBE DN100", (265, 90), (20, 40), "#555"), ("BRIDE PLATE", (470, 430), (330, 545), ROUGE),
         ("JOINT LARGE\nØ115 × Ø162", (205, 390), (-10, 500), ROUGE),
         ("bord intérieur ROUGE :\njoint desserré, l'eau passe", (140, 385), (-10, 250), ROUGE),
         ("écrous des 8 vis M16", (155, 270), (330, 40), "#555")],
     1: [("TUBE DN100", (265, 90), (20, 40), "#555"), ("BRIDE À COLLERETTE", (470, 430), (290, 545), VERT),
         ("JOINT ÉTROIT\nØ140 × Ø162,\ncontre les vis", (100, 385), (-10, 500), VERT),
         ("tout VERT :\njoint serré partout", (430, 330), (330, 200), VERT),
         ("mêmes écrous, mêmes vis M16", (155, 270), (300, 40), "#555")]}
S = {0: [("TUBE : 86 % de Re\nau raccordement", (80, 540), (230, 300), ROUGE), ("BRIDE PLATE\n(20 mm)", (300, 770), (250, 470), ROUGE),
         ("JOINT LARGE", (330, 920), (180, 860), ROUGE), ("ÉCROU M16", (660, 520), (600, 360), "#555"),
         ("VIS M16 (même vis)", (660, 820), (700, 960), "#555"), ("appui de l'écrou\nsur le bord du trou", (545, 650), (800, 560), "#555")],
     1: [("TUBE : 47 % de Re", (80, 300), (230, 150), VERT), ("COLLERETTE\n+ congé R8", (215, 470), (380, 380), VERT),
         ("BRIDE (20 mm)", (300, 770), (250, 470), VERT), ("JOINT ÉTROIT", (420, 920), (180, 860), VERT),
         ("ÉCROU M16 (identique)", (660, 520), (600, 360), "#555"), ("VIS M16 (identique)", (660, 820), (700, 960), "#555"),
         ("appui de l'écrou :\nidentique (205 / 210 MPa)", (545, 650), (800, 560), "#555")]}


def annote(ax, liste):
    for txt, p, t, c in liste:
        ax.annotate(txt, p, t, fontsize=11.5, fontweight="bold", color=c, va="center", annotation_clip=False,
                    bbox=dict(boxstyle="round,pad=0.3", fc="white", ec=c, lw=1.5),
                    arrowprops=dict(arrowstyle="-|>", color=c, lw=1.6))


fig = plt.figure(figsize=(18, 17.5), dpi=100)
fig.text(0.02, 0.99, "Mêmes conditions : 16 bar ; mêmes vis M16 8.8 et mêmes écrous ; même couple 100 N·m à sec, "
         "donc même précharge 21,4 kN ; même tube, même perçage", fontsize=14.5, va="top")
cols = [("PROBLÈME : bride PLATE + joint LARGE", ROUGE, JA, SA,
         "Joint : 15,2 MPa en moyenne, bord intérieur sous 15 MPa :\nFUITE dès 18 bar",
         "Tube : 216 MPa au raccordement, 86 % de Re (rouge)\nVis : 287 MPa en fibre extrême"),
        ("SOLUTION : bride À COLLERETTE + joint ÉTROIT", VERT, JO, SO,
         "Joint : 30,7 MPa en moyenne, 25 MPa au minimum :\nÉTANCHE au-delà de 40 bar",
         "Tube : 118 MPa, 47 % de Re (bleu-vert) : − 45 %\nVis : 257 MPa en fibre extrême : − 10 %")]
for k, (t, c, Jm, Sm, cap1, cap2) in enumerate(cols):
    x0 = 0.03 + k * 0.46
    fig.text(x0, 0.955, t, fontsize=18, color=c, fontweight="bold", va="top")
    fig.text(x0, 0.925, "① Étanchéité : serrage du joint, vu de dessous", fontsize=13, va="top")
    ax = fig.add_axes([x0, 0.58, 0.40, 0.33]); ax.imshow(Jm); ax.axis("off"); annote(ax, J[k])
    fig.text(x0, 0.57, cap1, fontsize=13.5, color=c, va="top", fontweight="bold")
    fig.text(x0, 0.49, "② Résistance : contrainte de l'acier en % de sa limite élastique, coupe à l'échelle réelle",
             fontsize=13, va="top")
    fig.text(x0, 0.465, cap2, fontsize=13.5, color=c, va="top", fontweight="bold")
    ax = fig.add_axes([x0, 0.02, 0.40, 0.39]); ax.imshow(Sm); ax.axis("off"); annote(ax, S[k])
# 4. Barres de couleur, identiques aux échelles COMSOL
cax = fig.add_axes([0.94, 0.62, 0.012, 0.25])
cb = fig.colorbar(matplotlib.cm.ScalarMappable(matplotlib.colors.Normalize(5, 35), TRAF), cax=cax)
cb.ax.axhline(15, color="black", lw=2); cb.set_label("serrage du joint (MPa) ; seuil 15 MPa")
cax = fig.add_axes([0.94, 0.08, 0.012, 0.28])
cb = fig.colorbar(matplotlib.cm.ScalarMappable(matplotlib.colors.Normalize(0, 100), matplotlib.colormaps["jet"]), cax=cax)
cb.set_label("von Mises / Re (%) ; Re = 250 MPa bride et tube, 640 MPa vis")
fig.savefig(out)
