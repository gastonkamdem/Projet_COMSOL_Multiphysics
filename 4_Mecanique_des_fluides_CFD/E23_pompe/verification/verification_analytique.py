"""E23 - Pompe qui cavite : vérification analytique de la ligne d'aspiration (résultats COMSOL dans E23_probleme.mph / E23_solution.mph)."""
import math
rho, mu, g = 972.0, 3.55e-4, 9.81        # eau à 80 °C
pv = 47.4e3                              # pression de vapeur à 80 °C (Pa)
Q = 30/3600                              # débit (m3/s)
d_eye = 0.050; v_eye = Q/(math.pi*d_eye**2/4)
dz = 3.15                                # hauteur entre l'entrée du tuyau et l'axe de la pompe (m)
def f_haaland(Re, eps_D=0.0):            # coefficient de frottement (tube lisse)
    return (-1.8*math.log10((eps_D/3.7)**1.11 + 6.9/Re))**-2
for nom, D, L, K_coude, Tcomsol, NPSHc in [("Problème DN65, coude vif", 0.065, 3.30, 1.10, 11.70, 2.22),
                                          ("Solution DN100, coude R=1,5D", 0.100, 3.54, 0.17, 9.26, 2.87)]:
    v = Q/(math.pi*D**2/4); Re = rho*v*D/mu; f = f_haaland(Re); q = 0.5*rho*v**2
    pin = 101325 + rho*g*0.5 - 1.5*q                     # Bernoulli depuis le bac (entrée à 0,5 m sous la surface, K_entrée = 0,5)
    dp = f*L/D*q + K_coude*q + 0.5*rho*(v_eye**2 - v**2)  # frottement + coude + accélération jusqu'à l'œil
    p_eye = pin - rho*g*dz - dp
    npsh = (p_eye - pv)/(rho*g) + v_eye**2/(2*g)
    print(f"{nom}: v = {v:.2f} m/s, Re = {Re:.0f}, pertes + accélération = {dp/1e3:.1f} kPa (COMSOL {Tcomsol} kPa), "
          f"p_oeil = {p_eye/1e3:.1f} kPa, NPSH disponible = {npsh:.2f} m (COMSOL {NPSHc} m)")
