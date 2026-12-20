# =============================================================================
# Vérification analytique du modèle COMSOL : clé M8 en flexion
# Auteur : Gaston KAMDEM TCHOMTHOUA
# Principe : comparer la contrainte max de COMSOL Multiphysics à la contrainte de flexion en RDM
#            sigma = Mf * c / I  (flexion simple, section rectangulaire)
# =============================================================================
import os

# -----------------------------------------------------------------------------
# Étape 1 : paramètres (mêmes noms que dans COMSOL > Définitions globales)
# -----------------------------------------------------------------------------
F      = 150.0        # [N]  effort appliqué au bout de la clé
Length = 0.12         # [m]  bras de levier entre la section étudiée et l'effort
ht     = 0.0127       # [m]  hauteur de la section (direction de l'effort)
b      = 0.001778     # [m]  largeur de la section

# -----------------------------------------------------------------------------
# Étape 2 : grandeurs de RDM
# -----------------------------------------------------------------------------
Mf = F * Length               # [N.m] moment de flexion dans la section
c  = ht / 2                   # [m]   distance fibre neutre -> fibre extrême
I  = b * ht**3 / 12           # [m^4] moment quadratique de la section

sigma_RDM = Mf * c / I        # [Pa]  contrainte normale max (fibre extrême)

# -----------------------------------------------------------------------------
# Étape 3 : valeur COMSOL
#   - lue dans results/von_mises_max.csv si le fichier existe (export COMSOL)
#   - sinon valeur relevée au marqueur COMSOL (results/sigma_sim_point.csv)
# -----------------------------------------------------------------------------
sigma_COMSOL = 3.2943e8       # [Pa] von Mises lue au marqueur, fibre extrême du manche (x=-35,9 mm ; z=6,37 mm)
csv_path = os.path.join(os.path.dirname(__file__), "..", "results", "sigma_sim_point.csv")
if os.path.exists(csv_path):
    with open(csv_path, encoding="utf-8", errors="ignore") as f:
        lignes = [l.strip() for l in f if l.strip() and not l.startswith("%")]
    import re
    sigma_COMSOL = float(re.split(r"[,;\s]+", lignes[-1].strip())[-1])

# -----------------------------------------------------------------------------
# Étape 4 : comparaison et critère de résistance
# -----------------------------------------------------------------------------
ecart = abs(sigma_COMSOL - sigma_RDM) / sigma_RDM * 100

Re_acier = 350e6   # [Pa] limite élastique « Structural steel » (bibliothèque COMSOL, 20 °C)
Re_CrV   = 800e6   # [Pa] limite élastique acier chrome-vanadium 50CrV4 trempé-revenu (valeur conservatrice)

print("=== Vérification clé M8 en flexion ===")
print(f"Mf          = {Mf:.2f} N.m")
print(f"I           = {I:.3e} m^4")
print(f"sigma RDM   = {sigma_RDM/1e6:.1f} MPa")
print(f"sigma COMSOL= {sigma_COMSOL/1e6:.1f} MPa")
print(f"Écart       = {ecart:.2f} %")
# -----------------------------------------------------------------------------
# Étape 5 : effort de début de plastification  F_lim = F * CS
# -----------------------------------------------------------------------------
CS_acier = Re_acier / sigma_COMSOL
CS_CrV   = Re_CrV   / sigma_COMSOL
print(f"CS acier de construction = {CS_acier:.2f}  -> F_lim = {F*CS_acier:.0f} N")
print(f"CS acier chrome-vanadium = {CS_CrV:.2f}  -> F_lim = {F*CS_CrV:.0f} N")
