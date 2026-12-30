# P06 : yacht de 25 m en navigation (vent, vitesse, safran, contraintes)

![Animation de navigation](animation/P06_yacht_navigation_COMSOL.gif)

*Yacht de 25 m modélisé dans COMSOL à l'échelle 1:50, en navigation de 0 à 57 s (temps réel) : démarrage, 25 nœuds, virage au safran, houle de 1 m, vent de face de 20 nœuds. Les couleurs donnent la contrainte de von Mises calculée par éléments finis, ramenée au bateau réel. Vidéo en meilleure qualité : [P06_yacht_navigation_COMSOL.mp4](animation/P06_yacht_navigation_COMSOL.mp4).*

**Lire l'animation** :
- **Titre de chaque image** (généré par COMSOL) : temps réel, vitesse en nœuds, phase de navigation, contrainte maximale calculée à cet instant aux pieds des montants.
- **Échelle de couleurs logarithmique, de 0,5 à 65 MPa** : elle montre à la fois les faibles contraintes de la carène (1 à 5 MPa, bleu-cyan), la superstructure et le bord du flybridge (5 à 20 MPa, vert-jaune) et les pieds des montants (rouge).
- **Répartition non uniforme** : les efforts du hard-top descendent par les 4 montants et se concentrent à leurs pieds, puis s'étalent dans le flybridge. Dans la houle (42 à 56 s), les pics montent à chaque vague.
- La valeur exacte du pic se lit dans le titre : il est trop localisé pour apparaître en rouge franc à cette résolution.

## 1. Problème industriel
Un yacht à moteur de 25 m porte un flybridge (pont supérieur) en porte-à-faux, coiffé d'un hard-top posé sur 4 montants en inox. En service, les fissures du gelcoat et les infiltrations apparaissent aux pieds de ces montants. Cela coûte un passage au chantier puis, à terme, une réparation de structure.

> **Question** : où se concentrent les contraintes pendant une vraie navigation (accélération, virage, houle, vent), quelle marge reste-t-il sur le bateau réel, et quelle modification simple la rétablit ?

## 2. Données et hypothèses
| Donnée | Maquette 1:50 | Bateau réel |
|---|---|---|
| Longueur × largeur | 500 × 120 mm | 25 × 6 m |
| Tirant d'eau | 30 mm | 1,5 m |
| Vitesse de croisière | 1,819 m/s | 25 nœuds |
| Houle | 10 mm, longueur 500 mm | 1 m, longueur 25 m |
| Vent vrai de face | 0 / 20 / 40 nœuds (vitesse ramenée à la maquette) | 0 / 20 / 40 nœuds |
| Coque, ponts, rouf | composite verre-époxy 1,5 mm, E = 17 GPa | |
| Cloisons | composite 2 mm | |
| Montants du hard-top | inox 316L, E = 193 GPa | |

La maquette respecte la **similitude de Froude**, qui garde les mêmes vagues et les mêmes mouvements. Variables :

| Variable | Description | Valeur |
|---|---|---|
| $\lambda$ | échelle | 50 |
| $V_m$, $V_r$ | vitesse maquette, bateau réel | m/s |
| $t_m$, $t_r$ | temps maquette, bateau réel | s |
| $\sigma_m$, $\sigma_r$ | contrainte maquette, bateau réel | MPa |

$$V_m=\frac{V_r}{\sqrt{\lambda}} \qquad t_r=t_m\sqrt{\lambda} \qquad \sigma_r=\lambda\,\sigma_m$$

Toutes les valeurs affichées (figures, animation) sont **déjà ramenées au bateau réel**.

## 3. Modèle COMSOL
![Modèle 3D et maillage](images/interface_comsol/08_maillage.jpg)

*Figure 1 – Modèle de structure en coques dans COMSOL : carène, rouf, flybridge, hard-top sur 4 montants, filières et chandeliers, balcon avant, hélices, safrans. Maillage en triangles, plus fin aux montants.*

L'étude enchaîne quatre modèles, tous fournis dans [comsol](comsol) :

