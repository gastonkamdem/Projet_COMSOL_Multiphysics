# P03 : semelle de fer à repasser chauffée par effet Joule

## Le contexte

Un fabricant de petit électroménager reçoit des retours clients sur son nouveau fer : **le linge roussit**, et **la pointe ne repasse pas les cols**. Le produit est déjà en production. Le bureau d'études doit trouver la cause et corriger la conception **sans changer la résistance de 2 000 W ni le réglage du thermostat**, imposés par la certification électrique.

## La problématique

> **Pourquoi la semelle est-elle brûlante à un endroit et froide à un autre, et comment la rendre uniforme sans toucher à la puissance ?**

## Pourquoi ce projet est intéressant

- C'est un vrai problème de **thermique couplée à l'électricité** (effet Joule) : on chauffe une pièce avec un courant et on doit maîtriser où va la chaleur.
- La réponse n'est pas « plus de puissance » mais **une meilleure conception** : tracé de la résistance, épaisseur de la semelle, place du thermostat.
- La même démarche sert pour des plaques de cuisson, des moules chauffants, des dégivrages ou des cartes électroniques.

## Ce qui a été modifié

![Ce qui change](results/P03_ce_qui_change.png)

## Le résultat

![Problème et solution](results/P03_probleme_solution.png)

| | Problème | Solution |
|---|---|---|
| Zone qui roussit le linge (> 230 °C) | la moitié de la semelle | **aucune** |
| Pointe | froide (108 °C) | chaude (174 °C) |

![Chauffe animée](results/P03_chauffe.gif)

![Montée en température](results/P03_chauffe.png)

Le prix à payer : la semelle pèse 157 g de plus et la première coupure du thermostat arrive 6 s plus tard.

## 1. Le modèle en un coup d'œil

![Maillage et conditions aux limites](results/P03_maillage_conditions.png)

| Ce qu'on représente | Comment, dans COMSOL |
|---|---|
| La résistance qui chauffe | courant électrique sous 230 V dans le fil (Courants électriques) |
| La chaleur qui se diffuse | Transfert de chaleur dans les solides |
| Le linge humide sous la semelle | flux convectif sur la face de dessous |
| L'air autour | flux convectif + rayonnement sur les autres faces |
| Le thermostat | on règle la tension moyenne pour que la pastille soit à 200 °C |

Paramètres à charger : [parametres.txt](comsol/parametres.txt) et [variables.txt](comsol/variables.txt).

## 3. Refaire l'étude dans COMSOL, clic par clic

1. **Nouveau modèle** : Assistant de modèle › 3D › Chaleur › Interactions électromagnétiques › **Chauffage par effet Joule** › Stationnaire › Terminer. Géométrie 1 › Unité : **mm**.
2. **Paramètres** › **Charger depuis un fichier** › `parametres.txt`. Définitions › **Variables** › Charger depuis un fichier › `variables.txt` (après l'étape 4).
3. **Géométrie** :
   - Semelle : **Plan de travail** xy › **Polygone** (0 ; −60), (150 ; −60), (250 ; 0), (150 ; 60), (0 ; 60) › **Congé** 15 mm aux 4 coins arrière et latéraux, 8 mm à la pointe ; **Extrusion** `tS`.
   - Bossage : **Plan de travail** xy en z = `tS` › Rectangles « branches » de (`x0` ; `-ye-hwB`) de taille `xa-x0` × `2*hwB` (et symétrique) › Rectangles « brins convergents » centrés en (`(xa+xt)/2` ; ∓`ye/2`), taille `Lc` × `2*hwB`, rotation ±`phi` › Cercles de rayon `hwB` aux 3 sommets › **Union** sans frontières intérieures ; **Extrusion** `hB`.
   - Âme : même construction avec `hwC`, plan de travail en z = `tS+2[mm]`, extrusion `hC`. Cochez « Sélection résultante ».
   - Thermostat : **Cylindre** r = 6 mm, h = 3 mm, position (`xs` ; 0 ; `tS`), sélection résultante.
   - Construire tout (Constituer une union).
4. **Définitions** :
   - **Moyenne** `aveTh` sur la pastille du thermostat ; **Intégration** `intCore` sur l'âme.
   - **Boîtes** : face z = 0 ; borne 1 (x = `x0`, y < 0) ; borne 2 (x = `x0`, y > 0).
5. **Matériaux** : vierge « Aluminium » sur tout (k = `kS`, ρ, Cp, σ = 2e7 S/m, εr = 1) ; vierge « Âme » sur l'âme (k = 10, ρ = 5 000, Cp = 600, **σ = `Lw/(Rn*Ac)`**, εr = 1).
6. **Physique** :

   | Nœud | Sélection | Réglage |
   |---|---|---|
   | Courants électriques | âme seule | — |
   | › **Terminal** | borne 1 | Type : Tension ; `230[V]*sqrt(duty)` |
   | › **Masse** | borne 2 | — |
   | Transfert de chaleur dans les solides › Valeurs initiales | tout | `Tamb` |
   | › **Flux de chaleur** | face z = 0 | Flux convectif, h = `hFace`, T ext = `Tamb` |
   | › **Flux de chaleur** | autres faces | Flux convectif, h = `hA`, T ext = `Tamb` |
   | › **Rayonnement de surface vers l'ambiant** | toutes les faces extérieures | ε = `epsS` |
   | Multiphysique › Chauffage électromagnétique | âme | (créé par l'assistant) |

7. **Maillage** : Physique, taille **Fin** (10 100 tétraèdres).
8. **Étude 1** (Stationnaire) : Solveur › Solveur stationnaire 1 › clic droit › **Couplage fort** (désactiver Ségrégé). Calculer, lire `Ts` (Résultats › Évaluation globale), corriger `duty` ← `duty × 180/(Ts − 20)`, recalculer ; 3 calculs suffisent (`duty` = 0,651 pour le problème).
9. **Étude 2** (Temporel, `range(0,2,240)` s) : avant de calculer, `duty` = 1 et `hFace` = 10 ; remettre ensuite les valeurs.
10. **Résultats** : Surface `T` (°C, 100 à 300 °C, RainbowLight) sur la face z = 0, vue de dessous ; Évaluation globale `Ts`, `ec.V0_1*ec.I0_1`.
11. **Solution** : `tS` = 6 mm, `ye` = 40, `xa` = 130, `xt` = 195, `x0` = 15, `xs` = 140 mm › Construire tout › étapes 8 et 9 (`duty` = 0,566).


## 4. Vérifier son résultat

Avant de croire les couleurs, on vérifie que **toute la puissance électrique ressort de la semelle** (vers le linge, l'air et par rayonnement). Dans Résultats › Valeurs dérivées › Intégration sur les surfaces, la somme des trois flux doit égaler la puissance du terminal : ici l'écart est inférieur à 1 W.

## 5. À retenir pour le bureau d'études

1. La résistance doit **suivre le contour** de la semelle jusque dans la pointe.
2. Une semelle **plus épaisse** étale la chaleur entre les branches de la résistance.
3. Le thermostat doit lire **la température de la face**, donc se placer au centre, pas au talon.
4. Valider au banc par **caméra thermique**, fer posé sur un linge humide.

---

Modèles `P03_probleme.mph` et `P03_solution.mph` (non versionnés) ; figures : [scripts/P03_figures.py](scripts/P03_figures.py).
