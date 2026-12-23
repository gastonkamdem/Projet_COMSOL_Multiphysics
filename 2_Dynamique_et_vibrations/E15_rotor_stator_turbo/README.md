# E15 : un rotor qui frôle sa vitesse critique

Une machine tournante passe par toutes les vitesses au démarrage. Son rotor, jamais parfaitement équilibré, décrit une petite orbite, et la roue tourne à un demi-millimètre de son carter.

> **Le rotor peut-il démarrer et tourner sans que la roue touche le carter, et si elle touche, les aubes y résistent-elles ?**

**Pourquoi c'est intéressant :** la vitesse critique est le premier risque des machines tournantes (turbines, compresseurs, pompes) ; norme API 684.

## Le modèle

![Rotor sur paliers suspendus](results/A_modele_3D.png)
![Roue et carter](results/B_modele_3D.png)

## Les conditions aux limites


| Où | Dans COMSOL |
|---|---|
| Paliers + platines | Matériau rigide, translation seule |
| Dessous des platines | Attache par ressort, avec amortissement |
| Disque | Force volumique tournante (balourd) |
| Roue / carter (étude B) | Paire de contact, carter fixe, rotation imposée à l'alésage |

## Le résultat

![Ø20 et Ø23](results/A_comparaison_D20_D23.png)
![Réponses](results/A_comparaison_reponse.png)
![Contact aube / carter](results/B_rotor_stator.gif)

Avec l'arbre d'origine, la vitesse critique est trop proche du service et l'orbite dépasse le jeu à son passage : contact, et les aubes dépassent leur limite. Un arbre de **diamètre un peu plus grand** éloigne la vitesse critique et supprime le contact.

## Refaire l'étude

1. Assistant de modèle › 3D › **Mécanique du solide** › Fréquence propre.
2. Géométrie comme sur l'image : arbre, disque, roulements, paliers catalogue, platines.
3. Conditions aux limites comme dans le tableau.
4. Étude Fréquence propre : vitesse critique = 60 × première fréquence de flexion.
5. Étude **Domaine fréquentiel** : amplitude du disque en fonction de la vitesse.
6. Étude B : interface en **dynamique explicite**, contact, rotation imposée, étude temporelle courte.
7. Vérifier avec un modèle à deux masses ([script](scripts/E15_modele_deux_masses.py)).

## À retenir

- Vitesse critique au moins 15 % au-dessus du service.
- Comparer l'orbite au jeu, pas à une couleur.
- Autres leviers : équilibrage, paliers amortis, revêtement abradable.
