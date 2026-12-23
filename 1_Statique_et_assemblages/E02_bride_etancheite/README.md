# E02 : une bride qui fuit alors que les vis sont serrées

## Le contexte

Sur une ligne d'eau DN100, une bride boulonnée **fuit pendant l'épreuve hydraulique**. Le monteur a pourtant serré les vis au couple prescrit, à la clé dynamométrique. Premier réflexe sur chantier : resserrer plus fort. Mais on risque de casser une vis ou d'écraser le joint sans comprendre la cause.

## La problématique

> **Pourquoi une bride serrée au bon couple fuit-elle, à quelle pression la fuite apparaît-elle, et comment la rendre étanche avec les mêmes vis et le même couple ?**

## Pourquoi ce projet est intéressant

- Les fuites de brides sont l'une des premières causes d'arrêt en tuyauterie industrielle (eau, vapeur, chimie, pétrole).
- Le projet montre que **c'est l'effort dans la vis, pas le couple, qui serre le joint**, et que la bride elle-même **pivote** sous pression : le bord intérieur du joint se desserre.
- On apprend à appliquer une **précharge de vis** dans COMSOL et à lire le serrage du joint pour prédire une fuite.
- La démarche s'applique à tout assemblage boulonné étanche : brides, couvercles, trous d'homme, carters.

## Ce qui a été modifié

![Assemblage réel, problème et solution](results/E02_piece_reelle.png)

Deux changements seulement : une **bride à collerette** au lieu d'une bride plate, et un **joint plus étroit placé contre les vis**. Mêmes vis, mêmes écrous, même couple de serrage.

## Le résultat

![Mise en pression](results/E02_mise_en_pression.gif)

*Joint vu de dessous pendant la mise en pression. Rouge : joint trop peu serré, l'eau passe. Vert : joint bien serré.*

| | Bride plate (problème) | Bride à collerette (solution) |
|---|---|---|
| Joint pendant l'épreuve | se desserre côté intérieur : **fuite** | reste serré partout : **étanche** |
| Tube et vis | tube proche de sa limite | tous moins chargés |

![Serrage du joint en fonction de la pression](results/E02_serrage_vs_pression.png)

La courbe rouge coupe le seuil d'étanchéité avant la pression d'épreuve : c'est la fuite constatée sur chantier.

![Problème et solution, mêmes conditions](results/E02_probleme_solution.png)

![Profil du serrage sur la largeur du joint](results/E02_profil_joint.png)

**Pourquoi ?** Les vis tirent à l'extérieur du joint, la pression pousse à l'intérieur : la bride plate pivote comme un levier et le bord intérieur se décomprime. Le joint étroit concentre l'effort des vis sur une surface plus petite et raccourcit le levier ; la collerette rigidifie la bride.

## 1. Le modèle en un coup d'œil

![Modèle 3D](results/E02_modele_3D.png)

