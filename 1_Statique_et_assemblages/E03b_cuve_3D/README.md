# E03 bis : une cuve sous pression qui ne passe pas son épreuve

## Le contexte

Une cuve horizontale d'eau de 2,4 m³, en tôle de 6 mm, porte un trou d'homme, un piquage d'entrée, trois petits piquages et repose sur deux berceaux. Avant sa mise en service, elle doit passer l'**épreuve hydraulique** (1,5 fois la pression de service) devant un inspecteur. Les piquages et les berceaux ont été soudés directement sur la tôle, sans renfort.

## La problématique

> **Où la tôle est-elle la plus sollicitée, la cuve passe-t-elle l'épreuve, et comment la rendre conforme sans épaissir toute la tôle ?**

## Pourquoi ce projet est intéressant

- Sur un appareil à pression, la paroi « courante » se calcule à la main ; **les problèmes naissent aux ouvertures et aux appuis**, là où le calcul à la main ne suffit plus. C'est exactement là que la simulation 3D apporte de la valeur.
- On apprend à lire une carte de contraintes zone par zone, à comparer chaque zone à la limite d'élasticité, et à dimensionner des **renforts locaux** (plaques de renfort, cols épaissis, plaques d'appui) comme le font les codes de construction (CODAP, EN 13445).
- La méthode sert pour tous les réservoirs, ballons, échangeurs et cuves de process.

## Ce qui a été modifié

![Ce qui change](results/E03b_epaisseurs.png)

Même géométrie, même maillage : seules des plaques locales sont ajoutées autour des ouvertures et sur les berceaux. La tôle de 6 mm est conservée partout ailleurs.

## Le résultat

![Problème et solution](results/E03b_probleme_solution.png)

![Rotation complète](results/E03b_tour.gif)

| | Problème | Solution |
|---|---|---|
| Zone la plus chargée | trou d'homme, plus de 3 fois la limite | toutes les zones sous la limite |
| Verdict d'épreuve | refusée | acceptée |
| Masse ajoutée | | environ 10 % de la cuve |

![Zooms](results/E03b_zooms.png)

![Contrainte par zone](results/E03b_zones.png)

Aucune zone n'est dégradée par la solution. Les fonds elliptiques et la virole courante ne bougent pas : ils étaient déjà conformes.

## 1. Le modèle en un coup d'œil

![Conditions aux limites](results/E03b_conditions_limites.png)

![Maillage](results/E03b_maillage.png)

| Ce qu'on représente | Comment, dans COMSOL |
|---|---|
| Toutes les tôles (virole, fonds, cols, brides, berceaux) | une **coque** : on dessine la surface moyenne, l'épaisseur est une donnée par face |
| L'eau d'épreuve | pas maillée : une **charge de pression** sur les faces mouillées (pression d'épreuve + hauteur d'eau) |
| Un berceau ancré au sol | **Contrainte fixe** sur sa semelle |
| L'autre berceau à trous oblongs | glissement libre dans l'axe : la cuve s'allonge sans contrainte parasite |
| Le problème et la solution | un seul modèle, un paramètre `renf` (0 ou 1) qui change les épaisseurs locales |

## 2. Refaire l'étude dans COMSOL, clic par clic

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



## 3. Vérifier son résultat

- **Loin des ouvertures**, la virole doit donner la contrainte d'un cylindre mince, pression × rayon / épaisseur, soit environ 120 MPa ici. Si votre modèle s'en écarte de plus de 10 %, vérifiez l'unité de la pression et l'épaisseur affectée à la virole.
- **Les fonds 2:1** doivent rester sous la limite dans les deux cas (voir [E03](../E03_reservoir_fond)).
- **Maillage** : raffiner autour du trou d'homme ne doit pas changer le maximum de plus de quelques pour cent.

## 4. À retenir pour le bureau d'études

1. **Trou d'homme DN500** : plaque de renfort de 12 mm, largeur 250 mm autour du trou, col porté à 20 mm ; soudure d'angle à pleine pénétration sur le col et trou témoin taraudé dans la plaque pour le test d'étanchéité de la soudure.
2. **Piquage DN150** : plaque de renfort de 8 mm sur 120 mm, col 11 mm.
3. **Petits piquages (DN80, DN100, DN50)** : plaques de 10 mm, cols de 10 à 11 mm ; à défaut, piquages forgés renforcés (type « set-on » à col épais).
4. **Berceaux** : plaque d'appui de 8 mm soudée sur la virole, dépassant le berceau de 5° à 10° de part et d'autre, pour éloigner la corne de la tôle mince ; un berceau fixe, l'autre à trous oblongs.
5. **Brides** : serrage au couple à la clé dynamométrique en croix (voir E02) ; joint adapté à 14,3 bar d'épreuve.
6. **Contrôle** : radiographie ou ultrasons des soudures de piquage, ressuage des soudures de plaques, épreuve hydraulique à 14,3 bar avec relevé de la déformée.

---

Modèle `E03b_cuve_3D.mph` (paramètre `renf` : 0 = problème, 1 = solution). Valeurs par zone : [results/E03b_zones.csv](results/E03b_zones.csv). Figures : [scripts/E03b_figures.py](scripts/E03b_figures.py).
