# P04 : train d'atterrissage principal, essai de chute

## 1. Le problème
Un avion d'affaires (4 t par jambe de train principal) touche la piste à 3,05 m/s, cas limite des règlements CS-25. L'amortisseur oléopneumatique d'origine a un diaphragme percé d'un trou de 28 mm : l'huile passe trop facilement, l'amortisseur **talonne** (arrive en butée) et l'effort au sol monte à **2,68 fois le poids**.

**Enjeu** : ce pic d'effort traverse toute la jambe (tige, fût, contrefiches, tourillon) jusqu'à la voilure. Une jambe qui plastifie à l'atterrissage doit être déposée et l'avion immobilisé.

> **Question technique** : quelles pièces du train dépassent leur limite d'élasticité pendant l'essai de chute, et comment les ramener dans le domaine élastique **sans changer la jambe, l'avion ni la vitesse d'impact** ?

## 2. Données et hypothèses
| Donnée | Valeur | Statut |
|---|---|---|
| Masse reprise par la jambe | 4 000 kg | hypothèse (avion de 9 t) |
| Vitesse verticale à l'impact | 3,05 m/s (10 ft/s) | cas limite CS-25 |
| Portance pendant l'impact | égale au poids | hypothèse réglementaire |
| Amortisseur | piston Ø 100 mm, azote 3,5 L, course 350 mm | hypothèses |
| Jambe | acier 40NiCrMo7 trempé-revenu, E = 205 GPa, Re = 860 MPa | hypothèse |
| Jantes / pneus | aluminium (E = 71 GPa) / caoutchouc armé (E = 40 MPa) | ordres de grandeur |
| Traînée de mise en rotation des roues | 25 % de l'effort vertical | hypothèse |
| Comportement | élastique linéaire, petites déformations, amortissement de Rayleigh 2 % | hypothèses |

Fichiers : [parametres.txt](comsol/parametres.txt), [variables.txt](comsol/variables.txt), efforts au sol calculés ([serie_0.csv](comsol/serie_0.csv), [serie_2.csv](comsol/serie_2.csv)).

## 3. Modèle : géométrie 3D, conditions aux limites, maillage
![Figure 1 – Modèle 3D](results/P04_modele_3D.png)

*Figure 1 – Train principal complet modélisé dans COMSOL : tourillon, fût, tige, deux contrefiches, compas, essieu, deux roues jumelées.*

![Figure 2 – Conditions aux limites](results/P04_conditions_limites.png)

*Figure 2 – Conditions aux limites appliquées sur le modèle.*

| Où (sélection) | Nœud COMSOL (Mécanique du solide) | Réglage |
|---|---|---|
| Extrémités du tourillon, attaches des contrefiches | **Encastrement** | liaison à la voilure |
| Empreinte des deux pneus (bande z < 25 mm) | **Chargement sur frontière**, force par unité de surface | effort au sol F(t) réparti sur l'empreinte, + 25 % vers l'arrière |
| Toute la jambe | **Amortissement** (sous-nœud du matériau) | Rayleigh, 2 % entre 10 et 200 Hz |
| Fût / tige | bagues de guidage collées | l'amortisseur est représenté par l'effort F(t) |

**D'où vient F(t)** : un modèle à deux masses (avion, roue) de l'amortisseur oléopneumatique, résolu dans COMSOL (interface *EDO et EAD globales*) : ressort à gaz (azote comprimé) + effort hydraulique de l'huile à travers l'orifice ∝ $\dot s\,|\dot s|$ + butée en fin de course. Ce calcul donne l'effort au sol en fonction du temps (figure 6a), appliqué ensuite sur la jambe 3D.

![Figure 3 – Maillage](results/P04_maillage.png)

*Figure 3 – Maillage : 56 240 tétraèdres quadratiques, plus fins aux raccords (taille 8 à 65 mm).*

## 4. Résultats du modèle initial (orifice Ø 28 mm)
![Figure 4 – Atterrissage, modèle initial](results/P04_atterrissage_initial.gif)

*Figure 4 – Vue isométrique (gauche) et vue latérale aux roues semi-transparentes (droite). Atterrissage à 3,05 m/s au ralenti (×12) : approche, toucher, écrasement des pneus, enfoncement de la tige dans le fût jusqu'à la butée (350 mm), puis détente. Couleurs : contrainte de von Mises (calcul COMSOL temporel). En bas : effort au sol, contraintes du fût et de la tige, course de l'amortisseur, avec le curseur de l'instant affiché.*

**Ce qui est calculé, ce qui est imposé, ce qui est décor** :

