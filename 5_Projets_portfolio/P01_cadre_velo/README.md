# P01 : un cadre de vélo qui fissure au nœud de selle

Un fabricant de vélos de ville en aluminium reçoit des cadres en garantie : ils fissurent tous au même endroit, là où les haubans arrière rejoignent le tube de selle. Le bureau d'études doit comprendre comment l'effort du cycliste traverse le cadre, puis choisir la meilleure correction parmi plusieurs pistes, sans changer les tubes achetés en série.

> **Comment l'effort du cycliste se répartit-il dans tout le cadre, pourquoi le nœud de selle casse-t-il, et quelle modification est la plus efficace pour le moins de matière ?**

**Pourquoi c'est intéressant :** c'est le calcul type d'une structure soudée (cadres, châssis, potences) : charger la pièce comme dans la réalité, suivre le chemin des efforts jusqu'aux appuis, puis comparer plusieurs solutions sur la tenue **et** la masse.

## Le modèle

![Ce qui change](results/P01_ce_qui_change.png)

## Les conditions aux limites

![Conditions aux limites](results/P01_conditions_limites.png)

| Où | Dans COMSOL |
|---|---|
| ① Haut du tube de selle | Connecteur rigide + Force appliquée au point de la selle (la tige de selle fait levier) |
| ② Haut du tube de direction | Connecteur rigide + Force appliquée au guidon |
| ③ Boîtier de pédalier | Connecteur rigide + force sur la pédale + tension de chaîne |
| ④ Pattes arrière | Connecteur rigide au centre de l'axe : position bloquée, rotation libre autour de l'axe |
| ⑤ Bas du tube de direction | Connecteur rigide à l'axe de roue avant : vertical et latéral bloqués |

## Le résultat

![Problème et solution](results/P01_probleme_solution.png)
![Solutions comparées](results/P01_solutions_comparees.png)

Le poids du cycliste arrive par la tige de selle, qui fait levier sur le haut du tube de selle : **le nœud de selle est la zone la plus chargée**, puis le tube de selle, les haubans et les bases, jusqu'aux pattes arrière ; à l'avant, l'appui des mains charge le tube de direction. Avec des haubans soudés en tangence, l'effort se concentre sur une ligne de soudure : la fissure part de là.

Quatre corrections ont été simulées dans les mêmes conditions. Épaissir le tube de selle ou grossir les haubans ajoute de la matière sans traiter la ligne de soudure. Recentrer les haubans seul ne suffit pas. **Recentrer les haubans et ajouter un manchon** est la seule solution conforme, pour une quarantaine de grammes : c'est la plus efficace.

## Refaire l'étude

1. Assistant de modèle › 3D › **Mécanique du solide** › Stationnaire ; unité de longueur mm.
2. Paramètres › Charger depuis un fichier : [parametres.txt](comsol/parametres.txt).
3. Géométrie comme sur l'image : chaque tube = deux **Cylindres** (extérieur et intérieur), Union des extérieurs, Union des intérieurs, **Différence**.
4. Matériau : aluminium 6061-T6.
5. Conditions aux limites comme sur le schéma : un **Connecteur rigide** par liaison, avec un sous-nœud **Force appliquée** placé au point d'application réel (selle, guidon, pédale).
6. Maillage tétraédrique, plus fin aux nœuds de soudure.
7. Calculer ; tracer von Mises, échelle 0–120 MPa pour voir le chemin des efforts.
8. Solutions : changer un paramètre (épaisseur, diamètre, décalage `ySS`) ou activer le cylindre du manchon, Construire tout, recalculer.

## À retenir

- Charger un cadre par ses vraies liaisons (tige de selle, axes, fourche) : un encastrement direct fausse toute la répartition.
- Une soudure en tangence crée une ligne de concentration : souder les haubans franchement et renforcer le nœud.
- Comparer les solutions sur la tenue **et** sur la masse : la bonne solution met peu de matière, au bon endroit.

---

Modèles `P01v2_probleme.mph` et `P01v2_solution.mph` (sur le PC). Figures : [scripts/P01_figures.py](scripts/P01_figures.py).
