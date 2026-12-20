# 01 – Clé mixte M8 en flexion (statique linéaire)

## Problème
Un opérateur applique 150 N au bout d'une clé mixte M8, à 120 mm de la section étudiée.
La clé reste-t-elle dans le domaine élastique, et quel acier faut-il choisir ?

## Modèle
- Géométrie 3D importée puis simplifiée (suppression des détails).
- Matériau : « Structural steel » de la bibliothèque COMSOL, E = 200 GPa, ν = 0,30, élastique linéaire.
- Conditions aux limites : tête côté fourche encastrée sur l'écrou, effort de 150 N sur l'extrémité opposée.
- Maillage : tétraèdres libres (1,2 à 13,2 mm), 91 683 DDL, calcul en 16 s.

## Qualité du maillage
![Qualité du maillage](results/maillage_qualite.png)

Critère de dissymétrie : 1 = élément parfait. Qualité minimale 0,097, dans les mâchoires,
loin de la zone de contrainte maximale.

## Résultat
![Contrainte de von Mises](results/von_mises.png)

Les contraintes les plus élevées se situent sur les bords supérieur et inférieur du manche
(fibres extrêmes en flexion), au raccordement avec la tête côté fourche.

### Valeur relevée
![Valeur relevée au marqueur](results/preuve_sigma_sim.png)

Contrainte de von Mises relevée au marqueur sur la fibre extrême du manche :
**σ_Sim = 329,4 MPa**, au point x = −35,9 mm, y ≈ 0, z = 6,37 mm.
La cote z = 6,37 mm correspond à la demi-hauteur de la section (c = 6,35 mm) :
le point est bien sur la fibre extrême.

## Vérification analytique

### Hypothèses
Le manche est assimilé à une poutre de section rectangulaire constante, en flexion simple,
dans le domaine élastique linéaire (hypothèse de Navier-Bernoulli : les sections planes restent planes).

| Nom | Expression | Valeur | Description |
|---|---|---|---|
| F | donnée | 150 N | Effort appliqué au bout de la clé |
| Length | donnée | 0,12 m | Bras de levier entre la section étudiée et le point d'application de l'effort |
| ht | donnée | 0,0127 m | Hauteur de la section de la clé dans la direction de l'effort |
| b | donnée | 0,001778 m | Largeur de la section de la clé |
| Mf | F × Length | 18 N·m | Moment de flexion dans la section étudiée |
| c | ht / 2 | 6,35 × 10⁻³ m | Distance entre la fibre neutre et la fibre extrême |
| I | b × ht³ / 12 | 3,035 × 10⁻¹⁰ m⁴ | Moment quadratique de la section |
| σ_RDM | Mf × c / I | 376,6 MPa | Contrainte normale maximale calculée par la RDM |
| σ_Sim | relevée au marqueur COMSOL | 329,4 MPa | Contrainte de von Mises sur la fibre extrême du manche |
| ε | \|σ_Sim − σ_RDM\| / σ_RDM × 100 | 12,5 % | Écart relatif entre simulation et théorie |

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
- σ_Sim = **329,4 MPa**
- ε = |329,4 − 376,6| / 376,6 × 100 = **12,5 %**

L'ordre de grandeur est confirmé, mais l'écart dépasse 5 %. Le point relevé se trouve
dans le raccordement entre le manche et la tête, où la section s'élargit progressivement,
alors que la RDM suppose une section constante située exactement à 120 mm de l'effort :
la simulation y donne logiquement une contrainte plus faible.

À la fibre extrême, en flexion pure, seule la contrainte normale existe : la contrainte
de von Mises est alors égale à la contrainte normale, ce qui rend la comparaison possible.

Script de vérification : [verification_analytique.py](verification/verification_analytique.py)

## Décision : choix du matériau

### Variables
| Nom | Expression | Valeur | Description |
|---|---|---|---|
| Re_acier | donnée | 350 MPa | Limite élastique de l'acier de construction « Structural steel » (bibliothèque COMSOL, 20 °C) |
| Re_CrV | donnée | ≥ 800 MPa | Limite élastique de l'acier chrome-vanadium 50CrV4 trempé-revenu (EN 10083, valeur conservatrice) |
| σ_Sim | relevée au marqueur COMSOL | 329,4 MPa | Contrainte de von Mises sur la fibre extrême du manche |
| CS | Re / σ_Sim | ci-dessous | Coefficient de sécurité vis-à-vis de la limite élastique |
| F_lim | F × CS | ci-dessous | Effort au bout de la clé provoquant le début de plastification |

### Formules
- **CS = Re / σ_Sim** : la pièce reste élastique si CS > 1.
- **F_lim = F × CS** : en élasticité linéaire, la contrainte est proportionnelle à l'effort.

### Application numérique
| Acier | Re | CS | F_lim |
|---|---|---|---|
| Acier de construction | 350 MPa | 350 / 329,4 = **1,06** | 150 × 1,06 = **159 N** |
| Acier chrome-vanadium | 800 MPa | 800 / 329,4 = **2,43** | 150 × 2,43 = **364 N** |

### Observation
En élasticité linéaire et sous effort imposé, la contrainte dépend de la géométrie et du chargement,
pas du matériau : les deux aciers subissent la même contrainte. Pour comparer leur tenue,
l'échelle de couleurs de chaque carte va de 0 à la limite élastique Re de l'acier :
le rouge signifie que la limite est atteinte.

![Von Mises – acier de construction](results/von_mises_acier.png)

Acier de construction : les bords du manche, au raccordement avec la tête, sont en rouge foncé.
La contrainte y atteint la limite élastique.

![Von Mises – acier chrome-vanadium](results/von_mises_CrV.png)

Acier chrome-vanadium : le manche reste dans le bleu et le vert-bleu,
à moins de la moitié de la limite élastique.

### Conclusion
- L'acier de construction tient l'effort nominal de 150 N, mais avec une marge quasi nulle
  (CS = 1,06) : la clé plastifie dès 159 N, soit 6 % au-dessus de l'effort nominal.
  Un opérateur qui force, un écrou grippé ou un choc suffisent à la déformer définitivement.
- Pour un outil manuel, on vise un coefficient de sécurité d'au moins 1,5 à 2.
- **Recommandation : acier chrome-vanadium trempé-revenu** (CS = 2,43, plastification à 364 N),
  comme pour les clés du commerce.

## Limites
- L'écart de 12,5 % avec la RDM est à confirmer en relevant la contrainte exactement
  à 120 mm de l'effort, dans la partie à section constante du manche.
- Le manche fait 1,8 mm d'épaisseur pour une taille d'élément max de 13,2 mm :
  une étude de convergence du maillage confirmera la valeur relevée.
- Des contraintes plus élevées apparaissent près de l'encastrement (vis soudée à la clé) :
  ce sont des effets locaux de la condition d'appui, non représentatifs du manche.
- Calcul élastique linéaire : un calcul élastoplastique donnerait l'étendue réelle
  de la zone plastifiée au-delà de 159 N pour l'acier de construction.

## Fichiers
- `model/` : modèle COMSOL (.mph, sans solutions)
- `results/` : images exportées et valeur relevée
- `verification/` : calcul analytique (Python)
- `rapport/` : rapport COMSOL complet

