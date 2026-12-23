# E03 bis : cuve horizontale sous pression DN1000, en 3D complète

> **Problème industriel.** Une cuve horizontale de 2,4 m³ (virole Ø1006 × 6 mm, fonds elliptiques 2:1) porte un trou d'homme DN500, un piquage d'entrée DN150, trois petits piquages (DN80 en haut, vidange DN100 en bas, DN50 latéral), toutes avec brides boulonnées, et repose sur deux berceaux soudés. À l'épreuve hydraulique, l'inspecteur demande où la tôle est la plus sollicitée et si la cuve passe.
>
> **Réponse de la simulation.** Telle qu'elle est construite (piquages et berceaux soudés directement sur la tôle de 6 mm), la cuve **ne passe pas** : 916 MPa autour du trou d'homme, 300 à 430 MPa autour de tous les piquages et aux cornes des berceaux, pour une limite d'élasticité de 265 MPa. Avec des **plaques de renfort**, des **cols épaissis** et des **plaques d'appui** sur les berceaux, la tôle de 6 mm est conservée partout ailleurs et **toutes les zones descendent sous 240 MPa**.

![Problème et solution](results/E03b_probleme_solution.png)

![Rotation complète](results/E03b_tour.gif)

*Les deux animations : la même cuve tourne sur elle-même, problème à gauche, solution à droite. Calcul COMSOL, mêmes charges, mêmes appuis, même maillage.*

---

## 1. Objet

Localiser les zones de forte contrainte d'une cuve complète (et pas seulement de son fond, traité dans [E03](../E03_reservoir_fond)), expliquer pourquoi la contrainte y monte, puis dimensionner les renforts qui ramènent chaque zone sous la limite d'élasticité **sans épaissir toute la cuve**.

## 2. Données et hypothèses

| Grandeur | Notation | Valeur |
|---|---|---|
| Rayon moyen de virole | $R$ | 503 mm |
| Longueur de virole entre fonds | $L_c$ | 3000 mm |
| Hauteur des fonds elliptiques 2:1 | $B$ | 253 mm |
| Épaisseur de tôle (virole et fonds) | $e$ | 6 mm |
| Pression d'épreuve | $p_e$ | 14,3 bar (1,43 MPa) |
| Charge hydrostatique de l'eau | $\rho g (R - z)$ | ajoutée à $p_e$ |
| Acier P265GH : module, Poisson, limite | $E,\ \nu,\ R_e$ | 210 GPa ; 0,3 ; 265 MPa |
| Trou d'homme : rayon, col | $R_m,\ e_m$ | 254 mm ; 8 mm |
| Piquage d'entrée DN150 : rayon, col | $R_n$ | 82 mm ; 7 mm |
| Petits piquages DN80 / DN100 / DN50 | $R_p,\ R_o,\ R_l$ | 45 / 55 / 30 mm ; cols 5 à 6 mm |
| Brides (épaisseur coque équivalente) | $t_f$ | 30 mm |
| Berceaux : axe, angle d'appui, tôle | $x_s,\ \theta_s,\ t_s$ | ± 1000 mm ; 120° ; 12 mm |

