# E01 : une console murale qui plie sous un tuyau

Dans une chaufferie, une conduite d'eau longe un mur sur des consoles en acier. Après la mise en eau, l'aile des consoles s'affaisse et ne revient plus.

> **Pourquoi la console se déforme-t-elle définitivement, et comment la renforcer sans gêner le tuyau ni les chevilles ?**

**Pourquoi c'est intéressant :** le premier calcul d'un jeune ingénieur en bureau d'études : pièce simple, charge connue, deux renforts comparés sur la tenue et la masse.

## Le modèle

![Application](results/schema_application.png)
![Géométrie](results/model_3D.png)

## Les conditions aux limites

![Conditions aux limites](results/maillage.png)

| Où | Dans COMSOL |
|---|---|
| 4 trous de la platine (chevilles) | Contrainte fixe |
| Bande sous le tuyau | Charge sur la frontière, force totale = poids du tuyau plein entre deux consoles |
| Trous de l'étrier | libres |

## Le résultat

![Dessin initial](results/avant_12mm.png)
![Solution 1 : tôle épaissie](results/solution1_18mm.png)
![Solution 2 : congé plein](results/solution2_conge_plein.png)

Le dessin initial plastifie dans l'angle (rouge foncé). Les deux renforts sont conformes ; le **congé plein** est retenu car il donne la meilleure marge avec moins de matière que la tôle épaissie.

## Refaire l'étude

1. Assistant de modèle › 3D › **Mécanique du solide** › Stationnaire.
2. Géométrie comme sur l'image : profil en L dessiné dans un plan de travail, congé, extrusion, perçages, partition de la bande de charge.
3. Matériau : acier de construction.
4. Conditions aux limites comme dans le tableau.
5. Maillage tétraédrique, plus fin dans le congé et autour des trous.
6. Calculer ; tracer von Mises, échelle bornée à la limite élastique.
7. Solutions : changer l'épaisseur ou le profil du congé, Construire tout, recalculer.
8. Vérifier avec la formule de poutre ([script](verification/verification_analytique.py)).

## À retenir

- Mettre la matière là où le moment est maximal, plutôt qu'épaissir partout.
- Le trou d'étrier devient le nouveau point faible : ébavurer et chanfreiner.
- Avant fabrication, vérifier aussi les chevilles dans le béton et la dilatation du tuyau.
