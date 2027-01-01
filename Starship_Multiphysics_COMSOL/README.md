# Starship / Super Heavy : contraintes dans les parois du pas de tir à la séparation

Le projet a deux parties :
- **A.** la tour de lancement seule, calculée avec **Code_Aster** (SALOME-MECA 2025) avant la pose du lanceur ;
- **B.** le lanceur, calculé avec **COMSOL Multiphysics**.

## Partie A – La tour de lancement seule, avant la pose du lanceur (Code_Aster)

![Tour de lancement calculée avec Code_Aster](Animations/Tour_CodeAster.gif)

*Animation : les couleurs sont les contraintes calculées par Code_Aster. La tour tourne d'abord sous son poids, puis le vent monte jusqu'au cas de calcul, avant des vues rapprochées des zones les plus chargées. Pendant la montée du vent, chaque image est une vraie combinaison linéaire des deux calculs Code_Aster. La rotation de la caméra est une mise en scène. Le sol, la dalle, la mer et le ciel sont construits dans ParaView et ne sont pas calculés. Vidéo : [Tour_CodeAster.mp4](Animations/Tour_CodeAster.mp4).*

### A.1 Le problème
Avant de poser 5 000 t de lanceur à côté d'elle, la tour doit tenir seule. Elle porte déjà ses bras de levage en porte-à-faux (plus de 280 t à 130 m de haut) et doit résister à un ouragan sur la côte du Texas.

> **Question technique** : la tour est-elle assez raide et assez résistante sous son propre poids, puis sous l'ouragan de calcul ? Où sont les barres les plus chargées ?

### A.2 Données et hypothèses
| Grandeur | Valeur | Source / statut |
|---|---|---|
| Géométrie | Tour du modèle COMSOL (partie B) à l'échelle réelle : 138,5 m, section 11 × 11 m, 14 étages en croix de Saint-André | modèle du projet (la tour réelle mesure 146 m) |
| Acier | S355, $E$ = 210 GPa, $R_e$ = 355 MPa | hypothèse |
| Montants | caisson 1 000 × 40 mm | hypothèse de dimensionnement |
| Traverses / diagonales | tubes Ø 610 × 20 / Ø 406 × 16 mm | hypothèse de dimensionnement |
| Bras de levage + chariots | 293 t à 129–132 m, porte-à-faux de 14,6 m | hypothèse (ordre de grandeur publié : « des centaines de tonnes ») |
| Bras d'alimentation (QD) | 60 t à 92 m | hypothèse |
| Vent d'ouragan | 75 m/s (168 mph), rafale de 3 s, zone côtière « Seaward » du Texas (ASCE 7-10), exposition D | valeur réglementaire |
| Cas 1 : tour seule | poids propre + bras | — |
| Cas 2 : ouragan (ELU) | 1,2 × poids + vent, sans masquage entre faces (prudent) | ASCE 7 |

### A.3 Modèle Code_Aster
| Modèle (1 697 poutres, 1 460 nœuds) | Conditions aux limites et charges |
|---|---|
| ![](Figures/tour_modele.png) | ![](Figures/tour_conditions_limites.png) |

| Où | Commande Code_Aster | Ce qu'elle représente |
|---|---|---|
| Toutes les barres | `AFFE_MODELE`, modélisation `POU_D_T` | poutres de Timoshenko |
| Montants, traverses, diagonales, bras | `AFFE_CARA_ELEM`, sections `RECTANGLE` creuse et `CERCLE` creux | profils du tableau A.2 |
| 4 pieds | `AFFE_CHAR_MECA`, `DDL_IMPO` (6 degrés bloqués) | encastrement sur les fondations |
| Toute la tour | `PESANTEUR` | poids propre ; masse des bras par masse volumique équivalente |
| Chaque famille de barres | `AFFE_CHAR_MECA_F`, `FORCE_POUTRE` | vent normal à la barre, $q(z)$ variable avec la hauteur, + poids |
| Études | `MECA_STATIQUE`, `CALC_MODES` (fréquences puis flambement) | statique, modes propres, facteur de flambement |

