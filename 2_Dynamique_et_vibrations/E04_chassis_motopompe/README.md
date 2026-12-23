# E04 : une motopompe fait vibrer tout son châssis

Une motopompe neuve posée sur un châssis mécanosoudé fait vibrer toute l'installation, et les roulements s'usent en quelques mois. La vitesse de rotation est imposée par le point de fonctionnement de la pompe.

> **Pourquoi ce châssis vibre-t-il autant, et comment le corriger sans toucher à la machine ni à sa vitesse ?**

**Pourquoi c'est intéressant :** le cas d'école de la résonance ; la démarche sert pour tous les bâtis de machines tournantes.

## Le modèle

![Ce qui change](results/E04_ce_qui_change.png)

## Les conditions aux limites

![Conditions aux limites](results/E04_conditions_limites.png)

| Où | Dans COMSOL |
|---|---|
| Emprises du moteur et de la pompe | Masse ajoutée |
| 4 pattes d'ancrage | Contrainte fixe |
| Emprise du moteur | Charge harmonique tournante (balourd) |
| Tout le châssis | Amortissement par facteur de perte |

## Le résultat

![Problème et solution](results/E04_probleme_solution.png)
![Animation](results/E04_vibration.gif)
![Réponse en fréquence](results/E04_reponse.png)

Le premier mode du châssis tombait exactement sur la vitesse de service : résonance. Quatre traverses sous les pattes repoussent ce mode loin au-dessus ; la vibration passe de la zone « dommages » à la zone « machine neuve ». Une plaque pleine ferait aussi bien, pour six fois plus de matière.

## Refaire l'étude

1. Assistant de modèle › 3D › **Coque** › **Fréquence propre**.
2. Paramètres : [parametres.txt](comsol/parametres.txt).
3. Géométrie comme sur l'image : tôle, longerons, traverses (un plan de travail par tôle), Union.
4. Matériau acier ; épaisseurs dans les nœuds de coque.
5. Conditions aux limites comme sur le schéma.
6. Étude 1 Fréquence propre ; étude 2 **Domaine fréquentiel** autour de la vitesse de service.
7. Tracer la déformée modale et la vitesse vibratoire en fonction de la fréquence.

## À retenir

- Placer le premier mode au moins 20 % au-dessus de la vitesse de service.
- Des traverses sous chaque paire de pattes, sur le chemin des efforts.
- Valider sur site par un essai au marteau de choc avant la mise en service.

---

Variantes de matériau et plaque pleine : [results/E04_variantes.png](results/E04_variantes.png).
