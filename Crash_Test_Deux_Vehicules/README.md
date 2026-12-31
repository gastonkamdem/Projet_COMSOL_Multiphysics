# Collision frontale de deux voitures : où l'énergie est-elle absorbée ?

![Collision de deux berlines électriques calculée dans COMSOL, de 0 à 10 ms](Animations/Crash_deux_vehicules_deformables_0-10ms_COMSOL.gif)

*Version 2, essai de 0 à 10 ms : deux berlines électriques entières (demi-modèle + miroir). Couleurs : taux de chargement σVM/σy, où 1 = la pièce plastifie. Courbes de vitesse et d'écrasement calculées par COMSOL. Vidéo : [MP4](Animations/Crash_deux_vehicules_deformables_0-10ms_COMSOL.mp4).*

> **À lire avec cette animation.** Dans cet essai, les habitacles n'avaient pas encore de loi de matériau (élastique et plastique) : seules les 16 pièces avant en avaient une. Les couleurs des avants et les courbes sont calculées ; celles des habitacles ne sont pas fiables. Ce défaut est corrigé dans le calcul complet de 0 à 100 ms en cours.

> **Statut.** Version 1, publiée : avants déformables, habitacles rigides, 10 premières ms du choc. Une version 2 est en cours de calcul : habitacles déformables, silhouette de berline électrique, choc complet de 0 à 100 ms. Ses images de modèle et de maillage sont plus bas ; ses résultats seront ajoutés à la fin du calcul.

## 1. Le problème

Deux voitures se heurtent de face, avec 100 % de recouvrement :
- **voiture A** : 1 500 kg, roulant à +50 km/h ;
- **voiture B** : 1 700 kg, roulant à −50 km/h.

Question de bureau d'études : quelles pièces de l'avant travaillent en premier, comment chaque voiture ralentit, et de combien les avants s'écrasent.

## 2. Données

| Donnée | Valeur |
|---|---|
| Masses A / B | 1 500 kg / 1 700 kg |
| Vitesses A / B | +50 km/h / −50 km/h (13,9 m/s) |
| Jeu initial entre les pare-chocs | 20 mm |
| Traverse, absorbeurs, longerons | acier HLE HC420LA (Re = 420 MPa) |
| Traverse de berceau | acier doux DC04 (Re = 280 MPa) |
| Capot et ailes | aluminium 6016-T4 (Re = 200 MPa) |
| Bouclier | polypropylène chargé (Re = 25 MPa) |
| Moteur et boîte | 180 kg, rigide |

## 3. Modèle

| Demi-modèle calculé et conditions aux limites | Maillage |
|---|---|
| ![](Images/crash_demi_modele_conditions_limites.png) | ![](Images/crash_maillage_demi_modele.png) |

*Ces deux images montrent le modèle de la version 2 (berline électrique), en cours de calcul. La version 1 a la même structure avant, la même symétrie et les mêmes conditions aux limites, avec une caisse de berline classique.*

- **Symétrie** : les deux voitures sont symétriques par rapport à leur plan médian, donc seule une moitié est calculée. Le plan y = 0 est en bleu. Les vues 3D des résultats reconstituent les voitures entières par miroir.
- **Rouge** : avant déformable (bouclier, traverse, absorbeurs, longerons, berceau, capot, ailes).
- **Gris** : habitacle, rigide en version 1 et déformable en version 2.
- **Noir** : moteur rigide.
- **Flèches vertes** : vitesses initiales, +50 km/h pour A et −50 km/h pour B.
- **Contact** : contact général entre les avants et les moteurs des deux voitures.

## 4. Méthode de calcul

- **Interface** : *Mécanique du solide, dynamique explicite*, étude *Dynamique explicite* (intégration de Verlet, pas de temps limité par la condition CFL).
- **Tôles épaissies** : les tôles avant sont modélisées deux fois plus épaisses (k_eq = 2), avec des propriétés corrigées pour garder la même masse et la même force moyenne d'écrasement. Le pas de temps est ainsi doublé.
- **Mise à l'échelle des masses** : quelques éléments très petits reçoivent un peu de masse ajoutée, pour un pas de temps cible de 0,5 µs.
- **Viscosité artificielle** : elle amortit les oscillations numériques du choc.
- **Plasticité** : écrouissage isotrope linéaire, critère de von Mises.
- **Pas de gravité, pas de frottement au sol** : en 10 ms, leur effet est négligeable devant les efforts de choc.

## 5. Résultats de la version 1 (0 à 10 ms)

![Collision version 1, habitacles rigides](Animations/Crash_collision_0-10ms_COMSOL.gif)

