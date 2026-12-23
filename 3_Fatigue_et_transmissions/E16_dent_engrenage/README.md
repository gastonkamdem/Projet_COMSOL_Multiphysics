# E16 : un pignon de réducteur qui perd ses dents

## Le contexte

Le pignon d'un réducteur de convoyeur **perd une dent après quelques mois de service**. La cassure part toujours du même endroit : l'arrondi au pied de la dent, côté flanc qui pousse. Le client veut une pièce de remplacement qui tienne, **sans changer le réducteur** : même carter, même entraxe, mêmes arbres.

## La problématique

> **Pourquoi la dent casse-t-elle toujours au pied, et quelle denture tient, dans le même réducteur, au même couple ?**

## Pourquoi ce projet est intéressant

- Les engrenages sont partout (réducteurs, boîtes de vitesses, éoliennes, robots) et la **rupture de dent en fatigue** est leur défaillance la plus coûteuse.
- Le projet modélise **la paire complète avec le contact**, pas une dent isolée : on voit le moment exact où une dent porte seule tout l'effort.
- On confronte le calcul éléments finis à la **norme ISO 6336**, celle qu'utilisent les logiciels d'engrenages du métier.
- La solution est un réglage d'atelier : seul **l'outil de taillage** change.

## Ce qui a été modifié

![Profils](results/E16_profils.png)

Denture d'origine en rouge, denture corrigée en vert : un outil de taillage à **arrondi de tête plus large** et un **déport** (pignon plus épais au pied, roue compensée pour garder l'entraxe). Même module, mêmes nombres de dents, même matériau, même couple.

## Le résultat

![Comparaison avant et après](results/E16_comparaison_avant_apres.gif)

| | Denture d'origine | Denture corrigée |
|---|---|---|
| Pied de dent quand elle est seule en prise | au-dessus de l'admissible | sous l'admissible pendant tout le passage |
| Sécurité en fatigue (ISO 6336, objectif 1,5) | **non conforme** | **conforme** |