![Maillage du pied de tour](Figures/tour_maillage.png)

### A.4 Résultats

**Cas 1 : tour seule, avant la pose du lanceur**

![](Figures/tour_poids_propre.png)

| Famille (calcul Code_Aster) | Contrainte max | Taux de travail (flambement compris) |
|---|---|---|
| Bras de levage (attache) | 174 MPa | 0,49 |
| Montants | 98 MPa | 0,28 |
| Diagonales / traverses | 61 / 47 MPa | 0,18 / 0,13 |

Toutes les barres restent sous la moitié de leur capacité. Le porte-à-faux des bras fait pencher la tête de tour de **95 mm** vers le lanceur, soit $H$/1 460, et le bout des bras descend de 85 mm. La tour est donc **raide et résistante avant la pose du lanceur**. Ce dévers de 95 mm est à reprendre au montage, par exemple par un réglage de verticalité, pour que les bras arrivent bien en face des points de prise du lanceur.

**Cas 2 : ouragan de calcul**

| Pied de tour | Attache des bras |
|---|---|
| ![](Figures/tour_pied.png) | ![](Figures/tour_bras.png) |

| Grandeur (calcul Code_Aster) | Valeur |
|---|---|
| Bras de levage : contrainte / taux de travail | 281 MPa / 0,79 |
| Montants sous le vent, au pied : contrainte / compression | 277 MPa / 32,4 MN, taux de travail 0,81 |
| Diagonales du premier étage | 182 MPa, taux de travail 0,59 |
| Déplacement en tête | 905 mm ($H$/153) |
| Facteur critique de flambement global $\alpha_{cr}$ | 9,4 |
| Fréquences propres | 0,40 Hz (flexion Y), 0,43 Hz (flexion X), 0,81 Hz (3ᵉ mode, sans masse effective en translation : torsion) |

- **Pied de tour** : les montants sous le vent sont les barres les plus chargées. Le moment de renversement du vent (642 MN·m) s'y transforme en compression. Avec un taux de travail de 0,81, il reste environ 20 % de marge.
- **Attache des bras** : le porte-à-faux en flexion, sous poids et vent, y donne la contrainte maximale, 281 MPa.
- **Flambement** : $\alpha_{cr}$ = 9,4, juste sous la limite de 10 de l'Eurocode 3 en dessous de laquelle les effets du second ordre doivent être pris en compte. Ces effets majorent les efforts d'environ 12 % ($1/(1-1/\alpha_{cr})$), ce qui porte le taux des montants à environ 0,91. La tour tient, mais sans grande réserve.

### A.5 Vérification à la main
| Grandeur | Formule | Main | Code_Aster | Écart |
|---|---|---|---|---|
| Masse totale | $\sum \rho A L$ + bras | 1 477 t | 1 477 t | 0 % |
| Vent total | $\int q(z)\,G\,C_f\,d\,dz$ | 8,15 MN | 8,24 MN | 1,1 % |
| Moment de renversement | $\int q(z)\,G\,C_f\,d\,z\,dz$ | 636 MN·m | 642 MN·m | 0,9 % |
| Montant sous le vent | $M/(2b) + 1{,}2\,m g/4$ | 33,3 MN | 32,4 MN | 2,8 % |
| Flèche en tête | flexion $\int M (H-z)/(EI)\,dz$ + cisaillement des croix | 936 mm | 905 mm | 3,4 % |
| 1ʳᵉ fréquence | Rayleigh, console | 0,44 Hz | 0,40 Hz | 10 % (Rayleigh majore) |

Variables : $q(z)$ est la pression dynamique du vent à la hauteur $z$, $G$ = 0,85 le facteur de rafale, $C_f$ le coefficient de traînée de la barre (2,0 caisson, 1,2 tube), $d$ sa largeur, $b$ = 11 m l'entraxe des montants, $m$ la masse totale, $EI$ la rigidité de flexion de la tour ($I = 4 A_{montant} (b/2)^2$). Script : [verification_analytique.py](Tour_CodeAster/scripts/verification_analytique.py).

