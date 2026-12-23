# E02 : une bride qui fuit alors que les vis sont serrées

Une bride de tuyauterie fuit pendant l'épreuve hydraulique, alors que les vis ont été serrées au couple prescrit. Resserrer plus fort risque de casser une vis sans régler la cause.

> **Pourquoi la bride fuit-elle, et comment la rendre étanche avec les mêmes vis et le même couple ?**

**Pourquoi c'est intéressant :** les fuites de brides arrêtent des installations entières ; on apprend à appliquer une précharge de vis et à prédire une fuite.

## Le modèle

![Modèle 3D](results/E02_modele_3D.png)
![Problème et solution](results/E02_piece_reelle.png)

## Les conditions aux limites

![Conditions aux limites](results/E02_CL_interface.png)

| Où | Dans COMSOL |
|---|---|
| Faces de coupe du secteur | Symétrie |
| Plan médian du joint (bride d'en face) | Symétrie |
| Section médiane de la vis | Déplacement prescrit vertical (serrage) |
| Tube, alésage et bord du joint | Charge sur la frontière : pression de l'eau |
| Bout du tube | Charge sur la frontière : poussée de fond |
| Écrou / bride, joint / bride | Continuité (Constituer un assemblage) |

## Le résultat

![Mise en pression](results/E02_mise_en_pression.gif)
![Problème et solution](results/E02_probleme_solution.png)

Rouge : joint trop peu serré, l'eau passe. La bride plate pivote sous la pression et le bord intérieur du joint se desserre avant la pression d'épreuve. Avec une **bride à collerette** et un **joint étroit près des vis**, le joint reste serré partout.

## Refaire l'étude

1. Assistant de modèle › 3D › **Mécanique du solide** › Stationnaire.
2. Géométrie comme sur l'image : profil de bride en révolution sur un secteur, joint, vis et écrou ; Constituer un assemblage.
3. Matériaux : acier pour bride, tube et vis ; matériau souple pour le joint.
4. Conditions aux limites comme sur le schéma.
5. Calculer une fois avec un petit raccourcissement de vis, lire l'effort, ajuster par règle de trois pour obtenir la précharge.
6. Balayage auxiliaire sur la pression ; tracer la pression de contact du joint.
7. Vérifier par un bilan d'efforts ([script](scripts/E02_verification_analytique.py)).

## À retenir

- C'est l'effort dans la vis, pas le couple, qui serre le joint.
- Bride à collerette + joint à portée réduite près des vis, mêmes vis et même couple.
- Serrer en croix en 3 passes, resserrer après la première montée en température.
