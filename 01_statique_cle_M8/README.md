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

### Hypothèses
Le manche est assimilé à une poutre de section rectangulaire constante, en flexion simple,
dans le domaine élastique linéaire (hypothèse de Navier-Bernoulli : les sections planes restent planes).

### Variables
| Nom | Description | Valeur |
|---|---|---|
| F | Effort appliqué au bout de la clé | 150 N |
| Length | Bras de levier entre la section étudiée et le point d'application de l'effort | 0,12 m |
| ht | Hauteur de la section de la clé dans la direction de l'effort | 0,0127 m |
| b | Largeur de la section de la clé | 0,001778 m |
| Mf | Moment de flexion dans la section étudiée | calculé |
| c | Distance entre la fibre neutre et la fibre extrême | calculé |
| I | Moment quadratique de la section | calculé |
| σ_RDM | Contrainte normale maximale calculée par la RDM | calculé |
| σ_Sim | Contrainte de von Mises maximale donnée par COMSOL | ≈ 370 MPa |
| ε | Écart relatif entre simulation et théorie | calculé |

### Formules
- Moment de flexion : **Mf = F × Length**
- Distance fibre neutre – fibre extrême : **c = ht / 2**
- Moment quadratique d'une section rectangulaire : **I = b × ht³ / 12**
- Contrainte normale maximale : **σ_RDM = Mf × c / I**
- Écart relatif : **ε = |σ_Sim − σ_RDM| / σ_RDM × 100**

### Application numérique
- Mf = 150 × 0,12 = **18 N·m**
- c = 0,0127 / 2 = **6,35 × 10⁻³ m**
- I = 0,001778 × 0,0127³ / 12 = **3,035 × 10⁻¹⁰ m⁴**
- σ_RDM = 18 × 6,35 × 10⁻³ / 3,035 × 10⁻¹⁰ = **376,6 MPa**

### Comparaison
- σ_RDM = **376,6 MPa**
- σ_Sim ≈ **370 MPa**
- ε = |370 − 376,6| / 376,6 × 100 ≈ **1,8 %**

Un écart inférieur à 5 % valide le modèle : les conditions aux limites, le chargement
et le matériau sont cohérents avec la théorie des poutres.

Script de vérification : [verification_analytique.py](verification/verification_analytique.py)

## Décision
- Acier de construction (S235 (acier de construction, norme EN 10025) : Re = 235 MPa, d'où CS = 235 / 370 = 0,64), la clé plastifie.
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
