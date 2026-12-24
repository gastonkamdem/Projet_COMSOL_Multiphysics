# P05 : la peau d'un avion qui fissure autour des hublots

La ceinture de hublots d'un avion de ligne monocouloir, vue depuis la cabine : la peau, les cadres, les lisses, et autour de chaque hublot un cadre de renfort sur lequel la vitre acrylique repose par son joint. À chaque vol, la cabine est pressurisée puis dépressurisée et le fuselage plie sous le poids de l'avion. L'objectif de conception est de **60 000 vols sans fissure**.

> **Comment la peau, les cadres et les vitres travaillent-ils en vol, où naît la fissure de fatigue, et combien de vols la peau tient-elle ?**

**Pourquoi c'est intéressant :** c'est le problème qui a fait tomber les premiers avions à réaction (de Havilland Comet, 1954), avec des fissures nées autour des hublots. La démarche (charges de vol → contraintes → durée de vie) est celle des bureaux d'études aéronautiques.

## Le modèle

![Ce que voit le fuselage pendant un vol](results/P05_mission.png)

## Les conditions aux limites

![Conditions aux limites](results/P05_modele_conditions.png)

| Où | Dans COMSOL |
|---|---|
| Peau et vitres | Chargement surfacique : pression cabine |
| Vitre | coque acrylique posée sur un joint souple, lui-même posé sur le rebord du cadre de hublot |
| Bouts du tronçon | Chargement sur arête : flexion et effort tranchant du fuselage en vol |
| Plan vertical du fuselage | Symétrie (on calcule une moitié) |
| 2 points | Déplacement imposé : bloque seulement les mouvements d'ensemble |

## Le résultat

![Problème et solution](results/P05_probleme_solution.png)
![Durée de vie](results/P05_duree_de_vie.png)

La contrainte se concentre aux **coins du cadre de hublot**, là où l'épaisseur passe brutalement de la surépaisseur à la peau nue : c'est le premier rang de rivets, d'où part la fissure. Avec des **coins plus arrondis** et un **bord de cadre effilé**, même hublot, même vitre, même peau, la contrainte s'étale et la durée de vie dépasse l'objectif. La vitre, elle, reste peu chargée : elle flotte sur son joint et ne porte pas la peau.

## Refaire l'étude

1. Assistant de modèle › 3D › **Coque** › Stationnaire ; unité de longueur mm.
2. Paramètres et variables › Charger depuis un fichier : [parametres.txt](comsol/parametres.txt), [variables.txt](comsol/variables.txt).
3. Géométrie comme sur l'image : demi-cylindre de peau, hublots découpés (rectangles à coins `rc`), rebord, joint et vitre, cadres et lisses.
4. Coque › Épaisseur : une par pièce ; pour la peau `tk+tD*(dW<wD)` met la surépaisseur du cadre de hublot autour de chaque ouverture.
5. Matériaux : aluminium 2024-T3, acrylique (vitre), élastomère (joint).
6. Conditions aux limites comme sur le schéma.
7. Maillage triangulaire, taille fine autour des hublots.
8. Calculer ; tracer von Mises vu de l'intérieur, vitres en transparence (Surface + sous-nœud **Transparence**).
9. Solution : `rc` = 80 mm et bord du cadre effilé (épaisseur qui décroît sur 40 mm), recalculer.
10. Durée de vie : contrainte au coin + facteur d'entaille du trou de rivet, dans [fatigue.py](scripts/fatigue.py).

## À retenir

- Les hublots se dessinent avec de **grands rayons de coin**, et un cadre de renfort dont le bord est **effilé**.
- La fissure part du trou de rivet le plus chargé : soigner le premier rang (rivets posés serrés, alésage).
- Vérifier par essai de fatigue en vraie grandeur et inspections programmées.

---

Modèles `P05_probleme.mph` et `P05_solution.mph` (sur le PC). Figures : [scripts](scripts).
