"""E04 : vérifications analytiques du châssis de motopompe (résonance).
1) effort de balourd G6.3 ; 2) rapport de fréquences ; 3) rapport des réponses par un oscillateur à 1 ddl
(mêmes masse modale et effort, raideur modale k = m (2 pi f)^2, amortissement par facteur de perte eta)."""
import math
N, mr, G, eta = 1620, 45.0, 6.3e-3, 0.02
fN = N / 60; W = 2 * math.pi * fN
e_u = G / W
F = mr * e_u * W**2
print(f"Fréquence de service {fN:.2f} Hz ; excentricité {e_u*1e6:.1f} um ; effort tournant de balourd {F:.0f} N")
for nom, f1 in (("Problème", 27.02), ("Solution", 124.14)):
    r = fN / f1
    H = 1 / math.sqrt((1 - r**2)**2 + eta**2)    # amplification dynamique (facteur de perte)
    print(f"{nom} : f1 = {f1:.2f} Hz, r = {r:.3f}, amplification = {H:.1f}")
rI, rS = fN / 27.02, fN / 124.14
HI = 1 / math.sqrt((1 - rI**2)**2 + eta**2); HS = 1 / math.sqrt((1 - rS**2)**2 + eta**2)
ratio = HI / HS * (124.14 / 27.02)**2        # x = F H / k, k proportionnel à f^2 (même masse modale)
print(f"Rapport des vibrations problème/solution estimé : {ratio:.0f} ; COMSOL : {47.55/0.0541:.0f}")
