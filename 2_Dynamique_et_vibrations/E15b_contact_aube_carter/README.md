# E15 bis : aubes qui frottent contre leur carter

## 1. Le problème
Au passage de la vitesse critique, le disque d'une turbomachine décrit une orbite plus grande que le jeu (étude [E15](../E15_rotor_vitesse_critique)) : les têtes d'aubes viennent frotter l'alésage du carter, à pleine vitesse. Chaque démarrage répète ce choc.

**Enjeu** : un frottement aube / carter peut écraser la tête d'aube, amorcer une fissure en pied d'aube et arracher une aube : c'est un incident majeur en turbomachine.

> **Question technique** : si le contact a lieu, les aubes restent-elles dans le domaine élastique ?

**Critère** : contrainte de von Mises dans les aubes inférieure à la limite d'élasticité du titane (880 MPa).

## 2. Données et hypothèses
| Donnée | Valeur |
|---|---|
| Roue | moyeu + 6 aubes en Ti-6Al-4V (Re = 880 MPa) |
| Carter | anneau en acier, fixe |
| Vitesse | 8 600 tr/min |
| Jeu radial | 0,5 mm |
| Orbite imposée | 0,8 mm (> jeu, cas du passage de la critique de l'arbre Ø 20) |
| Hypothèses | dynamique explicite, grandes transformations, contact sans frottement thermique |

## 3. Physique du problème : conditions aux limites
![Conditions aux limites](results/B_conditions_limites.png)

| Où (sélection) | Nœud COMSOL (Mécanique du solide, dynamique explicite) | Réglage |
|---|---|---|
| Alésage du moyeu | **Déplacement prescrit** | rotation à Ω + décentrement de l'arbre qui monte en 0,4 ms |
| Face extérieure du carter | **Contrainte fixe** | carter fixé au bâti |
| Têtes d'aubes / alésage du carter | **Contact** sur la paire | méthode de pénalité |
| Roue | **Valeurs initiales** | champ de vitesse de rotation Ω |

| Maillage (le plus petit élément fixe le pas de temps stable) |
|---|
| ![Maillage](results/B_maillage.png) |

## 4. Résultats
![Contact aube / carter](results/B_rotor_stator.gif)

![Vue légendée](results/B_vue_legendee.png)

| Grandeur (COMSOL) | Valeur |
|---|---|
| Aubes avant le contact (centrifuge seul) | 7 à 19 MPa |
| Aubes pendant le frottement | **pics de 930 à 1 190 MPa > Re = 880 MPa** |

**Mécanisme** : avant le contact, la force centrifuge charge à peine les aubes. Au contact, le carter freine brutalement la tête d'aube, qui fléchit comme une poutre encastrée dans le moyeu : la tête s'écrase et le **pied d'aube plastifie**, site d'amorçage d'une fissure de fatigue.

## 5. Vérification analytique (aube en traction centrifuge)
| Variable | Description | Valeur |
|---|---|---|
| $\rho$ | masse volumique du titane | 4 430 kg/m³ |
| $\Omega$ | vitesse de rotation | 900,6 rad/s |
| $r_0$ | rayon du pied d'aube (moyeu) | 30 mm |
| $r_1$ | rayon de la tête d'aube | 75 mm |

$$\sigma_{c}=\rho\,\Omega^2\,\frac{r_1^2-r_0^2}{2}=8{,}5\ \text{MPa}$$

COMSOL donne 7 à 19 MPa avant le contact : même ordre de grandeur. Le frottement multiplie la contrainte par environ 60.

## 6. Solution
Le frottement n'est pas acceptable : il faut **l'empêcher**, pas renforcer les aubes. La solution est calculée dans [E15](../E15_rotor_vitesse_critique) : avec l'arbre Ø 23 mm, l'orbite maximale tombe à 256 µm, la moitié du jeu. Le contact ne se produit plus, et les aubes restent sous charge centrifuge seule (7 à 19 MPa).

En sécurité : revêtement **abradable** sur l'alésage du carter, pour qu'un contact accidentel use le carter et non l'aube (non simulé ici).

## 7. Conclusion
- **Cause** : un seul frottement à pleine vitesse suffit à faire dépasser la limite d'élasticité des aubes, avec jusqu'à 1 190 MPa en pied d'aube contre 880 MPa admissibles.
- **Solution** : supprimer le contact plutôt que renforcer les aubes. L'arbre de Ø 23 mm de l'étude E15 ramène l'orbite à la moitié du jeu.
- **Recommandation** : ajouter un revêtement abradable sur le carter, pour qu'un contact accidentel use le carter et non l'aube.

## Annexe : refaire l'étude dans COMSOL, clic par clic
1. **Assistant de modèle** › 3D › **Mécanique du solide** › étude **Dépendant du temps** › Terminer ; dans les réglages de l'interface, choisir **Dynamique explicite**.
2. **Géométrie** : Cylindre (moyeu) ; Bloc (une aube) › **Copie par rotation** (6 aubes) ; Cylindre − Cylindre (carter annulaire) ; terminer par **Former un assemblage** et cocher *Créer des paires* (roue et carter restent séparés).
3. **Matériaux** : Ti-6Al-4V sur la roue, acier sur le carter.
4. **Physique** (clic droit sur Mécanique du solide) :
   - **Contrainte fixe** › face extérieure du carter ;
   - **Déplacement prescrit** › alésage du moyeu › rotation à `Om` + décentrement en rampe sur 0,4 ms ;
   - **Valeurs initiales** › champ de vitesse de rotation `Om` ;
   - **Contact** › paire têtes d'aubes / alésage › méthode **Pénalité**.
5. **Maillage** : Tétraédrique libre, taille *Fine* sur les aubes.
6. **Étude** : de 0 à 2,5 ms, sortie tous les 0,025 ms › Calculer.
7. **Résultats** : Surface de `solid.mises`, échelle bornée à 880 MPa (le rouge signale la plastification) › **Animation** › Exporter en GIF.
