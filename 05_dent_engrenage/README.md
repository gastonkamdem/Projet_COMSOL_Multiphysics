# Note de calcul : dent d'engrenage cassée au pied (E16)

**Logiciel :** COMSOL Multiphysics 2027 (Mécanique du solide 2D, contact)
**Domaine :** transmissions de puissance, engrenages, fatigue

## 1. Objet

Le pignon d'un réducteur de convoyeur perd une dent après quelques mois de service. La cassure part toujours du raccordement au pied de la dent, côté flanc qui pousse. Cette note explique la rupture, vérifie la tenue en fatigue et propose une denture qui tient sans changer le réducteur (même entraxe, mêmes arbres).

![Engrènement, denture d'origine](results/E16_engrenement_A.gif)

**Lecture de l'animation :** à gauche, la paire complète ; flèche rouge : le pignon moteur tourne dans le sens trigonométrique ; flèche bleue : la roue menée tourne dans le sens horaire ; le cercle rouge suit la dent étudiée. À droite, le zoom sur cette dent. En bas, la contrainte au pied au fil de la rotation, avec la limite admissible en pointillés. Quand la dent devient **seule en prise**, une tache rouge apparaît au pied : 516 MPa, au-dessus de l'admissible.

## 2. Données d'entrée et hypothèses

| Élément | Donnée |
|---|---|
| Pignon | $`z_1`$ = 20 dents, module $`m`$ = 3 mm, angle de pression $`\alpha`$ = 20°, largeur $`b`$ = 30 mm |
| Roue | $`z_2`$ = 40 dents (rapport 2), entraxe 90,1 mm (0,1 mm de jeu) |
| Chargement | Couple sur le pignon $`T_1`$ = 400 N·m (moteur de 60 kW à 1 450 tr/min) |
| Sens de rotation | Pignon moteur : sens trigonométrique ; roue menée : sens horaire |
| Matériau | 18CrNiMo7-6 cémenté-trempé, $`E`$ = 210 GPa, $`\nu`$ = 0,3 |
| Comportement | Élastique linéaire, 2D déformations planes, contact sans frottement, statique à chaque position |
| Critère | Sécurité en fatigue de flexion $`S_F \geq 1{,}5`$ (ISO 6336-3), soit 404 MPa admissibles au pied |

**Phénomènes en jeu :**

| Phénomène | Définition |
|---|---|
| Rapport de conduite $`\varepsilon_\alpha`$ | Nombre moyen de paires de dents en prise ; ici 1,64 : deux dents se partagent l'effort, sauf pendant une partie du passage où **une seule dent porte tout** |
| Flexion de la dent | La dent est une petite poutre encastrée : son pied est tendu côté flanc qui pousse |
| Concentration de contrainte | Pic de contrainte au raccordement du pied, d'autant plus fort que l'arrondi est serré |
| Fatigue | Chaque dent est chargée une fois par tour (2 millions de cycles par jour) : une fissure finit par s'amorcer au point le plus tendu |
| Déport | Outil de taillage éloigné du centre : dent plus épaisse au pied ; la roue reçoit le déport opposé pour garder l'entraxe |

## 3. Modèle éléments finis

| Paire complète | Profils des deux dentures |
|---|---|
| ![Paire complète](results/E16_paire_vue.png) | ![Profils](results/E16_profils.png) |
| Les deux roues entières, avec leur sens de rotation | A d'origine (rouge), C optimisée (vert) |

**Lecture :** les dentures sont obtenues par simulation du taillage (un outil crémaillère roule sur la pièce, comme en atelier) : la forme du pied est donc exacte. La denture C a un pied plus épais et un raccordement plus arrondi, précisément là où la dent casse.

![Maillage](results/E16_maillage.png)

**Lecture du maillage :** environ 137 000 triangles. Éléments de 0,1 mm sur les flancs en contact et dans les pieds de dent, où la contrainte varie vite ; éléments plus gros dans les jantes. Un pied mal maillé sous-estimerait le pic de contrainte.

### 3.1 Physique du problème et conditions aux limites

Interface *Mécanique du solide*, 2D, étude *Stationnaire*. L'engrenage tourne en réalité ; le calcul le représente par une suite de positions, tous les 2,25° de pignon, chacune résolue en statique.

![Conditions aux limites](results/E16_conditions_limites.png)

| Couleur | Bords | Nœud dans l'interface COMSOL | Réglages | Sens physique |
|---|---|---|---|---|
| Rouge | Alésage de la roue | *Mécanique du solide > Contrainte fixe* | Aucun | Arbre de la roue, retenu par la charge du convoyeur |
| Orange | Alésage du pignon | *Mécanique du solide > Connecteur rigide* | Centre *Automatique* ; *Déplacement imposé* x et y = 0 ; *Rotation imposée* = `phiP` | Le moteur fait tourner le pignon contre la roue |
| Bleu et vert | Flancs de la roue et du pignon en prise | *Définitions > Paire de contact*, puis *Mécanique du solide > Contact* | Source : flancs de la roue ; destination : flancs du pignon ; méthode *Pénalité*, *Automatique, souple* | Transmission de l'effort de dent à dent |
| Gris | Autres bords | *Libre* | Aucun | Dents hors engrènement, jantes |
| (interface) | Toute la paire | *Mécanique du solide* | *Approximation 2D* : déformations planes ; épaisseur `b` | Denture droite de 30 mm |

**Comment on applique les 400 N·m :** on n'impose pas directement le couple, car le calcul diverge quand une dent entre ou sort du contact. On fait tourner le pignon d'un petit angle `phiP`, et COMSOL calcule le couple $`T_1`$ que cet angle transmet. On garde le résultat qui correspond à $`T_1`$ = 400 N·m.

### 3.2 Reproduire le modèle dans l'interface COMSOL

1. **Paramètres** : `m` = 3[mm], `z1` = 20, `z2` = 40, `b` = 30[mm], `da` = 0.1[mm], `a` = 90[mm]+da, `th` = 0[deg] (position du pignon), `phiP` = 0.8e-3 (rotation imposée, rad), `rcut` = 27.6[mm] (A) ou 28.5[mm] (C) (limite de la zone de pied).
2. **Géométrie** (mm) : *Polygone*, source *Table*, fichier `geometrie/PA.txt` (ou `PC.txt`) ; *Cercle* R12 en (0, 0) et *Différence*. *Polygone* `geometrie/WA.txt` (ou `WC.txt`), *Déplacer* de (0, `da`), *Cercle* R35 en (0, `a`) et *Différence*. *Rotation* du pignon de `th` autour de (0, 0), de la roue de `-th*z1/z2` autour de (0, `a`). *Finaliser* : *Constituer un assemblage*.
3. **Matériau** : $`E`$ = 210 GPa, $`\nu`$ = 0,3.
4. **Conditions aux limites** : tableau ci-dessus.
5. **Définitions** : *Intégration* `iC` sur les flancs du pignon de la paire ; *Maximum* `mxP` sur le pignon ; *Variables* `xr = x*cos(th)+y*sin(th)`, `yr = -x*sin(th)+y*cos(th)`, `rr = sqrt(x^2+y^2)`, `inT = abs(atan2(xr,yr))<pi/z1` (vaut 1 sur la dent étudiée).
6. **Maillage** : taille maximale 2 mm ; *Taille* locale 0,1 mm sur les flancs et les pieds en prise ; *Triangle libre*.
7. **Étude** : *Stationnaire*, *Balayage auxiliaire* `phiP` = `0.8e-3 1.2e-3 1.6e-3 2.0e-3 2.4e-3 2.8e-3` ; relancer pour chaque position `th` = −21° à + 13,5°, pas de 2,25°.
8. **Résultats** (*Évaluation globale*) :

| Grandeur | Expression | Unité |
|---|---|---|
| Couple transmis $`T_1`$ | `b*iC(solid.Tn*(x*solid.ny-y*solid.nx))` | N·m |
| Contrainte au pied $`\sigma_F`$ | `mxP(solid.sp1*inT*(xr<0)*(rr<rcut))` | MPa |
| Part de charge de la dent | `iC(solid.Tn*inT)/iC(solid.Tn)` | 1 |

Pour chaque position, on prend les deux paliers qui encadrent 400 N·m et on interpole :

```math
\sigma_{F} = \sigma_{F,k} + \left( 400 - T_{1,k} \right) \frac{\sigma_{F,k+1} - \sigma_{F,k}}{T_{1,k+1} - T_{1,k}}
```

## 4. Résultats

### 4.1 Contrainte au pied pendant l'engrènement

![Contrainte au pied pendant l'engrènement](results/E16_contrainte_engrenement.png)

**Lecture :** la contrainte **double brutalement** quand la dent devient seule en prise : cette marche, répétée à chaque tour, fatigue le pied. Denture A : 516 MPa, au-dessus de l'admissible de 404 MPa ; denture C : 366 MPa, en dessous sur tout le passage. **Prédiction :** une usure ou un défaut d'alignement qui allonge la zone à une seule dent ferait dépasser 550 MPa à la denture A.

### 4.2 Partage de la charge entre les dents

![Partage de la charge](results/E16_partage_charge.png)

**Lecture :** la dent porte 40 % de l'effort en entrant en prise, puis 100 % quand sa voisine sort du contact. Les deux dentures montent à 100 % : le gain de C vient de la forme du pied, pas d'un meilleur partage. Ce partage, calculé par le contact, est celui qu'utilisent les logiciels d'engrenages (KISSsoft, Romax) pour définir les corrections de profil.

**Lecture des couleurs (animations et zooms) :** première contrainte principale, c'est-à-dire la traction, de 0 (bleu) à 500 MPa (rouge). Rouge au pied du pignon : lieu d'amorçage de la fissure. Petite tache bleu foncé au contact : flanc comprimé (usure, pas rupture). Le rouge ne signifie pas rupture immédiate (l'acier cémenté résiste bien au-delà) : c'est la répétition qui casse la dent.

## 5. Justification analytique (ISO 6336-3, méthode B)

```math
F_t = \frac{2\,T_1}{d_1}
\qquad
\sigma_{F0} = \frac{F_t}{b\,m}\,Y_F\,Y_S
\qquad
S_F = \frac{\sigma_{F,lim}\,Y_{ST}}{K\,\sigma_F}
```

| Nom | Expression | Valeur | Description |
|---|---|---|---|
| $`T_1`$ | donnée | 400 N·m | Couple sur le pignon |
| $`d_1`$ | $`m\,z_1`$ | 60 mm | Diamètre primitif du pignon |
| $`F_t`$ | $`2\,T_1/d_1`$ | 13 333 N | Effort tangentiel sur la dent |
| $`Y_F`$ | ISO 6336-3 | 1,79 (A) ; 1,27 (C) | Facteur de forme de la dent |
| $`Y_S`$ | ISO 6336-3 | 2,00 (A) ; 2,12 (C) | Facteur de concentration de contrainte au pied |
| $`\sigma_{F0}`$ | $`F_t\,Y_F\,Y_S/(b\,m)`$ | 529 MPa (A) ; 400 MPa (C) | Contrainte au pied selon la norme |
| $`\sigma_F`$ | relevé COMSOL | 516 MPa (A) ; 366 MPa (C) | Contrainte maximale au pied, paire complète |
| $`K`$ | $`K_A\,K_v\,K_{F\beta}`$ = 1,25 × 1,10 × 1,20 | 1,65 | Facteur de charge (chocs, dynamique, alignement) |
| $`\sigma_{F,lim}\,Y_{ST}`$ | ISO 6336-5 | 1 000 MPa | Limite de fatigue en pied, acier cémenté |
| $`\varepsilon`$ | $`\lvert \sigma_F - \sigma_{F0} \rvert / \sigma_{F0}`$ | 2,5 % (A) ; 8,5 % (C) | Écart simulation / norme |

L'ordre de grandeur est validé. COMSOL est un peu plus bas car il calcule le partage réel de la charge, alors que la norme suppose la dent seule au point le plus défavorable. Calcul reproductible : [iso6336.py](scripts/iso6336.py)

## 6. Vérification de la tenue : avant / après

### 6.1 Comparaison dans les mêmes conditions

| Paramètre | Denture A (d'origine) | Denture C (solution) |
|---|---|---|
| Couple, sens de rotation, module, nombres de dents, entraxe, matériau, maillage, conditions aux limites | identiques | identiques |
| **Rayon de tête de l'outil de taillage** | **0,3 mm** | **1,14 mm** |
| **Déport pignon / roue** | **0 / 0** | **+ 0,3 / − 0,3** |
| Contrainte au pied $`\sigma_F`$ | 516 MPa | 366 MPa |
| Sécurité en fatigue $`S_F`$ | **1,18 : non conforme** | **1,66 : conforme** |
| $`S_F`$ avec grenaillage du pied (+ 20 %) | 1,41 : toujours insuffisant | 1,99 |

### 6.2 Animations : problème et solution

![Engrènement, denture optimisée](results/E16_engrenement_C.gif)

![Comparaison avant et après](results/E16_comparaison_avant_apres.gif)

**Lecture :** même sens de rotation, même couple, dent comparée au même instant de son engrènement. Quand la dent est seule en prise, le pied passe du rouge (516 MPa) au jaune-vert (366 MPa) : − 29 %, pour la seule modification de l'outil de taillage. La courbe verte reste sous la limite admissible pendant tout le passage.

![Pied de dent A et C](results/E16_zoom_pied_A_C.png)

**Lecture :** sur A, la tache rouge est petite et intense : le raccordement serré concentre la contrainte. Sur C, le raccordement plus large l'étale. La position de la tache coïncide avec l'origine des cassures sur les dents rompues : rupture par fatigue de flexion, pas par surcharge.

## 7. Préconisations

**Solution retenue : denture C**, sans changer le réducteur.
* Tailler les pignons de remplacement avec un outil à rayon de tête plein (0,38 × module) et un déport de + 0,3 ; la roue avec un déport de − 0,3 pour garder l'entraxe.
* Contrôler la portée de denture au montage (bleu de Prusse) : un mauvais alignement réduirait le gain.
* En option, grenailler le pied de dent pour une marge supplémentaire. Seul, le grenaillage ne suffit pas sur la denture A.

## 8. Conclusion

- La dent casse par **fatigue de flexion** au pied, quand elle est **seule en prise** : 516 MPa, $`S_F`$ = 1,18.
- Dans les mêmes conditions, la **denture C** ramène la contrainte à 366 MPa : $`S_F`$ = 1,66, **conforme**.
- COMSOL et la norme ISO 6336 concordent à moins de 9 %.

**Limites :** modèle 2D (répartition sur la largeur prise en compte par $`K_{F\beta}`$) ; quelques positions d'entrée en contact n'ont pas convergé, dont la fin exacte de la zone à une seule dent, où la contrainte serait 5 à 10 % plus haute sans changer les conclusions ; effets dynamiques représentés par $`K_v`$.

## 9. Fichiers

| Fichier | Contenu |
|---|---|
| `geometrie/PA.txt`, `WA.txt`, `PC.txt`, `WC.txt` | Contours des dentures A et C (x, y en mm), à importer avec *Polygone*, source *Table* |
| `scripts/gear_pair.py` | Dessin des dentures par simulation du taillage |
| `scripts/iso6336.py` | Facteurs $`Y_F`$ et $`Y_S`$ selon ISO 6336-3 |
| `scripts/pair_post.py` | Interpolation à 400 N·m (même calcul que la formule de la partie 3.2) |
| `scripts/graphes_paire.py`, `figs_paire.py`, `anim_pair.py`, `anim_comparaison.py`, `sens.py` | Graphiques et animations |
| `results/E16_paire_A_400Nm.csv`, `results/E16_paire_C_400Nm.csv` | Contrainte au pied et part de charge à 400 N·m pour chaque position |
