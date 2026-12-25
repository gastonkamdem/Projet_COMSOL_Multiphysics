"""E03 : vérification analytique du réservoir (virole et fonds) à l'épreuve hydraulique.
Formules de membrane (réservoirs minces) et facteur de forme du fond torisphérique (ASME VIII div. 1, UG-32)."""
import math
p  = 14.3e5     # pression d'épreuve (Pa)
D  = 1.000      # diamètre de la virole (m)
e  = 0.006      # épaisseur virole et fonds (m)
Re = 265e6      # limite élastique P265GH (Pa)
R  = (D + e) / 2            # rayon moyen
s_t = p * R / e             # contrainte circonférentielle de la virole
s_l = p * R / (2 * e)       # contrainte longitudinale
vm  = math.sqrt(s_t**2 - s_t * s_l + s_l**2)
print(f"Virole : sigma_theta = {s_t/1e6:.0f} MPa, sigma_z = {s_l/1e6:.0f} MPa, von Mises = {vm/1e6:.0f} MPa (COMSOL 104 MPa)")
# fond elliptique 2:1 : au sommet, sigma = p a^2 / (2 b e) avec b = a/2
a = R; b = a / 2
s_sommet = p * a**2 / (2 * b * e)
print(f"Fond elliptique 2:1 : sommet {s_sommet/1e6:.0f} MPa (membrane) ; COMSOL max 181 MPa (68 % Re)")
# fond torisphérique L = D, r = 0,1 D : facteur M de l'ASME
L, r = D, 0.1 * D
M = 0.25 * (3 + math.sqrt(L / r))
s_tori = p * L * M / (2 * e)
print(f"Fond torisphérique : M = {M:.2f}, contrainte de membrane équivalente {s_tori/1e6:.0f} MPa ; "
      f"COMSOL élastique 462 MPa au tore (flexion locale) -> plastification")
print(f"Pression de première plastification estimée par COMSOL : 8,6 bar ; service 10 bar")
