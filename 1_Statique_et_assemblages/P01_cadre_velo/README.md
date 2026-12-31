# P01 : cadre de vélo en aluminium fissuré au nœud de selle

## 1. Le problème
Des cadres de vélo de ville en aluminium reviennent en garantie, fissurés au **nœud de selle**, là où les haubans arrière rejoignent le tube de selle. L'étude suit le chemin des efforts du cycliste dans tout le cadre, localise la zone critique, puis compare quatre corrections.

> **Question technique** : pourquoi le cadre se fissure-t-il au nœud de selle, et quelle correction le rend conforme sans changer les tubes, achetés en série ?

**Objectif** : von Mises sous Re = 276 MPa au nœud de selle, avec le moins de masse ajoutée possible.

## 2. Données et hypothèses
- **Cycliste assis qui pédale** : 1 200 N sur la selle, 400 N sur le guidon, 600 N sur la pédale (norme vélo EN ISO 4210).
- **Tige de selle** : la selle est 190 mm au-dessus et 57 mm en arrière du haut du tube de selle ; elle fait levier.
- **Tension de chaîne** : elle équilibre l'effort de pédale (manivelle 170 mm, plateau de rayon 95 mm).
- **Appuis** : axe de roue arrière en pivot (le cadre peut tourner autour de l'axe), roue avant portée par la fourche.
- **Matériau** : aluminium 6061-T6, E = 69 GPa, ν = 0,33, Re = 276 MPa.
- **Comportement** : élastique linéaire, petites déformations, chargement statique.
- **Critère** : contrainte de von Mises sous Re au nœud de selle.

## 3. Modèle numérique (géométrie, maillage, conditions aux limites)
![Conditions aux limites](results/P01_conditions_limites.png)

| Où | Dans COMSOL |
|---|---|
| ① Haut du tube de selle | **Connecteur rigide** + **Force appliquée** au point de la selle |
| ② Haut du tube de direction | **Connecteur rigide** + **Force appliquée** au guidon |
| ③ Boîtier de pédalier | **Connecteur rigide** + force de pédale + tension de chaîne |
| ④ Pattes arrière | **Connecteur rigide** au centre de l'axe : bloqué, libre en rotation autour de l'axe |
| ⑤ Bas du tube de direction | **Connecteur rigide** à l'axe avant : vertical et latéral bloqués |

Tubes en volumes 3D (cylindre extérieur moins cylindre intérieur), tétraèdres, plus fins aux soudures.

## 4. Résultats du modèle initial
![Problème et solution](results/P01_probleme_solution.png)

Le poids du cycliste entre dans le cadre par la tige de selle, qui fait levier et plie le haut du tube de selle. **Le nœud de selle est la zone la plus chargée.** L'effort descend ensuite par le tube de selle, les haubans et les bases jusqu'aux pattes arrière. À l'avant, l'appui des mains charge le tube de direction.

Dans le cadre d'origine, les haubans sont soudés **en tangence** sur le tube de selle : tout l'effort passe par une simple ligne de soudure, et la contrainte y dépasse la limite élastique de l'aluminium. C'est là que naît la fissure observée en garantie.

## 5. Vérification analytique (équilibre du cadre)
Le cadre est posé sur ses deux axes de roue : les réactions se calculent par l'équilibre des moments.

| Nom | Expression | Valeur | Description |
|---|---|---|---|
| F_s, x_s | données | 1 200 N ; −210 mm | Selle (abscisse par rapport au boîtier) |
| F_h, x_h | données | 400 N ; +475 mm | Guidon |
| F_p, x_p | données | 600 N ; +170 mm | Pédale |
| x_r, x_f | géométrie | −404 mm ; +585 mm | Axes arrière et avant |
| R_r | [F_s(x_f−x_s) + F_h(x_f−x_h) + F_p(x_f−x_p)] / (x_f−x_r) | **1 261 N** | Réaction à la roue arrière |
| R_f | F_s + F_h + F_p − R_r | **939 N** | Réaction à la roue avant |
| R_r,Sim | effort vertical transmis aux pattes arrière (COMSOL, intégrale des contraintes) | **1 275 N** | |
| ε | \|R_r,Sim − R_r\| / R_r | 1,1 % | Écart simulation / statique |
| M_tige | F_s × 57 mm | 68 N·m | Moment de la tige de selle en haut du tube |
| σ_tige | M_tige × r / I + F_s / A | 74 MPa | Contrainte en haut du tube de selle (Ø31,8 × 1,5) |

La réaction calculée par COMSOL à la roue arrière ne diffère que de 1,1 % de l'équilibre statique : les efforts entrent et sortent du cadre aux bons endroits. La contrainte nominale du tube de selle (74 MPa) est faible devant Re : c'est donc la **forme du nœud de soudure** qui crée le pic, et non la section des tubes.

## 6. Solutions comparées et validation (mêmes conditions)
Quatre corrections ont été simulées dans les mêmes conditions.

| Solution | Contrainte au nœud de selle | Masse ajoutée | Verdict |
|---|---|---|---|
| Cadre d'origine | au-delà de Re | — | **Non conforme** |
| Tube de selle épaissi (2,5 mm) | au-delà de Re | +119 g | Non conforme |
| Haubans plus gros (Ø19 × 1,4) | au-delà de Re | +52 g | Non conforme |
| Haubans recentrés seuls | au-delà de Re | ≈ 0 g | Non conforme |
| **Haubans recentrés + manchon** | **158 MPa** | **+45 g** | **Conforme (CS = 1,75)** |

Pour les solutions non conformes, le pic se trouve sur une arête vive de soudure, où sa valeur dépend de la finesse du maillage : seul le fait qu'il dépasse Re est retenu.

![Solutions comparées](results/P01_solutions_comparees.png)

## 7. Préconisations
**Solution retenue** : souder les haubans **franchement** sur le tube de selle, axes recentrés, et ajouter un **manchon de renfort** de 2,5 mm sur 85 mm au nœud de selle. Les tubes et la géométrie générale du cadre ne changent pas.

**Pourquoi pas les autres** : épaissir ou grossir les tubes ajoute de la matière sans supprimer la ligne de soudure en tangence, qui reste le point faible.

**Fabrication** : cordon de soudure continu autour du manchon, contrôle par ressuage des premiers cadres.

## 8. Conclusion
- Le cadre d'origine casse au nœud de selle à cause d'une **soudure en tangence**, pas d'une section de tube trop faible.
- La seule correction conforme est **haubans recentrés + manchon**, pour **45 g** : c'est aussi la plus légère.
- Le chemin des efforts (selle → nœud de selle → haubans et bases → axe arrière) est retrouvé par l'équilibre du cadre.

## Annexe : refaire l'étude dans COMSOL, clic par clic
1. Assistant de modèle › 3D › **Mécanique du solide** › Stationnaire ; unité mm.
2. Paramètres › Charger depuis un fichier : [parametres.txt](comsol/parametres.txt).
3. Géométrie : chaque tube = deux **Cylindres** (extérieur, intérieur) ; Union des extérieurs, Union des intérieurs, **Différence**.
4. Matériau : aluminium 6061-T6.
5. Conditions aux limites comme dans le tableau du § 3 (un **Connecteur rigide** par liaison).
6. Maillage tétraédrique, plus fin aux nœuds de soudure ; calculer ; tracer von Mises (0 – 120 MPa).
7. Solutions : changer `tST`, `rSS`, `ySS` ou activer le cylindre du manchon, Construire tout, recalculer.

Modèles `P01v2_probleme.mph` et `P01v2_solution.mph` (sur le PC). Figures : [scripts/P01_figures.py](scripts/P01_figures.py).
