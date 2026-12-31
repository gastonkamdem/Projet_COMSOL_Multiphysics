# E02 : une bride qui fuit alors que les vis sont serrées

## 1. Problématique industrielle
Une bride de tuyauterie DN100 PN16 fuit pendant l'épreuve hydraulique à 24 bar, alors que ses 8 vis M16 ont été serrées au couple prescrit. Resserrer plus fort risque de casser une vis sans traiter la cause.

> **Question technique** : pourquoi la bride fuit-elle, et comment la rendre étanche **avec les mêmes vis et le même couple** ?

**Objectif** : le joint doit garder une pression de contact d'au moins 15 MPa sur toute sa largeur à 24 bar. C'est le seuil d'étanchéité en service, valeur typique de l'EN 13555.

## 2. Données d'entrée et hypothèses
| Donnée | Valeur |
|---|---|
| Assemblage | bride DN100 PN16, 8 vis M16 classe 8.8 (Re = 640 MPa) |
| Serrage | 100 N·m à sec, K = 0,29, soit une précharge de 21,6 kN par vis |
| Pressions | service 16 bar, épreuve 24 bar |
| Joint (problème) | plat 115 × 162 mm |
| Hypothèses | statique, élastique linéaire, secteur d'une vis avec symétries, joint en matériau souple |

## 3. Modèle numérique
| Géométrie 3D | Conditions aux limites |
|---|---|
| ![Modèle 3D](results/E02_modele_3D.png) | ![Conditions aux limites](results/E02_CL_interface.png) |

