# E15 : un rotor qui frôle sa vitesse critique, et ce que subissent les aubes s'il touche

## Le contexte

Une machine tournante (compresseur, turbine, ventilateur) tourne à 8 600 tr/min. Son rotor porte une roue dont les aubes passent à un demi-millimètre du carter. Aucun rotor n'est parfaitement équilibré : un léger **balourd** fait toujours tourner l'arbre sur une petite orbite. À chaque démarrage, la machine passe par toutes les vitesses jusqu'à son régime de service.

## La problématique

> **Le rotor peut-il tourner, démarrer et s'arrêter sans que la roue touche le carter ? Et si le contact a lieu, les aubes y résistent-elles ?**

## Pourquoi ce projet est intéressant

- La **vitesse critique** est le premier risque des machines tournantes : énergie, aéronautique, pétrole et gaz (norme API 684), turbocompresseurs, pompes, broches.
- Le projet enchaîne les trois calculs d'un ingénieur en dynamique des rotors : **modes propres**, **réponse au balourd** en fonction de la vitesse, puis **scénario de contact** aube / carter en dynamique explicite.
- La correction est une décision de conception simple et chiffrée : un arbre un peu plus gros.

## Ce qui a été modifié

![Comparaison Ø20 et Ø23](results/A_comparaison_D20_D23.png)

Seul le **diamètre de l'arbre** passe de 20 à 23 mm. Même disque, mêmes paliers, même suspension, même balourd, même vitesse. Même échelle de couleurs : le disque passe du rouge au vert.

## Le résultat

| Arbre d'origine | Arbre renforcé |
|---|---|
| ![Ø20](results/A_rotor_Jeffcott.gif) | ![Ø23](results/A_rotor_Jeffcott_D23.gif) |

*Couleur : amplitude de vibration. Encart : orbite du centre du disque, comparée au jeu.*

![Comparaison des réponses](results/A_comparaison_reponse.png)

*La zone orange marque ± 15 % autour de la vitesse de service : aucune vitesse critique ne doit s'y trouver.*

| | Arbre d'origine | Arbre renforcé |
|---|---|---|
| Vitesse critique | trop proche du service (non conforme API 684) | marge confortable |
| En service | le disque utilise une petite part du jeu | encore trois fois moins |
| Au passage de la vitesse critique | **l'orbite dépasse le jeu : contact** | pas de contact |

**Pourquoi ?** La raideur en flexion d'un arbre croît comme la puissance 4 de son diamètre : un arbre un peu plus gros éloigne fortement la vitesse critique, pour très peu de masse en plus.

### Et si le contact a lieu ?

![Contact aube / carter](results/B_rotor_stator.gif)

![Vue légendée](results/B_vue_legendee.png)

Roue à 6 aubes décentrée plus que le jeu, comme au passage de la vitesse critique de l'arbre d'origine. Avant le contact, la force centrifuge ne sollicite presque pas les aubes. **Au contact, la tête et le pied de l'aube dépassent la limite d'élasticité** du titane : la tête s'écrase, le pied devient un site d'amorçage de fissure. Chaque démarrage ajoute un choc.

## 1. Le modèle en un coup d'œil

| Rotor (étude A) | Maillage |
|---|---|
| ![Modèle 3D](results/A_modele_3D.png) | ![Maillage](results/A_maillage.png) |

| Ce qu'on représente | Comment, dans COMSOL |
|---|---|
| Arbre, disque, roulements, paliers normalisés | solides 3D dessinés dans COMSOL (cotes catalogue des paliers UCP204) |
| La rangée de billes | une couche de matériau orthotrope : raide en radial, très souple en cisaillement, pour guider sans encastrer |
| Les supports suspendus (ressorts + amortisseur) | **Attache par ressort** sous chaque platine, avec raideur et amortissement |
| Le balourd | une **Force volumique** tournante sur le disque (partie réelle en y, imaginaire en z) |
| La vitesse critique et la réponse | études **Fréquences propres** puis **Domaine fréquentiel** |

| Roue et carter (étude B) | Maillage |
|---|---|
| ![Modèle 3D B](results/B_modele_3D.png) | ![Maillage B](results/B_maillage.png) |

| Ce qu'on représente | Comment, dans COMSOL |
|---|---|
| La roue qui tourne vite et frotte | interface **Dynamique explicite**, non-linéarité géométrique |
| La rotation et l'orbite de l'arbre | **Déplacement prescrit** sur l'alésage : rotation + décentrement |
| Le carter fixé au bâti | **Contrainte fixe** sur sa face extérieure |
| Le frottement des têtes d'aubes | **Paire de contact** tête d'aube / alésage du carter, méthode de pénalité |

## 2. Refaire l'étude dans COMSOL, clic par clic

### Étude A : vitesse critique et réponse au balourd

**Étape 1 : nouveau modèle**
Assistant de modèle › **3D** › Mécanique des structures › **Mécanique du solide** › Étude **Fréquences propres** › Terminer.

**Étape 2 : paramètres**
Diamètre d'arbre `d`, entraxe des paliers `L`, raideur et amortissement de suspension `k` et `c`, excentricité de balourd `e`, vitesse `N`, `Om` = 2*pi*N/60.

