"""E02 : vérification analytique de la bride DN100 PN16 (8 vis M16, joint fibre 115 x 162).

Du couple de serrage à la précharge, puis serrage résiduel du joint sous pression
et pression de fuite. Le facteur de charge PHI est celui calculé par COMSOL.
"""
import numpy as np

# 1. Données
n = 8                    # nombre de vis
d = 0.016                # diamètre nominal (m)
A_s = 157e-6             # section résistante M16 (m2)
R_e = 640e6              # limite élastique classe 8.8 (Pa)
T = 100.0                # couple de serrage prescrit (N.m)
d_g1, d_g2 = 0.115, 0.162  # diamètres intérieur et extérieur du joint (m)
Q_smin = 15e6            # seuil d'étanchéité en service (Pa), valeur typique EN 13555
PHI = 0.035              # part de l'effet de fond reprise par les vis (COMSOL)
p_service, p_epreuve = 16e5, 24e5

A_g = np.pi / 4 * (d_g2**2 - d_g1**2)        # surface du joint
A_p = np.pi / 4 * d_g1**2                    # surface soumise à l'effet de fond


def analyse(K, nom, Fp_comsol):
    print(f"{nom} : précharge par la formule T/(K d) = {T / (K * d) / 1e3:5.1f} kN, COMSOL = {Fp_comsol / 1e3:5.1f} kN")
    Fp = Fp_comsol                            # précharge réellement obtenue dans le modèle
    QA = n * Fp / A_g                         # serrage du joint au montage
    Q = lambda p: (n * Fp - (1 - PHI) * p * A_p) / A_g
    pf = (n * Fp - Q_smin * A_g) / ((1 - PHI) * A_p)
    print(f"   K = {K:.2f}  F_p = {Fp / 1e3:5.1f} kN  sigma_vis = {Fp / A_s / 1e6:4.0f} MPa "
          f"({Fp / A_s / R_e * 100:3.0f} % Re)")
    print(f"   Q au montage = {QA / 1e6:5.1f} MPa, Q à 16 bar = {Q(p_service) / 1e6:5.1f} MPa, "
          f"Q à 24 bar = {Q(p_epreuve) / 1e6:5.1f} MPa")
    print(f"   pression de fuite = {pf / 1e5:5.1f} bar -> "
          + ("fuite à l'épreuve" if pf < p_epreuve else "étanche à l'épreuve"))


if __name__ == "__main__":
    print(f"Surface du joint : {A_g * 1e6:.0f} mm2, effet de fond à 16 bar : {p_service * A_p / 1e3:.1f} kN")
    analyse(0.29, "Cas A, filetage sec", 21.45e3)
    analyse(0.15, "Cas B, filetage lubrifié", 41.53e3)
