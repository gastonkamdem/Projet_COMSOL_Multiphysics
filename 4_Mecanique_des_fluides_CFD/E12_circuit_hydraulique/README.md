# E12 : une presse dont l'huile chauffe et perd de la pression

Sur une presse hydraulique, l'huile dépasse 70 °C en quelques heures et le vérin ne reçoit pas toute la pression de la pompe. La ligne est en petit tube, avec des coudes percés à angle vif.

> **Où passe la pression perdue, pourquoi l'huile chauffe-t-elle, et quelle ligne choisir au même débit ?**

**Pourquoi c'est intéressant :** la perte de charge est de l'énergie payée puis transformée en chaleur ; la CFD montre ce qui se passe dans le tube.

## Le modèle

![Maillages](results/E12_maillages.png)

## Les conditions aux limites

![Conditions aux limites](results/E12_conditions_limites.png)

| Où | Dans COMSOL |
|---|---|
| Section d'entrée | Entrée : écoulement développé au débit de la pompe |
| Section de sortie | Sortie : pression de référence |
| Paroi du tube | Paroi (non-glissement) |
| Plan de coupe | Symétrie |

## Le résultat

![Vitesse de l'huile](results/E12_vitesse_probleme_solution.png)
![Démarrage](results/E12_demarrage.gif)
![Bilan](results/E12_bilan_ligne.png)

Dans le coude vif, l'huile décolle de la paroi et se plaque en jet : la pression se transforme en chaleur. Un **tube plus gros** avec des **coudes cintrés** perd dix fois moins et ne chauffe presque plus l'huile.

## Refaire l'étude

1. Assistant de modèle › 3D › **Écoulement turbulent, k-ε** › Stationnaire.
2. Géométrie : demi-tube droit + coude + droit (on maille l'huile, pas le tube).
3. Matériau : huile (masse volumique, viscosité).
4. Conditions aux limites comme sur le schéma.
5. Maillage *Contrôlé par la physique*, couches limites automatiques.
6. Calculer ; plans de coupe avant et après le coude, moyenne de pression : on lit la perte.
7. Démarrage : rampe de vitesse à l'entrée et étude **Dépendant du temps**.

## À retenir

- Dimensionner sur la vitesse : 3 à 5 m/s en pression.
- Coudes cintrés, intersections de perçages arrondies.
- Redimensionner le refroidisseur seulement après avoir réduit les pertes.

---

Calcul de vérification : [scripts/E12_analyse.py](scripts/E12_analyse.py).
