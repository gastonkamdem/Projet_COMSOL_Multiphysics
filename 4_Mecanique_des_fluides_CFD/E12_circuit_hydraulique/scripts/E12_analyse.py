"""E12 : pertes de charge, puissance perdue en chaleur et échauffement de l'huile.
Valeurs CFD relevées dans COMSOL (pressions moyennes sur des sections, Pa), puis comparaison
avec Darcy-Weisbach (Blasius) et extrapolation à la ligne complète.
Usage : python E12_analyse.py dossier_sortie"""
import sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

out = sys.argv[1] if len(sys.argv) > 1 else "."
rho, mu, cp = 860.0, 0.017, 1900.0        # huile ISO VG 46 à 60 °C : kg/m3, Pa.s, J/(kg.K)
Q = 100e-3 / 60                           # 100 L/min en m3/s
L1, L2 = 0.30, 0.50                       # longueurs droites du modèle (m)

# Pressions CFD (Pa) : entrée, x = 0,10 m, x = 0,25 m, z = 0,30 m, z = 0,45 m, sortie
CFD = {"P": dict(D=0.016, Rc=0.0, p=[84809, 78948, 69837, 12866, 3665, 301]),
       "S16": dict(D=0.016, Rc=0.032, p=[55747, 50012, 40896, 12807, 3830, 308]),   # variante calculée : Ø16 + coude cintré R = 2D
       "S": dict(D=0.025, Rc=0.050, p=[7205, 6478, 5399, 1602, 489, 39])}
LIGNE, NCOUDES = 5.0, 6                   # ligne de pression réelle : 5 m et 6 coudes

res = {}
for k, c in CFD.items():
    D, p = c["D"], c["p"]
    U = Q / (np.pi * D**2 / 4); Re = rho * U * D / mu; q = rho * U**2 / 2
    f = 0.316 / Re**0.25                                  # Blasius, tube lisse
    g_th = f / D * q                                      # Pa/m
    g_in = (p[1] - p[2]) / 0.15; g_out = (p[3] - p[4]) / 0.15
    p_avant = p[1] - g_in * (L1 - 0.10)                   # droite amont prolongée jusqu'au début du coude
    p_apres = p[3] + g_out * (0.30 - c["Rc"])            # droite aval prolongée jusqu'à la fin du coude
    dp_coude = p_avant - p_apres
    K = dp_coude / q
    dp_ligne = g_in * LIGNE + NCOUDES * dp_coude
    P = dp_ligne * Q
    res[k] = dict(U=U, Re=Re, f=f, g_th=g_th, g_cfd=(g_in + g_out) / 2, dp_coude=dp_coude, K=K,
                  dp_ligne=dp_ligne, P=P, dT=dp_ligne / (rho * cp))
    print(f"{k}: U={U:.2f} m/s Re={Re:.0f} grad théo={g_th/1e3:.1f} kPa/m CFD={res[k]['g_cfd']/1e3:.1f} kPa/m "
          f"coude {dp_coude/1e5:.3f} bar K={K:.2f} ligne {dp_ligne/1e5:.2f} bar P={P:.0f} W dT/passage={res[k]['dT']:.2f} K")

m_bac = 100e-3 * rho                     # 100 L d'huile dans le réservoir
for k in res:
    print(k, "échauffement sans refroidisseur : %.1f K/h" % (res[k]["P"] / (m_bac * cp) * 3600))
eco = (res["P"]["P"] - res["S"]["P"]) * 4000 / 1000
print("économie : %.0f W, %.0f kWh/an (4000 h)" % (res["P"]["P"] - res["S"]["P"], eco))

# Graphe : perte de charge et puissance perdue sur la ligne complète
CP, CS, TXT = "#c0392b", "#1e8449", "#2b2b2b"
plt.rcParams.update({"font.size": 11, "axes.spines.top": False, "axes.spines.right": False})
fig, axs = plt.subplots(1, 2, figsize=(11, 4.4), dpi=130)
lab = ["Problème\nØ16, coudes vifs", "Variante\nØ16, coudes cintrés", "Solution\nØ25, coudes cintrés"]
for ax, key, unit, fac, tit in ((axs[0], "dp_ligne", "bar", 1e-5, "Perte de charge de la ligne (5 m, 6 coudes)"),
                                 (axs[1], "P", "W", 1.0, "Puissance perdue en chaleur")):
    v = [res["P"][key] * fac, res["S16"][key] * fac, res["S"][key] * fac]
    b = ax.bar(lab, v, color=[CP, "#d68910", CS], width=0.55)
    for bi, vi in zip(b, v):
        ax.text(bi.get_x() + bi.get_width() / 2, vi, f"{vi:.2f} {unit}" if unit == "bar" else f"{vi:.0f} {unit}",
                ha="center", va="bottom", fontsize=11, color=TXT)
    ax.set_title(tit, loc="left", fontsize=11); ax.set_ylabel(unit)
fig.tight_layout(); fig.savefig(f"{out}/E12_bilan_ligne.png")

# Graphe : pression le long du modèle (abscisse curviligne)
fig, ax = plt.subplots(figsize=(9, 4.6), dpi=130)
for k, col, name in (("P", CP, "Problème : Ø16, coude vif"), ("S16", "#d68910", "Variante : Ø16, coude cintré"), ("S", CS, "Solution : Ø25, coude cintré")):
    c = CFD[k]; Rc = c["Rc"]; arc = np.pi * Rc / 2
    s = [0, 0.10, 0.25, L1 + arc + (0.30 - Rc), L1 + arc + (0.45 - Rc), L1 + arc + (0.50 - Rc)]
    ax.plot(s, np.array(c["p"]) / 1e5, "-o", color=col, lw=2, ms=5, label=name)
ax.axvspan(0.30, 0.38, color="#eeeeee", zorder=0); ax.text(0.305, 0.80, "coude", fontsize=10)
ax.set_xlabel("Distance parcourue par l'huile depuis l'entrée (m)"); ax.set_ylabel("Pression moyenne (bar, relative à la sortie)")
ax.set_title("Pression le long du tronçon simulé (0,8 m et un coude)", loc="left", fontsize=11)
ax.legend(frameon=False); fig.tight_layout(); fig.savefig(f"{out}/E12_pression_ligne.png")
