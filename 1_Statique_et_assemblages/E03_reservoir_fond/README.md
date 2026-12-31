# E03 : un réservoir qui reste gonflé après son épreuve

## 1. Problématique industrielle
Un réservoir d'eau passe son épreuve hydraulique sans fuite, mais ses fonds restent gonflés après : l'acier s'est déformé de façon permanente. L'inspecteur refuse l'appareil.

> **Question technique** : pourquoi le fond garde-t-il une déformation permanente, et quel fond choisir **à même épaisseur** ?

**Objectif** : aucune déformation plastique à l'épreuve de 14,3 bar, sans épaissir la tôle.

## 2. Données d'entrée et hypothèses
| Donnée | Valeur |
|---|---|
| Virole | Ø 1 000 mm, épaisseur 6 mm |
| Fond (problème) | torisphérique, rayon de tore r = 0,1 D, épaisseur 6 mm |
| Fond (solution) | elliptique 2:1, épaisseur 6 mm |
| Matériau | acier P265GH, Re = 265 MPa, écrouissage isotrope |
| Pressions | service 10 bar, épreuve 14,3 bar puis retour à 0 |
| Hypothèses | axisymétrique, élastoplastique, pas de soudure ni de corrosion modélisées |

## 3. Modèle numérique
| Conditions aux limites | Maillage (zoom sur le raccord, problème) |
|---|---|
| ![Conditions aux limites](results/E03_conditions_limites.png) | ![Maillage](results/E03_maillage_probleme.png) |

| Où | Condition COMSOL |
|---|---|
| Paroi intérieure | Charge sur la frontière : pression qui monte puis redescend |
| Section au milieu de la virole | Appui plan (symétrie) |
| Paroi d'acier | Matériau élastique linéaire › sous-nœud Plasticité |

**Maillage** : coupe 2D axisymétrique de la seule paroi d'acier, en quadrangles cartographiés de 1,5 mm, avec 4 éléments dans l'épaisseur. Cela fait 5 779 éléments pour le problème et 6 101 pour la solution.

## 4. Résultats du modèle initial
![Épreuve hydraulique, fond torisphérique](results/E03_initial_epreuve.gif)

| Grandeur (COMSOL) | Fond torisphérique |
|---|---|
| von Mises au tore à 14,3 bar | 267 MPa : limite élastique atteinte (462 MPa en calcul élastique) |
| Début de plastification | **8,6 bar, donc dès le service (10 bar)** |
| Déformation plastique résiduelle | jusqu'à 0,29 % dans le tore |
| Gonflement permanent du sommet | **0,7 mm** |

**Mécanisme** : le tore à faible rayon (0,1 D) raccorde brutalement la calotte à la virole. Sous pression, il fléchit fortement et la flexion s'ajoute à la membrane. Le tore plastifie et le fond ne revient pas.

## 5. Vérification analytique
| Variable | Description | Valeur |
|---|---|---|
| $p$ | pression d'épreuve | 1,43 MPa |
| $R$ | rayon moyen de la virole | 503 mm |
| $e$ | épaisseur | 6 mm |
| $L,\ r$ | rayon de calotte et rayon de tore du fond torisphérique | 1 000 mm, 100 mm |

$$\sigma_\theta=\frac{p\,R}{e} \qquad \sigma_z=\frac{p\,R}{2e} \qquad \sigma_{VM}=\sqrt{\sigma_\theta^2-\sigma_\theta\sigma_z+\sigma_z^2} \qquad M=\frac{1}{4}\left(3+\sqrt{\frac{L}{r}}\right)$$

| Zone | Analytique | COMSOL | Commentaire |
|---|---|---|---|
| Virole (von Mises) | 104 MPa | 104 MPa | écart < 1 % : modèle validé loin des fonds |
| Sommet du fond elliptique 2:1 | 120 MPa (membrane) | 181 MPa au plus | + flexion au raccord, reste à 68 % de Re |
| Tore du fond torisphérique | 184 MPa (membrane × M = 1,54) | 462 MPa (élastique) | la flexion locale domine : la formule de membrane ne suffit pas |

Script : [E03_verification_analytique.py](verification/E03_verification_analytique.py).

## 6. Solutions comparées (calculs COMSOL, épreuve 14,3 bar puis décharge)
| Solution | Début de plastification | Déformation plastique max | Gonflement permanent | Masse (demi-cuve, 1 fond) | Verdict |
|---|---|---|---|---|---|
| Origine : torisphérique, tore 0,1 D, 6 mm | 8,6 bar (< service) | 0,29 % | **0,69 mm** | 271 kg | non conforme |
| S1 : torisphérique, tore 0,154 D (Korbbogen), 6 mm | 12,9 bar | 0,03 % | 0,012 mm | 275 kg | plastifie encore à l'épreuve |
| S2 : torisphérique 0,1 D, tôle de 8 mm partout | 12,9 bar | 0,04 % | 0,016 mm | 362 kg (+91 kg) | plastifie encore, lourd |
| **S3 : fond elliptique 2:1, 6 mm** | **aucune** | **0** | **0** | **273 kg** | **retenue** |

Seul le fond elliptique reste élastique à l'épreuve, pour la même masse que l'origine (+2 kg).

## 7. Modèle optimisé et validation
![Problème à gauche, solution à droite](results/E03_probleme_solution.png)

![Épreuve puis décharge, problème à gauche, solution à droite](results/E03_epreuve.gif)
![Gonflement du fond](results/E03_gonflement.png)

| Grandeur (COMSOL, 14,3 bar) | Torisphérique | Elliptique 2:1 |
|---|---|---|
| von Mises maximal | 267 MPa (plastique) | **181 MPa (68 % de Re)** |
| Déformation plastique résiduelle | 0,29 % | **0** |
| Gonflement après décharge | 0,7 mm | **0 mm** |
| Déplacement du sommet à 14,3 bar | 2,6 mm | 1,06 mm |

## 8. Conclusion et préconisations
- **Cause** : le tore de petit rayon du fond torisphérique fléchit et plastifie dès 8,6 bar, donc avant même la pression de service.
- **Solution** : un fond elliptique 2:1 de même épaisseur reste élastique à l'épreuve, à 68 % de Re.
- **Recommandations** :
  - vérifier l'encombrement, car le fond elliptique est plus profond ;
  - ajouter une surépaisseur de corrosion ;
  - contrôler les soudures fond/virole, qui restent la zone la plus sollicitée.

La cuve complète avec piquages et berceaux est traitée dans [E03 bis](../E03b_cuve_3D).

## Annexe : refaire l'étude dans COMSOL
1. Assistant de modèle › **2D axisymétrique** › Mécanique du solide › Stationnaire.
2. Géométrie : coupe de la paroi (virole + fond).
3. Matériau acier, puis Mécanique du solide › Matériau élastique linéaire › clic droit › **Plasticité** (écrouissage isotrope).
4. Conditions aux limites comme dans le tableau du § 3.
5. Maillage › Cartographié, avec Distribution 4 éléments dans l'épaisseur.
6. Étude 1 : pression de 0 au maximum. Étude 2 : retour à 0 en repartant de la fin de l'étude 1 (Valeurs des variables non résolues › Solution).
7. Tracer von Mises (jeu de données Révolution 2D pour la vue 3D) et le déplacement du sommet du fond.