### A.6 Conclusion et limites
- **Avant la pose du lanceur**, la tour est rigide et largement dimensionnée : taux de travail de 0,49 au maximum, et 95 mm de dévers en tête à rattraper au montage.
- **Sous l'ouragan de calcul**, la tour tient : taux de travail de 0,81 au maximum (0,91 avec le second ordre). Les montants du pied et les attaches des bras sont les zones à surveiller.
- **Limites** :
  - les fréquences propres sont inférieures à 1 Hz, donc la tour est « flexible » au sens de l'ASCE 7. Le facteur de rafale devrait être calculé pour une structure dynamique plutôt que pris à 0,85 ;
  - les profils sont des hypothèses, ce ne sont pas ceux de la tour réelle ;
  - ni les assemblages boulonnés ni les fondations n'ont été vérifiés.

### A.7 Refaire le calcul dans SALOME-MECA
1. Copier le dossier [Tour_CodeAster](Tour_CodeAster) sur le PC. Dans `tour.export`, remplacer le chemin `C:\Users\admin\...` par celui du dossier.
2. **Lancer le calcul** (c'est ainsi qu'il a été fait) : ouvrir *SALOME-MECA 2025 Shell*, aller dans le dossier, puis taper `C:\SALOME-MECA\2025\W64\CODE_ASTER_17.4\bin\run_aster.bat tour.export`. Le calcul prend moins d'une minute.
3. **Ou avec AsterStudy** : lancer *SALOME-MECA 2025*, ouvrir le module *AsterStudy*, importer le fichier de commandes `tour.comm`, associer l'unité 20 au maillage `tour.mail` (format ASTER), puis lancer le calcul.
4. **Résultats** :
   - `tour.resu` donne la masse, les déplacements, les réactions, les fréquences et le facteur de flambement ;
   - les fichiers `sipm_*.csv` et `efge_*.csv` donnent les contraintes et les efforts de chaque barre ;
   - `tour.rmed` s'ouvre dans *ParaVis* : *Warp By Vector* sur `DEPL`, puis coloration par `SIPM_ELNO`.
5. **Images et animation** : scripts [build_vtu.py](Tour_CodeAster/scripts/build_vtu.py) et [render_tour.py](Tour_CodeAster/scripts/render_tour.py), à lancer avec `pvpython` (ParaView).

## Partie B – Le lanceur (COMSOL Multiphysics)

![Lancement calculé dans COMSOL](Animations/Starship_lancement_COMSOL.gif)

*Animation : les couleurs sur le lanceur sont les contraintes de von Mises calculées par COMSOL. Le mouvement (montée, séparation) est cinématique. Les panaches orange sont décoratifs : ils ne sont pas calculés. Vidéo complète : [Starship_lancement_COMSOL.mp4](Animations/Starship_lancement_COMSOL.mp4).*

## 1. Le problème

Un lanceur en acier inoxydable a des parois de quelques millimètres pour 9 m de diamètre. Pendant la montée, trois charges évoluent en même temps :

- la **pression** des réservoirs ;
- la **colonne d'ergols**, qui pèse de plus en plus lourd à mesure que l'accélération augmente, alors que sa hauteur diminue ;
- la **compression** due à la poussée, qui augmente quand la fusée s'allège.

> **Question technique** : où se trouve la paroi la plus chargée, à quel moment du vol, et que se passe-t-il à l'allumage, quand la poussée monte alors que le lanceur est encore retenu ?

## 2. Données et hypothèses

| Grandeur | Valeur réelle | Maquette 1:100 | Source / statut |
|---|---|---|---|
| Hauteur totale, diamètre | 121 m, 9 m | 1 210 mm, 90 mm | données publiques |
| Super Heavy : sec / ergols | 200 t / 3 400 t | ÷ 10⁶ | données publiques |
| Starship : sec / ergols | 100 t / 1 200 t | ÷ 10⁶ | données publiques |
| Poussée 33 Raptor | 74,4 MN | 7,44 kN | données publiques |
| $I_{sp}$ niveau de la mer | 327 s | – | données publiques |
| Paroi en acier 304L | 4 mm | 0,04 mm | ordre de grandeur publié |
| Pression des réservoirs $p_u$ | 4 bar | 4 bar | **hypothèse** (non publiée ; 2, 4 et 6 bar ont été comparés) |
| Amortissement structural | 1 % | 1 % | **hypothèse** |

