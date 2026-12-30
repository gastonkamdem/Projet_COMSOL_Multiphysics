"""Montée verticale de Super Heavy + Starship (échelle réelle) jusqu'à l'extinction du booster.

Fournit, pour chaque instant, le facteur de charge axial n = (T - D)/(m g0) et la fraction
d'ergols restant dans Super Heavy. Ces deux grandeurs pilotent l'étude COMSOL « Statique en vol »
(paramètres nax et fr). Même calcul que celui exécuté dans COMSOL (Java Shell).
"""
import math

T, Isp, g0 = 74.4e6, 327.0, 9.80665          # poussée 33 Raptor (N), Isp niveau mer (s)
M0, mp_SH = 4877e3, 3311e3                   # masse au décollage (kg), ergols SH du modèle (kg)
Cd, A = 0.5, math.pi * 4.5**2                # traînée (hypothèse), maître-couple (m2)
mdot = T / (Isp * g0)                        # débit massique (kg/s)
t_meco = mp_SH / mdot

m = M0; v = h = 0.0; dt = 0.05; rows = []
for k in range(int(t_meco / dt) + 1):
    t = k * dt
    rho = 1.225 * math.exp(-h / 8500)
    D = 0.5 * rho * Cd * A * v * abs(v)
    a = (T - D) / m - g0
    if k % 20 == 0:
        rows.append((t, h, v, a, m, max(0, 1 - (M0 - m) / mp_SH), D, (T - D) / (m * g0)))
    v += a * dt; h += v * dt; m -= mdot * dt

with open("../Data/trajectoire_montee_SH.txt", "w") as f:
    f.write("% t(s) h(m) v(m/s) a(m/s2) m(kg) fraction_ergols_SH D(N) n_axial(g)\n")
    for r in rows:
        f.write("%.2f %.1f %.2f %.4f %.0f %.5f %.0f %.4f\n" % r)
print("MECO t=%.1f s, h=%.1f km, v=%.0f m/s, n=%.2f g" % (rows[-1][0], rows[-1][1] / 1e3, rows[-1][2], rows[-1][7]))
