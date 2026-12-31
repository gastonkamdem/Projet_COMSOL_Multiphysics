"""Chape en U de verin : verification analytique (RDM) des calculs COMSOL.

Chaque variable est definie avant usage. Unites : N, mm, MPa.
"""
import math

# --- Donnees communes ---------------------------------------------------
F = 40e3            # effort du verin (N)
alpha = math.radians(30)  # inclinaison de l'effort par rapport a la verticale
Re = 355.0          # limite elastique S355 (MPa)
d = 25.0            # diametre de l'axe (mm)
zc = 60.0           # hauteur de l'axe au-dessus du dessous de la semelle (mm)

Fy = F * math.sin(alpha)   # composante laterale (N)
Fz = F * math.cos(alpha)   # composante verticale (N)

# Geometrie : t epaisseur d'oreille, Ro rayon exterieur d'oreille, eb epaisseur de semelle
cas = {
    "Initiale": dict(t=10.0, Ro=22.0, eb=12.0, sig_ales_fem=420.5),
    "Optimisee": dict(t=12.0, Ro=30.0, eb=20.0, sig_ales_fem=190.2),
}

print(f"Composantes : Fy = {Fy/1e3:.2f} kN, Fz = {Fz/1e3:.2f} kN "
      "(reactions COMSOL : 20.00 kN et 34.64 kN)")
res = {}
for nom, c in cas.items():
    t, Ro, eb = c["t"], c["Ro"], c["eb"]
    # Section nette de l'oreille au droit de l'alesage
    A_net = (2 * Ro - d) * t
    sig_net = (F / 2) / A_net
    # Pression de matage axe / alesage
    p_mat = (F / 2) / (d * t)
    # Pied d'oreille : traction + flexion dans le plan de l'oreille
    h = zc - eb
    A_pied = t * 2 * Ro
    W_pied = t * (2 * Ro) ** 2 / 6
    sig_pied = (Fz / 2) / A_pied + (Fy / 2) * h / W_pied
    Kt = c["sig_ales_fem"] / sig_net
    res[nom] = sig_net
    print(f"\n{nom} : t = {t} mm, Ro = {Ro} mm, eb = {eb} mm")
    print(f"  sigma_net (alesage) = {sig_net:.1f} MPa ; COMSOL = {c['sig_ales_fem']} MPa ; rapport = {Kt:.2f}")
    print(f"  pression de matage  = {p_mat:.1f} MPa")
    print(f"  sigma_nominal pied  = {sig_pied:.1f} MPa")

r_rdm = res["Initiale"] / res["Optimisee"]
r_fem = 420.5 / 190.2
print(f"\nGain sur l'alesage : RDM x{r_rdm:.2f} ; COMSOL x{r_fem:.2f} ; ecart {abs(r_fem-r_rdm)/r_rdm*100:.1f} %")
print(f"Coefficient de securite optimise : Re / sigma_max = {Re}/210.3 = {Re/210.3:.2f}")
