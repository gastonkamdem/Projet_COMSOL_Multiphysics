# E38 : té de mélange qui fissure là où l'eau chaude rencontre l'eau froide

## 1. Le problème
Dans un réseau d'eau chaude industrielle, une conduite Ø80 transporte de l'eau à 80 °C. Un piquage Ø50 y injecte de l'eau froide à 15 °C pour régler la température. Après quelques années, des **fissures** apparaissent dans la paroi de la conduite, juste en aval du té, alors que la pression est faible.

La cause suspectée est la **fatigue thermique** : la paroi est léchée tour à tour par de l'eau froide et de l'eau chaude. Chaque écart de température la contracte puis la dilate. C'est un problème connu des centrales et des réseaux de chaleur.

> **Question technique** : quelle température voit réellement la paroi en aval du té, et comment injecter l'eau froide pour qu'elle ne touche plus la paroi, avec les mêmes débits ?

## 2. Données et hypothèses
| Nom | Description | Valeur |
|---|---|---|
| $D$, $U_m$, $T_h$ | Conduite principale : diamètre intérieur, vitesse, température | 80 mm ; 1 m/s ; 80 °C |
| $d$, $U_b$, $T_c$ | Piquage : diamètre intérieur, vitesse, température | 50 mm ; 1 m/s ; 15 °C |
| Eau | $\rho$ = 990 kg/m³, $\mu$ = 5,5·10⁻⁴ Pa·s, $k$ = 0,64 W/(m·K), $c_p$ = 4 180 J/(kg·K) | propriétés constantes |
| Écoulement | Turbulent ($Re \approx$ 144 000 dans la conduite), modèle k-ε avec lois de paroi, stationnaire | — |
| Paroi | Adiabatique ; on relève la température de l'eau au contact de la paroi | — |

## 3. Modèle éléments finis
![Modèle, conditions aux limites et maillage](results/E38_modele_conditions_maillage.png)

| Où | Nœud COMSOL | Ce qu'il représente |
|---|---|---|
| Entrée de la conduite | **Entrée**, vitesse `Um` ; **Température** `Th` | Eau chaude à 80 °C |
| Entrée du piquage | **Entrée**, vitesse `Ub` ; **Température** `Tc` | Eau froide à 15 °C |
| Sortie | **Sortie**, pression 0 ; **Flux sortant convectif** | L'eau mélangée quitte le modèle |
| Plan vertical médian | **Symétrie** | Seule la moitié du té est calculée |
| Canne d'injection (solution) | **Paroi intérieure** | Le piquage prolongé jusqu'à l'axe de la conduite |

Les deux modèles ont exactement la même géométrie et le même maillage, soit 26 700 éléments avec des couches limites le long des parois. Seule la condition **Paroi intérieure** sur la canne est ajoutée dans la solution.

## 4. Résultats du problème, puis comparaison avec la solution
La solution prolonge le piquage par une **canne d'injection** qui descend jusqu'à l'axe de la conduite. L'eau froide est lâchée au centre de l'écoulement chaud, et non plus contre la paroi. Les débits, les températures et la conduite restent les mêmes.

![Plan de symétrie, problème et solution](results/E38_probleme_solution_plan_symetrie.png)

*Température de l'eau dans le plan vertical médian (15 – 80 °C), calcul COMSOL.*

![Sections successives, problème et solution](animations/E38_sections_probleme_solution.gif)

*Section de la conduite qui avance de −40 à +480 mm du piquage. Valeurs calculées par COMSOL ; seul le déplacement de la section est une animation (cinématique).*

**Lecture** :
- **Problème** : le jet froid du piquage est couché par l'écoulement chaud et reste plaqué contre la paroi, sur le haut de la conduite, sur toute la longueur modélisée. La paroi voit de l'eau à **15 °C** là où, un peu plus loin, elle voit de l'eau à 80 °C.
- **Solution** : l'eau froide sort au centre. Elle se mélange dans le cœur de l'écoulement avant d'atteindre la paroi, qui reste **au-dessus de 60 °C**.

| Grandeur (calcul COMSOL) | Problème (piquage droit) | Solution (canne au centre) |
|---|---|---|
| Température minimale de la paroi de la conduite | 15,1 °C | **59,8 °C** |
| Écart de température sur la paroi | 65,1 K | **20,2 K** (÷ 3,2) |
| Température de mélange en sortie | 61,9 °C | 61,9 °C |

La température de sortie est la même dans les deux cas : le bilan d'énergie ne change pas. Ce qui change, c'est l'endroit où le mélange se fait, contre la paroi ou au centre.

## 5. Vérification analytique
Variables : $\dot m_h = \rho U_m \pi D^2/4$ et $\dot m_c = \rho U_b \pi d^2/4$ sont les débits massiques chaud et froid. $E$ = 193 GPa, $\alpha$ = 16·10⁻⁶ K⁻¹ et $\nu$ = 0,3 sont le module d'Young, la dilatation et le coefficient de Poisson de l'inox 316L.