| Où | Condition COMSOL |
|---|---|
| Faces de coupe du secteur | Symétrie |
| Plan médian du joint (bride d'en face) | Symétrie |
| Section médiane de la vis | Déplacement prescrit vertical (serrage), ajusté pour obtenir la précharge |
| Tube, alésage et bord du joint | Charge sur la frontière : pression de l'eau |
| Bout du tube | Charge sur la frontière : effet de fond |
| Écrou / bride, joint / bride | Continuité (Constituer un assemblage) |

| Maillage du problème (25 888 éléments, secteur d'une vis) | Maillage de la solution (22 249 éléments) |
|---|---|
| ![Maillage problème](results/E02_maillage_probleme.png) | ![Maillage solution](results/E02_maillage_solution.png) |

## 4. Résultats du modèle initial
![Mise en pression, bride plate](results/E02_initial_mise_en_pression.gif)

Résultats calculés par COMSOL (balayage de pression) :

| Pression | Contact moyen du joint | Contact au bord intérieur (entre vis) |
|---|---|---|
| 0 bar (montage) | 16,8 MPa | 6,1 MPa |
| 16 bar (service) | 15,2 MPa | 3,6 MPa |
| 24 bar (épreuve) | 14,4 MPa | **2,3 MPa** |
| 40 bar | 12,8 MPa | **−0,4 MPa : décollement** |

**Mécanisme** : la bride plate pivote autour des vis sous la pression. Le bord intérieur du joint, côté eau, se desserre en premier. Dès le montage, il n'est serré qu'à 6 MPa, sous le seuil de 15 MPa : l'eau passe à l'épreuve.

## 5. Vérification analytique (bilan des efforts)
| Variable | Description | Valeur |
|---|---|---|
| $T$ | couple de serrage | 100 N·m |
| $K$ | coefficient de couple à sec | 0,29 |
| $d$ | diamètre nominal des vis | 16 mm |
| $n$ | nombre de vis | 8 |
| $A_g$ | surface du joint | 10 225 mm² (problème), 5 218 mm² (solution) |
| $A_p$ | surface soumise à l'effet de fond | $\pi\,d_{g1}^2/4$ |
| $\Phi$ | facteur de charge de l'assemblage (COMSOL) | 0,035 (problème), 0,53 (solution) |
| $Q_{min}$ | seuil d'étanchéité | 15 MPa |

$$F_p = \frac{T}{K\,d} \qquad Q(p) = \frac{n\,F_p-(1-\Phi)\,p\,A_p}{A_g} \qquad p_{fuite} = \frac{n\,F_p - Q_{min}\,A_g}{(1-\Phi)\,A_p}$$

| Grandeur | Analytique | COMSOL |
|---|---|---|
| Précharge par vis | 21,6 kN | 21,45 kN (écart 0,7 %) |
| Contrainte dans la vis | 137 MPa, soit 21 % de Re | – |
| Contact moyen à 24 bar (problème) | 14,4 MPa | 14,4 MPa |
| Pression de fuite (problème) | **18,2 bar : fuite à l'épreuve** | décollement local du bord intérieur |
| Pression de fuite (solution) | **129 bar : étanche** | 29,5 MPa de contact moyen à 24 bar |

Le bilan moyen confirme la fuite. COMSOL montre en plus qu'elle démarre au bord intérieur, bien avant la moyenne, à cause de la rotation de la bride. Script : [E02_verification_analytique.py](scripts/E02_verification_analytique.py).

## 6. Solutions comparées (mêmes vis, même couple)
| Solution | Effet attendu | Verdict |
|---|---|---|
| S1 : serrer deux fois plus (41,5 kN par vis, 42 % de Re) | calcul COMSOL : contact au bord intérieur 9,6 MPa à 24 bar, toujours sous 15 MPa | rejetée : la rotation de la bride demeure, et les vis et le joint sont plus chargés |
| S2 : joint épais (3 mm au lieu de 1 mm), même précharge | calcul COMSOL à 24 bar : contact moyen 14,8 MPa, contact minimal 9,1 MPa (contre 14,4 et 2,2 MPa à l'origine, même critère) | rejetée : moyenne toujours sous 15 MPa, et un joint épais flue dans le temps |
| **S3 : bride à collerette + joint étroit (140 × 162) près des vis** | bride plus rigide en rotation et surface de joint réduite de moitié | **retenue** |

## 7. Modèle optimisé et validation
![Problème à gauche, solution à droite](results/E02_probleme_solution.png)

![Mise en pression, problème à gauche, solution à droite](results/E02_mise_en_pression.gif)

| Grandeur (24 bar) | Problème | Solution |
|---|---|---|
| Contact moyen du joint | 14,4 MPa | **29,5 MPa** |
| Contact minimal (bord intérieur) | 2,3 MPa | **≈ 24 MPa** |
| Effort de vis | 21,6 kN | 23,9 kN (+11 %, 23 % de Re) |
| Pression de fuite estimée | 18 bar | 129 bar |
| Masse (secteur d'une vis calculé, bride + joint + vis) | 0,493 kg | 0,506 kg (**+2,6 %**) |

Le joint reste au-dessus de 15 MPa partout, jusqu'à 40 bar et au-delà. La vis reprend un peu plus d'effort, mais reste loin de sa limite.

## 8. Conclusion et préconisations
- **Cause** : c'est la rotation de la bride plate, et non le couple, qui desserre le bord intérieur du joint.
- **Solution** : bride à collerette avec un joint à portée réduite près des vis. Le contact est doublé et la pression de fuite multipliée par 7, avec les mêmes vis et le même couple.
- **Recommandations** :
  - serrer en croix en 3 passes, en contrôlant l'effort de vis plutôt que le couple (clé hydraulique ou rondelles indicatrices) ;
  - resserrer après la première montée en température.

## Annexe : refaire l'étude dans COMSOL
1. Assistant de modèle › 3D › **Mécanique du solide** › Stationnaire.
2. Géométrie : profil de bride en révolution sur un secteur, joint, vis et écrou, puis Constituer un assemblage.
3. Matériaux : acier pour la bride, le tube et la vis ; matériau souple pour le joint.
4. Conditions aux limites comme dans le tableau du § 3.
5. Calculer une fois avec un petit raccourcissement de vis, lire l'effort, puis ajuster par règle de trois pour obtenir 21,6 kN.
6. Étude › Paramètres auxiliaires : balayage de la pression de 0 à 40 bar, puis tracer la pression de contact du joint.
