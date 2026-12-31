# Clé mixte M8 : tenue en flexion sous l'effort de serrage

## 1. Le problème
Un opérateur qui force sur une clé mixte M8 la fait travailler en flexion : si la contrainte dépasse la limite élastique de l'acier, la clé se tord de façon permanente.

> **Question technique** : la clé tient-elle l'effort de serrage d'un opérateur avec une marge suffisante, et quel matériau choisir ?

**Objectif** : une contrainte de von Mises au plus égale à la moitié de la limite élastique (coefficient de sécurité de 2).

## 2. Données et hypothèses
- **Chargement** : effort de 150 N appliqué en bout de clé, bras de levier de 120 mm jusqu'à la section étudiée.
- **Conditions aux limites** : tête côté fourche encastrée sur l'écrou.
- **Matériau de référence** : acier de construction « Structural steel » (bibliothèque COMSOL), E = 200 GPa, ν = 0,30, Re = 350 MPa.
- **Comportement** : élastique linéaire, petites déformations, chargement statique.
- **Critère de dimensionnement** : contrainte équivalente de von Mises ≤ Re / CS, avec un coefficient de sécurité cible **CS = 2** (outil manuel exposé aux surcharges).

## 3. Modèle éléments finis
| Géométrie 3D | Maillage |
|---|---|
| ![Géométrie 3D](results/model_3D.jpg) | ![Maillage](results/maillage.jpg) |
| Clé importée puis simplifiée, vis encastrée côté fourche | Tétraèdres libres, 91 683 DDL, éléments de 1,2 à 13,2 mm |

## 4. Résultats
![Contrainte de von Mises](results/von_mises_acier.png)

La **zone critique** se situe sur les fibres supérieure et inférieure du manche, au raccordement avec la tête côté fourche, là où le moment de flexion est maximal.

### Relevé en zone critique
![Relevé au marqueur](results/preuve_sigma_sim.png)

Contrainte de von Mises sur la fibre extrême (z = 6,37 mm ≈ ht/2) : **σ_Sim = 329,4 MPa**.

## 5. Justification analytique (RDM)
Modèle : poutre de section rectangulaire en flexion simple (Navier-Bernoulli).

| Nom | Expression | Valeur | Description |
|---|---|---|---|
| F | donnée | 150 N | Effort appliqué en bout de clé |
| Length | donnée | 0,12 m | Bras de levier jusqu'à la section étudiée |
| ht | donnée | 12,7 mm | Hauteur de la section dans la direction de l'effort |
| b | donnée | 1,778 mm | Épaisseur de la section |
| Mf | F × Length | 18 N·m | Moment fléchissant |
| c | ht / 2 | 6,35 mm | Distance fibre neutre – fibre extrême |
| I | b × ht³ / 12 | 3,035 × 10⁻¹⁰ m⁴ | Moment quadratique |
| σ_RDM | Mf × c / I | 376,6 MPa | Contrainte normale maximale |
| σ_Sim | relevé COMSOL | 329,4 MPa | Contrainte de von Mises en zone critique |
| ε | \|σ_Sim − σ_RDM\| / σ_RDM | 12,5 % | Écart simulation / théorie |

L'ordre de grandeur est validé. Le modèle RDM, à section constante, est conservatif : dans le raccordement, la section s'élargit et la contrainte réelle est plus faible. Le dimensionnement est mené sur la valeur relevée σ_Sim.

Calcul reproductible : [verification_analytique.py](verification/verification_analytique.py)

## 6. Vérification de la tenue et choix du matériau
| Nom | Expression | Acier de construction | Acier 50CrV4 trempé-revenu |
|---|---|---|---|
| Re | donnée | 350 MPa | ≥ 800 MPa (EN 10083) |
| CS | Re / σ_Sim | 1,06 | 2,43 |
| F_lim | F × CS | 159 N | 364 N |
| F_adm | F × Re / (2 × σ_Sim) | **80 N** | **182 N** |
| Verdict | F_adm ≥ 150 N | **Non conforme** | **Conforme** |

- **F_lim** : effort en bout de clé provoquant le début de plastification.
- **F_adm** : effort admissible en service avec le coefficient de sécurité cible CS = 2.

| Acier de construction (échelle 0 – 350 MPa) | Acier 50CrV4 (échelle 0 – 800 MPa) |
|---|---|
| ![Acier de construction](results/von_mises_acier.png) | ![Acier 50CrV4](results/von_mises_CrV.png) |
| Zone critique en rouge : limite élastique atteinte | Manche à moins de la moitié de Re |

## 7. Préconisations
**Solution retenue – changement de matériau** : acier allié au chrome-vanadium **50CrV4 trempé-revenu**. La géométrie est conservée, l'effort admissible passe de 80 N à 182 N.

**Alternative – renforcer la section en conservant l'acier de construction.** La contrainte de flexion varie en σ = 6·Mf / (b·ht²). Pour ramener σ à Re / 2 = 175 MPa :
- épaisseur du manche portée de 1,8 mm à **3,4 mm** (b × 329,4 / 175), ou
- hauteur du manche portée de 12,7 mm à **17,5 mm** (ht × √(329,4 / 175)).

Ces options augmentent la masse et l'encombrement de la clé (accès aux écrous plus difficile) : elles sont moins intéressantes que le changement de matériau.

**Détail de conception** : augmenter le rayon de raccordement entre le manche et la tête pour réduire la concentration de contraintes dans la zone critique.

## 8. Conclusion
- En acier de construction, la clé tient l'effort nominal, mais plastifie dès **159 N** : un écrou grippé ou un opérateur qui force suffit à la déformer définitivement.
- En **50CrV4 trempé-revenu**, la clé supporte **182 N en service** avec un coefficient de sécurité de 2, et ne plastifie qu'au-delà de **364 N**.
- **La géométrie actuelle est validée avec l'acier 50CrV4**, solution retenue par les fabricants de clés.


## Annexe : refaire l'étude dans COMSOL, clic par clic
1. **Assistant de modèle** › 3D › Mécanique des structures › **Mécanique du solide** › Stationnaire.
2. **Géométrie** › *Importer* le fichier de la clé, puis *Construire tout*. Unité de longueur : mm.
3. **Matériaux** › *Ajouter un matériau* › Bibliothèque › *Structural steel* (E = 200 GPa, ν = 0,30) ; renseigner Re = 350 MPa.
4. **Mécanique du solide** :
   - clic droit › **Encastrement**, sélection des faces intérieures de la fourche en contact avec l'écrou ;
   - clic droit › **Chargement sur frontière**, sélection de la face d'extrémité du manche, type *Force totale*, 150 N dans la direction de serrage.
5. **Maillage** › *Tétraédrique libre* › *Construire tout* : éléments de 1,2 à 13,2 mm, 91 683 degrés de liberté.
6. **Étude › Calculer**.
7. **Résultats** :
   - contrainte de von Mises en MPa, plage de couleurs 0 – 350 ;
   - *Valeurs dérivées › Évaluation ponctuelle* sur la fibre extrême du manche, au raccordement avec la tête, pour relever σ_Sim.
8. **Solution** : dans *Matériaux*, remplacer la limite élastique par celle du 50CrV4 trempé-revenu (800 MPa), passer l'échelle à 0 – 800 MPa, puis comparer les deux cartes de contrainte.
