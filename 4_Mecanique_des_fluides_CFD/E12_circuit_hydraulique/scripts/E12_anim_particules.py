"""E12 : animation de particules d'huile dans le coude, problème (gauche) et solution (droite).
Les particules sont transportées par le champ de vitesse calculé par COMSOL dans le plan de symétrie
(grille exportée : x, z en mm ; u, w en m/s ; NaN hors du fluide). Même temps physique pour les deux cas.
Usage : python E12_anim_particules.py grille_probleme.csv grille_solution.csv sortie"""
import sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.collections import LineCollection
from scipy.interpolate import RegularGridInterpolator
from PIL import Image

fP, fS, out = sys.argv[1:4]
CP, CS = "#c0392b", "#1e8449"


def charge(f, xr, zr):
    """xr, zr : (début, fin) de la grille exportée, pas de 0,5 mm ; x varie le plus vite."""
    d = np.genfromtxt(f, delimiter=",", names=True)
    xs = np.arange(xr[0], xr[1] + 0.25, 0.5); zs = np.arange(zr[0], zr[1] + 0.25, 0.5)
    U = d["u"].reshape(len(zs), len(xs)).T; W = d["w"].reshape(len(zs), len(xs)).T
    fl = ~np.isnan(U)
    iu = RegularGridInterpolator((xs, zs), np.nan_to_num(U), bounds_error=False, fill_value=0.0)
    iw = RegularGridInterpolator((xs, zs), np.nan_to_num(W), bounds_error=False, fill_value=0.0)
    im = RegularGridInterpolator((xs, zs), fl.astype(float), bounds_error=False, fill_value=0.0)
    return xs, zs, U, W, iu, iw, im


class Nuage:
    """Particules injectées en continu dans la section d'entrée de la fenêtre."""
    def __init__(self, g, D, n_inj, rng):
        self.xs, self.zs, self.U, self.W, self.iu, self.iw, self.im = g
        self.D, self.n_inj, self.rng = D, n_inj, rng
        X, Z = np.meshgrid(self.xs[::3], self.zs[::3], indexing="ij")
        P0 = np.c_[X.ravel(), Z.ravel()]
        self.P = P0[self.im(P0) > 0.99]           # huile déjà présente dans le tube au départ

    def vitesse(self, P):
        return np.c_[self.iu(P), self.iw(P)] * 1000.0          # mm/s

    def pas(self, dt):
        z = self.rng.uniform(-0.45 * self.D, 0.45 * self.D, self.n_inj)
        new = np.c_[np.full(self.n_inj, self.xs[0] + 0.5), z]
        self.P = np.vstack([self.P, new])
        k1 = self.vitesse(self.P); k2 = self.vitesse(self.P + 0.5 * dt * k1)
        self.P = self.P + dt * k2
        ok = (self.im(self.P) > 0.5) & (self.P[:, 1] < self.zs[-1] - 1)
        self.P = self.P[ok]


gP, gS = charge(fP, (150, 308), (-8, 200)), charge(fS, (150, 362.5), (-12.5, 250))
rng = np.random.default_rng(1)
NP, NS = Nuage(gP, 16.0, 10, rng), Nuage(gS, 25.0, 10, rng)
dt = 2e-4                                    # s (temps physique)
nsub, nframes = 3, 120                       # 120 images = 0,072 s de temps réel
frames = []
for it in range(nframes):
    for _ in range(nsub):
        NP.pas(dt); NS.pas(dt)
    fig, axs = plt.subplots(1, 2, figsize=(12, 6.6), dpi=90)
    for ax, N, col, tit in ((axs[0], NP, CP, "PROBLÈME : Ø16, coude vif, 8,3 m/s"),
                            (axs[1], NS, CS, "SOLUTION : Ø25, coude cintré, 3,4 m/s")):
        sp = np.hypot(N.U, N.W)
        ax.contourf(N.xs, N.zs, (~np.isnan(N.U)).T.astype(float), levels=[0.5, 1.5], colors=["#eeeeee"])
        ax.contour(N.xs, N.zs, (~np.isnan(N.U)).T.astype(float), levels=[0.5], colors=["#555555"], linewidths=1.5)
        v = np.hypot(*N.vitesse(N.P).T) / 1000 if len(N.P) else np.zeros(0)
        ax.scatter(N.P[:, 0], N.P[:, 1], c=v, cmap="jet", vmin=0, vmax=15, s=9, lw=0)
        xe = N.xs[-1]
        ax.set_aspect("equal"); ax.set_xlim(xe - 135, xe + 8); ax.set_ylim(N.zs[0] - 4, N.zs[0] + 139); ax.axis("off")
        ax.set_title(tit, color=col, fontsize=13, fontweight="bold", loc="left")
    axs[0].annotate("zone morte : l'huile décolle\nde la paroi, aucun débit utile", (296, 40), xytext=(200, 85), fontsize=11, fontweight="bold",
                    arrowprops=dict(arrowstyle="-|>", lw=1.2), bbox=dict(boxstyle="round", fc="white", ec="none"))
    axs[0].annotate("jet plaqué\ncontre la paroi", (305, 25), xytext=(250, 120), fontsize=11, fontweight="bold",
                    arrowprops=dict(arrowstyle="-|>", lw=1.2), bbox=dict(boxstyle="round", fc="white", ec="none"))
    axs[0].annotate("fond du perçage :\nhuile stagnante", (305, -5), xytext=(225, 20), fontsize=10, fontweight="bold",
                    arrowprops=dict(arrowstyle="-|>", lw=1.2), bbox=dict(boxstyle="round", fc="white", ec="none"))
    axs[1].annotate("l'huile suit le coude,\nvitesse régulière", (340, 40), xytext=(240, 100), fontsize=11, fontweight="bold",
                    arrowprops=dict(arrowstyle="-|>", lw=1.2), bbox=dict(boxstyle="round", fc="white", ec="none"))
    for ax in axs:
        ax.annotate("", (ax.get_xlim()[0] + 60, ax.get_ylim()[0] - 2), xytext=(ax.get_xlim()[0] + 5, ax.get_ylim()[0] - 2),
                    arrowprops=dict(arrowstyle="-|>", lw=2, color="#333"), annotation_clip=False)
    axs[0].text(0.02, -0.06, "Problème : le décollement et le jet transforment la pression en tourbillons, donc en chaleur. Solution : écoulement guidé, 3 fois plus lent.",
                transform=axs[0].transAxes, fontsize=10)
    fig.suptitle(f"Huile ISO VG 46, 100 L/min, mêmes conditions ; temps réel {it*nsub*dt*1000:.0f} ms (ralenti)", fontsize=12, x=0.01, ha="left")
    cax = fig.add_axes([0.93, 0.25, 0.012, 0.5])
    fig.colorbar(matplotlib.cm.ScalarMappable(matplotlib.colors.Normalize(0, 15), matplotlib.colormaps["jet"]), cax=cax).set_label("vitesse de la particule (m/s)")
    fig.subplots_adjust(left=0.01, right=0.91, top=0.88, bottom=0.08, wspace=0.05)
    fig.canvas.draw()
    frames.append(Image.frombuffer("RGBA", fig.canvas.get_width_height(), fig.canvas.buffer_rgba()).convert("RGB"))
    plt.close(fig)
frames[0].save(out + ".gif", save_all=True, append_images=frames[1:], duration=70, loop=0)
frames[-1].save(out + "_fin.png")
print("ok", len(frames))
