# Note de calcul – Semelle de fer à repasser chauffée par effet Joule

## 1. Problématique industrielle
Un fer à repasser neuf **roussit le linge** par endroits et sa **pointe reste trop froide** pour repasser les cols.
La note identifie la cause par une simulation électrothermique de la semelle, puis valide une nouvelle conception
**sans changer la puissance de 2 000 W ni la consigne du thermostat**, imposées par la certification.

> **Question technique** : Pourquoi la semelle a-t-elle des points trop chauds et une pointe trop froide, et comment uniformiser sa température à puissance et consigne identiques ?

**Objectif** : une température de semelle homogène autour de la consigne, avec 2 000 W et le même thermostat.

## 2. Données d'entrée et hypothèses
- **Élément chauffant** : 2 000 W sous 230 V, logé dans un bossage de la semelle.
- **Thermostat** : consigne 200 °C (coton), lue par une pastille sur la semelle ; il coupe et remet le courant (taux de marche).
- **Échanges** : linge humide sous la semelle (h = 250 W/m²·K), air autour (h = 10 W/m²·K), rayonnement (ε = 0,3), ambiance 20 °C.
- **Matériau** : aluminium de fonderie (k = 150 W/m·K).
- **Comportement** : conduction + effet Joule couplés, régime établi (repassage) et transitoire (chauffe).
- **Critères** : toute la face de repassage entre **180 et 220 °C** (au-delà de 230 °C le coton roussit) ; pointe chaude.

## 3. Modèle numérique (géométrie, maillage, conditions aux limites)
| Ce qui change entre le problème et la solution | Maillage et conditions aux limites |
|---|---|
| ![Ce qui change](results/P03_ce_qui_change.png) | ![Maillage](results/P03_maillage_conditions.png) |
| Tracé de la résistance, épaisseur de semelle, place du thermostat | Tétraèdres, environ 10 000 éléments |

| Où | Dans COMSOL |
|---|---|
| Fil de la résistance | Courants électriques › **Terminal** (tension) à une borne, **Masse** à l'autre |
| Face de repassage (linge humide) | Transfert de chaleur › **Flux de chaleur** convectif |
| Autres faces (air) | **Flux de chaleur** convectif + **Rayonnement de surface vers l'ambiant** |
| Thermostat | la tension moyenne est réglée pour que la pastille soit à 200 °C |

## 4. Résultats du modèle initial
![Chauffe, dessin d'origine](results/P03_initial_chauffe.gif)

Dans le dessin d'origine, la résistance s'arrête loin de la pointe et le thermostat lit le talon :
**la moitié de la face dépasse 230 °C** (le linge roussit) pendant que **la pointe reste à 108 °C**.

## 5. Vérification analytique (bilan thermique)
En régime établi, toute la puissance électrique doit ressortir par la face de repassage, l'air et le rayonnement.

| Nom | Expression | Valeur | Description |
|---|---|---|---|
| A_f | géométrie | 0,023 m² | Aire de la face de repassage |
| A_a | géométrie | 0,030 m² | Aire des autres faces |
| T_m | consigne | 200 °C | Température moyenne de la face |
| Q_f | h_f × A_f × (T_m − T_amb) | 1 035 W | Chaleur cédée au linge |
| Q_a | h_a × A_a × (T_m − T_amb) | 54 W | Convection dans l'air |
| Q_r | ε σ (A_f + A_a) (T_m⁴ − T_amb⁴) | 38 W | Rayonnement |
| P_RDM | Q_f + Q_a + Q_r | **1 127 W** | Puissance moyenne nécessaire |
| P_Sim | relevé COMSOL (solution) | **1 143 W** | Puissance moyenne du terminal |
| ε | \|P_Sim − P_RDM\| / P_RDM | 1,4 % | Écart simulation / bilan |
| t_RDM | m c (T_m − T_amb) / P₀ | 40 s | Temps de première chauffe (solution, 495 g) |
| t_Sim | relevé COMSOL | 42 s | Première coupure du thermostat |

Le modèle conserve l'énergie et donne la bonne inertie thermique.

## 6. Solutions comparées et validation (mêmes conditions)
![Problème et solution](results/P03_probleme_solution.png)

![Chauffe, problème à gauche, solution à droite](results/P03_chauffe.gif)

Chaque modification a été calculée dans COMSOL, à 2 000 W et avec le thermostat réglé à 200 °C (taux de marche recalculé pour chaque variante).

| Variante | Face > 230 °C (roussit) | Face entre 180 et 220 °C | Pointe (10 derniers mm) | T max | Masse | Verdict |
|---|---|---|---|---|---|---|
| Dessin d'origine : semelle 4 mm, résistance courte, thermostat au talon | 51 % | 25 % | 108 °C | 285 °C | 338 g | **non conforme** |
| S1 : semelle 6 mm seule | 39 % | 32 % | 126 °C | 258 °C | 467 g | non conforme : lourd et roussit encore |
| S2 : nouvelle résistance + thermostat au centre, semelle 4 mm | 0 % | 60 % | 168 °C | 229 °C | 367 g | ne roussit plus, mais 40 % de la face hors plage |
| **S3 : les deux** | **0 %** | **79 %** | **176 °C** | **219 °C** | **495 g** | **retenue** |

Le tracé de la résistance et la place du thermostat suppriment le roussissement (S2) ; la semelle plus épaisse étale ensuite la chaleur entre les branches et fait passer la face utile de 60 à 79 %. S2 reste une option si la masse prime (128 g de moins que S3). Chauffe (calcul temporel) : première coupure du thermostat à 36 s pour l'origine, 42 s pour S3.

## 7. Préconisations
**Solution retenue** : la résistance **suit le contour** jusqu'à la pointe, la semelle passe de **4 à 6 mm**
pour étaler la chaleur entre les branches, et le thermostat est **déplacé au centre** de la semelle.
Puissance et consigne inchangées.

**Prix à payer** : 157 g de plus que l'origine et une chauffe plus longue de 6 s, acceptables pour un fer domestique.

**Validation au banc** : caméra thermique, fer posé sur un linge humide.

## 8. Conclusion
- Le roussissement vient de la **conception**, pas de la puissance : résistance trop courte et thermostat mal placé.
- Avec la nouvelle semelle, **79 % de la face** est dans la bonne plage, sans aucune zone qui roussit, et la pointe repasse.

## Annexe – Refaire l'étude dans COMSOL
1. Assistant de modèle › 3D › **Chauffage par effet Joule** › Stationnaire ; unité mm.
2. Paramètres et variables › Charger depuis un fichier : [parametres.txt](comsol/parametres.txt), [variables.txt](comsol/variables.txt).
3. Géométrie comme sur l'image : semelle extrudée (`tS`), bossage et fil de résistance extrudés dessus, pastille du thermostat.
4. Matériaux : aluminium sur tout ; matériau « âme » conducteur sur le fil.
5. Conditions aux limites comme dans le tableau du § 3.
6. Solveur en **couplage fort** ; calculer, lire la pastille, corriger `duty`, recalculer (3 fois suffisent).
7. Étude temporelle pour la chauffe ; solution : changer `tS`, `ye`, `xa`, `xt`, `x0`, `xs`, Construire tout, recalculer.

Figures : [scripts/P03_figures.py](scripts/P03_figures.py).
