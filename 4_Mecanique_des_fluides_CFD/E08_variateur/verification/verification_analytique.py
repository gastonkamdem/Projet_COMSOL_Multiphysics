"""E08 - Variateur : vérifications analytiques des résultats COMSOL.
Toutes les valeurs "COMSOL" ci-dessous sont relevées dans les modèles E08_probleme.mph / E08_solution.mph."""
rho, cp, mu = 1.13, 1006.0, 1.9e-5          # air à 40 °C : kg/m3, J/(kg.K), Pa.s
P, Ta = 80.0, 40.0                           # puissance IGBT (W), air entrant (°C)
Qv = 15/3600                                 # débit du ventilateur (m3/s)

# 1. Bilan d'énergie : toute la chaleur de l'IGBT part dans l'air
for nom, Qcomsol, Tout_comsol in [("Problème", 14.681/3600, 60.88), ("Solution", 14.629/3600, 60.94)]:
    dT = P/(rho*Qcomsol*cp)
    print(f"{nom}: échauffement de l'air attendu {dT:.1f} K -> sortie {Ta+dT:.1f} °C ; COMSOL {Tout_comsol:.1f} °C")

# 2. Régime d'écoulement entre deux ailettes
s, L, e = 13.5e-3, 40e-3, 3e-3               # écart entre ailettes, profondeur, épaisseur (m)
Dh = 2*s*L/(s+L)                             # diamètre hydraulique d'un canal
U = 0.5                                      # vitesse typique entre ailettes (m/s, coupe COMSOL)
Re = rho*U*Dh/mu
Le = 0.05*Re*Dh                              # longueur d'établissement laminaire
print(f"Canal entre ailettes : Dh = {Dh*1e3:.1f} mm, Re = {Re:.0f} (laminaire), longueur d'établissement {Le*1e3:.0f} mm > 180 mm d'ailette")

# 3. Part du débit qui traverse les ailettes (problème, capot à 25 mm)
A_fins = 0.130*0.040 - 8*e*0.040             # section libre entre ailettes
A_gap = 0.130*0.025                          # section libre entre bout d'ailettes et capot
print(f"Bornes : écoulement non établi (partage au prorata des sections) {A_fins/(A_fins+A_gap):.0%}")
def q(w, h):  # débit d'un canal rectangulaire laminaire établi, à gradient de pression fixé (h < w)
    return w*h**3*(1-0.63*h/w)
qf = 7*q(L, s); qg = q(0.130, 0.025)
print(f"       écoulement établi (Poiseuille) {qf/(qf+qg):.0%} ; COMSOL : 48 % (problème), 96 % (solution)")

# 4. Résistance thermique radiateur + air
for nom, Tmax in [("Problème", 118.62), ("Solution", 99.63)]:
    print(f"{nom}: R_th = (Tmax - Ta)/P = {(Tmax-Ta)/P:.3f} K/W")
