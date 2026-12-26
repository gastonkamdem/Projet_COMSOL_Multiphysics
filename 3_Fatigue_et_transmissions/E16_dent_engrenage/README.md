# E16 : un pignon de réducteur qui perd ses dents

## 1. Problématique industrielle
Le pignon d'un réducteur de convoyeur perd une dent après quelques mois. La cassure part toujours du pied de la dent. Le réducteur ne peut pas changer : même entraxe, mêmes arbres, même couple.

> **Question technique** : pourquoi la dent casse-t-elle au pied, et quelle denture tient dans le même réducteur ?

**Objectif** : une contrainte de pied de dent sous l'admissible en fatigue, avec un coefficient de sécurité de 1,5, sans changer l'entraxe.

## 2. Données d'entrée et hypothèses
| Donnée | Valeur |
|---|---|
| Engrenage | denture droite, module 3, pignon de 20 dents, roue de 40 dents, largeur 30 mm, entraxe 90,1 mm |
| Couple sur le pignon | 400 N·m |
| Matériau | acier 18CrNiMo7-6 cémenté, limite de fatigue en pied σ_FE = 1 000 MPa (non grenaillé) |
| Facteurs de service | K = K_A × K_V × K_Fβ = 1,25 × 1,10 × 1,20 = 1,65 |
| Critère | contrainte nominale au pied ≤ σ_FE / (1,5 K) = **404 MPa** |
| Hypothèses | 2D en déformations planes, élastique linéaire, contact sans frottement |

## 3. Modèle numérique
| Paire complète | Profils comparés |
|---|---|
| ![Paire complète](results/E16_paire_vue.png) | ![Profils](results/E16_profils.png) |

![Conditions aux limites](results/E16_CL_interface.png)

| Où | Condition COMSOL |
|---|---|
| Alésage de la roue | Contrainte fixe |
| Alésage du pignon | Connecteur rigide, petite rotation imposée |
| Flancs en prise | Paire de contact, sans frottement |

**Maillage** : triangles de 0,1 mm sur les flancs et dans les congés de pied. Les profils sont générés à la cote par la cinématique de taillage ([geometrie](geometrie), [gear_pair.py](scripts/gear_pair.py)).

## 4. Résultats du modèle initial (outil à faible arrondi, sans déport)
| Grandeur (COMSOL, 400 N·m) | Valeur |
|---|---|
| Contrainte au pied, deux dents en prise | 138 à 260 MPa |
| Contrainte au pied, **une seule dent en prise** | **516 MPa > 404 MPa admissible** |
| Coefficient de sécurité en fatigue | 1 000 / (516 × 1,65) = **1,17** |

**Mécanisme** : quand une seule dent porte tout l'effort, la contrainte au pied double. Le congé de pied, de faible rayon (0,1 m), concentre la contrainte. Une fissure de fatigue s'amorce à chaque passage et la dent casse.

## 5. Vérification analytique (ISO 6336-3, méthode B)
| Variable | Description | Valeur |
|---|---|---|
| $F_t$ | effort tangentiel, $2T/d$ | 13,3 kN |
| $b,\ m$ | largeur, module | 30 mm, 3 mm |
| $Y_F$ | facteur de forme | 1,79 (A), 1,27 (C) |
| $Y_S$ | facteur de concentration de contrainte | 2,00 (A), 2,12 (C) |
| $\rho_F$ | rayon du congé de pied | 1,24 mm (A), 1,43 mm (C) |

$$\sigma_{F0}=\frac{F_t}{b\,m}\,Y_F\,Y_S \qquad S_F=\frac{\sigma_{FE}}{\sigma_{F0}\,K}$$

| Denture | ISO 6336 $\sigma_{F0}$ | COMSOL (pic) | Écart |
|---|---|---|---|
| A : origine (ρ = 0,1 m, x = 0) | 529 MPa | 516 MPa | −2,6 % |
| B : arrondi plein (ρ = 0,38 m), sans déport | 429 MPa | ≈ 464 MPa (dent seule, voir § 6) | +8 % |
| C : arrondi plein + déport x = +0,3 | 400 MPa | 366 MPa | −8,5 % |

La norme et COMSOL concordent à moins de 9 %. Script : [iso6336.py](scripts/iso6336.py).

## 6. Solutions comparées (même entraxe, même couple)
Les trois dentures ont d'abord été calculées par COMSOL avec un **modèle de dent seule** (même maillage, effort au point de contact unique HPSTC, 300 N·m). Le modèle de la paire complète a ensuite servi pour A et C.

| Denture | Dent seule, 300 N·m (COMSOL) | Rapport à A | Paire complète, 400 N·m | S_F | Verdict |
|---|---|---|---|---|---|
| A : origine | 430 MPa | 1,00 | 516 MPa (COMSOL) | 1,17 | non conforme |
| B : arrondi plein (ρ = 0,38 m) | 387 MPa | 0,90 | ≈ 464 MPa (516 × 0,90) | 1,31 | **insuffisant** |
| **C : arrondi plein + déport ±0,3** | 359 MPa | 0,83 | **366 MPa (COMSOL)** | **1,66** | **retenue** |
| Grenaillage seul sur A | – | – | 516 MPa | ≈ 1,3 à 1,4 (σ_FE + 10 à 20 %, ordre de grandeur) | insuffisant |

L'arrondi plein seul (B) gagne 10 %, ce qui ne suffit pas. Il faut aussi le déport (C) pour épaissir le pied.

## 7. Modèle optimisé et validation
![Avant / après](results/E16_comparaison_avant_apres.gif)
![Contrainte au pied pendant l'engrènement](results/E16_contrainte_engrenement.png)

| Grandeur (COMSOL, 400 N·m) | A : origine | C : solution |
|---|---|---|
| Pic de contrainte au pied | 516 MPa | **366 MPa (−29 %)** |
| Coefficient de sécurité en fatigue | 1,17 | **1,66** |
| Entraxe | 90,1 mm | 90,1 mm (déports opposés) |

La contrainte reste sous l'admissible pendant tout le passage de la dent.

## 8. Conclusion et préconisations
- **Cause** : un congé de pied trop petit, avec une seule dent en prise. La contrainte au pied atteint 128 % de l'admissible et la dent casse en fatigue.
- **Solution** : un outil à arrondi de tête plein et un déport de +0,3 sur le pignon (−0,3 sur la roue). La contrainte baisse de 29 % et le coefficient de sécurité atteint 1,66, dans le même réducteur.
- **Recommandations** :
  - contrôler la portée de denture au montage (K_Fβ) ;
  - vérifier aussi la pression de contact (pitting, ISO 6336-2), qui n'est pas traitée ici ;
  - le grenaillage reste un complément, pas une solution à lui seul.

## Annexe : refaire l'étude dans COMSOL
1. Assistant de modèle › **2D** › Mécanique du solide (déformations planes) › Stationnaire.
2. Géométrie : Polygones importés depuis [geometrie](geometrie), roue placée à l'entraxe, puis Constituer un assemblage.
3. Conditions aux limites comme dans le tableau du § 3.
4. Maillage › Taille 0,1 mm sur les flancs et les pieds de dent.
5. Balayage paramétrique sur la rotation imposée (pour obtenir le couple) et sur la position d'engrènement.
6. Tracer la 1re contrainte principale au pied, puis interpoler au couple de service ([pair_post.py](scripts/pair_post.py)).
