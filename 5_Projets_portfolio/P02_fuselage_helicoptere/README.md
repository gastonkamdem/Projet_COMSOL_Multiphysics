# P02 : une cellule d'hélicoptère composite qui casse à l'attache des patins

Un hélicoptère léger de 5 à 7 places : cabine en coque composite carbone, verrière et vitres de portes en acrylique, plancher sandwich, toit-plateforme qui porte la boîte de transmission et le rotor, poutre de queue, patins. À l'atterrissage dur, toute la masse de l'appareil descend dans les patins.

> **Comment les efforts du rotor, des passagers et des patins traversent-ils la cellule, où le composite casse-t-il, et que changer dans la structure ?**

**Pourquoi c'est intéressant :** c'est le calcul type d'une cellule d'aéronef en composite : une coque multicouche pli par pli, des ouvertures (portes, vitres) et des attaches qui concentrent les efforts. On y apprend à modéliser un stratifié dans COMSOL et à lire un indice de rupture des plis.

## Le modèle

![Cellule complète](results/P02_modele_conditions.png)
![Cabine vue de côté, vitres transparentes](results/P02_cabine.png)

## Les conditions aux limites


| Où | Dans COMSOL |
|---|---|
| ① Tubes des patins | Encastrement (l'appareil touche le sol) |
| ② Boîte de transmission | Chargement surfacique : masse de la boîte, du mât et du rotor × 3,5 g |
| ③ Plancher | Chargement surfacique : passagers, sièges, carburant × 3,5 g |
| ④ Toute la structure | Gravité × 3,5 g (poids propre) |
| Peau, portes, encadrements | Matériau élastique linéaire **multicouche** : stratifié carbone pli par pli |
| Cadres, plancher, poutre, rotor, patins | Matériau élastique linéaire, épaisseur par pièce |

## Le résultat

![Problème et solution](results/P02_probleme_solution.png)

La traverse arrière des patins est fixée sur la peau, à quelques centimètres du cadre. À l'atterrissage, elle poinçonne la peau mince de 8 plis : **les plis rompent autour de l'attache**. Dans la solution, la traverse est **alignée sur le cadre** et l'**encadrement de porte** autour d'elle passe à 32 plis : l'indice de rupture redescend sous 1, pour environ 16 kg de stratifié en plus. Le reste de la cellule travaille peu : les efforts passent par les cadres, le plancher et le toit-plateforme, qui sont faits pour ça.

## Refaire l'étude

1. Géométrie : coques de la cellule construites par sections, découpées par les vitres et les portes ([P02_geometrie_gmsh.py](scripts/P02_geometrie_gmsh.py)), puis Maillage › **Importer** (fichier NASTRAN) ; une sélection par pièce ([groupes de faces](comsol/groupes_de_faces.txt)).
2. Paramètres › Charger depuis un fichier : [parametres.txt](comsol/parametres.txt).
3. Matériaux globaux : pli carbone **orthotrope**, puis un **Matériau multicouche** par stratifié ([stratifies.txt](comsol/stratifies.txt)) ; dans le composant, **Lien vers un matériau multicouche** sur la peau, les portes et les encadrements.
4. Coque : nœud **Matériau élastique linéaire, multicouche** (orthotrope) sur la peau ; épaisseurs par pièce pour le reste.
5. Conditions aux limites comme dans le tableau.
6. Calculer ; jeu de données **Matériau multicouche** pour voir les plis ; tracer l'indice de Tsai-Hill de chaque pli, vitres en transparence.
7. Solution : relier la traverse au cadre et lier l'encadrement de porte au stratifié de 32 plis, recalculer.

## À retenir

- Un effort concentré (traverse, ferrure, attache moteur) ne s'accroche jamais sur la peau seule : il va sur un cadre ou une poutre.
- Le stratifié se renforce localement, pli par pli, là où l'effort entre.
- Vérifier pli par pli (Tsai-Hill ou Tsai-Wu), pas seulement la contrainte de von Mises : le composite casse d'abord dans le pli le plus mal orienté.

---

Modèles `P02_probleme.mph` et `P02_solution.mph` (sur le PC). Figures : [scripts/P02_figures.py](scripts/P02_figures.py).
