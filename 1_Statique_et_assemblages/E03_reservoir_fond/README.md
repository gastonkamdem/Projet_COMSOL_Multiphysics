# E03 : un réservoir qui reste gonflé après son épreuve

## Le contexte

Un réservoir d'eau en tôle de 6 mm passe son **épreuve hydraulique** sans fuite. Mais après l'épreuve, le contrôleur mesure que les fonds sont restés gonflés : l'acier s'est déformé de façon permanente. Les fonds sont **torisphériques** à petit rayon de raccord, un choix courant parce qu'il est compact et bon marché.

## La problématique

> **Pourquoi le fond garde-t-il une déformation permanente alors que la virole ne bouge pas, et quel fond choisir, à même épaisseur, pour que cela n'arrive plus ?**

## Pourquoi ce projet est intéressant

- Une déformation permanente à l'épreuve, c'est un **appareil refusé** ou déclassé. Comprendre d'où elle vient évite de surépaissir toute la tôle.
- Le projet montre la différence entre la **contrainte moyenne** des formules de norme et le **pic local** de flexion que voit la simulation.
- On y fait un vrai calcul **élastoplastique avec charge et décharge** : la méthode pour prédire un gonflement résiduel, mesurable sur site.
- Le choix torisphérique / elliptique se pose sur tous les ballons, réservoirs d'air et cuves de process.

## Ce qui a été modifié

![Problème et solution](results/E03_probleme_solution.png)

Seule la forme du fond change : fond **elliptique 2:1** au lieu du torisphérique. Même tôle, même épaisseur, même acier, même pression.

## Le résultat

![Épreuve hydraulique](results/E03_epreuve.gif)

| | Fond torisphérique | Fond elliptique 2:1 |
|---|---|---|
| Pendant l'épreuve | le raccord courbé plastifie, avant même la pression de service | reste élastique |
| Après l'épreuve | gonflement permanent mesurable | revient à sa forme |

![Gonflement du fond](results/E03_gonflement.png)

Le sommet du fond torisphérique ne redescend pas sur la même droite : c'est la signature de la plastification. Le fond elliptique monte et redescend sur la même droite.

**Pourquoi ?** Le fond torisphérique passe brutalement d'un grand rayon (la calotte) à un petit rayon (le tore) : la paroi doit fléchir pour suivre, et la flexion s'ajoute à la traction. L'ellipse change de courbure progressivement : la paroi reste en traction pure.

## 1. Le modèle en un coup d'œil

![Conditions aux limites](results/E03_conditions_limites.png)

![Maillage](results/E03_maillage.png)

| Ce qu'on représente | Comment, dans COMSOL |
|---|---|
| Le réservoir, de révolution | une **coupe 2D axisymétrique** de la paroi (rayon, hauteur) ; COMSOL reconstruit la 3D pour l'affichage |
| La moitié du réservoir | **Appui plan** sur la section au milieu de la virole (symétrie) |
| L'eau d'épreuve | pas maillée : une **pression** sur la paroi intérieure, multipliée par un facteur `lam` qui monte puis redescend |
| L'acier qui plastifie | sous-nœud **Plasticité** du matériau, écrouissage isotrope linéaire |
| La flexion dans l'épaisseur | 4 quadrangles dans l'épaisseur de la tôle |

## 2. Refaire l'étude dans COMSOL, clic par clic

**Étape 1 : nouveau modèle**
Fichier › Nouveau › Assistant de modèle › **2D axisymétrique** › Mécanique des structures › **Mécanique du solide** › Étude **Stationnaire** › Terminer.

**Étape 2 : paramètres** (Définitions globales › Paramètres 1)
Saisir `Di` = 1000 mm, `e` = 6 mm, `Lv` = 1500 mm (demi-virole), `pe` = 1.43 MPa, `Re` = 265 MPa, `Et` = 700 MPa, `lam` = 0.