| Modèle | Fichier | Ce qu'il calcule |
|---|---|---|
| CFD eau | [P06_CFD_eau_carene.mph](comsol/P06_CFD_eau_carene.mph) | pression de l'eau sur la carène et résistance à l'avancement |
| CFD air | [P06_CFD_air_vent.mph](comsol/P06_CFD_air_vent.mph) | pression et frottement du vent sur la superstructure |
| Dynamique | [P06_yacht_dynamique.mph](comsol/P06_yacht_dynamique.mph) | vitesse, trajectoire, cap, roulis, tangage pendant 62 s réels |
| Structure | [P06_yacht_structure_sans_solution.mph](comsol/P06_yacht_structure_sans_solution.mph) | contraintes à 181 instants de la navigation |

### Conditions aux limites appliquées sur la structure
| | Chargement | Où | Nœud COMSOL (physique Coque) |
|---|---|---|---|
| ![](images/bc_1_appui_elastique_flottaison.png) | **Flottaison** : l'eau porte le bateau comme un ressort | carène mouillée | Fondation élastique |
| ![](images/bc_2_pression_eau.png) | **Pression de l'eau** : hydrostatique + houle + pression de la CFD eau | toute la carène | Chargement sur frontière, pression suiveuse |
| ![](images/bc_3_vent.png) | **Vent** : efforts issus de la CFD air | parois émergées | Chargement sur frontière, force par unité de surface |
| ![](images/bc_4_poussee_safrans.png) | **Poussée des hélices, effort des safrans, lest** | fond arrière | Chargement sur frontière |
| ![](images/bc_5_montants_inox.png) | **Montants inox** : épaisseur de paroi propre | 4 montants | Épaisseur et excentrement + matériau 316L |

Le poids et les forces d'inertie (accélérations calculées par le modèle dynamique) s'appliquent sur toute la structure.

### Pressions réellement appliquées
| Eau, croisière 25 nœuds | Eau, dans la houle |
|---|---|
| ![](images/press_1_eau_croisiere.png) | ![](images/press_2_eau_houle.png) |

| CFD eau : écoulement autour de la carène | CFD air : vent sur la superstructure |
|---|---|
| ![](images/cfd_1_ecoulement_carene_25nd.png) | ![](images/cfd_2_vent_superstructure.png) |

- **Eau** : la pression croît avec la profondeur et se renforce à l'étrave, où l'eau est freinée.
- **Air** : surpression sur la face avant du rouf et du hard-top, dépression sur le dessus. Le vent tend donc à soulever le hard-top.

### Physique imposée
| Modèle | Interface COMSOL | Hypothèse |
|---|---|---|
| Structure | Mécanique des structures › **Coque** | parois minces, élastique linéaire, **quasi-statique** : équilibre résolu à 181 instants, les accélérations du bateau entrent comme forces d'inertie (d'Alembert) |
| CFD eau | Écoulement turbulent **k-ε**, stationnaire | modèle « double corps » : la surface de l'eau est un plan de symétrie |
| CFD air | Écoulement turbulent **k-ε**, stationnaire | vent apparent aligné sur l'axe du bateau |
| Mouvement du bateau | **EDO et EAD globales**, temporel | corps rigide : avance, cap, pilonnement, tangage, roulis ; équations ci-dessous |

Couplage **à sens unique** : CFD → dynamique → structure. La structure ne vibre pas dans le calcul (pas de dynamique propre de la coque) et le mouvement ne modifie pas l'écoulement.

### Équations du mouvement du bateau (modèle dynamique)
**Variables**

