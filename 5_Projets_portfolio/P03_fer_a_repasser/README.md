# P03 : un fer à repasser qui roussit le linge

Un fer neuf roussit le linge par endroits, et sa pointe reste trop froide pour repasser les cols. La puissance et le thermostat sont imposés par la certification : on ne peut changer que la conception de la semelle.

> **Pourquoi la semelle est-elle brûlante à un endroit et froide à un autre, et comment la rendre uniforme sans toucher à la puissance ?**

**Pourquoi c'est intéressant :** thermique couplée à l'électricité (effet Joule) : la même démarche sert pour plaques de cuisson, moules chauffants, dégivrage, électronique.

## Le modèle

![Ce qui change](results/P03_ce_qui_change.png)

## Les conditions aux limites

![Conditions aux limites](results/P03_maillage_conditions.png)

| Où | Dans COMSOL |
|---|---|
| Fil de la résistance (âme) | Courants électriques › Terminal en tension, et Masse à l'autre borne |
| Face sous la semelle (linge humide) | Flux de chaleur convectif |
| Autres faces (air) | Flux convectif + Rayonnement de surface |
| Thermostat | on ajuste la tension moyenne pour que la pastille reste à sa consigne |

## Le résultat

![Problème et solution](results/P03_probleme_solution.png)
![Chauffe](results/P03_chauffe.gif)

À gauche, la moitié de la semelle dépasse la température qui roussit le linge et la pointe reste froide. À droite, toute la face est dans la plage de repassage. La résistance suit maintenant le contour, la semelle plus épaisse étale la chaleur et le thermostat lit le centre.

## Refaire l'étude

1. Assistant de modèle › 3D › **Chauffage par effet Joule** › Stationnaire.
2. Paramètres et variables › Charger depuis un fichier : [parametres.txt](comsol/parametres.txt), [variables.txt](comsol/variables.txt).
3. Géométrie comme sur l'image : semelle extrudée, bossage et fil de résistance extrudés dessus, pastille du thermostat.
4. Matériaux : aluminium pour la semelle, matériau « âme » conducteur pour le fil.
5. Conditions aux limites comme sur le schéma.
6. Maillage *Physique*, taille Fin ; solveur en **couplage fort**.
7. Calculer, lire la température du thermostat, corriger la tension, recalculer (3 fois suffisent).
8. Tracé : température de la face de dessous. Solution : changer les paramètres de tracé et d'épaisseur, Construire tout, recalculer.
9. Vérifier : la puissance électrique doit égaler la chaleur qui sort par les faces.

## À retenir

- La résistance doit suivre le contour de la semelle jusqu'à la pointe.
- Une semelle plus épaisse étale la chaleur ; le thermostat doit lire le centre, pas le talon.
- Valider au banc à la caméra thermique, fer posé sur un linge humide.

---

Figures : [scripts/P03_figures.py](scripts/P03_figures.py).
