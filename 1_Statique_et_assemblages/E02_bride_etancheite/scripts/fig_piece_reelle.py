"""E02 : figure de la pièce réelle annotée, problème à gauche, solution à droite.
Usage : python fig_piece_reelle.py dossier_rendus sortie.png   (rendus de rendu_piece_reelle.py)"""
import sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from PIL import Image

src, out = sys.argv[1], sys.argv[2]
ROUGE, VERT, GRIS = "#c0392b", "#1e8449", "#555555"
crop = (330, 120, 1300, 1200)                     # zone utile des rendus 1600 × 1300
# (texte, point visé, position du texte, couleur) en pixels de l'image recadrée
LAB = {
    "probleme": [("TUBE DN100\nØ114,3 × 6", (470, 140), (-260, 120), GRIS),
                 ("soudure d'angle\nsur le tube", (330, 410), (-300, 280), ROUGE),
                 ("BRIDE PLATE (à souder)\nØ220 × 20 mm", (170, 460), (-300, 430), ROUGE),
                 ("JOINT LARGE\nØ115 × Ø162 × 2 mm", (470, 745), (-300, 760), ROUGE),
                 ("écrou M16", (570, 520), (830, 330), GRIS),
                 ("vis M16 8.8 (× 8)\n100 N·m à sec", (710, 650), (830, 600), GRIS)],
    "solution": [("TUBE DN100\nØ114,3 × 6", (470, 140), (-260, 120), GRIS),
                 ("COLLERETTE\nØ131, congé R8", (390, 380), (-300, 280), VERT),
                 ("BRIDE À COLLERETTE\nØ220 × 20 mm", (170, 460), (-300, 440), VERT),
                 ("JOINT ÉTROIT\nØ140 × Ø162 × 2 mm,\ncontre les vis", (470, 745), (-300, 760), VERT),
                 ("même écrou M16", (570, 520), (830, 330), GRIS),
                 ("mêmes vis M16 8.8 (× 8)\n100 N·m à sec", (710, 650), (830, 600), GRIS)]}
fig = plt.figure(figsize=(20, 8.6), dpi=100)
fig.text(0.01, 0.97, "Assemblage réel, vue éclatée (bride supérieure soulevée pour montrer le joint). Mêmes cotes que le modèle COMSOL, vue sans perspective : les deux tubes ont le même diamètre.",
         fontsize=14, va="top")
for k, (cas, titre, c) in enumerate((("probleme", "PROBLÈME : bride PLATE + joint LARGE", ROUGE),
                                     ("solution", "SOLUTION : bride À COLLERETTE + joint ÉTROIT", VERT))):
    im = Image.open(f"{src}/E02_reel_{cas}.png").convert("RGB").crop(crop)
    ax = fig.add_axes([0.12 + k * 0.5, 0.02, 0.27, 0.82]); ax.imshow(im); ax.axis("off")
    fig.text(0.01 + k * 0.5, 0.9, titre, fontsize=17, fontweight="bold", color=c, va="top")
    for txt, p, t, col in LAB[cas]:
        ax.annotate(txt, p, t, fontsize=11.5, fontweight="bold", color=col, va="center", annotation_clip=False,
                    bbox=dict(boxstyle="round,pad=0.3", fc="white", ec=col, lw=1.5),
                    arrowprops=dict(arrowstyle="-|>", color=col, lw=1.6))
fig.savefig(out)