Hypothèses : calcul élastique linéaire (on cherche les zones qui dépassent $R_e$ ; le comportement au-delà est traité dans E03) ; soudures parfaites ; les goujons et écrous des brides sont représentés géométriquement (couronne de 16 goujons au trou d'homme, 8 sur les DN150 / DN80 / DN100, 4 sur le DN50) mais **leur précharge n'est pas calculée ici** : le serrage d'une bride est l'objet de [E02](../E02_bride_etancheite).

## 3. Modèle

### 3.1 Géométrie et maillage

Toute la cuve est modélisée en **coque** (surface moyenne des tôles) : virole, fonds, cols, brides, goujons, âmes, raidisseurs et semelles des berceaux. L'épaisseur est une donnée de chaque face, ce qui permet de comparer problème et solution **avec la même géométrie et le même maillage** : seule l'épaisseur locale change.

![Maillage](results/E03b_maillage.png)

*72 277 triangles, taille maxi 25 mm, mini 3 mm aux raccords. L'eau n'est pas maillée : elle n'agit que par sa pression sur les parois.*

![Épaisseurs](results/E03b_epaisseurs.png)

*Ce qui change entre les deux modèles : à gauche tout est en 6 mm ; à droite, seules des plaques locales sont ajoutées.*

### 3.2 Physique du problème et conditions aux limites

![Conditions aux limites](results/E03b_conditions_limites.png)

| Condition | Où | Pourquoi |
|---|---|---|
| ① Pression 14,3 bar + hauteur d'eau | toutes les faces mouillées (virole, fonds, cols) | épreuve hydraulique |
| ② Berceau fixe | semelle du berceau droit, déplacements bloqués | ancré au sol |
| ③ Berceau coulissant | semelle du berceau gauche, glissement libre dans l'axe | trous oblongs : la cuve s'allonge sous pression sans contrainte parasite |
| ④ Poids de l'acier | toutes les tôles | poids propre |

### 3.3 Reproduire le modèle dans COMSOL, clic par clic

Les deux fichiers à charger sont dans [comsol/](comsol) : [parametres.txt](comsol/parametres.txt) et [variables.txt](comsol/variables.txt). Les noms de menus sont ceux de COMSOL 6.x en français.

**Étape 1 : nouveau modèle**
1. Fichier › Nouveau › **Assistant de modèle** › **3D**.
2. Mécanique des structures › **Coque (shell)** › Ajouter › Étude › **Stationnaire** › Terminer.

**Étape 2 : paramètres et variables**
1. Arbre du modèle › Définitions globales › **Paramètres 1** › bouton **Charger depuis un fichier** › `parametres.txt`.
2. Composant 1 › clic droit sur **Définitions** › **Variables** › bouton **Charger depuis un fichier** › `variables.txt`.
   Ces variables ne servent qu'à une chose : donner à chaque face son épaisseur (`dShell`) et repérer les faces mouillées (`wet`), sans avoir à découper la géométrie à la main.

**Étape 3 : géométrie** (ruban **Géométrie**)

| Pièce | Commande | Réglages |
|---|---|---|
| Virole | Cylindre | Rayon `R`, Hauteur `Lc`, Position (`-Lc/2`, 0, 0), Axe : x |
| Fonds elliptiques (× 2) | Ellipsoïde | Demi-axes (`B`, `R`, `R`), Position (± `Lc/2`, 0, 0) |
| Trou d'homme | Cylindre | Rayon `Rm`, Hauteur `Hm+R`, Position (`xm`, 0, 0), Axe : z |
| Piquage d'entrée | Cylindre | Rayon `Rn`, Hauteur `R+230[mm]`, Position (`xn`, 0, 0), Axe : z |
| DN80, vidange, latéral | Cylindre | Rayons `Rp`, `Ro`, `Rl` ; axes +z, −z, −y |
| Brides (× 5) | Plan de travail (xy, ou zx pour le latéral) à la cote de la bride › Cercle extérieur − Cercle intérieur (Booléens › **Différence**) | ex. trou d'homme : z = `Hm+R`, rayons `Rm+90[mm]` et `Rm` |
| Goujons | Cylindre r = 12 mm, h = 40 mm sur la couronne, puis Transformations › **Rotation** avec « Conserver les objets d'entrée » coché | 16 au trou d'homme, 8 sur DN150 / DN80 / DN100, 4 sur DN50 |
| Âme de berceau (× 2) | Plan de travail yz en x = ± `xs` › Rectangle − Cercle de rayon `R` | largeur `2*R*sin(ths/2)`, hauteur jusqu'à z = `-R-hs` |
| Semelle (× 2) | Plan de travail xy en z = `-R-hs` › Rectangle | 300 mm × (`2*R*sin(ths/2)+80[mm]`) |
| Raidisseurs (× 4) | Plan de travail zx en y = ± `0.55*R*sin(ths/2)` › Rectangle | 280 mm de long |
| Assemblage | Booléens › **Union** (tout sélectionner), décocher **Conserver les frontières intérieures** | puis **Construire tout** |

Comme on calcule en coque, ce sont les **faces** de ces volumes qui deviennent les tôles.

**Étape 4 : matériau**
Ruban Matériaux › Ajouter un matériau › Fer et acier : choisir un acier, puis entrer Module d'Young 210 GPa, Coefficient de Poisson 0,3, Masse volumique 7850 kg/m³. Sélection : toutes les frontières.

**Étape 5 : physique** (Composant 1 › Coque)

| Nœud | Comment le créer | Sélection | Réglage à taper |
|---|---|---|---|
| Épaisseur et décalage 1 | existe déjà | toutes | Épaisseur : `dShell` |
| Chargement surfacique 1 : pression | clic droit sur Coque › **Chargement surfacique** | toutes | Type de charge : **Pression suiveuse** ; Pression : `wet*(pe+rhow*g_const*max(R-z,0[mm]))` |
| Chargement surfacique 2 : poids propre | clic droit sur Coque › **Chargement surfacique** | toutes | Type : Force par unité de surface ; z : `-7850[kg/m^3]*g_const*dShell` |
| Déplacement imposé 1 : berceau fixe | clic droit sur Coque › **Déplacement imposé** | semelle du berceau x > 0 | cocher x, y, z ; valeurs 0 |
| Déplacement imposé 2 : berceau coulissant | clic droit sur Coque › **Déplacement imposé** | semelle du berceau x < 0 | cocher y et z seulement ; x reste libre |

Astuce : pour sélectionner une semelle, Définitions › clic droit › Sélections › **Boîte**, avec z entre `-R-hs-1[mm]` et `-R-hs+1[mm]`, et Condition d'inclusion : **Entité entièrement à l'intérieur de la boîte**.

**Étape 6 : maillage**
Maillage 1 › Taille › Personnalisé : taille maximale **25 mm**, taille minimale **3 mm** › clic droit › **Triangulaire libre** › Construire tout.

**Étape 7 : étude**
Étude 1 › clic droit › **Balayage paramétrique** › ajouter le paramètre `renf`, liste `0 1` › **Calculer**. La solution 1 est le problème, la solution 2 la solution renforcée.

**Étape 8 : résultats**
Clic droit sur Résultats › Groupe de graphiques 3D › Surface : expression `max(shell.mises_top,shell.mises_bot)`, unité MPa, Plage de couleurs 0 à 250, table **Rainbow**. Le choix de la valeur du paramètre `renf` dans le groupe de graphiques bascule entre le problème et la solution.

**Pourquoi un berceau fixe et un berceau coulissant :** c'est la réalisation industrielle courante (trous oblongs sur un berceau). Bloquer les deux berceaux empêcherait la virole de s'allonger sous pression et créerait une contrainte qui n'existe pas en service.


## 4. Résultats commentés

**Contrainte de von Mises** : contrainte équivalente qui combine les composantes du tenseur des contraintes ; la tôle commence à plastifier quand elle atteint $R_e$. En coque, elle est évaluée sur les deux faces (intérieure et extérieure) et on retient la plus grande.

![Zooms](results/E03b_zooms.png)

![Contrainte par zone](results/E03b_zones.png)

| Zone | Problème (MPa) | Solution (MPa) | Pourquoi |
|---|---|---|---|
| Virole autour du trou d'homme | **916** | 240 | grande ouverture, tôle non compensée |
| Col du trou d'homme | 626 | 186 | col de 8 mm qui suit la flexion de la virole |
| Virole autour du piquage DN150 | 430 | 159 | même mécanisme, ouverture moyenne |
| Col du piquage DN150 | 313 | 142 | |
| Virole autour du DN80, de la vidange DN100, du DN50 | 376 / 365 / 305 | 161 / 157 / 168 | petites ouvertures, concentration locale |
| Cols des petits piquages | 288 | 103 | |
| Virole au-dessus des berceaux (cornes) | 301 | 166 | appui sur une arête |
| Berceaux | 73 | 49 | peu chargés |
| Fonds elliptiques (raccord) | 199 | 196 | inchangé, sous $R_e$ |
| Virole courante | 118 | 114 | contrainte membranaire $pR/e$ |
| Brides et goujons | 223 | 77 | suivent la rotation du col |

Lecture technologique :

- **Virole courante (vert, ≈ 115 MPa)** : la tôle travaille en membrane, sans flexion ; c'est la situation idéale et elle est conforme au calcul à la main (§ 5).
- **Ouvertures (rouge)** : découper un trou retire de la matière qui portait l'effort circonférentiel. La pression pousse sur le bord libre, la virole **fléchit** localement et la contrainte de flexion s'ajoute à la membrane. Plus l'ouverture est grande devant $\sqrt{R e}$ (ici $\sqrt{503 \times 6}$ = 55 mm), plus l'effet est fort : 916 MPa pour le DN500, 430 MPa pour le DN150, ≈ 300 à 375 MPa pour les petits piquages.
- **Cornes des berceaux** : la virole circulaire repose sur un berceau rigide qui s'arrête brutalement à 120° ; à l'extrémité de l'appui (la « corne »), la tôle se plie (contrainte de Zick).
- **Raccord fond / virole (jaune, 199 MPa)** : la courbure change brutalement entre le cylindre et l'ellipse ; avec un fond 2:1 cela reste sous $R_e$, c'est pour cela que ce fond a été retenu dans E03.

## 5. Justification analytique

Contraintes membranaires d'un cylindre mince :

$$
\sigma_\theta = \frac{p_e R}{e} = \frac{1{,}43 \times 503}{6} = 119{,}9\ \text{MPa}, \qquad
\sigma_z = \frac{p_e R}{2e} = 59{,}9\ \text{MPa}
$$

$$
\sigma_{VM} = \sqrt{\sigma_\theta^2 - \sigma_\theta \sigma_z + \sigma_z^2} = 103{,}8\ \text{MPa}
$$

COMSOL donne 114 à 118 MPa en virole courante : la différence vient de la hauteur d'eau (+ 0,1 bar en fond de cuve) et du maximum pris sur les deux faces. Écart de 10 % sur la bonne grandeur : **le modèle est validé**.

Compensation des ouvertures (principe de la surface de remplacement, EN 13445-3 § 9) : la matière retirée par le trou doit être remise autour de lui.

| Ouverture | Surface retirée $A_r \approx d\,e$ | Surface ajoutée par la plaque $A_p = 2\,W\,e_{plaque}$ | $A_p / A_r$ |
|---|---|---|---|
| Trou d'homme $d$ = 508 mm | 3048 mm² | 2 × 250 × 12 = 6000 mm² | 2,0 |
| Piquage DN150 $d$ = 164 mm | 984 mm² | 2 × 120 × 8 = 1920 mm² | 2,0 |

Le rapport ≥ 1 est la condition de la norme ; la marge couvre la flexion locale que la règle simplifiée ne voit pas, ce que confirme le calcul (240 et 159 MPa).

## 6. Vérification problème / solution, toutes choses égales par ailleurs

Même géométrie, même maillage, mêmes brides et goujons, même pression, même eau, mêmes appuis : seul le paramètre `renf` passe de 0 à 1.

- **Toutes les zones s'améliorent ou restent égales** (graphe par zone) : aucune pièce n'est dégradée par la solution.
- Le maximum global passe de **916 à 240 MPa** (− 74 %), sous $R_e$ = 265 MPa.
- La virole courante et les fonds restent en 6 mm : la masse ajoutée se limite aux plaques locales (de l’ordre de 10 % de la masse de la cuve).

## 7. Préconisations

1. **Trou d'homme DN500** : plaque de renfort de 12 mm, largeur 250 mm autour du trou, col porté à 20 mm ; soudure d'angle à pleine pénétration sur le col et trou témoin taraudé dans la plaque pour le test d'étanchéité de la soudure.
2. **Piquage DN150** : plaque de renfort de 8 mm sur 120 mm, col 11 mm.
3. **Petits piquages (DN80, DN100, DN50)** : plaques de 10 mm, cols de 10 à 11 mm ; à défaut, piquages forgés renforcés (type « set-on » à col épais).
4. **Berceaux** : plaque d'appui de 8 mm soudée sur la virole, dépassant le berceau de 5° à 10° de part et d'autre, pour éloigner la corne de la tôle mince ; un berceau fixe, l'autre à trous oblongs.
5. **Brides** : serrage au couple à la clé dynamométrique en croix (voir E02) ; joint adapté à 14,3 bar d'épreuve.
6. **Contrôle** : radiographie ou ultrasons des soudures de piquage, ressuage des soudures de plaques, épreuve hydraulique à 14,3 bar avec relevé de la déformée.

## 8. Conclusion

Sur une cuve sous pression, la virole « courante » est rarement le problème : elle se calcule à la main ($pR/e$) et le modèle le confirme à 10 %. Les ruptures et les fuites naissent **aux ouvertures et aux appuis**, où la tôle fléchit. La simulation 3D complète localise chacune de ces zones, les classe et permet de dimensionner des renforts **locaux** : le maximum passe de 916 à 240 MPa sans épaissir la cuve.

---

**Fichiers.** Modèle COMSOL : `E03b_cuve_3D.mph` (paramètre `renf` : 0 = problème, 1 = solution). Valeurs par zone : [results/E03b_zones.csv](results/E03b_zones.csv). Figures et animation : [scripts/E03b_figures.py](scripts/E03b_figures.py), à partir des images exportées de COMSOL.