| Variable | Description | Valeur (maquette 1:50) |
|---|---|---|
| $X$, $Y$, $\psi$ | position et cap | calculés |
| $U$, $r$ | vitesse d'avance, vitesse de rotation en lacet | calculés |
| $z$, $\theta$, $\varphi$ | pilonnement, tangage, roulis | calculés |
| $m$ | masse du bateau (égale au déplacement calculé par COMSOL) | 0,966 kg |
| $a_{11}$ | masse d'eau ajoutée en avance | $0{,}05\,m$ (estimée) |
| $T$ | poussée des hélices, régulée pour suivre la vitesse de consigne | limitée par $P_{max} = 2{,}567$ W |
| $R(U)$ | résistance de l'eau, interpolée sur les 4 vitesses calculées | **CFD eau COMSOL** |
| $X_w$ | traînée du vent, $\tfrac12 \rho_a\, C_dA\, V_{app}\lvert V_{app}\rvert$ | $C_dA = 3{,}615\times10^{-3}$ m² (**CFD air COMSOL**) |
| $V_{app}$ | vent apparent = vitesse + vent vrai de face | |
| $T_N$, $K_N$ | constante de temps et gain de giration (Nomoto) | 1,5 et 1,2 (estimés) |
| $L_{wl}$ | longueur à la flottaison | 487 mm |
| $\delta$ | angle de safran : 10° de 30,5 à 41 s | imposé |
| $m_{ii}$ | masse ou inertie, eau ajoutée comprise | estimées |
| $c_{33}$, $c_{44}$, $c_{55}$ | raideurs hydrostatiques $\rho g A_w$, $\rho g V\,GM_t$, $\rho g V\,GM_l$ | $A_w$, $V$ calculés ; $GM_t = 20{,}2$ mm, $GM_l = 789$ mm |
| $b_{ii}$ | amortissements, $2\zeta\sqrt{c\,m}$ | $\zeta$ = 0,25 (pilonnement, tangage), 0,08 (roulis), estimés |
| $F_3$, $M_5$, $M_4$ | force et moments de la houle (pression de la vague non perturbée intégrée sur la flottaison) | houle 10 mm, longueur 500 mm |
| $M_t$ | moment de gîte en virage, $-m\,U\,r\,(KG - T/2)$ | $KG$ = 46 mm, $T$ = 30 mm |

**Équations résolues par COMSOL**

| Mouvement | Équation | Ce qu'elle traduit |
|---|---|---|
| Trajectoire | $\dot X = U\cos\psi \qquad \dot Y = U\sin\psi \qquad \dot\psi = r$ | le bateau avance selon son cap |
| Avance | $(m + a_{11})\,\dot U = T - R(U) - X_w$ | la poussée accélère le bateau, l'eau et le vent le freinent |
| Virage (Nomoto) | $T_N \dfrac{L_{wl}}{U}\,\dot r + r = K_N \dfrac{U}{L_{wl}}\,\delta$ | le safran fait tourner le bateau d'autant plus vite qu'il va vite |
| Pilonnement | $m_{33}\ddot z + b_{33}\dot z + c_{33} z = F_3(t)$ | oscillateur : la vague soulève, l'eau rappelle |
| Tangage | $m_{55}\ddot\theta + b_{55}\dot\theta + c_{55}\theta = M_5(t)$ | idem en rotation avant-arrière |
| Roulis | $m_{44}\ddot\varphi + b_{44}\dot\varphi + c_{44}\varphi = M_4(t) + M_t$ | la vague et la force centrifuge du virage font gîter, la stabilité ($GM_t$) redresse |

Où trouver ces équations dans [P06_yacht_dynamique.mph](comsol/P06_yacht_dynamique.mph) : *Composant › EDO et EAD globales › Équations globales 1* (une ligne par mouvement), coefficients dans *Définitions globales › Paramètres* et *Définitions globales › Variables*.

## 4. Résultats sur la conception initiale
![Zone critique](images/res_3_zone_critique.png)

*Figure 2 – Les contraintes se concentrent aux pieds des montants du hard-top.*

| Vue 3/4 | Sous la carène |
|---|---|
| ![](images/res_1_vonmises_vue_3-4.png) | ![](images/res_2_vonmises_dessous.png) |

| Zone (bateau réel) | Contrainte |
|---|---|
| **Pieds des montants du hard-top, paroi 0,6 mm** | **jusqu'à 136 MPa** (dans la houle, t = 45,4 s) |
| Superstructure, bord du flybridge | environ 33 MPa |
| Carène, entre les cloisons | environ 10 MPa |

- **Pourquoi les montants** : tout le hard-top, haut placé, passe par 4 petites sections. Dans la houle, ses forces d'inertie s'ajoutent à son poids à chaque vague.
- **Marge** : l'inox 316L a une limite élastique minimale de 170 MPa. Le coefficient de sécurité tombe à **1,25**, sous un chargement répété à chaque vague. C'est le point faible, cohérent avec les fissures observées en service.

### Influence du vent, de la vitesse et du safran
| Vent vrai de face (25 nd, t = 45,4 s) | 0 nd | 20 nd | 40 nd |
|---|---|---|---|
| Effort de traînée du vent | 0,9 kN | 2,9 kN | 6,1 kN |
| Soulèvement du hard-top | 1,1 kN | 3,6 kN | 7,5 kN |
| σ max aux pieds de montants (optimisé) | 61,8 MPa | 62,0 MPa | 62,4 MPa |

