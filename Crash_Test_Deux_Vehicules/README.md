# Collision frontale de deux berlines : absorption de l'énergie par la structure avant

![Collision de deux berlines calculée dans COMSOL, de 0 à 10 ms](Animations/Crash_deux_vehicules_deformables_0-10ms_COMSOL.gif)

*Calcul COMSOL de 0 à 10 ms : les deux berlines entières (demi-modèle reconstitué par symétrie). En haut, le taux de chargement σVM/σy (1 = la pièce plastifie). En bas, la vitesse de chaque véhicule et l'écrasement des avants. [Vidéo MP4](Animations/Crash_deux_vehicules_deformables_0-10ms_COMSOL.mp4).*

## 1. Le problème
Lors d'un choc frontal, la structure avant (traverse de pare-chocs, absorbeurs, longerons) doit dissiper l'énergie cinétique par déformation plastique, avant que l'effort n'atteigne l'habitacle.

L'étude simule le choc frontal, à 100 % de recouvrement, de deux berlines de masses différentes roulant chacune à 50 km/h. Elle a trois objectifs :
- identifier les composants qui absorbent l'énergie dès le début du choc ;
- quantifier le ralentissement de chaque véhicule ;
- mesurer l'écrasement des avants.

## 2. Données et hypothèses

| Donnée | Valeur |
|---|---|
| Véhicule A | 1 500 kg, +50 km/h |
| Véhicule B | 1 700 kg, −50 km/h |
| Jeu initial entre les pare-chocs | 20 mm |
| Traverse, absorbeurs, longerons | Acier HLE HC420LA, Re = 420 MPa |
| Traverse de berceau | Acier DC04, Re = 280 MPa |
| Capot, ailes | Aluminium 6016-T4, Re = 200 MPa |
| Bouclier | Polypropylène chargé, Re = 25 MPa |
| Habitacle | Acier, paroi de 30 mm équivalente à une tôle de 1,5 mm |
| Groupe motopropulseur | 180 kg, rigide |

Le calcul se fait sans gravité ni frottement au sol : sur la durée du choc, leur effet est négligeable devant les efforts de contact.

## 3. Modèle et conditions aux limites

| Demi-modèle calculé et conditions aux limites | Maillage |
|---|---|
| ![](Images/crash_demi_modele_conditions_limites.png) | ![](Images/crash_maillage_demi_modele.png) |

- **Symétrie** : les véhicules sont symétriques par rapport à leur plan médian, donc seule une moitié est calculée. Le plan de symétrie y = 0 est en bleu. Les résultats sont reconstitués par miroir.
- **Couleurs** : en rouge, la structure avant déformable ; en gris, l'habitacle ; en noir, le groupe motopropulseur rigide.
- **Vitesses initiales** : en vert, +50 km/h pour A et −50 km/h pour B.
- **Contact** : contact général entre les structures avant et les moteurs des deux véhicules.
- **Maillage** : 80 846 éléments. Les tôles avant sont maillées en hexaèdres (40 mm), l'habitacle en tétraèdres.

## 4. Méthode de calcul

- **Interface** : *Mécanique du solide, dynamique explicite*, étude *Dynamique explicite* (schéma de Verlet, pas de temps limité par la condition CFL).
- **Comportement** : élastoplastique, critère de von Mises, écrouissage isotrope linéaire.
- **Tôles avant épaissies** : elles sont modélisées deux fois plus épaisses (k_eq = 2), avec des propriétés corrigées pour conserver la masse et la force moyenne d'écrasement. Le pas de temps est ainsi doublé.
- **Mise à l'échelle des masses** : pas de temps cible de 0,5 µs.
- **Viscosité artificielle** : elle amortit les oscillations numériques du choc.

## 5. Résultats

| t = 0 ms | t = 5 ms | t = 10 ms |
|---|---|---|
| ![](Images/crash_v2_berlines_t0ms.png) | ![](Images/crash_v2_berlines_t5ms.png) | ![](Images/crash_v2_berlines_t10ms.png) |

| Grandeur calculée | À 10 ms |
|---|---:|
| Vitesse du véhicule A | 47,4 km/h |
| Vitesse du véhicule B | 48,1 km/h |
| Rapprochement des deux caisses | 271 mm, dont 20 mm de jeu initial |

**Analyse.**
- **Absorption d'énergie** : à 10 ms, les zones plastifiées (en rouge) se concentrent sur les structures avant et les capots. Le reste des véhicules est encore peu chargé.
- **Ralentissement** : le véhicule A, plus léger, ralentit plus vite que le véhicule B.

## 6. Vérification analytique

| Grandeur | Formule | Valeur |
|---|---|---:|
| Quantité de mouvement totale | $p = m_A v_A + m_B v_B$ | −2 778 kg·m/s |
| Vitesse commune finale (choc plastique) | $V = p/(m_A+m_B)$ | −0,868 m/s |
| Énergie cinétique initiale | $E_c = \tfrac12 m_A v_A^2 + \tfrac12 m_B v_B^2$ | 308,6 kJ |
| Énergie à dissiper par les structures | $E_c - \tfrac12 (m_A+m_B) V^2$ | 307,4 kJ |

Les structures doivent dissiper 99,6 % de l'énergie cinétique initiale. À 10 ms, les véhicules roulent encore à environ 48 km/h : seule la première phase de l'absorption est calculée.

## 7. Limites et suite

- **Durée** : 10 ms, soit le contact et le début de l'écrasement. Un choc frontal complet dure environ 80 à 100 ms. Le calcul complet de 0 à 100 ms n'a pas été mené à terme : les résultats publiés s'arrêtent à 10 ms.
- **Habitacles** : dans ce calcul, ils n'avaient pas encore de loi de matériau, donc leurs couleurs ne sont pas représentatives. Le modèle publié est corrigé.
- **Contraintes avant** : ce sont celles du modèle à tôles épaissies. Le taux de chargement σVM/σy permet néanmoins de comparer toutes les pièces entre elles.

## 8. Reproduire dans COMSOL

1. *Fichier › Ouvrir* `COMSOL_Models/Crash_Test_Deux_Vehicules.mph`.
2. *Composant › Maillage › Construire tout*.
3. *Collision – dynamique explicite › Étape 1* : régler les *Temps de sortie*, puis *Calculer*.
4. *Résultats* : le groupe *Collision – taux de chargement* affiche les deux véhicules entiers (jeu de données *Miroir 3D*) ; les groupes 1D donnent la vitesse et l'écrasement.

## Fichiers

| Dossier | Contenu |
|---|---|
| `Animations/` | Animation GIF et MP4 |
| `Images/` | Demi-modèle et conditions aux limites, maillage, instants 0, 5 et 10 ms |
| `COMSOL_Models/` | Modèle COMSOL (géométrie, matériaux, physique, maillage, étude) |
