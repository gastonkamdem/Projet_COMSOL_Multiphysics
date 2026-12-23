"""E16 : figures statiques du modèle complet (profils, modèle 3D/maillage, zoom A/C).
Usage : python figs_paire.py dossier_images dossier_geom sortie"""
import sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from PIL import Image

img, geom, out = sys.argv[1:4]
COL = {"A": "#257de0", "C": "#f47230"}

# 1. profils de denture A et C
fig, ax = plt.subplots(figsize=(7, 6), dpi=130)
for v, lab in (("A", "A : outil à petit rayon de tête, sans déport"), ("C", "C : rayon de tête 0,38 m, déport + 0,3")):
    a = np.loadtxt(f"{geom}/P{v}.txt"); a = np.vstack([a, a[:1]])
    ax.plot(a[:, 0], a[:, 1], color=COL[v], lw=1.8, label=lab)
ax.set_aspect("equal"); ax.set_xlim(-6, 9); ax.set_ylim(24, 35)
ax.annotate("raccordement serré (A)", (2.75, 26.3), (4.2, 24.8), fontsize=10, arrowprops=dict(arrowstyle="-", lw=0.8))
ax.annotate("pied plus épais\net plus arrondi (C)", (3.0, 27.6), (5.0, 28.6), fontsize=10, arrowprops=dict(arrowstyle="-", lw=0.8))
ax.set_xlabel("x (mm)"); ax.set_ylabel("y (mm)")
ax.set_title("Profil de la dent du pignon selon l'outil de taillage", loc="left")
ax.legend(loc="upper left", frameon=False, fontsize=9)
for s in ("top", "right"): ax.spines[s].set_visible(False)
fig.tight_layout(); fig.savefig(f"{out}/E16_profils.png"); plt.close(fig)


def mapping(a, ra2):
    nw = np.where(a.min(2) < 240); x0, x1, y0 = nw[1].min(), nw[1].max(), nw[0].min()
    s = (x1 - x0) / (2 * ra2); cx = (x0 + x1) / 2
    return (lambda X, Y: (cx + s * X, y0 + s * (90.1 + ra2 - Y))), s


def zoom(path, th, ra2, half=7.5):
    raw = Image.open(path).convert("RGB"); a = np.asarray(raw)
    f, s = mapping(a, ra2); t = np.radians(th)
    zx, zy = f(-29.0 * np.sin(t), 29.0 * np.cos(t)); hw = half * s
    return raw.crop((int(zx - hw), int(zy - hw), int(zx + hw), int(zy + hw))).resize((700, 700))


# 2. zoom comparé au moment le plus chargé
fig = plt.figure(figsize=(12.5, 6.2), dpi=120)
for k, (v, f, th, ra2, tit) in enumerate((("A", "A_07.png", -5.25, 63.0, "A : denture d'origine, 516 MPa"),
                                         ("C", "C_08.png", 0.0, 62.1, "C : denture optimisée, 366 MPa"))):
    ax = fig.add_axes([0.01 + k * 0.45, 0.02, 0.44, 0.88]); ax.imshow(zoom(f"{img}/{f}", th, ra2)); ax.axis("off")
    ax.set_title(tit, fontsize=13, loc="left")
cax = fig.add_axes([0.925, 0.15, 0.018, 0.65])
cb = fig.colorbar(matplotlib.cm.ScalarMappable(matplotlib.colors.Normalize(0, 500), matplotlib.colormaps["jet"]), cax=cax)
cb.set_label("traction (MPa)")
fig.savefig(f"{out}/E16_zoom_pied_A_C.png"); plt.close(fig)

# 3. vue d'ensemble de la paire (modèle) à partir d'une image de calcul
raw = Image.open(f"{img}/C_08.png").convert("RGB"); a = np.asarray(raw)
nw = np.where(a.min(2) < 240)
crop = raw.crop((nw[1].min() - 40, nw[0].min() - 40, nw[1].max() + 40, nw[0].max() + 40))
crop.thumbnail((900, 1100)); crop.save(f"{out}/E16_paire_vue.png")
print("ok")