**Étape 3 : géométrie**
1. **Cylindres** pour l'arbre (diamètre `d`) et le disque, centrés sur l'axe.
2. Pour chaque palier : cylindres pour la bague intérieure, la couche de billes et la bague extérieure ; **Bloc** et **Cylindre** + **Différence** pour la semelle du palier (cotes du catalogue) ; **Bloc** pour la platine. Dégager le logement autour de la bague intérieure : seule la bague extérieure doit appuyer.
3. **Former l'union** › Construire tout.

**Étape 4 : matériaux**
Acier pour toutes les pièces ; pour la couche de billes, un matériau **orthotrope** en repère cylindrique (Définitions › Système de coordonnées cylindriques), raide en radial, 1 000 fois plus souple en cisaillement.

**Étape 5 : physique** (Mécanique du solide)
1. **Matériau rigide** sur chaque ensemble palier + platine, rotations bloquées : le support ne peut que translater.
2. **Attache par ressort** sur la face inférieure de chaque platine : raideur `k` en y et z, très grande en x, amortissement `c`.
3. **Force volumique** sur le disque : y = `rho*e*Om^2`, z = `-i*rho*e*Om^2` (le `i` fait tourner la force avec l'arbre). Cocher *Charge harmonique*.

**Étape 6 : maillage**
Tétraèdres libres ; plus fins sur les roulements et paliers, qui fixent la raideur.

**Étape 7 : études**
1. **Fréquences propres** : 10 modes autour de 20 Hz. La vitesse critique (tr/min) = 60 × première fréquence de flexion.
2. Ajouter une étude **Domaine fréquentiel** : fréquences de 100 à 215 Hz, avec des points serrés autour de la vitesse critique. Dans la force, remplacer `Om` par `2*pi*freq`.

**Étape 8 : résultats**
1. Tracé **Surface** du déplacement total, échelle fixe (0 à 80 µm), déformée amplifiée.
2. **Graphique ponctuel** de l'amplitude du centre du disque en fonction de la fréquence, avec une ligne horizontale au jeu roue / carter.
3. Variante : passer `d` à 23 mm, Construire tout, recalculer, superposer les deux courbes.

### Étude B : contact aube / carter

1. Nouveau modèle 3D, interface **Mécanique du solide**, étude **Temporelle** ; dans les réglages de l'interface, choisir la formulation **Dynamique explicite**.
2. Géométrie : moyeu, 6 aubes (**Bloc** + **Copie par rotation**), carter annulaire ; **Former un assemblage** pour garder roue et carter séparés, avec une paire de contact entre têtes d'aubes et alésage.
3. Matériaux : Ti-6Al-4V pour la roue, acier pour le carter.
4. Physique : **Contrainte fixe** sur l'extérieur du carter ; **Déplacement prescrit** sur l'alésage de la roue (rotation à vitesse `Om` plus décentrement qui monte en 0,4 ms) ; **Valeurs initiales** : champ de vitesse de rotation ; **Contact** sur la paire, méthode de pénalité.
5. Étude temporelle de 0 à 2,5 ms, sortie tous les 0,025 ms. Calculer.
6. Tracé de `solid.mises` avec l'échelle bornée à la limite d'élasticité du titane : le rouge signale la plastification.

## 3. Vérifier son résultat

- **Modèle à deux masses** (disque + supports) : il doit donner la même vitesse critique et la même orbite que COMSOL, à quelques pour cent près. Script : [scripts/E15_modele_deux_masses.py](scripts/E15_modele_deux_masses.py).
- Si la vitesse critique sort deux fois trop haute, la bague intérieure est probablement collée au palier : l'arbre est encastré au lieu d'être guidé.
- **Étude B** : avant le contact, la contrainte en pied d'aube doit retrouver l'ordre de grandeur de la formule centrifuge (masse volumique × vitesse² × (rayon de tête² − rayon de moyeu²) / 2). La corde parcourue par la tête d'aube doit correspondre à l'angle tourné.

## 4. À retenir pour le bureau d'études

- Placer la vitesse critique **au moins 15 % au-dessus** de la vitesse de service (API 684). Ici, un arbre un peu plus gros suffit ; en pratique, on retiendrait le diamètre normalisé supérieur et les paliers correspondants, à revérifier par le même calcul.
- Comparer toujours l'orbite au **jeu**, pas à une couleur : le rouge d'une échelle ne veut rien dire en soi.
- Autres leviers : meilleur équilibrage, paliers amortis, revêtement abradable dans le carter, passage rapide de la vitesse critique au démarrage.
- Limites : effet gyroscopique négligé (disque centré), étude B élastique sans frottement ; un modèle élastoplastique est nécessaire pour chiffrer l'écrasement des têtes d'aubes.

---

Construction du modèle A depuis Python : [scripts/E15_A_modele_rotor.py](scripts/E15_A_modele_rotor.py). Réponses au balourd : [results/A_reponse.txt](results/A_reponse.txt), [results/A_reponse_D23.txt](results/A_reponse_D23.txt).
