"""E03 bis : vérifications analytiques de la cuve à l'épreuve (14,3 bar).
1) virole courante : contraintes de membrane ; 2) trou d'homme DN500 : facteur de concentration d'un trou
dans un champ biaxial 2:1 ; 3) compensation par surfaces (principe de l'EN 13445-3, simplifié)."""
import math
p, Di, e, Re = 14.3e5, 1.000, 0.006, 265e6
R = (Di + e) / 2
st, sl = p * R / e, p * R / (2 * e)
vm = math.sqrt(st**2 - st * sl + sl**2)
print(f"Virole : sigma_theta = {st/1e6:.0f} MPa, von Mises = {vm/1e6:.0f} MPa (COMSOL virole courante : 118 MPa, avec poids de l'eau)")
Kt = 2.5   # trou circulaire, champ biaxial sigma_z = sigma_theta / 2
print(f"Trou d'homme (petit trou, plaque) : Kt x sigma_theta = {Kt*st/1e6:.0f} MPa ; COMSOL 916 MPa "
      f"(grande ouverture d/(sqrt(D e)) = {0.508/math.sqrt(Di*e):.1f} : la flexion de la coque s'ajoute)")
f_test = Re / 1.05          # contrainte admissible d'épreuve
e_r = p * Di / (2 * f_test - p)
d = 0.508
A_req = d * e_r
l_s = math.sqrt((Di + e) * e)            # longueur efficace de compensation de part et d'autre de l'ouverture
A_dispo = 2 * l_s * (e - e_r)             # surplus d'épaisseur de la tôle dans la zone efficace
A_plaque = 2 * min(0.250, l_s) * 0.012    # plaque de renfort de 12 mm, limitée à la zone efficace
print(f"e_r = {e_r*1e3:.2f} mm ; l_s = {l_s*1e3:.0f} mm ; surface retirée {A_req*1e6:.0f} mm2")
print(f"Sans renfort : surface disponible {A_dispo*1e6:.0f} mm2 -> {'compensé' if A_dispo>=A_req else 'NON compensé'}")
print(f"Avec plaque 12 mm : {A_dispo*1e6:.0f} + {A_plaque*1e6:.0f} = {(A_dispo+A_plaque)*1e6:.0f} mm2 -> {'compensé' if A_dispo+A_plaque>=A_req else 'NON compensé'}")