| Vent 0 nd | Vent 20 nd | Vent 40 nd |
|---|---|---|
| ![](images/vent_pression_0nd.png) | ![](images/vent_pression_20nd.png) | ![](images/vent_pression_40nd.png) |

**Lecture** : même à 40 nœuds de vent de face, le vent ajoute moins de 1 % à la contrainte des montants. Ce sont la houle et l'inertie qui dimensionnent. Le soulèvement du hard-top (7,5 kN) reste à reprendre par la fixation de ses montants.

| Safran 5°, 10°, 15° à 25 nd | Roulis en virage |
|---|---|
| ![](images/dyn_1_trajectoire_safran.png) | ![](images/dyn_2_roulis_safran.png) |

| Safran | Rayon de giration | Gîte |
|---|---|---|
| 5° | 257 m | 6,9° |
| 10° | 129 m | 13,7° |
| 15° | 86 m | 20,6° |

| Vitesse 15, 20, 25 nd (safran 10°) | Trajectoire | Roulis |
|---|---|---|
| ![](images/dyn_3_vitesse.png) | ![](images/dyn_4_trajectoire_vitesse.png) | ![](images/dyn_5_roulis_vitesse.png) |

**Lecture** : la gîte croît avec la vitesse (4,3° à 15 nd, 13,7° à 25 nd) et avec l'angle de safran. Au-delà de 15° de safran à 25 nœuds, la gîte dépasse 20° : le virage serré à pleine vitesse est le cas de navigation le plus sévère pour l'équipage et l'aménagement.

## 5. Solution : montants à paroi épaissie
| Conception initiale : paroi 0,6 mm | Conception optimisée : paroi 1,0 mm |
|---|---|
| ![](images/montants_initial_e06.png) | ![](images/montants_optimise_e10.png) |

La seule modification porte sur l'**épaisseur de paroi des 4 montants inox**, de 0,6 à 1,0 mm (30 à 50 mm sur le bateau réel). Tout le reste est identique : géométrie, matériaux, navigation, houle, vent.

*Une variante avec platines élargies sous les pieds a aussi été calculée. Posées sur l'arrondi du flybridge, elles créaient de nouveaux pics de contrainte : elle a été écartée.*

![Comparaison](images/comparaison_sigma_montants.png)

*Figure 3 – Contrainte maximale aux pieds des montants pendant toute la navigation.*

| | Initial (0,6 mm) | Optimisé (1,0 mm) |
|---|---|---|
| σ max (houle, bateau réel) | 136 MPa | **62 MPa** |
| Coefficient de sécurité (316L, 170 MPa) | 1,25 | **2,7** |

- **À l'arrêt et en croisière**, la contrainte passe d'environ 120 à 55 MPa.
- **Dans la houle (42 à 56 s)**, elle oscille à chaque vague. Le pic baisse de plus de moitié, ce qui allonge fortement la durée de vie en fatigue des soudures.

![Déplacement](images/res_4_deplacement.png)

*Figure 4 – Déformée de la structure optimisée (amplifiée) : le hard-top bascule légèrement vers l'arrière sous l'inertie et le vent.*

## 6. Reproduire l'étude dans COMSOL
Ouvrir [P06_yacht_structure_sans_solution.mph](comsol/P06_yacht_structure_sans_solution.mph). Les fichiers de données de [data](data) doivent être placés dans un dossier `donnees` à côté du modèle (ou rechargés depuis chaque nœud *Interpolation*).

**1. Paramètres** – *Définitions globales › Paramètres* : échelle `lam`, épaisseurs `e_c`, `e_r`, `e_s`, vent `Vw` (en nœuds).

![](images/interface_comsol/01_parametres.jpg)

**2. Données importées** – *Définitions globales › Interpolation* :
- `dyn` : mouvement du bateau (`dynamique_reference.txt`), une fonction par colonne ;
- `pc` : pression de la CFD eau (`eau_pression_CFD_carene_25nd.txt`) ;
- `tw` : efforts de la CFD air (`vent_traction_CFD_air.txt`).

**3. Matériaux** – *Composant › Matériaux* : composite (E = 17 GPa, ν = 0,28, ρ = 1 850 kg/m³) sur toute la structure ; inox 316L sur la sélection *Montants du hard-top*.

