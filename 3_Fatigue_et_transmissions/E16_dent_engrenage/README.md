# E16 : un pignon de réducteur qui perd ses dents

Le pignon d'un réducteur de convoyeur perd une dent après quelques mois. La cassure part toujours du pied de la dent. Le réducteur ne peut pas changer : même entraxe, mêmes arbres.

> **Pourquoi la dent casse-t-elle au pied, et quelle denture tient dans le même réducteur ?**

**Pourquoi c'est intéressant :** la rupture de dent en fatigue est la défaillance la plus coûteuse des engrenages ; on modélise la paire complète avec le contact et on la confronte à la norme ISO 6336.

## Le modèle

![Paire complète](results/E16_paire_vue.png)
![Profils](results/E16_profils.png)

## Les conditions aux limites

![Conditions aux limites](results/E16_CL_interface.png)

| Où | Dans COMSOL |
|---|---|
| Alésage de la roue | Contrainte fixe |
| Alésage du pignon | Connecteur rigide, petite rotation imposée |
| Flancs en prise | Paire de contact, sans frottement |

## Le résultat

![Avant / après](results/E16_comparaison_avant_apres.gif)
![Contrainte au pied](results/E16_contrainte_engrenement.png)

Quand une seule dent porte tout l'effort, la contrainte au pied double et dépasse l'admissible. Un outil de taillage à **arrondi plus large** et un **déport** épaississent le pied : la contrainte reste sous l'admissible pendant tout le passage.

## Refaire l'étude

1. Assistant de modèle › **2D** › Mécanique du solide (déformations planes) › Stationnaire.
2. Géométrie : Polygones importés depuis [geometrie](geometrie), roue placée à l'entraxe ; Constituer un assemblage.
3. Conditions aux limites comme sur le schéma.
4. Maillage fin sur les flancs et les pieds de dent.
5. Balayage sur la rotation imposée (pour obtenir le couple) et sur la position d'engrènement.
6. Tracer la 1re contrainte principale au pied ; interpoler au couple de service ([pair_post.py](scripts/pair_post.py)).
7. Vérifier avec ISO 6336-3 ([iso6336.py](scripts/iso6336.py)).

## À retenir

- Rayon de tête d'outil plein et déport positif sur le pignon, négatif sur la roue.
- Contrôler la portée de denture au montage.
- Le grenaillage seul ne sauve pas la denture d'origine.