**Similitude de réplique** (facteur d'échelle $\lambda = 100$, même matériau). La maquette fait 1:100 et a les mêmes contraintes que le vrai lanceur. Variables :

- $L$ : longueur ; $t$ : temps ; $a$ : accélération ; $F$ : force ; $m$ : masse ; $f$ : fréquence ; $\sigma$ : contrainte ;
- indice $m$ : maquette ; indice $r$ : réel.

Lois de passage :

$$L_m=\frac{L_r}{\lambda},\quad t_m=\frac{t_r}{\lambda},\quad a_m=\lambda\,a_r,\quad F_m=\frac{F_r}{\lambda^2},\quad m_m=\frac{m_r}{\lambda^3},\quad f_r=\frac{f_m}{\lambda},\quad \sigma_m=\sigma_r$$

Ainsi, toutes les contraintes affichées sont celles du lanceur réel. Les vitesses réelles ne sont jamais appliquées à la maquette.

**Trajectoire** ([trajectoire_montee.py](Python/trajectoire_montee.py)) : montée verticale. Variables :

- $m$ : masse instantanée ; $v$ : vitesse ; $T$ : poussée ; $D$ : traînée ; $g_0$ : pesanteur ;
- $\dot m$ : débit massique ; $n$ : facteur de charge axial vu par la structure.

$$m\frac{dv}{dt}=T-D-m g_0,\qquad \dot m=-\frac{T}{I_{sp}\,g_0},\qquad n=\frac{T-D}{m\,g_0}$$

Résultat à l'extinction de Super Heavy : $t$ = 142 s, 109 km d'altitude, 7 900 km/h, $n$ = 4,8 g. Le vrai booster réduit sa poussée en fin de vol pour limiter $n$. Ce modèle ne le fait pas, donc il majore $n$ en fin de vol.

## 3. Modèle COMSOL

| Sur le pas de tir avant allumage (σ calculée) | Géométrie complète |
|---|---|
| ![](Figures/vm_pas_de_tir.png) | ![](Figures/Starship_pas_de_tir.png) |

- **Calcul** : composant « Lanceur (coques porteuses) ». Il comprend :
  - les viroles ;
  - 6 fonds elliptiques 2:1 : bas, commun et haut de chaque étage ;
  - les plaques de poussée ;
  - l'anneau de séparation ajouré (36 montants) ;
  - les volets et les grilles.

  Maillage : environ 27 900 triangles de coque.
- **Visualisation** : composant séparé, non calculé. Il comprend la tour avec ses bras, la table de lancement, les 39 Raptor et les réservoirs au sol.

**Conditions aux limites**

| Charge / liaison | Où | Valeur maquette |
|---|---|---|
| Pression des ergols + colonne hydrostatique | parois et fonds de chaque réservoir | $p_u+\rho\,g_e\,(z_{liq}-z)$ |
| Poids propre et masses non modélisées | toutes les coques | accélération $g_e=\lambda\,n\,g_0$ |
| Poussée des 33 Raptor | arête jupe / plaque de poussée (z = 30 mm) | $(T-D)/\lambda^2$ |
| En vol : équilibre dynamique | lanceur libre | Suppression des mouvements de corps rigide |
| Sur le pas de tir : bras de maintien | bord inférieur de la jupe (z = 0) | Encastrement |

Variables de la pression : $\rho$ est la masse volumique de l'ergol (LOX 1 141 kg/m³, CH4 422 kg/m³). $z_{liq}$ est le niveau du liquide, qui baisse avec la fraction d'ergols restants.

**Études**

1. *Statique en vol* : 15 instants de 0 à 140 s, balayage conjoint de $n$ et du niveau d'ergols.
2. *Statique sur le pas de tir* : poids à 1 g et pressurisation.
3. *Temporel* : allumage. La poussée monte de 0 à 100 % en 2 s réelles pendant que les bras retiennent le lanceur ; 4 s réelles sont simulées.
4. *Fréquences propres* : sur le pas de tir.

## 4. Résultats

### Pendant la montée

![](Figures/graphe_contraintes_vol.png)

- **Bas du réservoir LOX du booster** : contrainte la plus forte au décollage (880 MPa). La colonne de LOX y pousse le plus fort sur la paroi. Pendant la montée, cette colonne se vide plus vite que l'accélération n'augmente, donc la contrainte baisse jusqu'à 557 MPa vers 80 s. Ensuite, la compression due à la poussée domine et la contrainte remonte.
- **Anneau de séparation** : point critique en fin de vol (de 386 à 1 142 MPa). Il porte tout le Starship encore plein (1 365 t) sous 4,8 g, avec seulement 65 % de matière à cause des ouïes. Il dépasse 1 000 MPa à partir de 128 s. Sur le vrai lanceur, cet anneau est beaucoup plus épais qu'une virole de 4 mm, et la poussée est réduite en fin de vol.
- **Réservoirs du Starship** : la contrainte augmente régulièrement (de 430 à 640 MPa), car ils restent pleins alors que l'accélération augmente.
- **Jonctions fond / virole** (pics de 2 à 6 GPa, en rouge dans l'animation) : il s'agit de flexion locale au changement de forme. C'est là que, sur un vrai réservoir, on soude des anneaux ou on épaissit la tôle. Avec une paroi de 4 mm partout, le modèle les surestime.

| | Vol à 90 s | Extinction du booster (142 s) |
|---|---|---|
| Contrainte calculée par COMSOL | ![](Figures/vm_t90s.png) | ![](Figures/vm_extinction_booster.png) |

### À l'allumage, sur le pas de tir

![](Figures/graphe_dynamique_allumage.png)

- **Jupe arrière, au départ** : comprimée par le poids du lanceur plein (400 MPa).
- **Jupe arrière, quand la poussée monte** : la jupe se décharge. La contrainte passe par zéro à 1,25 s, quand la poussée égale le poids ($T/W$ = 1,556 → 64 % de poussée). Elle finit en **traction** à 250 MPa : les bras de maintien retiennent l'excédent de poussée.
- **Reste du lanceur** : la poussée et la réaction des bras sont à 30 mm l'une de l'autre, donc le reste du lanceur ne « voit » la poussée qu'au lâcher des bras. Le LOX reste à 674 MPa à 1 MPa près.
- **Effet dynamique** : faible. La poussée monte en 2 s, ce qui est lent devant la période propre axiale, donc le surcroît dû à la dynamique ne dépasse pas 1 %.

## 5. Vérification à la main

Variables : $p$ est la pression locale, $R$ = 4,5 m le rayon, $t$ = 4 mm l'épaisseur, $M_{SS}$ la masse du Starship plein et $A$ la section d'acier de l'anneau.

| Vérification | Formule | Main | COMSOL | Écart |
|---|---|---|---|---|
| Contrainte circonférentielle, LOX booster, décollage | $\sigma_\theta=pR/t$ | 839 MPa | 838 MPa | 0,1 % |
| Contrainte circonférentielle, LOX booster vide (4 bar) | $\sigma_\theta=p_uR/t$ | 450 MPa | 449 MPa | 0,2 % |
| Masse au décollage | $\sum m$ | 4 900 t (publié) | 4 877 t | 0,5 % |
| Poussée appliquée | $(T-D)$ | 74,4 MN | 74,4 MN | < 0,1 % |
| Anneau de séparation, 140 s | $\sigma=M_{SS}\,n\,g_0/A$ | 873 MPa (moyenne) | 1 142 MPa (bord d'ouïe) | concentration ≈ 1,3 au bord des ouïes |
| Fréquence axiale sur le pas de tir | $f\approx c/4L$ avec $c=\sqrt{EA/\mu}$ | ≈ 1,5 Hz | 1,67 Hz (période de 0,6 s lue sur l'oscillation du nez) | 10 % |
| 1ᵉʳ mode de flexion sur le pas de tir | poutre encastrée-libre | 0,09 Hz (masse uniforme) | 0,13 Hz | même ordre (la masse est concentrée en bas) |

Dans la formule de la fréquence axiale, $E$ est le module d'Young, $\mu$ la masse par mètre de lanceur et $L$ la hauteur.

## 6. Conclusion

- **Plus forte contrainte au décollage** : la paroi la plus chargée est le **bas du réservoir LOX du booster**, au décollage, à cause de la pression hydrostatique.
- **Plus forte contrainte en fin de vol** : l'**anneau de séparation**, quand l'accélération est maximale. C'est la zone à renforcer en priorité.
- **Limite du modèle** : avec une paroi de 4 mm uniforme, deux zones dépassent l'ordre de grandeur de la limite élastique du 304L écroui (≈ 1 000 MPa) : les jonctions de fonds et l'anneau en fin de vol. Le vrai lanceur doit donc y avoir des épaisseurs ou des raidisseurs plus importants. Ce résultat vient de l'hypothèse de paroi uniforme ; ce n'est pas une donnée constructeur.
- **Allumage** : la montée de poussée inverse l'effort dans la jupe arrière, qui passe de la compression à la traction. Les bras de maintien et la jupe doivent donc être dimensionnés dans les deux sens.

**Non calculé :**
- l'étude thermique (ergols cryogéniques, chauffage par les jets) ;
- le lâcher des bras ;
- les charges latérales (vent, braquage des moteurs) ;
- le Starship seul après la séparation.

## 7. Reproduire dans COMSOL (interface graphique)

1. **Ouvrir le modèle** : *Fichier › Ouvrir* `COMSOL_Models/Starship_modele_leger.mph`. Ce fichier contient le modèle sans maillage ni solution.
2. **Mailler** : *Définitions globales › Paramètres* contient toutes les données (`lam`, `T_r`, `pu`, `nax`, `fr`…). Dans *Lanceur › Maillage*, cliquer sur *Construire tout*. Faire de même pour *Visualisation › Maillage*.
3. **Statique en vol** : dans *Étude « Statique en vol »*, ouvrir *Analyse paramétrique*. Les listes `nax` et `fr` correspondent aux 15 instants de [Data/trajectoire_montee_SH.txt](Data/trajectoire_montee_SH.txt). Cliquer sur *Calculer* (environ 2 min).
4. **Sur le pas de tir** : *Étude « Statique sur le pas de tir »* › *Calculer*. Cette étude utilise l'*Encastrement* « Bras de maintien » ; la *Suppression des mouvements de corps rigide* est désactivée dans *Étape › Physique et variables*.
5. **Allumage** : *Étude « Dynamique temporelle »* › *Temporel*.
   - Valeurs initiales : *Solution de l'étude « Pas de tir »*.
   - Charge : *Chargement sur arête* « Poussée transitoire », `T_full*min(t/t_ramp,1)`.
   - Solveur : *Configurations du solveur › Solveur temporel › BDF*, pas fixe de 0,5 ms.

   Cliquer sur *Calculer* (environ 25 min, 2,4 Go de mémoire).
6. **Résultats** : groupe *Animation du lancement* (surfaces `shell.mises` en GPa, de 0 à 1). Pour une image : *Export › Image*.

## Fichiers

| Dossier | Contenu |
|---|---|
| `3D_Models/` | Géométries STEP : coques de calcul, pas de tir de visualisation |
| `COMSOL_Models/` | Modèle `.mph` sans solution. Les modèles calculés (1,1 Go) restent sur le poste. |
| `Python/` | Trajectoire, graphes |
| `Data/` | Trajectoire, contraintes aux 15 instants, réponse à l'allumage (exportées de COMSOL) |
| `Animations/`, `Figures/vm_*.png`, `Figures/Starship_pas_de_tir.png`, `Figures/separation_cinematique.png` | Images rendues dans COMSOL (animation : images COMSOL assemblées en vidéo) |
| `Figures/graphe_*.png` | Courbes tracées en Python (`Python/graphes_resultats.py`) à partir des données exportées de COMSOL |
