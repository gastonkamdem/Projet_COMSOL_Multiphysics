# E03 : un réservoir qui reste gonflé après son épreuve

Un réservoir d'eau passe son épreuve hydraulique sans fuite, mais ses fonds restent gonflés après : l'acier s'est déformé de façon permanente.

> **Pourquoi le fond garde-t-il une déformation permanente, et quel fond choisir à même épaisseur ?**

**Pourquoi c'est intéressant :** une déformation permanente à l'épreuve, c'est un appareil refusé ; on y fait un calcul élastoplastique avec charge et décharge.

## Le modèle

![Problème et solution](results/E03_probleme_solution.png)

## Les conditions aux limites

![Conditions aux limites](results/E03_conditions_limites.png)

| Où | Dans COMSOL |
|---|---|
| Paroi intérieure | Charge sur la frontière : pression qui monte puis redescend |
| Section au milieu de la virole | Appui plan (symétrie) |
| Paroi d'acier | Matériau avec Plasticité |

## Le résultat

![Épreuve hydraulique](results/E03_epreuve.gif)
![Gonflement du fond](results/E03_gonflement.png)

Le fond **torisphérique** plastifie dans son raccord courbé et ne revient pas. Le fond **elliptique 2:1**, même épaisseur, change de courbure sans à-coup et reste élastique.

## Refaire l'étude

1. Assistant de modèle › **2D axisymétrique** › Mécanique du solide › Stationnaire.
2. Géométrie : coupe de la paroi (virole + fond), comme sur l'image.
3. Matériau acier avec sous-nœud **Plasticité** (écrouissage isotrope).
4. Conditions aux limites comme sur le schéma.
5. Maillage cartographié, 4 éléments dans l'épaisseur.
6. Étude 1 : pression de 0 au maximum ; étude 2 : retour à 0 en repartant de la fin de l'étude 1.
7. Tracer von Mises (jeu de données Révolution 2D pour la 3D) et le déplacement du sommet du fond.

## À retenir

- À épaisseur égale, le fond elliptique 2:1 ne plastifie pas.
- Vérifier l'encombrement : il est plus profond.
- Ajouter une surépaisseur de corrosion : le raccord est déjà la zone critique.

---

La cuve complète avec piquages : [E03 bis](../E03b_cuve_3D).