| Élément de l'animation | Origine |
|---|---|
| Couleurs (von Mises), courbes F(t), σ(t), s(t) | calculs COMSOL (inchangés) |
| Descente de l'avion $x_1$, de la roue $x_2$, course $s = x_1 - x_2$, écrasement du pneu | modèle à 2 masses de l'amortisseur, appliqué en déformation d'affichage |
| Pliage du compas | interpolation linéaire entre ses deux articulations (affichage) |
| Rotation des roues, défilement de la piste | décor, vitesse horizontale supposée de 70 m/s (non calculée), dessiné en Python |
| Piste, marquages, ombre de contact, ciel | décor dessiné en Python (pas dans COMSOL), avec la même caméra que COMSOL, puis le train rendu par COMSOL est superposé |

Scripts : [P04_rendu_atterrissage_v2.java](scripts/P04_rendu_atterrissage_v2.java) (images COMSOL), [P04_scene_piste.py](scripts/P04_scene_piste.py), [P04_graphiques.py](scripts/P04_graphiques.py), [P04_assemblage.py](scripts/P04_assemblage.py).

| Pièce | σ max (MPa) | Instant | Re/σ | Verdict |
|---|---|---|---|---|
| Fût, au palier haut (z = 1 230 mm) | **1 080** | 0,23 s (talonnage) | 0,80 | **plastifie** |
| Tige, au pied (au-dessus de la fourche) | **999** | 0,23 s | 0,86 | **plastifie** |
| Compas | 449 | 0,23 s | 1,9 | tient |
| Essieu (racine) | 260 | 0,23 s | 3,3 | tient |
| Contrefiche de traînée | 219 | 0,23 s | 3,9 | tient |
| Tourillon | 158 | 0,23 s | 5,4 | tient |

**Talonnage** : la tige arrive en butée métal contre métal ; l'énergie restante est arrêtée sur quelques millimètres, d'où le pic de 105 kN. La jambe fléchit sous l'effort vertical et la traînée des roues : le moment est maximal dans la tige et le fût, au niveau des paliers qui transmettent l'effort de l'une à l'autre. Les pics sont localisés à l'intérieur des paliers (peu visibles de l'extérieur), c'est là que s'amorcerait la plastification.

## 5. Vérification analytique (flexion de l'essieu)
| Variable | Description | Valeur |
|---|---|---|
| $F$ | effort au sol maximal (2 roues) | 105,3 kN |
| $b$ | bras de levier, racine de l'essieu → centre de roue | 0,19 m |
| $k_D$ | rapport traînée / effort vertical | 0,25 |
| $d$ | diamètre de l'essieu | 80 mm |

$$\sigma = \frac{(F/2)\,b\,\sqrt{1+k_D^2}}{\pi d^3/32}$$

