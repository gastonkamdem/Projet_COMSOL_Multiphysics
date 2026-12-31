# Chape en U : tenue de l'ancrage d'un vérin hydraulique

## 1. Le problème
Une chape en U boulonnée sur un châssis reçoit l'œil de tige d'un vérin de levage. Dans sa conception initiale, la pièce est compacte et légère : oreilles de 10 mm, étroites autour de l'axe, raccordées à angle vif sur une semelle de 12 mm. À pleine charge, le vérin tire sur l'axe avec 40 kN, incliné de 30° par rapport à la verticale.

> **Question technique** : la chape tient-elle l'effort maximal du vérin avec un coefficient de sécurité de 1,5, et que faut-il modifier sans toucher au vérin, à l'axe ni au perçage du châssis ?

**Objectif** : une contrainte de von Mises au plus égale à $R_e/1{,}5 = 237$ MPa, hors singularités des appuis.

## 2. Données et hypothèses
| Nom | Description | Valeur |
|---|---|---|
| $F$ | Effort maximal du vérin sur l'axe | 40 kN |
| $\alpha$ | Inclinaison de l'effort par rapport à la verticale | 30° |
| $d$ | Diamètre de l'axe | 25 mm |
| $z_c$ | Hauteur de l'axe au-dessus du châssis | 60 mm |
| $g$ | Écart entre les oreilles (largeur de l'œil de tige) | 32 mm |
| $t$, $R_o$, $e_b$ | Épaisseur et rayon des oreilles, épaisseur de semelle (initiale) | 10 mm, 22 mm, 12 mm |
| Fixation | 4 boulons M12 (trous Ø13) sur un châssis supposé rigide | — |
| Matériau | Acier S355 : $E$ = 210 GPa, $\nu$ = 0,3, $R_e$ = 355 MPa | — |
| Comportement | Élastique linéaire, statique, petites déformations | — |

## 3. Modèle éléments finis
![Conditions aux limites](results/chape_conditions_limites.png)

| Où | Nœud COMSOL | Ce qu'il représente |
|---|---|---|
| Alésages des deux oreilles (rouge) | **Chargement sur frontière** | L'axe appuie sur la moitié de l'alésage tournée vers le vérin : 20 kN par oreille, répartis en cosinus |
| Trous des 4 boulons (bleu) | **Encastrement** | Boulons serrés sur le châssis |

![Maillage](results/chape_maillage.png)

Tétraèdres, avec un maillage resserré à 1,2 mm sur les alésages.

## 4. Résultats du modèle initial
![Animation du modèle initial](animations/chape_probleme_animation.gif)

*Déformée amplifiée 100 fois (calcul COMSOL). Couleurs : contrainte de von Mises de 0 à 355 MPa ; le rouge signale une contrainte au-delà de la limite élastique.*

![Résultat initial](results/chape_resultat_initial.png)

Une **concentration de contrainte** est une hausse locale de la contrainte là où la forme change brusquement : un trou, un angle. La chape initiale en cumule trois :

- **Autour de l'alésage**, la section de métal qui reste de part et d'autre de l'axe est étroite. Elle atteint **420 MPa, au-delà de $R_e$** : l'oreille s'ovalise puis se fissure à partir du trou.
- **Au pied des oreilles**, l'effort latéral de 20 kN plie chaque oreille dans son plan, et l'angle vif concentre cette flexion au coin. Le pic y est une **singularité** : sa valeur augmente sans fin quand on affine le maillage, et seul le fait qu'il dépasse $R_e$ est retenu.
- **Au bord des trous de boulons**, la semelle de 12 mm fléchit entre les boulons.

## 5. Vérification analytique
Variables : $F_y = F\sin\alpha$ et $F_z = F\cos\alpha$ sont les composantes latérale et verticale de l'effort. $A_{net} = (2R_o - d)\,t$ est la section nette d'une oreille au droit de l'alésage. $h = z_c - e_b$ est la hauteur de l'axe au-dessus de la semelle.

| Grandeur | Formule | Initiale | Optimisée |
|---|---|---|---|
| Réactions des boulons | $F_y$ ; $F_z$ | 20,00 kN ; 34,64 kN | identiques |
| Réactions calculées par COMSOL | — | 20,00 kN ; 34,64 kN | identiques |
| Contrainte nette à l'alésage | $\sigma_{net} = \dfrac{F/2}{(2R_o-d)\,t}$ | 105,3 MPa | 47,6 MPa |
| Contrainte COMSOL à l'alésage | — | 420,5 MPa | 190,2 MPa |
| Rapport COMSOL / RDM | $K_t = \sigma_{COMSOL}/\sigma_{net}$ | 3,99 | 3,99 |
| Pied d'oreille (nominal) | $\sigma = \dfrac{F_z/2}{2R_o t} + \dfrac{6\,(F_y/2)\,h}{t\,(2R_o)^2}$ | 188 MPa | 80 MPa |

- **Équilibre** : les efforts repris par les boulons égalent exactement l'effort du vérin.
- **Alésage** : COMSOL et la RDM donnent le même gain (facteur 2,21). Le rapport constant de 4 est le facteur de concentration de contrainte d'une oreille chargée par un axe, qui ne dépend que de la forme.
- **Pied d'oreille** : la contrainte nominale de 188 MPa, multipliée par la concentration d'un angle vif, dépasse forcément $R_e$. Avec des oreilles plus larges et une semelle plus épaisse, elle tombe à 80 MPa ; le congé R10 limite ensuite la concentration (187 MPa dans COMSOL).

Calcul reproductible : [verification_analytique.py](verification/verification_analytique.py)

## 6. Solutions comparées (mêmes conditions)
Toutes les variantes ont été calculées dans COMSOL avec le même effort, les mêmes boulons et le même matériau. Contraintes de von Mises en MPa.

| Variante | Modification | Alésage | Fût d'oreille | Pied | Semelle | Masse | Verdict |
|---|---|---|---|---|---|---|---|
| Initiale | — | **420** | 430 | > Re (angle vif) | 479 | 1,45 kg | non conforme |
| S1 | Oreilles de rayon 30 mm | 229 | 262 | 480 | 311 | 1,68 kg | non conforme |
| S2 | S1 + congé R8 au pied | 229 | 394 | 509 | 191 | 1,71 kg | non conforme |
| S3 | S2 + semelle de 15 mm | 228 | 327 | 359 | 128 | 1,95 kg | non conforme |
| S4 | S3 + oreilles de 14 mm | 163 | 271 | 292 | 131 | 2,18 kg | non conforme |
| S5 | S3 + oreilles de 16 mm | 142 | 257 | 291 | 129 | 2,30 kg | non conforme |
| S6 | S4 + congé R12 | 163 | 211 | 278 | 131 | 2,23 kg | non conforme |
| S7 | Oreilles de 12 mm, semelle de 20 mm, congé R8 | 190 | 240 | 240 | 84 | 2,46 kg | limite (CS 1,48) |
| **S10** | **Oreilles de 12 mm, semelle de 20 mm, congé R10** | **190** | **210** | **187** | **83** | **2,48 kg** | **conforme (CS 1,69)** |
| S11 | S10 + semelle de 22 mm | 196 | 200 | 168 | 81 | 2,64 kg | conforme, plus lourde |

Épaissir les oreilles seules (S4, S5) plafonne vers 290 MPa au pied. Le pic vient de la semelle, qui fléchit sous l'oreille et reporte l'effort sur ses extrémités. Il faut donc traiter ensemble l'oreille, le congé et la semelle : **S10** est la variante conforme la plus légère.

## 7. Solution retenue, puis comparaison dans les mêmes conditions
![Solution en 3D](results/chape_solution_3D.png)

Seule la pièce change : oreilles de 30 mm de rayon et 12 mm d'épaisseur, congé de R10 au pied, semelle de 20 mm. Le vérin, l'axe Ø25, l'écart entre oreilles et le perçage du châssis restent les mêmes.

![Problème et solution](results/chape_probleme_solution.png)

| Conception initiale | Conception optimisée |
|---|---|
| ![Problème](animations/chape_probleme_animation.gif) | ![Solution](animations/chape_solution_animation.gif) |

| Grandeur | Initiale | Optimisée |
|---|---|---|
| Contrainte maximale, hors singularités | 430 MPa (fût), 420 MPa (alésage) | 210 MPa (fût d'oreille) |
| Coefficient de sécurité $R_e/\sigma$ | 0,83 | **1,69** |
| Déplacement maximal | 0,182 mm | 0,043 mm |
| Masse | 1,45 kg | 2,48 kg (+1,03 kg) |

Chaque zone de la pièce baisse : alésage, fût, pied et semelle. Aucune ne devient plus chargée qu'avant.

## 8. Préconisations
- **Fabrication** : réaliser le congé de R10 par usinage, ou par un cordon de soudure meulé si la chape est mécano-soudée. Un angle vif au pied annule le gain.
- **Montage** : les congés passent près des têtes des boulons avant. Il faut vérifier que les têtes et rondelles M12 portent bien à plat, ou réduire le congé à R6 du côté des boulons.
- **Suite de l'étude** :
  - vérifier la tenue en fatigue sur le nombre de cycles de levage ;
  - modéliser le contact réel entre l'axe et l'alésage, avec son jeu ;
  - tenir compte de la souplesse du châssis.

## 9. Conclusion
- **Cause** : la chape initiale plastifie à pleine charge du vérin. La section autour de l'alésage est trop étroite (420 MPa), le fût atteint 430 MPa, le pied des oreilles est à angle vif et la semelle est trop mince.
- **Solution** : oreilles plus larges et plus épaisses, congé R10, semelle de 20 mm. La contrainte maximale tombe à 210 MPa, soit un coefficient de sécurité de 1,69, pour 1 kg de plus et sans changer le vérin, l'axe ni le châssis.
- **Vérification** : la RDM retrouve exactement l'équilibre des efforts et le gain d'un facteur 2,21 à l'alésage.

## Annexe : refaire l'étude dans COMSOL, clic par clic
1. **Assistant de modèle** › 3D › Mécanique des structures › **Mécanique du solide** › Stationnaire. Unité de longueur de la géométrie : mm.
2. **Définitions globales › Paramètres** › bouton *Charger depuis un fichier* : [parametres.txt](comsol/parametres.txt).
3. **Géométrie** :
   - un **Bloc** pour la semelle (100 × 120 × `eb`) ;
   - pour chaque oreille, un **Bloc** (`t` × `2*Ro` × `zc-eb`) et un **Cylindre** d'axe x (rayon `Ro`, hauteur `t`, centré à `zc`) ;
   - **Union** de ces volumes ;
   - un **Cylindre** Ø25 pour l'alésage et quatre **Cylindres** Ø13 pour les boulons, à retrancher avec **Différence** ;
   - pour la solution, un **Congé** de rayon `rf` sur les arêtes du pied des oreilles.
4. **Définitions › Variables** › *Charger depuis un fichier* : [variables.txt](comsol/variables.txt). La variable `pc` répartit l'effort de l'axe sur l'alésage.
5. **Définitions › Sélections › Boîte** : une boîte pour les alésages, une par trou de boulon (condition : *entièrement à l'intérieur*).
6. **Matériaux** › *Matériau vierge* : E = 210 GPa, ν = 0,3, ρ = 7 850 kg/m³.
7. **Mécanique du solide** :
   - clic droit › **Encastrement**, sélection des trous de boulons ;
   - clic droit › **Chargement sur frontière**, sélection des alésages, type *Force par unité de surface* : `0`, `pc*ry`, `pc*rz`.
8. **Maillage** :
   - séquence *Contrôlée par l'utilisateur*, taille *Plus fin* ;
   - ajouter une **Taille** sur les alésages, avec une taille maximale de 1,2 mm ;
   - **Tétraédrique libre**.
9. **Étude › Calculer**.
10. **Résultats** :
    - contrainte de von Mises en MPa, plage de couleurs 0 – 355 ;
    - *Valeurs dérivées › Maximum volumique* pour relever les pics ;
    - *Intégration surfacique* de `solid.RFy` et `solid.RFz` sur les trous de boulons pour vérifier l'équilibre.
11. **Solution** : modifier `t` = 12 mm, `Ro` = 30 mm, `eb` = 20 mm et ajouter le congé `rf` = 10 mm, puis *Construire tout* et recalculer.

Modèles : [Chape_probleme.mph](comsol/Chape_probleme.mph) et [Chape_solution.mph](comsol/Chape_solution.mph). Toutes les images et animations sont des exports COMSOL ; seules les étiquettes ont été ajoutées.
