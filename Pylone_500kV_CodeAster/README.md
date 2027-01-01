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
Variables : $M$ est le moment de renversement au pied, $b$ = 12 m l'écartement des pieds, $N_v$ la charge verticale totale, $A$ l'aire du montant L250 × 25, $f_y$ = 355 MPa la limite d'élasticité, $\chi$ le coefficient de flambement (EN 1993-1-1, courbe b) et $k$ le coefficient de longueur de flambement du panneau de 4 m.

$$N_{montant} = \frac{M(V)}{2\,b} + \frac{N_v}{4}, \qquad M(V) = M_{10}\left(\frac{V}{10}\right)^2, \qquad N_{b} = \chi(k)\,A\,f_y$$

| Grandeur | Main | Code_Aster |
|---|---|---|
| Masse d'acier $\sum \rho A L$ | 62,5 t | 62,5 t |
| Charge verticale | 782 kN | 782 kN |
| Flambement du montant, $k$ = 1 (articulé) | 47,7 m/s | — |
| Flambement du montant, $k$ = 0,5 (continu, encastré) | 60,6 m/s | 61,5 m/s (dernier équilibre) |
| Écrasement plastique du montant | 65,2 m/s | — |

Le calcul non linéaire de Code_Aster se place là où on l'attend : entre le flambement d'un montant continu et son écrasement plastique. Script : [verification_analytique.py](scripts/verification_analytique.py).

## 6. Préconisations
- **Montants du pied** : ce sont eux qui décident de la ruine. Passer au L250 × 28 ou doubler la cornière sur les 8 premiers mètres, ou ajouter une barre de maintien à mi-panneau, augmenterait directement la vitesse de ruine.
- **Diagonales du haut du fût** (L130 × 12) : premières barres à leur limite réglementaire. Un maintien secondaire au croisement ou un profil supérieur relèverait le vent admissible.
- **Suite de l'étude** :
  - calculer les câbles par éléments finis, pour la chute en cascade ;
  - modéliser les assemblages boulonnés et les fondations ;
  - faire une vraie analyse dynamique des rafales.

## 7. Conclusion
- **Vent de projet** : le pylône, dimensionné pour 40 m/s, y travaille à 85 % de sa capacité réglementaire.
- **Ruine** : elle survient vers **62 m/s (223 km/h)**, par flambement du montant sous le vent, au pied, sous le moment de renversement dû aux conducteurs.
- **Limites** :
  - les câbles n'apportent que leurs charges, sans leur masse ni leur propre dynamique ;
  - les assemblages sont parfaits ;
  - le calcul s'arrête quand le montant est écrasé, la tour est alors en train de tomber.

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

La géométrie, les défauts initiaux et les fichiers de commandes sont générés par [mesh_pylone.py](scripts/mesh_pylone.py), [imperfections.py](scripts/imperfections.py) et [gen_comm.py](scripts/gen_comm.py).