| Grandeur | Formule | Analytique | COMSOL |
|---|---|---|---|
| Débit total | $\dot m_h + \dot m_c$ | 6,92 kg/s | 6,81 kg/s |
| Température de mélange | $T_{mix} = \dfrac{\dot m_h T_h + \dot m_c T_c}{\dot m_h + \dot m_c}$ | 61,7 °C | 61,9 °C |
| Reynolds de la conduite | $Re = \rho U_m D/\mu$ | 144 000 : turbulent | modèle k-ε |
| Contrainte thermique, ordre de grandeur (paroi bridée) | $\sigma = \dfrac{E\,\alpha\,\Delta T}{1-\nu}$ | 287 MPa (problème) ; 89 MPa (solution) | — |

- **Bilan** : le débit et la température de mélange sont retrouvés à 1,6 % et 0,2 °C près. Le petit écart de débit vient du maillage grossier près des parois.
- **Fatigue** : 287 MPa dépasse largement la limite d'endurance d'un inox austénitique, de l'ordre de 100 à 200 MPa. Chaque passage de l'eau froide consomme donc de la durée de vie. Avec la canne, 89 MPa reste en dessous. Ce calcul est une borne haute (paroi entièrement bridée) : il sert à comparer, pas à dimensionner.

Calcul reproductible : [verification_analytique.py](verification/verification_analytique.py)

## 6. Préconisations
- **Conception** : injecter l'eau froide par une canne qui débouche au centre de la conduite, ou par une buse orientée dans le sens de l'écoulement. Un simple piquage à 90° avec ces débits plaque l'eau froide contre la paroi.
- **Canne** : la canne elle-même voit l'écart de température. Elle doit être démontable et contrôlée, car c'est une pièce d'usure qui se remplace, contrairement à la conduite.
- **Suite de l'étude** : le modèle k-ε stationnaire donne la température moyenne. Les fluctuations rapides qui causent la fatigue demandent un calcul instationnaire (LES). Il faudrait aussi modéliser l'épaisseur de la paroi et le transfert de chaleur à travers elle, puis raffiner le maillage près des parois.

## 7. Conclusion
- **Cause** : avec un piquage droit, le jet d'eau froide reste plaqué contre la paroi de la conduite. La paroi passe de 15 à 80 °C sur quelques centimètres, d'où des contraintes thermiques de l'ordre de 290 MPa qui expliquent les fissures de fatigue.
- **Solution** : une canne d'injection jusqu'à l'axe. La paroi ne descend plus sous 60 °C et l'écart de température est divisé par 3, avec les mêmes débits.
- **Vérification** : débit et température de mélange retrouvés par le bilan à 1,6 % et 0,2 °C près.

## Annexe : refaire l'étude dans COMSOL, clic par clic
1. **Assistant de modèle** › 3D › Transfert de chaleur › Flux conjugué › Écoulement turbulent › **Turbulent, k-ε** › étude *Stationnaire avec initialisation de la distance à la paroi*. Unité de longueur : mm.
2. **Définitions globales › Paramètres** › *Charger depuis un fichier* : [parametres.txt](comsol/parametres.txt).
3. **Géométrie** :
   - **Cylindre** r = 40, h = 700, axe x, position (−200, 0, 0) : la conduite ;
   - **Cylindre** r = 25, h = 240, axe z, position (0, 0, 0) : le piquage, qui descend jusqu'à l'axe ;
   - **Union**, en gardant *Garder les frontières intérieures* : la surface du piquage à l'intérieur de la conduite sert de canne dans la solution ;
   - **Bloc** (y ≥ 0) et **Intersection** : on ne garde que la moitié.
4. **Matériaux** › *Matériau vierge* « Eau » avec les valeurs du tableau de la section 2.
5. **Écoulement turbulent** :
   - **Entrée** sur la face de la conduite (vitesse `Um`) et sur celle du piquage (vitesse `Ub`) ;
   - **Sortie**, pression 0 ;
   - **Symétrie** sur le plan y = 0 ;
   - solution seulement : **Paroi intérieure** sur la surface latérale du piquage située dans la conduite.
6. **Transfert de chaleur dans les fluides** :
   - **Température** `Th` et `Tc` sur les deux entrées ;
   - **Flux sortant convectif** sur la sortie ;
   - valeur initiale `Th`.
7. **Maillage** : *Contrôlé par la physique*, taille *Extrêmement grossier* (environ 27 000 éléments, couches limites comprises).
8. **Étude** : l'eau ayant des propriétés constantes, l'écoulement ne dépend pas de la température.
   - *Initialisation de la distance à la paroi* ;
   - **Stationnaire 1** avec *Transfert de chaleur* décoché ;
   - **Stationnaire 2** avec *Écoulement turbulent* décoché ;
   - **Calculer** (environ 4 à 5 min par modèle).
9. **Résultats** :
   - *Surface* de `T` sur les parois et le plan de symétrie ;
   - *Coupe* yz de `T`, avec un jeu de données *Miroir 3D* pour voir la conduite entière ;
   - *Minimum surfacique* et *Maximum surfacique* de `T` sur la paroi de la conduite ;
   - *Intégration* de `u*T` et `u` sur la sortie pour la température de mélange.

Modèles COMSOL : conservés sur le poste de travail. Toutes les images et l'animation sont des exports COMSOL ; seuls les titres et les étiquettes ont été ajoutés.
