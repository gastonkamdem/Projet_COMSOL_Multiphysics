# P05 : un fuselage d'avion qui fissure aux coins des hublots

Un tronçon de fuselage d'avion de ligne monocouloir, avec ses cadres, ses lisses et ses hublots. À chaque vol, la cabine est pressurisée puis dépressurisée, le fuselage plie sous le poids de l'avion, les rafales le secouent et la peau refroidit à −30 °C. L'objectif de conception est de **60 000 vols sans fissure**.

> **Comment la peau et les vitres travaillent-elles en vol, où naît la fissure de fatigue, et combien de vols le fuselage tient-il ?**

**Pourquoi c'est intéressant :** c'est le problème qui a fait tomber les premiers avions à réaction (de Havilland Comet, 1954) : des fissures de fatigue nées aux coins de hublots. La même démarche (charges de mission → contraintes → durée de vie) est celle des bureaux d'études aéronautiques pour toute la structure.

## Le modèle

![Ce que voit le fuselage pendant un vol](results/P05_mission.png)

## Les conditions aux limites

![Conditions aux limites](results/P05_modele_conditions.png)

| Où | Dans COMSOL |
|---|---|
| ① Intérieur de la peau | Charge sur la frontière : pression cabine |
| ② Extérieur de la peau | Charge sur la frontière : pression aérodynamique |
| ③ Cadre autour de chaque hublot | Charge sur la frontière : poussée de la vitre sur son siège |
| ④ Arêtes d'extrémité | Charge sur une arête : flexion et effort tranchant du fuselage |
| ⑤ Cadres, lisses, peau | Épaisseurs de coque différentes, une seule géométrie |
| ⑥ Toute la structure | Dilatation thermique (froid de croisière) |
| ⑦ 3 points | Déplacement imposé (bloque seulement les mouvements d'ensemble) |

## Le résultat

![Problème et solution](results/P05_probleme_solution.png)
![Durée de vie](results/P05_duree_de_vie.png)

Avec des coins serrés, l'effort de la peau doit contourner le hublot dans un virage trop court : le coin dépasse la limite élastique et la fissure apparaît **bien avant l'objectif**. Avec des **coins largement arrondis**, même hublot, même cadre, même peau, la contrainte s'étale et la durée de vie dépasse l'objectif. Le point faible devient alors la jonction peau / cadres, loin des hublots.

**Et la vitre ?** Calculée à part (acrylique, posée sur son joint, pression cabine), elle reste largement dans son domaine, coins serrés ou arrondis :

![Vitre](results/P05_vitre.png)

## Refaire l'étude

1. Assistant de modèle › 3D › **Coque** › Stationnaire.
2. Paramètres et variables › Charger depuis un fichier : [parametres.txt](comsol/parametres.txt), [variables.txt](comsol/variables.txt).
3. Géométrie : cylindre de peau, cadres (plans), lisses, hublots découpés avec un rectangle à coins arrondis `rc` ; tout en surfaces, Union.
4. Coque › Épaisseur = `dS` : la variable donne la bonne épaisseur à la peau, au cadre de hublot, aux cadres et aux lisses.
5. Matériau : aluminium 2024-T3, avec dilatation thermique.
6. Conditions aux limites comme sur le schéma.
7. Maillage triangulaire, taille fine sur les bords des hublots.
8. Calculer ; tracer la contrainte maximale des deux faces de coque, en masquant les extrémités (zones d'introduction des efforts).
9. Solution : `rc` = 80 mm, Construire tout, recalculer.
10. Durée de vie : la contrainte au coin, en vol et en rafale, passe dans [fatigue.py](scripts/fatigue.py) (correction de Neuber, critère de Smith-Watson-Topper).

## À retenir

- Un hublot se dessine avec de **grands rayons de coin** : c'est la règle depuis le Comet.
- La vitre ne porte pas la peau : elle flotte sur son joint et pousse sur le cadre de hublot.
- Vérifier ensuite par essai de fatigue en vraie grandeur et inspections programmées (tolérance aux dommages).

---

Modèles `P05v2_probleme.mph`, `P05v2_solution.mph` et `P05v2_vitre.mph` (sur le PC). Figures : [scripts](scripts).