![Secteur calculé dans l'assemblage](results/E02_secteur_dans_assemblage.png)

![Maillage](results/E02_maillage.png)

| Ce qu'on représente | Comment, dans COMSOL |
|---|---|
| Toute la bride, ses 8 vis et la bride opposée | un **secteur** d'une demi-vis et d'une bride, en 3D ; COMSOL reconstruit l'assemblage par rotation et miroir |
| Les 15 autres secteurs | **Symétrie** sur les faces de coupe |
| La bride d'en face | **Symétrie** sur le plan médian du joint |
| Le serrage de l'écrou | un **Déplacement prescrit** vertical sur la section médiane de la vis, réglé pour obtenir la précharge |
| L'eau sous pression | **Charge sur la frontière** (pression) sur le tube, l'alésage et le bord du joint, plus l'effet de fond au bout du tube |
| Le contact écrou / bride et joint / bride | liaisons collées créées par **Constituer un assemblage** |

![Conditions aux limites dans l'interface COMSOL](results/E02_CL_interface.png)

## 2. Refaire l'étude dans COMSOL, clic par clic

**Étape 1 : nouveau modèle**
Fichier › Nouveau › Assistant de modèle › **3D** › Mécanique des structures › **Mécanique du solide** › Étude **Stationnaire** › Terminer.

**Étape 2 : paramètres** (Définitions globales › Paramètres 1)
Rayons du tube `ri`, `ro` ; diamètre et épaisseur de bride ; rayons du joint `rg1`, `rg2` ; diamètre de la vis ; `dB` (raccourcissement de la vis) = -0.01 mm ; `p` = 0 bar. Les valeurs normalisées se trouvent dans EN 1092-1 (brides) et EN 1514-1 (joints).

**Étape 3 : géométrie** (ruban Géométrie)
1. **Plan de travail** xz : dessiner avec **Polygone** le profil de la bride et du tube (et la collerette avec un **Congé** pour la solution), puis **Révolution** sur 22,5°.
2. **Cylindres** pour le joint (entre `rg1` et `rg2`), la vis et l'écrou, placés sur le cercle de perçage.
3. **Différence** pour percer le trou de passage de la vis dans la bride.
4. Nœud Former l'union / l'assemblage › Action **Constituer un assemblage**, cocher *Créer des paires* › Construire tout.

**Étape 4 : matériaux**
Acier de construction pour tube, bride, vis et écrou ; un matériau « joint fibre » avec seulement le module d'Young du joint et un coefficient de Poisson faible.

**Étape 5 : physique** (Mécanique du solide)
1. **Symétrie** : les 6 faces de coupe du secteur, puis le plan médian du joint.
2. **Déplacement prescrit** : section médiane de la vis, direction z seulement, valeur `dB`.
3. **Charge sur la frontière**, type Pression, valeur `p` : paroi intérieure du tube, alésage de bride, bord intérieur du joint.
4. **Charge sur la frontière** en force par unité de surface au bout du tube, direction z : `p*ri^2/(ro^2-ri^2)` (la poussée de l'eau sur le fond de la ligne).
5. **Continuité** : vérifier que les paires écrou / bride et joint / bride sont bien listées.

**Étape 6 : maillage**
Tétraèdres libres, taille fine dans le joint et la vis, plus grossière dans le tube.

**Étape 7 : régler la précharge**
1. Calculer une première fois avec `dB` = -0.01 mm, `p` = 0.
2. Résultats › Valeurs dérivées › **Intégration surfacique** de la contrainte axiale sur la section de la vis : on obtient l'effort.
3. Règle de trois : `dB` = -0.01 mm × (précharge voulue / effort obtenu). La précharge voulue vient du couple : effort = couple / (0,2 à 0,3 × diamètre de la vis).

**Étape 8 : mise en pression**
Étude › Stationnaire › **Balayage auxiliaire** sur `p` de 0 à 40 bar › Calculer.

**Étape 9 : résultats**
1. **Surface** de la pression de contact dans le joint, en valeur absolue de la contrainte normale, avec une échelle de couleurs rouge / vert centrée sur le seuil d'étanchéité du joint.
2. Jeu de données **Symétrie sectorielle 3D** puis **Miroir 3D** pour voir l'assemblage complet.
3. **Graphique global** du serrage moyen du joint en fonction de `p`, avec une ligne au seuil.
4. Pour la solution : Fichier › Enregistrer sous, modifier le profil de bride et `rg1`, recaler `dB` (étape 7), recalculer.

## 3. Vérifier son résultat

- **Au montage**, le serrage moyen du joint doit valoir : (nombre de vis × précharge) / surface du joint. COMSOL le retrouve à 0,1 %.
- **Pression de fuite** : un bilan des efforts (précharge, effet de fond, seuil du joint) donne la même pression de fuite que COMSOL à 1 % près. Script : [scripts/E02_verification_analytique.py](scripts/E02_verification_analytique.py).
- Ce bilan à la main ne voit pas la rotation de bride : seul le modèle 3D montre **où** le joint se desserre.

## 4. À retenir pour le bureau d'études

- Remplacer les brides plates par des **brides à collerette** (même encombrement, même perçage).
- Utiliser un **joint à portée réduite**, placé contre le cercle de perçage.
- Garder les mêmes vis et le même couple ; serrer **en croix en 3 passes** puis une passe circulaire (ASME PCC-1).
- Option : filetage lubrifié, à couple réduit, pour la même précharge avec moins de dispersion.
- Resserrer après quelques heures ou après la première montée en température : le joint fibre se relâche.
- Dépannage provisoire sans changer les brides : lubrifier les vis supprime la fuite, mais charge davantage le tube.

---

Modèles `E02_bride_fuite.mph` et `E02_bride_optimisee.mph` (sur le PC). Courbes : [results/E02_balayage.csv](results/E02_balayage.csv), [results/E02_opt_balayage.csv](results/E02_opt_balayage.csv). Figures : dossier [scripts](scripts).
