# E03 bis : une cuve sous pression qui ne passe pas son épreuve

Une cuve horizontale en tôle mince porte un trou d'homme, plusieurs piquages et repose sur deux berceaux, tous soudés directement sur la tôle. Elle doit passer l'épreuve hydraulique devant un inspecteur.

> **Où la tôle est-elle la plus sollicitée, et comment rendre la cuve conforme sans épaissir toute la tôle ?**

**Pourquoi c'est intéressant :** les problèmes d'un appareil à pression naissent aux ouvertures et aux appuis ; on y dimensionne des renforts locaux comme les codes de construction.

## Le modèle

![Ce qui change](results/E03b_epaisseurs.png)

## Les conditions aux limites

![Conditions aux limites](results/E03b_conditions_limites.png)

| Où | Dans COMSOL |
|---|---|
| Toutes les faces mouillées | Charge sur la frontière : pression d'épreuve + hauteur d'eau |
| Semelle du berceau fixe | Contrainte fixe |
| Semelle du berceau coulissant | glissement libre dans l'axe |
| Toutes les tôles | poids propre |

## Le résultat

![Problème et solution](results/E03b_probleme_solution.png)
![Rotation complète](results/E03b_tour.gif)

Sans renfort, la tôle dépasse largement sa limite autour du trou d'homme, des piquages et aux cornes des berceaux. Avec des **plaques de renfort**, des **cols épaissis** et des **plaques d'appui**, toutes les zones repassent sous la limite.

## Refaire l'étude

1. Assistant de modèle › 3D › **Coque** › Stationnaire.
2. Géométrie comme sur l'image : surfaces moyennes de la virole, des fonds, des cols, des brides et des berceaux.
3. Épaisseur par face : un paramètre `renf` (0 ou 1) change les épaisseurs locales.
4. Matériau acier P265GH.
5. Conditions aux limites comme sur le schéma.
6. Maillage triangulaire, plus fin aux raccords.
7. Calculer pour `renf` = 0 puis 1 ; tracer von Mises (maximum des deux faces).

## À retenir

- Loin des ouvertures, la virole se vérifie à la main : pression × rayon / épaisseur.
- Renforcer localement chaque ouverture et chaque appui.
- Contrôler les soudures de piquages et relever la déformée pendant l'épreuve.

---

Valeurs par zone : [results/E03b_zones.csv](results/E03b_zones.csv).
