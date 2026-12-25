# E03 bis : une cuve sous pression qui ne passe pas son épreuve

## 1. Problématique industrielle
Une cuve horizontale en tôle mince porte un trou d'homme, plusieurs piquages et repose sur deux berceaux, tous soudés directement sur la tôle. Elle doit passer l'épreuve hydraulique à 14,3 bar devant un inspecteur.

> **Question technique** : où la tôle est-elle la plus sollicitée, et comment rendre la cuve conforme **sans épaissir toute la tôle** ?

**Objectif** : von Mises sous Re = 265 MPa partout à l'épreuve, avec des renforts locaux uniquement.

## 2. Données d'entrée et hypothèses
| Donnée | Valeur |
|---|---|
| Virole | Ø 1 000 × 6 mm, longueur 3 000 mm, fonds elliptiques 2:1 de 6 mm |
| Ouvertures | trou d'homme DN500, piquages DN150, DN100, DN80 et DN50 |
| Appuis | 2 berceaux de 120°, l'un fixe, l'autre coulissant |
| Matériau | acier P265GH, Re = 265 MPa |
| Charges | épreuve 14,3 bar + poids de l'eau + poids propre |
| Hypothèses | coques sur surfaces moyennes, élastique linéaire, soudures non modélisées |

Les paramètres COMSOL sont dans [comsol/parametres.txt](comsol/parametres.txt).

## 3. Modèle numérique
| Épaisseurs (problème / solution) | Conditions aux limites |
|---|---|
| ![Ce qui change](results/E03b_epaisseurs.png) | ![Conditions aux limites](results/E03b_conditions_limites.png) |

| Où | Condition COMSOL |
|---|---|
| Toutes les faces mouillées | Charge sur la frontière : pression d'épreuve + hauteur d'eau |
| Semelle du berceau fixe | Contrainte fixe |
| Semelle du berceau coulissant | glissement libre dans l'axe de la cuve |
| Toutes les tôles | Charge de gravité |

**Maillage** : triangles de coque, raffinés aux raccords des piquages et aux cornes des berceaux. Les épaisseurs sont pilotées par le paramètre `renf` (0 = problème, 1 = solution), si bien que les deux cas ont le même maillage.

## 4. Résultats du modèle initial
| Zone (COMSOL, 14,3 bar) | von Mises (MPa) | Re/σ |
|---|---|---|
| Virole autour du trou d'homme | **916** | 0,29 |
| Col du trou d'homme | 626 | 0,42 |
| Virole au piquage DN150 | 430 | 0,62 |
| Virole aux piquages DN80 / DN100 / DN50 | 376 / 365 / 305 | 0,70 à 0,87 |
| Virole au-dessus des berceaux | 301 | 0,88 |
| Virole courante | 118 | 2,25 |

**Mécanisme** : chaque ouverture retire de la matière qui portait l'effort circonférentiel. Pour le trou d'homme, la coque mince fléchit en plus autour du grand trou (d/√(D·e) = 6,6). Aux cornes des berceaux, la réaction d'appui se concentre sur la tôle.

## 5. Vérification analytique
| Variable | Description | Valeur |
|---|---|---|
| $p$ | pression d'épreuve | 1,43 MPa |
| $R,\ D_i,\ e$ | rayon moyen, diamètre intérieur, épaisseur | 503 mm, 1 000 mm, 6 mm |
| $f$ | contrainte admissible d'épreuve, $R_e/1{,}05$ | 252 MPa |
| $d$ | diamètre du trou d'homme | 508 mm |
| $l_s$ | longueur efficace de compensation, $\sqrt{(D_i+e)\,e}$ | 78 mm |

$$\sigma_\theta=\frac{pR}{e} \qquad e_r=\frac{p\,D_i}{2f-p} \qquad A_{retirée}=d\,e_r \qquad A_{dispo}=2\,l_s\,(e-e_r)$$

| Vérification | Résultat |
|---|---|
| Virole courante (membrane) | 104 MPa analytique, contre 118 MPa COMSOL (+ poids de l'eau et appuis) |
| Trou d'homme sans renfort | $A_{retirée}$ = 1 443 mm², $A_{dispo}$ = 491 mm² : **non compensé** |
| Trou d'homme avec plaque de 12 mm | 491 + 1 865 = 2 355 mm² : **compensé** |

La compensation par surfaces, principe simplifié de l'EN 13445-3, rejoint le diagnostic de COMSOL. Script : [E03b_verification_analytique.py](verification/E03b_verification_analytique.py).

## 6. Solutions comparées
| Solution | Effet | Verdict |
|---|---|---|
| Épaissir toute la virole (8 à 10 mm) | traite la virole, mais coûte cher et ne règle pas le col ni les cornes de berceau | non retenue, non calculée |
| **Renforts locaux** : plaque de 12 mm autour du trou d'homme et col de 20 mm, plaques de 8-10 mm autour des piquages, cols épaissis, plaques d'appui sur les berceaux | matière ajoutée seulement aux ouvertures et aux appuis | **retenue, calculée** |

## 7. Modèle optimisé et validation
![Problème à gauche, solution à droite](results/E03b_probleme_solution.png)
![Rotation complète](results/E03b_tour.gif)

| Zone (COMSOL, 14,3 bar) | Problème | Solution |
|---|---|---|
| Virole autour du trou d'homme | 916 | **240** |
| Col du trou d'homme | 626 | 186 |
| Virole au piquage DN150 | 430 | 159 |
| Virole aux petits piquages | 305 à 376 | 157 à 168 |
| Virole au-dessus des berceaux | 301 | 166 |
| Brides et boulons | 223 | 77 |
| Fonds elliptiques | 199 | 196 |
| **Maximum global** | **916** | **240 (Re/σ = 1,10)** |

Toutes les zones repassent sous Re, et aucune zone ne monte avec la solution.

## 8. Conclusion et préconisations
- **Cause** : les ouvertures et les appuis sont soudés sur une tôle de 6 mm sans compensation. Le maximum atteint 3,5 fois Re.
- **Solution** : renforts locaux uniquement. Le maximum passe de 916 à 240 MPa, avec la même tôle de 6 mm ailleurs.
- **Recommandations** :
  - la marge reste faible au trou d'homme (Re/σ = 1,10 à l'épreuve, soit 1,43 fois la pression de service) ; une plaque de 14 mm donnerait plus de marge ;
  - contrôler les soudures des piquages par ressuage ;
  - relever la déformée pendant l'épreuve.

## Annexe : refaire l'étude dans COMSOL
1. Assistant de modèle › 3D › **Coque** › Stationnaire.
2. Définitions globales › Paramètres : importer [parametres.txt](comsol/parametres.txt). Définitions › Variables : importer [variables.txt](comsol/variables.txt).
3. Géométrie : surfaces moyennes de la virole, des fonds, des cols, des brides et des berceaux.
4. Coque › Épaisseur et décalage : épaisseur = `dShell`, variable qui dépend de `renf`.
5. Matériau acier P265GH ; conditions aux limites comme dans le tableau du § 3.
6. Maillage › Triangulaire libre, plus fin aux raccords.
7. Étude › Balayage paramétrique sur `renf` = 0, 1, puis tracer von Mises (maximum des deux faces).