**Étape 3 : géométrie de la paroi** (ruban Géométrie)
1. **Rectangle** pour la virole : largeur `e`, hauteur `Lv`, coin en (`Di/2`, 0).
2. Problème : dessiner le fond torisphérique avec deux **Arcs de cercle** (calotte de rayon `Di`, tore de rayon `0.1*Di`) et leurs parallèles décalées de `e`, puis **Convertir en solide**.
   Solution : deux **Ellipses** (demi-axes `Di/2` × `Di/4`, puis `Di/2+e` × `Di/4+e`), **Différence**, et ne garder que le quart utile avec un rectangle et une **Intersection**.
3. **Union** de la virole et du fond › Construire tout.

**Étape 4 : matériau**
Matériaux › Ajouter › acier de construction ; régler E = 210 GPa, ν = 0,3. Dans la section **Plasticité élastique**, renseigner la limite `Re` et le module tangent `Et`.

**Étape 5 : physique** (Mécanique du solide)
1. Matériau élastique linéaire 1 › clic droit › **Plasticité** : modèle de von Mises, écrouissage **isotrope linéaire**.
2. Clic droit sur Mécanique du solide › **Chargement sur frontière** : sélectionner la paroi intérieure, type **Pression**, valeur `pe*lam`. Cocher *pression suiveuse*.
3. Clic droit › **Appui plan** : sélectionner la section horizontale de la virole à mi-longueur.
   L'axe de révolution n'a besoin d'aucune condition.

**Étape 6 : maillage**
Maillage › **Cartographié** sur la paroi, avec une **Distribution** de 4 éléments dans l'épaisseur et une taille de 1,5 mm le long de la paroi.

**Étape 7 : étude de charge puis décharge**
1. Étude 1 › Stationnaire › Extension de l'étude › cocher **Balayage auxiliaire** : `lam` = range(0, 0.05, 1).
2. Clic droit sur l'étude › Étapes d'étude › Stationnaire (2e étape) : balayage `lam` = range(1, -0.05, 0) ; dans *Valeurs des variables non résolues*, choisir **Solution de l'étape 1, dernière valeur**, pour que l'acier garde la mémoire de sa plastification.
3. Calculer.

**Étape 8 : résultats**
1. Groupe de tracés 2D : **Surface** de `solid.mises`, échelle 0 à 300 MPa ; ajouter une **Déformation** de facteur 40.
2. Jeu de données **Révolution 2D** pour voir le réservoir entier en 3D.
3. **Graphique ponctuel** du déplacement vertical au sommet du fond en fonction de `lam` : on obtient la courbe de gonflement.
4. Pour la solution : Fichier › Enregistrer sous, remplacer les arcs par les ellipses, Construire tout, recalculer.

## 3. Vérifier son résultat

- **Virole** : la contrainte circonférentielle doit valoir pression × diamètre moyen / (2 × épaisseur), environ 120 MPa ; COMSOL la retrouve à 1 %. Sinon, vérifier l'unité de la pression.
- **Fond** : la formule de la norme EN 13445-3 donne une contrainte moyenne ; COMSOL donne un pic de flexion en surface, plus élevé. Les deux doivent classer les fonds dans le même ordre.
- **Décharge** : sans plasticité, le gonflement final doit être exactement nul. Si votre fond elliptique garde un gonflement, la 2e étape ne repart pas de la fin de la 1re.

## 4. À retenir pour le bureau d'études

- Remplacer les fonds torisphériques à petit tore par des fonds **elliptiques 2:1** (ou à tore plus généreux), à même épaisseur.
- Vérifier l'encombrement : le fond elliptique est plus profond.
- Si les fonds actuels sont conservés : déclasser la pression de service ou épaissir, et contrôler la forme après chaque épreuve.
- Ajouter une surépaisseur de corrosion : la corrosion amincit le tore, qui est déjà la zone critique.

---

Modèles `E03_probleme.mph` et `E03_solution.mph` (sur le PC). Courbes : [results/E03_epreuve.csv](results/E03_epreuve.csv). Figures : [scripts/E03_figures.py](scripts/E03_figures.py). La cuve complète, avec piquages et berceaux, est traitée dans [E03 bis](../E03b_cuve_3D).