*Version 1 : avants déformables, habitacles rigides (gris). Couleurs : contrainte de von Mises du modèle à tôles épaissies, de 0 à 150 MPa.*

| t = 0 ms | t = 5 ms | t = 10 ms |
|---|---|---|
| ![](Images/crash_t0ms.png) | ![](Images/crash_t5ms.png) | ![](Images/crash_t10ms.png) |

| Grandeur calculée par COMSOL | À 10 ms |
|---|---:|
| Vitesse de la voiture A | 47,4 km/h (50 au départ) |
| Vitesse de la voiture B | 48,1 km/h (50 au départ) |
| Écrasement cumulé des deux avants | 251 mm |

**Lecture.**
- **Pièces les plus chargées** : la traverse de pare-chocs et les absorbeurs (en rouge), qui travaillent en premier, comme prévu par leur rôle.
- **Ralentissement** : la voiture A, plus légère, ralentit plus vite que B.

## 5 bis. Essai de la version 2 : deux berlines électriques (0 à 10 ms)

| t = 0 ms | t = 5 ms | t = 10 ms |
|---|---|---|
| ![](Images/crash_v2_berlines_t0ms.png) | ![](Images/crash_v2_berlines_t5ms.png) | ![](Images/crash_v2_berlines_t10ms.png) |

| Grandeur calculée par COMSOL | À 10 ms |
|---|---:|
| Vitesse de la voiture A | 47,4 km/h (50 au départ) |
| Vitesse de la voiture B | 48,1 km/h (50 au départ) |
| Rapprochement des deux caisses | 271 mm, dont 20 mm de jeu initial |

**Lecture.**
- **En rouge** : les pièces avant plastifient (taux de chargement ≥ 1). C'est là que l'énergie du choc est absorbée.
- **En bleu foncé** : les zones peu chargées.
- **Limite** : les habitacles n'avaient pas encore de loi de matériau dans cet essai, donc leurs couleurs ne sont pas fiables. Ce défaut est corrigé dans le calcul de 0 à 100 ms en cours.

## 6. Vérification à la main

Données : m_A = 1 500 kg, m_B = 1 700 kg, v_A = +13,89 m/s, v_B = −13,89 m/s.

| Grandeur | Formule | Valeur |
|---|---|---:|
| Quantité de mouvement totale | $p = m_A v_A + m_B v_B$ | −2 778 kg·m/s |
| Vitesse commune finale (choc plastique) | $V = p/(m_A+m_B)$ | −0,868 m/s |
| Énergie cinétique initiale | $E_c = \tfrac12 m_A v_A^2 + \tfrac12 m_B v_B^2$ | 308,6 kJ |
| Énergie à absorber par les structures | $E_c - \tfrac12 (m_A+m_B) V^2$ | 307,4 kJ |

Presque toute l'énergie, 99,6 %, doit être absorbée par la déformation des deux avants. À 10 ms, les voitures roulent encore à environ 48 km/h : la phase calculée n'est que le début de cette absorption. La version 2 calcule le choc jusqu'à 100 ms, pour vérifier que les vitesses tendent bien vers −0,87 m/s.

## 7. Limites

- **Durée** : 10 ms seulement, soit le contact et le début de l'écrasement. Un choc frontal complet dure environ 80 à 100 ms.
- **Habitacles rigides** : en version 1, ils ne se déforment pas.
- **Contraintes** : celles de l'avant sont des contraintes du modèle à tôles épaissies. Elles servent à comparer les zones entre elles, ce ne sont pas des valeurs de tôle réelle.
- **Maillage** : grossier (40 mm sur l'avant), choisi pour la rapidité.

## 8. Reproduire dans COMSOL

1. *Fichier › Ouvrir* `COMSOL_Models/Crash_Test_Deux_Vehicules_v1_habitacles_rigides.mph`.
2. *Composant › Maillage › Construire tout*.
3. *Collision – dynamique explicite › Calculer* (environ 1 h pour 10 ms).
4. *Résultats* : créer un *Jeu de données › Miroir 3D* (plan xz) sur la solution, puis un *Groupe de graphiques 3D › Surface* `solid.mises` en MPa, avec une *Déformation* d'échelle 1.

## Fichiers

| Fichier | Contenu |
|---|---|
| `Animations/` | Animations GIF et MP4 des versions 1 et 2 (images COMSOL assemblées) |
| `Images/` | Demi-modèle et conditions aux limites, maillage, instants 0 / 5 / 10 ms des versions 1 et 2 |
| `COMSOL_Models/` | Modèle de la version 1 (maillage grossier) |
