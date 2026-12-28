"""E04 v2 : oscillateur à 1 ddl, comparaison problème (traverses côté pompe) / solution (traverses sous le moteur)."""
import math
mr, G, eta = 45.0, 6.3e-3, 0.02            # masse tournante (kg), qualité d'équilibrage (m/s), facteur de perte
N = 1620.0; Om = 2 * math.pi * N / 60; fN = N / 60
Fu = mr * G * Om                           # effort de balourd (N)
f1 = {"probleme": 30.33, "solution": 35.07}   # premiers modes calculés par COMSOL (Hz)
H = {k: 1 / math.sqrt((1 - (fN / f) ** 2) ** 2 + eta ** 2) for k, f in f1.items()}
ratio = H["probleme"] / H["solution"] * (f1["solution"] / f1["probleme"]) ** 2
print(f"Fu = {Fu:.0f} N ; r_P = {fN/f1['probleme']:.3f} ; r_S = {fN/f1['solution']:.3f}")
print(f"H_P = {H['probleme']:.2f} ; H_S = {H['solution']:.2f} ; rapport 1 ddl = {ratio:.2f} ; COMSOL = {4.127/0.2404:.1f}")
