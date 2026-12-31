"""P03 - Verifications analytiques du cycle d'utilisation du fer a repasser.

Chaque grandeur est definie avant usage. Unites SI.
Les valeurs COMSOL de comparaison sont lues dans les fichiers results/*_cycle.csv.
"""
import csv, math, os

sigma = 5.670e-8     # constante de Stefan-Boltzmann (W/m2/K4)
eps   = 0.3          # emissivite de la semelle
hA    = 10.0         # convection naturelle (W/m2/K)
Tinf  = 293.15       # ambiance 20 degC (K)
A_f   = 0.023        # face de repassage (m2)
A_a   = 0.030        # autres faces (m2)
A     = A_f + A_a    # surface d'echange totale (m2)
P0    = 2000.0       # puissance nominale (W)
c     = 900.0        # capacite thermique massique aluminium (J/kg/K)
masses = {"P": 0.338, "S": 0.495}   # masses des semelles (kg)

# 1) Emballement : thermostat en panne, fer pose a l'air, 2000 W en continu
#    Bilan : P0 = eps*sigma*A*(T^4 - Tinf^4) + hA*A*(T - Tinf), resolu par dichotomie
lo, hi = Tinf, 3000.0
for _ in range(100):
    T = 0.5 * (lo + hi)
    f = eps * sigma * A * (T**4 - Tinf**4) + hA * A * (T - Tinf) - P0
    lo, hi = (T, hi) if f < 0 else (lo, T)
print(f"Emballement : T_eq = {T-273.15:.0f} degC (COMSOL, face moyenne : 851 degC origine, 843 degC solution)")

# 2) Refroidissement apres debranchement : T - Tinf = (T0 - Tinf) exp(-t/tau)
#    tau = m c / ((hA + hr) A), hr = 4 eps sigma Tm^3 (rayonnement linearise)
here = os.path.dirname(os.path.abspath(__file__))
for nm, m in masses.items():
    rows = list(csv.DictReader(open(os.path.join(here, "..", "results", f"{nm}_cycle.csv"))))
    g = lambda t: float([r for r in rows if abs(float(r["t_s"]) - t) < 1e-6][0]["Tface_C"]) + 273.15
    t1, t2 = 900.0, 1500.0
    T1, T2 = g(t1), g(t2)
    tau_sim = (t2 - t1) / math.log((T1 - Tinf) / (T2 - Tinf))
    Tm = 0.5 * (T1 + T2)
    hr = 4 * eps * sigma * Tm**3
    tau_rdm = m * c / ((hA + hr) * A)
    print(f"{nm} : tau_RDM = {tau_rdm:.0f} s ; tau_COMSOL = {tau_sim:.0f} s ; ecart {abs(tau_sim-tau_rdm)/tau_sim*100:.0f} %")
