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
Variables : $M$ est le moment de renversement au pied, $M_{10}$ sa valeur à 10 m/s (réaction Code_Aster), $b$ l'écartement des pieds (12 m pour le problème, 16 m pour la solution), $N_v$ la charge verticale totale, $A$ l'aire du montant, $f_y$ = 355 MPa la limite d'élasticité, $\chi$ le coefficient de flambement (EN 1993-1-1, courbe b) et $k$ le coefficient de longueur de flambement.

$$N_{montant} = \frac{M(V)}{2\,b} + \frac{N_v}{4}, \qquad M(V) = M_{10}\left(\frac{V}{10}\right)^2, \qquad N_{b} = \chi(k)\,A\,f_y$$

| Grandeur | Problème : main / Code_Aster | Solution : main / Code_Aster |
|---|---|---|
| Masse d'acier $\sum \rho A L$ | 62,5 / 62,5 t | 85,2 / 83,9 t |
| Charge verticale | 782 / 782 kN | 1005 / 1005 kN |
| Flambement du montant (panneau de 4 m), $k$ = 1 | 47,5 m/s / — | 55,0 m/s / — |
| Flambement du montant, $k$ = 0,5 | 60,5 m/s / **61,5 m/s** | 71,4 m/s / **72,1 m/s** |
| Écrasement plastique du montant ($N = A f_y$) | 65,1 m/s / — | 77,3 m/s / — |

Le calcul non linéaire de Code_Aster tombe à 1 à 2 % du flambement du montant continu ($k$ = 0,5). La formule montre aussi pourquoi la solution marche : l'effort dans le montant est inversement proportionnel à l'écartement $b$. Scripts : [problème](scripts/verification_analytique.py), [solution](scripts_solution/verification_analytique.py).

## 6. Solution : pied élargi
Le mécanisme de ruine désigne le montant du pied, comprimé par le moment de renversement. La solution agit sur la cause : **on élargit la base de 12 m à 16 m**, ce qui augmente le bras de levier des montants. **Aucune barre n'est ajoutée.** Les câbles, le vent et les défauts initiaux sont les mêmes.

| Ce qui change (en couleur) | Pied élargi |
|---|---|
| ![](images/ce_qui_change.png) | ![](images/ce_qui_change_pied.png) |

- **Empattement** : 16 × 16 m au lieu de 12 × 12 m. Le fût garde 6 × 6 m à 36 m : seule la pente des faces du bas change.
- **Montants 0 à 20 m** : L250 × 28 au lieu de L250 × 25 (plus de matière au pied).
- **Barres voisines** : les diagonales du bas (L180 × 18) sont plus longues avec le pied élargi, donc plus sensibles au flambement. Les montants et diagonales du haut (L200 × 24, L150 × 15), les ceintures (L120 × 12, L150 × 15) et les diaphragmes (L130 × 12) sont renforcés jusqu'à ce qu'aucune famille de barres ne soit moins bonne qu'à l'origine. Script : [compare_fam.py](scripts_solution/compare_fam.py).
- **Prix** : 83,9 t d'acier au lieu de 62,5 t (+34 %), et des fondations plus écartées.

## 7. Comparaison problème / solution

![Même vent croissant : problème à gauche, solution à droite](animations/pylone_probleme_solution.gif)

*Même vent croissant, même calcul Code_Aster pour les deux pylônes. Chaque panneau affiche la vitesse de son propre calcul. Le pylône d'origine s'effondre vers 221 km/h ; au même vent, le pylône au pied élargi est encore debout. Il ne cède qu'à 260 km/h. Vidéo : [pylone_probleme_solution.mp4](animations/pylone_probleme_solution.mp4).*

| Le problème s'effondre, la solution tient | Fin : les deux sont à la ruine |
|---|---|
| ![](images/comparaison_meme_vent.png) | ![](images/comparaison_ruine.png) |

| Grandeur (calcul Code_Aster) | Problème | Solution |
|---|---|---|
| Base | 12 × 12 m | 16 × 16 m |
| Masse d'acier | 62,5 t | 83,9 t (+34 %) |
| Première barre à sa limite réglementaire | 43,5 m/s (157 km/h) | 50,6 m/s (182 km/h) |
| **Dernier équilibre (ruine)** | **61,5 m/s (221 km/h)** | **72,1 m/s (260 km/h)** |
| Pression de vent de ruine | référence | **+37 %** |
| Mécanisme | flambement du montant sous le vent, au pied | le même, mais 39 km/h plus tard |

| Taux de travail réglementaire à 40 m/s | Montants 0–20 / 20–36 / 36–66 m | Diagonales bas / milieu / haut | Ceintures fût / consoles |
|---|---|---|---|
| Problème | 0,79 / 0,59 / 0,71 | 0,63 / 0,75 / 0,85 | 0,78 / 0,83 |
| Solution | **0,60** / 0,56 / 0,64 | 0,45 / 0,61 / 0,51 | 0,67 / 0,49 |

Aucune famille de barres n'est moins bonne dans la solution ; les consoles et la pointe sont inchangées.

| Effondrement de la solution (260 km/h) | Pied de la solution après flambement |
|---|---|
| ![](images/solution_ruine.png) | ![](images/solution_pied_ruine.png) |

## 8. Conclusion
- **Cause** : le pylône d'origine, dimensionné pour 40 m/s, cède vers 61,5 m/s (221 km/h). Le montant sous le vent flambe au pied, sous le moment de renversement dû pour moitié aux conducteurs.
- **Solution** : élargir le pied de 12 à 16 m et épaissir les montants du bas. La compression dans le montant baisse d'un quart au même vent ; la ruine recule à 72,1 m/s (260 km/h), soit **+37 % de pression de vent**, sans aucune barre supplémentaire.
- **À retenir pour un bureau d'études** : quand un pylône cède au pied, on agit sur le bras de levier (l'empattement), pas sur des maintiens supplémentaires. Une première version de la solution (maintiens des montants à mi-panneau) ne gagnait que 19 % de pression de vent.
- **Limites de l'étude** :
  - les câbles n'apportent que leurs charges, sans leur masse ni leur propre dynamique ;
  - les assemblages sont parfaits et les fondations ne sont pas modélisées (un pied plus large demande des massifs plus écartés) ;
  - le calcul s'arrête quand le montant est écrasé, la tour étant alors en train de tomber.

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

**Solution** : mêmes étapes avec le dossier [code_aster_solution](code_aster_solution) (à placer dans un sous-dossier `solution`) ; la géométrie du pied élargi (`B0 = 8000` mm dans [mesh_pylone.py](scripts_solution/mesh_pylone.py)) et les sections sont dans [scripts_solution](scripts_solution). Animation comparative : [compose.py](scripts_comparaison/compose.py).

La géométrie, les défauts initiaux et les fichiers de commandes sont générés par [mesh_pylone.py](scripts/mesh_pylone.py), [imperfections.py](scripts/imperfections.py) et [gen_comm.py](scripts/gen_comm.py).