![Contrainte au pied pendant l'engrènement](results/E16_contrainte_engrenement.png)

**Pourquoi ?** Deux paires de dents se partagent l'effort la plupart du temps, mais pendant une partie du passage **une seule dent porte tout** : la contrainte au pied double d'un coup. Répété à chaque tour, ce pic finit par amorcer une fissure là où l'arrondi est le plus serré. La denture corrigée épaissit le pied et adoucit l'arrondi, exactement à cet endroit.

Les deux engrènements complets, paire entière, zoom sur la dent étudiée et courbe de contrainte :

| Denture d'origine | Denture corrigée |
|---|---|
| ![A](results/E16_engrenement_A.gif) | ![C](results/E16_engrenement_C.gif) |

![Pied de dent avant et après](results/E16_zoom_pied_A_C.png)

![Partage de la charge](results/E16_partage_charge.png)

## 1. Le modèle en un coup d'œil

![Paire complète](results/E16_paire_vue.png)

![Maillage](results/E16_maillage.png)

| Ce qu'on représente | Comment, dans COMSOL |
|---|---|
| Le pignon et la roue entiers | 2D en déformations planes ; profils obtenus en simulant le taillage, importés comme **Polygones** |
| L'arbre de la roue, freiné par le convoyeur | **Contrainte fixe** sur l'alésage de la roue |
| Le moteur qui fait tourner le pignon | **Connecteur rigide** sur l'alésage du pignon, avec une petite rotation imposée |
| L'effort transmis de dent à dent | **Paire de contact** flancs du pignon / flancs de la roue, sans frottement |
| La rotation de l'engrenage | une suite de positions, chacune calculée en statique |

![Conditions aux limites dans l'interface COMSOL](results/E16_CL_interface.png)

## 2. Refaire l'étude dans COMSOL, clic par clic

**Étape 1 : nouveau modèle**
Assistant de modèle › **2D** › Mécanique des structures › **Mécanique du solide** › Étude **Stationnaire** › Terminer. Dans Mécanique du solide › Approximation 2D : **Déformations planes**, épaisseur = largeur de denture.

**Étape 2 : paramètres**
`phiP` (rotation imposée au pignon, en mrad) et `th` (position angulaire de l'engrènement).

**Étape 3 : géométrie**
1. **Polygone** › Type de données *Table* › Importer [geometrie/PA.txt](geometrie) (pignon d'origine) ; idem pour la roue (`WA.txt`). Pour la solution : `PC.txt` et `WC.txt`.
2. **Rotation** de chaque roue de l'angle `th` (et `-th/2` pour la roue, rapport 2), puis **Déplacement** de la roue à l'entraxe.
3. **Cercles** et **Différence** pour les alésages.
4. Former un **assemblage** (pas une union), cocher *Créer des paires* › Construire tout.

**Étape 4 : matériau**
Acier de construction, module et Poisson de l'acier cémenté.

**Étape 5 : physique**
1. **Contrainte fixe** : alésage de la roue.
2. **Connecteur rigide** : alésage du pignon ; *Déplacement imposé* x et y = 0, *Rotation imposée* = `phiP`.
3. Définitions › **Paire de contact** : source = flancs de la roue, destination = flancs du pignon. Dans Mécanique du solide › **Contact** : méthode Pénalité, sans frottement.

**Étape 6 : maillage**
Triangles libres ; **Taille** de 0,1 mm sur les flancs et les pieds de dent, plus gros dans les jantes.

**Étape 7 : étude**
1. Stationnaire › **Balayage auxiliaire** sur `phiP` (quelques valeurs croissantes) : on obtient le couple transmis pour chaque rotation.
2. Ajouter un **Balayage paramétrique** sur `th` pour faire passer la dent étudiée dans l'engrènement.
3. Calculer. On n'impose pas le couple directement : quand une dent entre ou sort du contact, le calcul piloté en couple diverge.

**Étape 8 : résultats**
1. Couple transmis : **Intégration** de la réaction du connecteur rigide (ou variable `solid.rig1.RM`).
2. Pour chaque position, interpoler entre les deux `phiP` qui encadrent le couple de service (script [scripts/pair_post.py](scripts/pair_post.py)).
3. Tracé **Surface** de la 1re contrainte principale (la traction), zoom sur le pied de la dent étudiée.
4. **Graphique global** de la contrainte maxi au pied en fonction de `th`, avec la limite admissible.

## 3. Vérifier son résultat

- La norme **ISO 6336-3** (méthode B) donne la contrainte au pied à partir de l'effort tangentiel et de deux facteurs de forme. Elle doit retrouver COMSOL à moins de 10 %. Script : [scripts/iso6336.py](scripts/iso6336.py).
- COMSOL donne un peu moins que la norme : il calcule le vrai partage de l'effort, la norme suppose la dent seule au pire endroit.
- La part de charge d'une dent doit monter vers 100 % quand sa voisine sort du contact : sinon, la paire de contact est mal définie.
- Si un calcul ne converge pas à l'entrée en contact, essayer une rotation `phiP` plus grande ou un facteur de pénalité plus souple.

## 4. À retenir pour le bureau d'études

- **Solution retenue : denture corrigée**, sans changer le réducteur : outil de taillage à rayon de tête plein et déport positif sur le pignon, négatif sur la roue pour garder l'entraxe.
- Contrôler la portée de denture au montage (bleu de Prusse) : un défaut d'alignement réduit le gain.
- Option : grenailler le pied de dent pour plus de marge. Seul, le grenaillage ne sauve pas la denture d'origine.
- Limites : modèle 2D (la répartition sur la largeur est prise en compte par un facteur de la norme), effets dynamiques par un facteur de la norme.

---

Contours des dentures : dossier [geometrie](geometrie). Taillage simulé : [scripts/gear_pair.py](scripts/gear_pair.py). Résultats par position : [results/E16_paire_A_400Nm.csv](results/E16_paire_A_400Nm.csv), [results/E16_paire_C_400Nm.csv](results/E16_paire_C_400Nm.csv).
