# E12 : presse hydraulique dont l'huile chauffe et perd de la pression

## 1. Le problème
Sur une presse hydraulique, l'huile dépasse 70 °C en quelques heures et le vérin ne reçoit pas toute la pression de la pompe. La ligne de pression est en tube Ø 16, avec des coudes percés à angle vif.

> **Question technique** : où passe la pression perdue, pourquoi l'huile chauffe-t-elle, et quelle ligne choisir **au même débit** ?

**Objectif** : diviser la perte de charge de la ligne et la chaleur produite, sans changer la pompe ni le débit.

## 2. Données et hypothèses
| Donnée | Valeur |
|---|---|
| Huile | ISO VG 46 à 60 °C : ρ = 860 kg/m³, μ = 0,017 Pa·s, c_p = 1 900 J/(kg·K) |
| Débit | 100 L/min |
| Ligne réelle | 5 m et 6 coudes ; réservoir de 100 L |
| Problème | tube Ø 16 mm, coudes percés à angle vif |
| Solution | tube Ø 25 mm, coudes cintrés de rayon 50 mm |
| Hypothèses | écoulement incompressible, turbulent (k-ε), isotherme dans le tronçon simulé |

## 3. Modèle numérique
| Maillages (problème / solution) | Conditions aux limites |
|---|---|
| ![Maillages](results/E12_maillages.png) | ![Conditions aux limites](results/E12_conditions_limites.png) |

| Où | Condition COMSOL |
|---|---|
| Section d'entrée | Entrée : écoulement développé au débit de la pompe |
| Section de sortie | Sortie : pression de référence |
| Paroi du tube | Paroi (non-glissement, lois de paroi) |
| Plan de coupe | Symétrie |

**Maillage** : on maille l'huile et non le tube. Le maillage est contrôlé par la physique, avec des couches limites à la paroi. Le tronçon simulé fait 0,8 m, avec un coude.

## 4. Résultats du modèle initial
![Vitesse de l'huile](results/E12_vitesse_probleme_solution.png)
![Pression le long du tronçon](results/E12_pression_ligne.png)

| Grandeur (CFD, Ø 16, coude vif) | Valeur |
|---|---|
| Vitesse moyenne | 8,3 m/s (Re = 6 700) |
| Gradient de perte en ligne droite | 61,0 kPa/m |
| Perte dans un coude vif | 0,355 bar (K = 1,20) |
| Perte extrapolée à la ligne (5 m, 6 coudes) | **5,2 bar** |
| Puissance perdue en chaleur | **861 W**, soit +19 K/h sur 100 L d'huile sans refroidisseur |

**Mécanisme** : dans le coude vif, l'huile décolle de la paroi intérieure et se plaque en jet sur la paroi extérieure. Le tourbillon dissipe l'énergie de pression en chaleur. À 8,3 m/s, bien au-dessus des 3 à 5 m/s usuels en ligne de pression, les pertes en ligne droite sont aussi élevées.

## 5. Vérification analytique (Darcy-Weisbach, Blasius)
| Variable | Description | Valeur (problème / solution) |
|---|---|---|
| $Q$ | débit | 1,67 × 10⁻³ m³/s |
| $D$ | diamètre intérieur | 16 / 25 mm |
| $U$ | vitesse moyenne, $4Q/(\pi D^2)$ | 8,29 / 3,40 m/s |
| $Re$ | nombre de Reynolds, $\rho U D/\mu$ | 6 709 / 4 294 |

$$f=\frac{0{,}316}{Re^{1/4}} \qquad \frac{\Delta p}{L}=\frac{f}{D}\,\frac{\rho U^2}{2} \qquad K=\frac{\Delta p_{coude}}{\rho U^2/2} \qquad P=\Delta p\,Q$$

| Grandeur | Blasius | CFD | Écart |
|---|---|---|---|
| Gradient en ligne droite, Ø 16 | 64,5 kPa/m | 61,0 kPa/m | −5 % |
| Gradient en ligne droite, Ø 25 | 7,7 kPa/m | 7,3 kPa/m | −5 % |
| Coefficient de coude vif / cintré | ≈ 1,1 / 0,2-0,3 (abaques usuels) | 1,20 / 0,32 | cohérent |

Script : [E12_analyse.py](scripts/E12_analyse.py).

## 6. Solutions comparées (même débit)
| Solution | Effet | Verdict |
|---|---|---|
| Refroidisseur plus gros | évacue la chaleur, mais ne rend pas la pression au vérin | non retenue seule |
| Coudes cintrés (R = 2D) en gardant Ø 16 | calcul COMSOL : perte par coude 0,090 bar (K = 0,30) au lieu de 0,355 ; mais ligne encore 3,6 bar et 597 W, car la vitesse reste de 8,3 m/s | partielle : −31 % seulement |
| **Tube Ø 25 + coudes cintrés** | calcul COMSOL : ligne 0,45 bar, 76 W | **retenue : ÷ 11** |

Le cintrage seul traite les coudes, mais les 5 m de tube droit Ø 16 perdent encore 3 bar : c'est la vitesse qu'il faut réduire.

## 7. Modèle optimisé et validation
![Démarrage](results/E12_demarrage.gif)
![Bilan](results/E12_bilan_ligne.png)

| Grandeur | Problème | Solution |
|---|---|---|
| Vitesse | 8,3 m/s | **3,4 m/s** |
| Perte par coude | 0,355 bar | **0,016 bar** |
| Perte de la ligne (5 m, 6 coudes) | 5,2 bar | **0,45 bar (÷ 11)** |
| Puissance perdue en chaleur | 861 W | **76 W** |
| Échauffement de 100 L sans refroidisseur | 19 K/h | **1,7 K/h** |
| Énergie économisée (4 000 h/an) | – | **3 140 kWh/an** |

Au démarrage (calcul temporel), la pression d'entrée culmine à 2,5 bar sur le tronçon Ø 16, contre 0,94 bar en Ø 25.

## 8. Conclusion et préconisations
- **Cause** : le tube est trop petit, ce qui fait circuler l'huile à 8,3 m/s, et les coudes sont vifs. La ligne perd 5,2 bar, transformés en 861 W de chaleur.
- **Solution** : un tube de Ø 25 avec des coudes cintrés. Au même débit, la perte de charge, et donc la chaleur produite, est divisée par 11.
- **Recommandations** :
  - dimensionner les lignes de pression à 3-5 m/s ;
  - arrondir les intersections de perçages dans les blocs foreurs ;
  - ne redimensionner le refroidisseur qu'après avoir réduit les pertes ;
  - vérifier la pression nominale du tube Ø 25.

## Annexe : refaire l'étude dans COMSOL, clic par clic
1. Assistant de modèle › 3D › **Écoulement turbulent, k-ε** › Stationnaire.
2. Géométrie : demi-tube droit, coude, puis droit.
3. Matériau : huile (masse volumique, viscosité dynamique).
4. Conditions aux limites comme dans le tableau du § 3.
5. Maillage › *Contrôlé par la physique*, avec couches limites automatiques.
6. Calculer, puis Résultats › Valeurs dérivées › Moyenne surfacique de la pression sur des plans de coupe avant et après le coude.
7. Démarrage : rampe de vitesse à l'entrée et étude **Dépendant du temps**.