**4. Physique Coque** – clic droit sur *Coque* :

| Étape | Nœud à ajouter | Sélection | Réglage | Capture |
|---|---|---|---|---|
| a | *Épaisseur et excentrement* | Montants du hard-top | `e_s` | [voir](images/interface_comsol/03_epaisseur_montants.jpg) |
| b | *Fondation élastique* | Carène mouillée | raideur par surface `rho_w*g_const` | [voir](images/interface_comsol/04_ressort_flottaison.jpg) |
| c | *Chargement sur frontière* › Pression suiveuse | Carène | `p_hs+p_cfd` | [voir](images/interface_comsol/05_pression_eau.jpg) |
| d | *Chargement sur frontière* › Force par unité de surface | Parois émergées exposées au vent | `twx(x,y,z)*q_w`, idem en y et z | [voir](images/interface_comsol/06_vent.jpg) |
| e | *Chargement sur frontière* | Fond arrière | poussée, safrans, lest | [voir](images/interface_comsol/07_poussee_safrans.jpg) |
| f | *Chargement sur frontière* | Structure (toutes) | poids + inertie | |

Les expressions `p_hs`, `p_cfd`, `q_w` sont dans *Composant › Définitions › Variables*.

**5. Maillage** – *Maillage structure* › *Triangle libre* ; *Construire tout*.

**6. Étude** – *Structure : navigation complète* › *Stationnaire* › *Extensions de l'étude* › cocher *Balayage de paramètres auxiliaires*, paramètre `tr`, liste `range(0,0.4,40) range(40.2,0.2,50) range(50.4,0.4,62)` ; *Calculer* (environ 6 min).

![](images/interface_comsol/09_etude_balayage_temps.jpg)

**7. Résultats** – *Animation de navigation* : Surface `lam*shell.mises` en MPa, avec *Déformation* (position et angles du bateau) et *Apparence du matériau*. Changer `e_s` dans les paramètres puis relancer pour comparer les deux conceptions.

**Vent** : l'étude *stdVent* relance l'instant t = 45,4 s pour `Vw` = 0, 20, 40.

## 7. Ce qui est calculé et ce qui est décoratif
| Élément | Origine |
|---|---|
| Couleurs de contrainte, graphes, tableaux | calcul éléments finis COMSOL (181 instants), × 50 |
| Mouvement du bateau | modèle dynamique COMSOL |
| Pression de l'eau, résistance | CFD eau COMSOL (k-ε) |
| Efforts du vent | CFD air COMSOL (k-ε), vent aligné sur l'axe du bateau |
| Masses ajoutées, amortissements, efficacité du safran | **estimés** (ordres de grandeur) |
| Sillage en V, rides et transparence de l'eau, ciel | **décoratif** : rendu COMSOL, sans valeur de calcul |
| Filières, chandeliers, balcon avant, teck, hélices, dômes radar | **géométrie d'aspect** dessinée dans COMSOL, non calculée (pas de contrainte affichée) |

## 8. Limites
- **Épaisseurs** : à l'échelle réelle, la maquette correspond à des parois de 75 mm (coque) et 50 mm (montants). Les valeurs servent à **localiser** et **comparer**, pas à dimensionner un vrai stratifié sandwich.
- **Tossage** : les impacts de l'étrave sur la vague ne sont pas modélisés (norme ISO 12215-5).
- **Vent** : seul le vent de face est étudié.
- **Pieds de montants** : la valeur du pic dépend du maillage (angle vif). La localisation et l'écart entre les deux conceptions sont fiables.

## 9. Conclusion
- **Zone critique** : les pieds des montants du hard-top, chargés à chaque vague.
- **Solution retenue** : paroi des montants portée de 0,6 à 1,0 mm. Le pic passe de 136 à 62 MPa et le coefficient de sécurité de 1,25 à 2,7, sans dégrader la superstructure.
- **Vent** : effet faible sur les contraintes, mais un soulèvement du hard-top à reprendre par les fixations.
- **Safran** : au-delà de 10° à 25 nœuds, la gîte dépasse 13° ; limiter l'angle de barre à pleine vitesse.

*Les fichiers de la version précédente (`P06v2_*`, dossier [results](results)) sont conservés pour l'historique.*
