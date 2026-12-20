# 01 – Clé mixte M8 en flexion (statique linéaire)

## Problème
Un opérateur applique 150 N au bout d'une clé mixte M8, à 120 mm de la section étudiée.
La clé reste-t-elle dans le domaine élastique ?

## Modèle
- Géométrie 3D importée puis simplifiée (suppression des détails).
- Matériau : acier, E = 200 GPa, ν = 0,30, élastique linéaire.
- Conditions aux limites : tête encastrée côté écrou, effort de 150 N sur l'extrémité opposée.
- Maillage : tétraèdres libres (1,2 à 13,2 mm), 91 683 DDL, calcul en 16 s.

## Qualité du maillage
![Qualité du maillage](results/maillage_qualite.png)

Critère de dissymétrie : 1 = élément parfait. Qualité minimale 0,097, dans les mâchoires,
loin de la zone de contrainte maximale.

## Résultat
![Contrainte de von Mises](results/von_mises.png)

Contrainte de von Mises maximale ≈ 370 MPa, sur les bords du manche.

## Vérification analytique
Flexion simple : σ = Mf·c / I
- Mf = F × L = 150 × 0,12 = 18 N·m
- c = h/2 = 6,35 mm
- I = b·h³/12 = 3,035·10⁻¹⁰ m⁴ (section 12,7 × 1,78 mm)
- σ RDM = 376,6 MPa, σ COMSOL ≈ 370 MPa : écart de 2 %.

Script : [verification_analytique.py](verification/verification_analytique.py)

## Décision
- Acier de construction (Re ≈ 250 MPa) : coefficient de sécurité 0,66, la clé plastifie.
- Acier allié Cr-V (Re ≈ 800 MPa) : coefficient de sécurité 2,1, conforme.

La géométrie est validée avec un acier Cr-V trempé, comme les clés du commerce.

## Limites
- Le manche fait 1,8 mm d'épaisseur pour une taille d'élément max de 13,2 mm :
  une étude de convergence du maillage confirmera la valeur de 370 MPa.
- Vérifier que le maximum n'est pas une singularité au droit de l'encastrement.

## Fichiers
- `model/` : modèle COMSOL (.mph, sans solutions)
- `results/` : images exportées
- `verification/` : calcul analytique
- `rapport/` : rapport COMSOL complet