| Cas | Analytique | COMSOL (racine de l'essieu) | Écart |
|---|---|---|---|
| Problème (105,3 kN) | 205 MPa | 260 MPa | +27 % |
| Solution (60,5 kN) | 118 MPa | 153 MPa | +30 % |

L'écart constant (≈ 1,3) est la concentration de contrainte au raccord essieu / fourche, que la formule de poutre ne voit pas. Le rapport problème / solution est presque le même dans les deux approches (1,74 analytique, 1,70 COMSOL), ce qui confirme que la contrainte suit l'effort au sol.

## 6. Solutions comparées (modèle de l'amortisseur, mêmes conditions)
| Solution | Passage de l'huile | Effort au sol max | Course | Verdict |
|---|---|---|---|---|
| Origine | trou Ø 28 mm | 2,68 g (talonnage) | 350 mm (butée) | non conforme |
| Variante | trou Ø 14 mm | 2,35 g (pic à 0,07 s) | 258 mm | rejetée : le pic se déplace au début |
| **Solution** | trou Ø 28 + **aiguille de dosage** | **1,54 g (palier)** | 318 mm | **retenue** |

La variante Ø 14 n'a pas été recalculée sur la jambe 3D : son effort maximal (92 kN) reste supérieur de 52 % à celui de la solution.

## 7. Solution retenue : ce qui change, puis comparaison dans les mêmes conditions
![Figure 5 – Ce qui change](results/P04_ce_qui_change.png)

*Figure 5 – Seule change la loi de passage de l'huile : une aiguille conique fixée au fût referme progressivement le trou au fil de la course. Même jambe, même avion, même vitesse, même azote.*

![Comparaison problème / solution, vue isométrique](results/P04_atterrissage_comparaison_iso.gif)

*Conception initiale à gauche, optimisée à droite : même atterrissage, même instant, même échelle de couleurs (0 à 300 MPa, rouge au-delà de 300 MPa). À gauche la tige talonne (course 350 mm, 2,68 g) et le fût atteint 1 080 MPa > Re ; à droite la course s'arrête à 318 mm, l'effort reste sur un palier de 1,5 g et le fût plafonne à 640 MPa.*

![Comparaison, vue latérale](results/P04_atterrissage_comparaison_laterale.gif)

*Vue latérale, roues rendues semi-transparentes pour voir la tige coulisser dans le fût.*

| Vue isométrique (t = 230 ms) | Vue latérale (t = 230 ms) |
|---|---|
| ![](results/P04_vue_isometrique.png) | ![](results/P04_vue_laterale.png) |

![Figure 6 – Effort et contraintes](results/P04_dynamique.png)

| Grandeur (COMSOL) | Problème | Solution |
|---|---|---|
| Effort au sol max | 105 kN (2,68 g) | **60,5 kN (1,54 g)** |
| Fût (palier haut) | 1 080 MPa | **640 MPa** (Re/σ = 1,34) |
| Tige (pied) | 999 MPa | **591 MPa** (Re/σ = 1,46) |
| Compas | 449 MPa | 265 MPa |
| Essieu | 260 MPa | 153 MPa |
| Contrefiche de traînée | 219 MPa | 134 MPa |
| Tourillon | 158 MPa | 99 MPa |

Toutes les pièces baissent d'environ 41 % : la solution décharge la jambe entière sans reporter l'effort ailleurs.

**Limite du modèle** : au bord des bagues collées, la contrainte maximale ponctuelle atteint 1 614 MPa (problème) et 953 MPa (solution). C'est une singularité de la liaison collée, qui dépend du maillage. Elle doit être reprise par un modèle de contact des paliers avant de conclure sur ce point précis.

## 8. Conclusion
- **Cause** : l'orifice fixe de l'amortisseur est trop grand. L'huile passe trop facilement, l'amortisseur talonne et l'effort au sol monte à 2,68 g. Le fût et la tige plastifient au niveau des paliers (1 080 et 999 MPa, pour une limite de 860 MPa).
- **Solution** : une aiguille de dosage dans l'amortisseur referme progressivement le passage de l'huile. L'effort au sol reste sur un palier de 1,54 g et toute la jambe repasse sous Re (fût 640 MPa, tige 591 MPa), sans modifier la structure.
- **À faire** :
  - modéliser le contact des paliers à la place des bagues collées ;
  - arrondir le raccord essieu / fourche ($K_t$ ≈ 1,3) ;
  - vérifier la fatigue sur le spectre d'atterrissages ;
  - réaliser l'essai de chute au banc.

## Annexe : refaire l'étude dans COMSOL, clic par clic
**A. Effort au sol (modèle de l'amortisseur)**
1. Assistant de modèle › 0D › Mathématiques › **EDO et EAD globales** › Temporel.
2. Paramètres et Variables › *Charger depuis un fichier* : `parametres.txt`, `variables.txt`.
3. **Équations globales** : `x1` (avion) `M*x1tt+Fs`, `x2` (roue) `mw*x2tt-Fs+Ft`, vitesses initiales `v0`.
4. Étude temporelle 0 à 0,6 s ; exporter `Ft` en fonction du temps (fichiers `serie_0.csv` problème, `serie_2.csv` solution).

**B. Jambe 3D**
1. Nouveau modèle › 3D › **Mécanique du solide** › Temporel ; unité mm.
2. Géométrie : **Cylindres** et **Différences** pour le fût, la tige, les contrefiches (axe défini par un vecteur), le tourillon, l'essieu ; **Sphère** à l'articulation du compas ; jantes et pneus en cylindres ; **Union**.
3. Matériaux : acier partout, aluminium sur les jantes, caoutchouc sur les pneus.
4. Définitions › **Interpolation** : `Fpb(t)` et `Fsol(t)` à partir des fichiers de l'étape A ; **Intégration** `intop1` sur l'empreinte des pneus ; variable `Ap = intop1(z<25[mm])`.
5. Physique : **Encastrement** sur les extrémités du tourillon et des contrefiches ; **Chargement sur frontière** sur l'empreinte, force par unité de surface (`kD*F/Ap*(z<25[mm])`, 0, `F/Ap*(z<25[mm])`) ; matériau › **Amortissement** › Rayleigh.
6. Maillage : Tétraédrique libre, taille max 65 mm, min 8 mm.
7. Étude **Dépendant du temps** 0 à 0,5 s (sortie tous les 5 ms, pas max 2,5 ms), solveur direct PARDISO.
8. Résultats : Surface `solid.mises` (0 à 860 MPa) ; *Maximum volumique* par pièce sur tous les pas de temps.

Fichiers : `P04v2_train_complet.mph` (sur le PC) ; figures : [scripts](scripts).
