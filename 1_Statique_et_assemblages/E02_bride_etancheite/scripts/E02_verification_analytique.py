"""E02 : vérification analytique de la bride DN100 PN16 (8 vis M16), problème et solution.

Du couple de serrage à la précharge, puis serrage résiduel du joint sous pression
et pression de fuite. Le facteur de charge PHI est celui calculé par COMSOL.
"""
import numpy as np

# 1. Données communes
n = 8                    # nombre de vis
d = 0.016                # diamètre nominal (m)
A_s = 157e-6             # section résistante M16 (m2)
R_e = 640e6              # limite élastique classe 8.8 (Pa)
Q_smin = 15e6            # seuil d'étanchéité en service (Pa), valeur typique EN 13555
p_service, p_epreuve = 16e5, 24e5

# 2. Les deux cas : (nom, couple T, coefficient K, joint d_g1, d_g2, PHI COMSOL, précharge COMSOL)
CAS = [("Problème : bride plate, joint 115 x 162, 100 N.m à sec", 100.0, 0.29, 0.115, 0.162, 0.035, 21.45e3),
       ("Solution : collerette, joint 140 x 162, mêmes vis, 52 N.m lubrifié", 52.0, 0.15, 0.140, 0.162, 0.53, 21.46e3)]


def analyse(nom, T, K, d_g1, d_g2, PHI, Fp):
    A_g = np.pi / 4 * (d_g2**2 - d_g1**2)    # surface du joint
    A_p = np.pi / 4 * d_g1**2                # surface soumise à l'effet de fond
    Q = lambda p: (n * Fp - (1 - PHI) * p * A_p) / A_g
    pf = (n * Fp - Q_smin * A_g) / ((1 - PHI) * A_p)
    print(nom)
    print(f"   précharge T/(K d) = {T / (K * d) / 1e3:5.1f} kN, COMSOL = {Fp / 1e3:5.2f} kN, "
          f"sigma_vis = {Fp / A_s / 1e6:4.0f} MPa ({Fp / A_s / R_e * 100:3.0f} % Re)")
    print(f"   A_g = {A_g * 1e6:5.0f} mm2, effet de fond à 16 bar = {p_service * A_p / 1e3:4.1f} kN")
    print(f"   Q au montage = {Q(0) / 1e6:5.1f} MPa, à 16 bar = {Q(p_service) / 1e6:5.1f} MPa, "
          f"à 24 bar = {Q(p_epreuve) / 1e6:5.1f} MPa")
    print(f"   pression de fuite = {pf / 1e5:5.1f} bar -> "
          + ("fuite à l'épreuve" if pf < p_epreuve else "étanche à l'épreuve"))


if __name__ == "__main__":
    for c in CAS:
        analyse(*c)
