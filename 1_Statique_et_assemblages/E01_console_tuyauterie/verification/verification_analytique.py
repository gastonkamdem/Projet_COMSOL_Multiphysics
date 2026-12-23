# =============================================================================
# Vérification analytique du modèle COMSOL : console de tuyauterie DN200
# Auteur : Gaston KAMDEM TCHOMTHOUA
# Principe : comparer la contrainte de COMSOL Multiphysics dans l'angle à la
#            contrainte de flexion en RDM : sigma = Mf * c / I
# =============================================================================

# -----------------------------------------------------------------------------
# Étape 1 : paramètres (mêmes noms que dans COMSOL > Définitions globales)
# -----------------------------------------------------------------------------
ml = 75.0         # [kg/m]  masse linéique du tuyau DN200 plein d'eau
es = 5.0          # [m]     espacement entre deux consoles
g  = 9.80665      # [m/s^2] pesanteur
d  = 0.300        # [m]     distance entre le mur et l'axe du tuyau
b  = 0.150        # [m]     largeur de la console
de = 0.018        # [m]     diamètre du trou d'étrier
xt = 0.180        # [m]     distance entre le mur et l'axe du trou d'étrier
Re = 235e6        # [Pa]    limite élastique de l'acier S235
CS = 1.5          # [-]     coefficient de sécurité cible

# -----------------------------------------------------------------------------
# Étape 2 : charge reprise par une console
# -----------------------------------------------------------------------------
F = ml * es * g   # [N]

# -----------------------------------------------------------------------------
# Étape 3 : valeurs relevées dans COMSOL (von Mises)
#   xs : distance entre le mur et la section critique [m]
#        (racine de l'aile, ou fin du congé plein pour la solution 2)
# -----------------------------------------------------------------------------
cas = [
    # nom,         ep [m], xs [m], angle [Pa], trou d'étrier [Pa]
    ("Initiale",   0.012,  0.012,  331.7e6,    251.7e6),
    ("Solution 1", 0.018,  0.018,  132.3e6,    120.4e6),
    ("Solution 2", 0.014,  0.144,  121.7e6,    192.9e6),
]

print("=== Vérification console DN200 ===")
print(f"F = {F:.0f} N ; contrainte admissible Re/CS = {Re/CS/1e6:.0f} MPa")

# -----------------------------------------------------------------------------
# Étape 4 : comparaison RDM / COMSOL, puis efforts limites
# -----------------------------------------------------------------------------
for nom, ep, xs, s_angle, s_trou in cas:
    Length = d - xs                          # [m]   bras de levier
    Mf = F * Length                          # [N.m] moment fléchissant
    c  = ep / 2                              # [m]   distance fibre neutre -> fibre extrême
    I  = b * ep**3 / 12                      # [m^4] moment quadratique
    sigma_RDM = Mf * c / I                   # [Pa]  contrainte de flexion
    ecart = abs(s_angle - sigma_RDM) / sigma_RDM * 100
    # contrainte nominale dans la section nette, au droit du trou d'étrier
    sigma_nette = F * (d - xt) * 6 / ((b - de) * ep**2)
    s_max = max(s_angle, s_trou)
    F_lim = F * Re / s_max                   # [N] début de plastification locale
    F_adm = min(F * Re / (CS * s_angle), F_lim)   # [N] effort admissible
    print(f"\n{nom} (ep = {ep*1e3:.0f} mm)")
    print(f"  Mf = {Mf:.0f} N.m ; I = {I:.3e} m^4")
    print(f"  sigma RDM = {sigma_RDM/1e6:.1f} MPa ; COMSOL = {s_angle/1e6:.1f} MPa ; écart = {ecart:.1f} %")
    print(f"  CS angle = {Re/s_angle:.2f} ; CS local trou = {Re/s_trou:.2f} ; section nette = {sigma_nette/1e6:.0f} MPa")
    print(f"  F_lim = {F_lim:.0f} N ; F_adm = {F_adm:.0f} N ; conforme = {F_adm >= F}")
