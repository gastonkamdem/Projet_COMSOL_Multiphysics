# Clé M8 : un outil qui se tord quand l'opérateur force

## Le contexte

Un fabricant d'outillage veut sortir une clé mixte M8 à bas coût, en acier de construction courant. Sur le terrain, un mécanicien qui débloque un écrou grippé tire fort en bout de manche, parfois avec une rallonge. La clé ne doit **ni se tordre ni casser**.

## La problématique

> **La clé tient-elle l'effort d'un opérateur qui force, et que faut-il changer pour qu'elle le tienne avec une marge de sécurité ?**

## Pourquoi ce projet est intéressant

- C'est un **calcul de validation de pièce** typique d'un bureau d'études produit : une charge d'usage, une marge de sécurité, un verdict.
- Il montre comment **lire une carte de contraintes**, relever une valeur au bon endroit et la confronter à la RDM.
- Il compare deux leviers classiques : **changer de matériau** ou **changer de géométrie**, avec leurs conséquences (masse, encombrement, coût).

## Ce qui a été modifié

Seul le matériau change : acier de construction → **acier allié 50CrV4 trempé-revenu** (celui des clés du commerce). Géométrie, charge et fixation identiques.

## Le résultat

| Acier de construction | Acier 50CrV4 |
|---|---|
| ![Acier de construction](results/von_mises_acier.png) | ![Acier 50CrV4](results/von_mises_CrV.png) |
| la zone rouge atteint la limite élastique | le manche reste sous la moitié de sa limite |

| | Acier de construction | 50CrV4 |
|---|---|---|
| Effort admissible avec un coefficient de sécurité de 2 | environ la moitié de l'effort d'usage | plus que l'effort d'usage |
| Verdict | **non conforme** | **conforme** |

**Pourquoi là ?** L'effort de la main crée un moment de flexion qui augmente en se rapprochant de l'écrou ; il est maximal au raccordement du manche et de la tête, sur les fibres haute et basse du manche.

## 1. Le modèle en un coup d'œil

| Géométrie | Maillage |
|---|---|
| ![Géométrie 3D](results/model_3D.jpg) | ![Maillage](results/maillage.jpg) |

| Ce qu'on représente | Comment, dans COMSOL |
|---|---|
| La clé | géométrie importée (CAO) puis simplifiée |
| L'écrou qui tient la tête | **Contrainte fixe** sur les faces de la fourche en contact avec l'écrou |
| La main de l'opérateur | **Charge sur la frontière**, force totale sur la face en bout de manche |
| Le matériau | élastique linéaire (Structural steel, puis 50CrV4) |

## 2. Refaire l'étude dans COMSOL, clic par clic

**Étape 1 : nouveau modèle**
Fichier › Nouveau › Assistant de modèle › **3D** › Mécanique des structures › **Mécanique du solide** › Étude **Stationnaire** › Terminer.

**Étape 2 : géométrie**
Géométrie › **Importer** › fichier CAO de la clé (STEP ou Parasolid) › Importer. Si l'import contient de petits détails inutiles (marquages, chanfreins minuscules), utiliser **Opérations virtuelles › Ignorer des faces** pour simplifier. Construire tout.

**Étape 3 : matériau**
Matériaux › Ajouter › **Structural steel**. Pour la variante, dupliquer le matériau et régler le module et la limite d'élasticité du 50CrV4 trempé-revenu (fiche EN 10083).

**Étape 4 : physique** (Mécanique du solide)
1. **Contrainte fixe** : sélectionner les faces intérieures de la fourche qui touchent l'écrou.
2. **Charge sur la frontière** : face en bout de manche, type *Force totale*, perpendiculaire au manche, valeur de l'effort d'un opérateur (paramètre `F`).

**Étape 5 : maillage**
Tétraèdres libres, taille *Fine* ; ajouter une **Taille** plus fine sur le raccordement manche / tête.

**Étape 6 : calcul et résultats**
1. Calculer.
2. Tracé **Surface** de `solid.mises`, échelle bornée à la limite élastique du matériau.
3. Ajouter une **Ligne de coupe 3D** à travers le manche au raccordement, et un **Graphique linéaire** de la contrainte : on lit la valeur sur la fibre extrême.
4. Changer de matériau, recalculer, comparer avec chacun sa propre échelle (0 à sa limite).

## 3. Vérifier son résultat

- **RDM** : le manche est une poutre rectangulaire en flexion. Contrainte = 6 × effort × bras de levier / (épaisseur × hauteur²). Elle doit donner le même ordre de grandeur que COMSOL (ici, à environ 12 % près). Script : [verification/verification_analytique.py](verification/verification_analytique.py).
- COMSOL donne un peu **moins** que la RDM : au raccordement, la section s'élargit. La RDM à section constante est donc du côté de la sécurité.
- Le relevé doit être pris sur la fibre extrême, pas au centre du manche :

![Relevé au marqueur](results/preuve_sigma_sim.png)

## 4. À retenir pour le bureau d'études

- **Solution retenue : acier 50CrV4 trempé-revenu**, géométrie inchangée. C'est le choix des fabricants de clés.
- Alternative en gardant l'acier de construction : épaissir ou élargir le manche, mais la clé devient plus lourde et passe moins bien entre les écrous.
- Dans tous les cas, **augmenter le rayon de raccordement** manche / tête pour réduire la concentration de contrainte.
- Le coefficient de sécurité de 2 couvre l'opérateur qui force ; il ne couvre pas l'usage d'une rallonge, à proscrire sur la notice.
