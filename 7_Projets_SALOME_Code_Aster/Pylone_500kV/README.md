# Pylône 500 kV : quel vent le fait tomber ? (Code_Aster)

![Pylône 500 kV soumis à un vent croissant jusqu'à la ruine](animations/pylone_ruine.gif)

*Animation : les couleurs sont les contraintes dans l'acier calculées par Code_Aster, et les déplacements sont réels (×1). Le vent monte jusqu'au dernier équilibre statique, puis le calcul dynamique suit l'effondrement. Les conducteurs sont dessinés avec leur flèche et leur déversement obtenus par la statique des câbles : ils ne sont pas calculés par éléments finis. Le sol et le ciel sont construits dans ParaView. Vidéo : [pylone_ruine.mp4](animations/pylone_ruine.mp4).*

## 1. Le problème
Une ligne de 500 kV traverse une zone exposée aux tempêtes. Si un pylône tombe, il entraîne les câbles, et souvent ses voisins avec eux. Le gestionnaire du réseau veut savoir :

> **Question technique** : à quelle vitesse de vent le pylône cède-t-il, quelle barre lâche en premier, et quelle marge reste-t-il au-dessus du vent de projet ?

Le pylône est **de ma conception**, dimensionné barre par barre pour un vent de projet de 40 m/s (144 km/h).

## 2. Données et hypothèses
| Grandeur | Valeur | Statut |
|---|---|---|
| Pylône | double terne, 66 m, base 12 × 12 m, fût 6 × 6 m, consoles de 11, 13 et 11 m | conception propre |
| Barres | 642 cornières à ailes égales en acier S355 (L70 × 7 à L250 × 25), 62,5 t | dimensionnées pour le vent de projet |
| Conducteurs | 6 phases, faisceaux de 4 conducteurs Ø 28,6 mm (1,621 kg/m), portées de 400 m | hypothèse courante en 500 kV |
| Câbles de garde | 2 câbles Ø 17,5 mm (0,60 kg/m) | hypothèse |
| Chaînes d'isolateurs | 5 m, 2 kN | hypothèse |
| Vent | perpendiculaire à la ligne, pression $q(z) = \tfrac12 \rho V^2 (z/10)^{0,32}$, $C_f$ = 2,0 sur les cornières, facteur de portée 0,75 sur les câbles | EN 1991-1-4 / EN 50341 (simplifié) |
| Défauts initiaux | rectitude L/200 sur chaque barre, faux aplomb 1/379 | EN 1993-1-1 §5.3 |

Variables : $V$ est la vitesse de rafale à 10 m de hauteur, $z$ la hauteur, $\rho$ = 1,225 kg/m³ la masse volumique de l'air.

## 3. Modèle Code_Aster
| Modèle (barres par famille) | Conditions aux limites et charges |
|---|---|
| ![](images/modele.png) | ![](images/conditions_limites.png) |

| Où | Commande Code_Aster | Ce qu'elle représente |
|---|---|---|
| Toutes les barres | `AFFE_MODELE` `POU_D_TGM` + `DEFI_GEOM_FIBRE` | cornières découpées en fibres : le flambement autour de l'axe faible et la plastification apparaissent d'eux-mêmes |
| Acier | `DEFI_MATERIAU` `ECRO_LINE`, `DEFI_COMPOR` `VMIS_ISOT_LINE` | S355, plasticité avec écrouissage |
| 4 pieds | `DDL_IMPO` | encastrement sur les fondations |
| Tour et câbles | `PESANTEUR` + `FORCE_NODALE` aux points d'accrochage | poids, fixe |
| Barres et câbles | `AFFE_CHAR_MECA_F` : `FORCE_POUTRE` type `VENT` + `FORCE_NODALE` | vent, qui augmente jusqu'à la ruine |
| Calcul | `STAT_NON_LINE` en `GROT_GDEP`, pilotage par le déplacement du sommet, puis `DYNA_NON_LINE` (HHT) | grands déplacements jusqu'au dernier équilibre, puis la chute |

![Maillage du pied de tour](images/maillage.png)

## 4. Résultats

**Au vent de projet (40 m/s, 144 km/h)**, la tour tient : taux de travail maximal de 0,85 selon la vérification réglementaire (EN 1993-1-1). Au palier de 41,6 m/s, la contrainte maximale est de 216 MPa.

![](images/projet.png)

**Jusqu'à la ruine** :

| Dernier équilibre : 61,5 m/s (221 km/h) | Effondrement |
|---|---|
| ![](images/limite.png) | ![](images/ruine.png) |

| Grandeur (calcul Code_Aster) | Valeur |
|---|---|
| Première barre à sa limite selon la règle (barres articulées) | **43,5 m/s (157 km/h)**, une diagonale du haut du fût |
| Dernier équilibre statique (grands déplacements + plasticité + défauts) | **61,5 m/s (221 km/h)**, déplacement en tête de 0,55 m |
| Juste au-dessus (61,9 m/s, 223 km/h) | le montant sous le vent flambe entre 2 et 4 m du sol ; le sommet se déplace de 3,5 m en 0,6 s et la chute accélère |

![Pied de tour après flambement du montant sous le vent](images/pied_ruine.png)

- **Mécanisme de ruine** : le vent sur les conducteurs représente environ la moitié du moment de renversement. Ce moment se transforme au pied en compression sur les deux montants sous le vent : 3,8 MN au dernier équilibre, soit 90 % de la charge d'écrasement plastique. Le premier panneau du montant flambe, la tour perd son appui et bascule sous le vent.
- **Marge** : la tour cède vers **62 m/s**, soit 1,55 fois le vent de projet, ou 2,4 fois la pression de projet. La règle, qui suppose les barres articulées, place la première barre à sa limite dès 43,5 m/s. C'est la marge de sécurité qu'apporte la vérification réglementaire.
- **Pourquoi un tel écart** : la vérification réglementaire suppose chaque barre articulée à ses deux bouts, alors que Code_Aster la modélise continue et encastrée aux nœuds. La réalité, avec des assemblages boulonnés, se situe entre les deux.

## 5. Vérification à la main
Variables : $M$ est le moment de renversement au pied, $M_{10}$ sa valeur à 10 m/s (réaction Code_Aster), $b$ l'écartement des pieds (12 m pour le problème, 18 m pour la solution), $N_v$ la charge verticale totale, $A$ l'aire du montant, $f_y$ = 355 MPa la limite d'élasticité, $\chi$ le coefficient de flambement (EN 1993-1-1, courbe b) et $k$ le coefficient de longueur de flambement.

$$N_{montant} = \frac{M(V)}{2\,b} + \frac{N_v}{4}, \qquad M(V) = M_{10}\left(\frac{V}{10}\right)^2, \qquad N_{b} = \chi(k)\,A\,f_y$$

| Grandeur | Problème : main / Code_Aster | Solution : main / Code_Aster |
|---|---|---|
| Masse d'acier $\sum \rho A L$ | 62,5 / 62,5 t | 96,7 / 96,7 t |
| Charge verticale | 782 / 782 kN | 1118 / 1118 kN |
| Flambement du montant du pied, $k$ = 0,5 | 60,5 m/s / **61,5 m/s** (ruine) | 83,3 m/s / pied intact à la ruine |
| Écrasement plastique du montant du pied | 65,1 m/s | 90,2 m/s |

Pour le problème, le calcul Code_Aster tombe à 2 % du flambement du montant du pied. Pour la solution, le calcul à la main annonce que le pied tiendrait jusqu'à 83 m/s : la ruine se déplace donc ailleurs, dans le fût sous les consoles, à 77,6 m/s. Scripts : [problème](scripts/verification_analytique.py), [solution](scripts_solution/verification_analytique.py).

## 6. Solution : pied élargi et montants renforcés
Le mécanisme de ruine désigne le montant du pied, comprimé par le moment de renversement. La solution agit sur la cause : **la base passe de 12 m à 18 m** et les **montants du bas passent de L250 × 25 à L250 × 35**. L'effort dans le montant est divisé par l'écartement : +50 % de bras de levier, c'est un tiers d'effort en moins. **Aucune barre n'est ajoutée.** Les câbles, le vent et les défauts initiaux sont les mêmes.

| Ce qui change (en couleur) | Pied élargi |
|---|---|
| ![](images/ce_qui_change.png) | ![](images/ce_qui_change_pied.png) |

Les barres voisines (diagonales plus longues, ceintures, diaphragmes, haut du fût) sont renforcées jusqu'à ce qu'aucune famille de barres ne soit moins bonne qu'à l'origine. Prix : **96,7 t d'acier au lieu de 62,5 t (+55 %)**, et des fondations plus écartées.

## 7. Comparaison problème / solution au même vent

![Même vent : problème à gauche, solution à droite](animations/pylone_probleme_solution.gif)

*Toutes choses égales par ailleurs : à chaque image, les deux pylônes sont exactement au même vent, avec les mêmes câbles et les mêmes défauts. Le vent monte jusqu'à l'effondrement du pylône d'origine (227 km/h). À gauche, les montants du pied passent au rouge puis flambent. À droite, au même vent, les pieds restent jaunes et le pylône est debout. La solution est calculée par Code_Aster aux mêmes niveaux de vent que chaque image du problème ([meme_vent.comm](code_aster_solution/meme_vent.comm)). Vidéo : [pylone_probleme_solution.mp4](animations/pylone_probleme_solution.mp4).*

![Fin de l'animation](images/comparaison_meme_vent.png)

| Grandeur (calcul Code_Aster) | Problème | Solution |
|---|---|---|
| Base / montants du pied | 12 × 12 m, L250 × 25 | 18 × 18 m, L250 × 35 |
| Masse d'acier | 62,5 t | 96,7 t (+55 %) |
| Contrainte dans le montant du pied à 221 km/h | 439 MPa : plastifié, il flambe | **248 MPa** |
| Première barre à sa limite réglementaire | 43,5 m/s (157 km/h) | 50,7 m/s (183 km/h) |
| **Dernier équilibre (ruine)** | **61,5 m/s (221 km/h)** | **77,6 m/s (279 km/h)** |
| Pression de vent de ruine | référence | **+59 %** |
| Lieu de la ruine | montant du pied | fût sous les consoles, au-dessus de 36 m ; le pied tient |

| Taux de travail réglementaire à 40 m/s | Montants 0–20 / 20–36 / 36–66 m | Diagonales bas / milieu / haut | Ceintures fût / consoles |
|---|---|---|---|
| Problème | 0,79 / 0,59 / 0,71 | 0,63 / 0,75 / 0,85 | 0,78 / 0,83 |
| Solution | **0,48** / 0,46 / 0,66 | 0,52 / 0,55 / 0,51 | 0,68 / 0,54 |

Aucune famille de barres n'est moins bonne dans la solution.

![Ruine de la solution, à 279 km/h](images/solution_ruine.png)

*À 279 km/h, la solution finit par céder dans le fût sous les consoles ; les pieds restent jaunes.*

## 8. Conclusion
- **Cause** : le pylône d'origine, dimensionné pour 40 m/s, cède à 61,5 m/s (221 km/h). Le montant sous le vent flambe au pied, sous le moment de renversement dû pour moitié aux conducteurs.
- **Solution** : élargir le pied de 12 à 18 m et passer les montants du bas en L250 × 35. Au vent de ruine d'origine, le montant du pied ne travaille plus qu'à 248 MPa au lieu de flamber. La ruine recule à 77,6 m/s (279 km/h), soit **+59 % de pression de vent**, sans aucune barre supplémentaire.
- **À retenir pour un bureau d'études** : quand un pylône cède au pied, on agit sur le bras de levier (l'empattement) et sur la section des montants, pas sur des maintiens supplémentaires. Le point faible suivant est le fût sous les consoles : c'est lui qu'il faudrait renforcer pour aller plus loin.
- **Limites de l'étude** :
  - les câbles n'apportent que leurs charges, sans leur masse ni leur propre dynamique ;
  - les assemblages sont parfaits et les fondations ne sont pas modélisées (un pied de 18 m demande des massifs plus écartés et une emprise au sol plus grande) ;
  - le calcul s'arrête quand la tour est en train de tomber.

## Annexe : refaire l'étude dans SALOME-MECA
1. Copier le dossier [code_aster](code_aster). Dans `lin.export` et `ruine.export`, remplacer le chemin `C:\Users\admin\...` par celui du dossier.
2. Ouvrir *SALOME-MECA 2025 Shell*, aller dans le dossier, puis lancer :
   - `C:\SALOME-MECA\2025\W64\CODE_ASTER_17.4\bin\run_aster.bat lin.export` : calculs linéaires (poids seul et vent de 10 m/s) ;
   - `... run_aster.bat ruine.export` : calcul jusqu'à la ruine (quelques minutes).
3. Lire les résultats :
   - `lin.resu` et `ruine.resu` donnent la masse, les réactions, le facteur de charge $\eta$ à chaque pas ($V = 10\sqrt{\eta}$ m/s) et le déplacement du sommet ;
   - les fichiers `.csv` donnent les efforts de chaque barre à chaque pas.
4. Vérifier les barres selon l'Eurocode : [vcrit.py](scripts/vcrit.py) ; redimensionner : [dimensionne.py](scripts/dimensionne.py).
5. Images et animation : [build_frames.py](scripts/build_frames.py) puis `pvpython` [render_pylone.py](scripts/render_pylone.py) (ParaView).

**Solution** : mêmes étapes avec le dossier [code_aster_solution](code_aster_solution) (à placer dans un sous-dossier `solution`) ; la géométrie du pied élargi (`B0 = 9000` mm dans [mesh_pylone.py](scripts_solution/mesh_pylone.py)) et les sections sont dans [scripts_solution](scripts_solution). Animation comparative : [compose.py](scripts_comparaison/compose.py).

La géométrie, les défauts initiaux et les fichiers de commandes sont générés par [mesh_pylone.py](scripts/mesh_pylone.py), [imperfections.py](scripts/imperfections.py) et [gen_comm.py](scripts/gen_comm.py).
