"""E37 - Pompage d'une pâte : écoulement de Herschel-Bulkley dans un tube, solution exacte (pas de régularisation).
Débit en fonction de la contrainte pariétale tau_w :  Q = pi R^3 / tau_w^3 * integrale_{tau_y}^{tau_w} tau^2 * gamma(tau) d tau,
avec gamma(tau) = ((tau - tau_y)/K)^(1/n). On cherche tau_w qui donne le débit Q, puis dp = 2 tau_w L / R."""
import math
from scipy.integrate import quad
from scipy.optimize import brentq
tau_y, K, n = 80.0, 20.0, 0.5            # seuil (Pa), consistance (Pa.s^n), indice
L = 50.0                                  # longueur de la ligne (m)
def Q_of(tw, R):
    f = lambda t: t**2*((t - tau_y)/K)**(1/n)
    return math.pi*R**3/tw**3*quad(f, tau_y, tw)[0]
comsol = {50: 14.26, 80: 5.58}
for Dmm in (50, 80):
    R = Dmm/2000
    for Qh in (0.75, 6.0):
        Q = Qh/3600
        tw = brentq(lambda t: Q_of(t, R) - Q, tau_y*1.0001, 1e5)
        dp = 2*tw*L/R/1e5
        rp = tau_y/tw*R*1000
        c = f" (COMSOL {comsol[Dmm]} bar)" if Qh == 6 else ""
        print(f"DN{Dmm}, {Qh} m3/h : tau_w = {tw:.0f} Pa, rayon du bouchon = {rp:.1f} mm, perte de charge sur 50 m = {dp:.2f} bar{c}")
