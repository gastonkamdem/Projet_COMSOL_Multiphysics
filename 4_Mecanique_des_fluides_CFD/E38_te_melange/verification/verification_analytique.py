"""E38 - Té de mélange : vérifications analytiques des résultats COMSOL (E38_probleme.mph / E38_solution.mph)."""
import math
rho, mu = 990.0, 5.5e-4                  # eau (kg/m3, Pa.s), propriétés constantes
D, d = 0.080, 0.050                      # diamètres intérieurs conduite principale / piquage (m)
Um, Ub = 1.0, 1.0                        # vitesses moyennes (m/s)
Th, Tc = 80.0, 15.0                      # températures (°C)
Am, Ab = math.pi*D**2/4, math.pi*d**2/4
mh, mc = rho*Um*Am, rho*Ub*Ab
Tmix = (mh*Th + mc*Tc)/(mh+mc)
print(f"Débits : chaud {mh:.2f} kg/s, froid {mc:.2f} kg/s, total {mh+mc:.2f} kg/s (COMSOL 6,81 kg/s)")
print(f"Température de mélange : {Tmix:.1f} °C (COMSOL 61,9 °C en sortie)")
print(f"Reynolds : conduite {rho*Um*D/mu:.0f}, piquage {rho*Ub*d/mu:.0f} -> turbulent")
MR = (rho*Ub**2*Ab)/(rho*Um**2*Am)
print(f"Rapport de quantité de mouvement piquage/conduite : {MR:.2f}")
# Contrainte thermique d'ordre de grandeur pour une paroi bridée en inox 316L
E, alpha, nu = 193e9, 16e-6, 0.3
for nom, dT in [("Problème", 65.06), ("Solution", 20.20)]:
    print(f"{nom}: écart de température de paroi {dT:.1f} K -> sigma = E.alpha.dT/(1-nu) = {E*alpha*dT/(1-nu)/1e6:.0f} MPa")
