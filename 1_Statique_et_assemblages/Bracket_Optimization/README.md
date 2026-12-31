# Chape métallique en U : localiser les pics de contrainte et tester un renfort

> **Statut : étude en cours de reprise.** Seuls deux résultats ont été réellement mesurés dans COMSOL : la contrainte de von Mises maximale et le déplacement maximal, pour les deux conceptions. La masse, le facteur de sécurité, la convergence du maillage et les cartes de la variante seront ajoutés après recalcul. Aucune valeur n'est estimée en attendant.

![Contrainte de von Mises, conception initiale](Results/Initial/von_Mises.png)

## 1. Le problème

Une chape en U transmet un effort par deux oreilles percées et un pont arrière. Les alésages et les changements de section concentrent la contrainte. > **Question technique** : où la pièce est-elle la plus sollicitée, et un renfort local des oreilles fait-il baisser la contrainte sans trop alourdir la pièce ?

## 2. Données et hypothèses

| Donnée | Valeur |
|---|---|
| Géométrie de départ | Chape du modèle d'exemple COMSOL `bracket_static` |
| Matériau | *Structural steel* de la bibliothèque COMSOL |
| Comportement | Élastique linéaire, petites déformations |
| Effort | $F_z = -480$ N |
| Moment | $M_y = 200$ N·m |
| Étude | Stationnaire |

## 3. Conditions aux limites

| Nœud COMSOL | Sélection | Rôle |
|---|---|---|
| *Encastrement* (Fixed Constraint) | Reprise du modèle d'exemple | Bloque la pièce |
| *Chargement sur frontière* 1 et 2 | Reprises du modèle d'exemple | Appliquent $F_z$ et $M_y$ |

Les faces exactes de ces sélections seront relues et illustrées sur le modèle lors de la reprise.

## 4. La modification testée

Deux plaques de renfort de **4 × 120 × 98 mm** sont ajoutées sur la face extérieure de chaque oreille. Le matériau, les charges et l'appui sont inchangés.

## 5. Résultats mesurés dans COMSOL

| Grandeur | Initiale | Renforcée | Écart |
|---|---:|---:|---:|
| von Mises maximal | 429,3 MPa | 319,8 MPa | −25,5 % |
| Déplacement maximal | 0,314 mm | 0,253 mm | −19,3 % |

![Comparaison des maxima](Results/Comparison/comparison_metrics.svg)

**Lecture.** Le renfort rigidifie les oreilles : le déplacement baisse de 19 %, et le pic de contrainte, situé au bord des alésages et au raccord oreille–pont, baisse de 25 %.

**Ce que ça ne prouve pas encore :**
- **Masse** : le gain se paie en masse, qui n'est pas encore mesurée.
- **Contrainte maximale** : un pic au bord d'un alésage peut dépendre de la finesse du maillage. L'étude de convergence sur trois maillages reste à faire.

## 6. Ce qui reste à faire

- Recalculer la variante et exporter ses cartes de von Mises et de déplacement, avec titre, unité et échelle.
- Mesurer la masse des deux pièces et calculer le facteur de sécurité $FS = R_e/\sigma_{VM,max}$, avec $R_e$ la limite d'élasticité lue dans le matériau COMSOL.
- Faire la convergence du maillage sur trois tailles.
- Vérifier que les faces chargées sont les mêmes dans les deux modèles.

## 7. Reproduire dans COMSOL

1. *Fichier › Ouvrir* : ouvrir `Models/Bracket_Initial.mph`.
2. *Étude 1 › Calculer*. Le calcul est stationnaire.
3. *Résultats › Valeurs dérivées › Maximum sur volume* : expression `solid.mises` en MPa, puis `solid.disp` en mm.
4. Faire de même avec `Models/Bracket_Optimized.mph`, qui contient les deux plaques de renfort.

## Fichiers

| Fichier | Contenu |
|---|---|
| `Models/Bracket_Initial.mph` | Conception initiale |
| `Models/Bracket_Optimized.mph` | Variante avec renforts. Son dernier recalcul n'a pas été confirmé ; il sera refait. |
| `Data/`, `Results/Comparison/` | Valeurs mesurées et graphique de comparaison |
| `Results/Initial/` | Cartes de la conception initiale |
| `Python/` | Scripts d'automatisation et de tracé |
