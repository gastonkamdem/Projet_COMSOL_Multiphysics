# Note de calcul : un circuit hydraulique chauffe et perd de la pression (E12)

**Logiciel :** COMSOL Multiphysics 2027, module CFD (*Computational Fluid Dynamics*, mécanique des fluides numérique : écoulement turbulent k-ε, 3D, stationnaire). Présentation de la CFD et de son intérêt : [README de la catégorie](../README.md)
**Domaine :** hydraulique industrielle, pertes de charge, échauffement de l'huile

## 1. Objet

Sur une presse hydraulique, l'huile monte à plus de 70 °C en quelques heures et la pression disponible au vérin est inférieure à la pression de la pompe. La ligne de pression a été réalisée en tube Ø16 mm intérieur avec des coudes percés à angle vif dans des blocs forés. Cette note chiffre la perte de charge par simulation CFD, la convertit en chaleur, puis vérifie une ligne redimensionnée dans les mêmes conditions.

![Vitesse de l'huile, problème et solution](results/E12_vitesse_probleme_solution.png)

**Lecture :** coupe du tube dans son plan de symétrie, même échelle de couleur et de longueur. Problème : l'huile arrive à 8,3 m/s ; dans le coude vif, elle décolle de la paroi intérieure (zone bleue : tourbillons, aucune vitesse utile) et se plaque en jet contre la paroi extérieure (rouge : 14,5 m/s). Cette agitation transforme la pression en chaleur. Solution : 3,4 m/s, le coude cintré guide l'huile sans décollement.

![Particules d'huile dans les deux coudes](results/E12_particules.gif)

**Lecture de l'animation :** des particules d'huile sont transportées par le champ de vitesse calculé, dans le plan de symétrie, au ralenti (71 ms de temps réel). Couleur = vitesse de chaque particule. Problème : les particules accélèrent jusqu'à 14,5 m/s contre la paroi extérieure ; la zone vide le long de la paroi intérieure est la zone décollée, où l'huile ne s'écoule plus ; au fond du perçage, l'huile stagne (bleu foncé). Solution : les particules suivent le coude à vitesse régulière, 3 fois plus lentement.

## 2. Données d'entrée et hypothèses

| Élément | Donnée |
|---|---|
| Fluide | Huile hydraulique ISO VG 46 à 60 °C : $`\rho`$ = 860 kg/m³, $`\mu`$ = 0,017 Pa·s, $`c_p`$ = 1 900 J/(kg·K) |
| Débit | $`Q`$ = 100 L/min |
| Problème | Tube Ø16 mm intérieur, coude percé à angle vif |
| Solution | Tube Ø25 mm intérieur, coude cintré de rayon 2 D |
| Ligne réelle | 5 m de tube et 6 coudes entre la pompe et le distributeur |
| Comportement | Écoulement turbulent stationnaire, incompressible, paroi lisse, température uniforme |
| Critère | Vitesse dans une ligne de pression : 3 à 5 m/s (règle de l'art des circuits hydrauliques) |

| Phénomène | Définition |
|---|---|
| Perte de charge | Pression perdue par frottement de l'huile sur la paroi et par l'agitation dans les singularités (coudes, raccords) |
| Nombre de Reynolds $`Re`$ | Rapport des forces d'inertie aux forces visqueuses ; au-delà d'environ 2 300 dans un tube, l'écoulement devient turbulent |
| Décollement | L'huile ne suit plus la paroi dans un changement de direction brusque : il se forme une zone morte et tourbillonnaire |
| Coefficient de perte $`K`$ | Perte de charge d'une singularité divisée par la pression dynamique $`\rho U^2/2`$ |
| Échauffement | Toute la puissance perdue en pression, $`\Delta p\,Q`$, devient de la chaleur dans l'huile |

## 3. Modèle éléments finis

![Maillage](results/E12_maillage.png)

**Lecture du maillage :** environ 184 000 éléments sur le demi-tube (problème). Des couches de prismes fines le long de la paroi décrivent la couche limite, où se crée la perte par frottement ; les tétraèdres sont plus fins dans le coude, où l'écoulement décolle.

### 3.1 Physique du problème et conditions aux limites

Interface *Écoulement turbulent, k-ε*, étude *Stationnaire*. Le tronçon simulé comprend 0,30 m de tube droit, le coude, puis 0,50 m de tube droit, pour que l'écoulement soit établi avant et après le coude.

![Conditions aux limites](results/E12_conditions_limites.png)

| Étape | Faces sélectionnées | Nœud dans l'interface COMSOL | Réglages | Sens physique |
|---|---|---|---|---|
| ① | Section d'entrée | *Écoulement turbulent > Entrée* | *Écoulement pleinement développé*, vitesse moyenne `U0` = `Q/(pi*D^2/4)` | Huile qui arrive d'une ligne déjà établie |
| ② | Section de sortie | *Écoulement turbulent > Sortie* | Pression `0`, suppression du refoulement | Référence de pression |
| ③ | Paroi du tube | *Paroi* (par défaut) | Non-glissement, fonctions de paroi | Frottement de l'huile sur le tube |
| ④ | Plan de coupe du tube | *Écoulement turbulent > Symétrie* | Aucun | Le tube est symétrique : on calcule une moitié |

**Comment on mesure la perte du coude :** *Plans de coupe* à 0,10 et 0,25 m avant le coude et à 0,30 et 0,45 m après ; la *Moyenne surfacique* de `p` donne la pente de frottement de chaque tube droit. On prolonge ces deux droites jusqu'au coude : l'écart de pression entre elles est la perte du coude.

## 4. Résultats

![Pression le long du tronçon](results/E12_pression_ligne.png)

**Lecture :** la pression baisse en ligne droite dans les tubes (frottement) et chute brutalement dans le coude vif (décollement). Sur ce seul tronçon de 0,8 m, le problème perd 0,85 bar, la solution 0,07 bar : 12 fois moins.

![Bilan de la ligne complète](results/E12_bilan_ligne.png)

**Lecture :** extrapolée à la ligne réelle (5 m, 6 coudes), la perte passe de 5,2 bar à 0,45 bar, et la puissance transformée en chaleur de 861 W à 76 W. **Prédiction :** sans refroidisseur, 861 W chauffent les 100 L du réservoir de 19 °C par heure : l'huile dépasse 70 °C en moins de 3 heures, sa viscosité chute, les fuites internes des pompes et des distributeurs augmentent et l'huile s'oxyde deux fois plus vite par tranche de 10 °C.

## 5. Justification analytique

```math
U = \frac{4\,Q}{\pi D^2}
\qquad
Re = \frac{\rho\,U\,D}{\mu}
\qquad
\lambda = \frac{0{,}316}{Re^{1/4}}
\qquad
\frac{\Delta p}{L} = \frac{\lambda}{D}\,\frac{\rho\,U^2}{2}
\qquad
P = \Delta p\,Q
```

| Nom | Expression | Problème | Solution | Description |
|---|---|---|---|---|
| $`U`$ | $`4Q/(\pi D^2)`$ | 8,3 m/s | 3,4 m/s | Vitesse moyenne |
| $`Re`$ | $`\rho U D/\mu`$ | 6 710 | 4 290 | Nombre de Reynolds : turbulent |
| $`\lambda`$ | Blasius | 0,035 | 0,039 | Coefficient de frottement d'un tube lisse |
| $`\Delta p/L`$ | Darcy-Weisbach | 64,5 kPa/m | 7,7 kPa/m | Perte linéique théorique |
| $`\Delta p/L`$ | CFD | 61,0 kPa/m | 7,3 kPa/m | Perte linéique calculée (écart 5 %) |
| $`K`$ | $`\Delta p_{coude}/(\rho U^2/2)`$ | 1,20 | 0,32 | Coude vif (tables : 1,1 à 1,3) ; coude R = 2D, frottement compris |
| $`\Delta p_{ligne}`$ | 5 m + 6 coudes | 5,2 bar | 0,45 bar | Perte de la ligne de pression |
| $`P`$ | $`\Delta p_{ligne}\,Q`$ | 861 W | 76 W | Puissance perdue en chaleur |

L'écart de 5 % entre la CFD et la loi de Blasius, et le coefficient du coude vif dans la fourchette des tables, valident le modèle. Calcul reproductible : [E12_analyse.py](scripts/E12_analyse.py)

## 6. Vérification : problème / solution

| Grandeur | Problème | Solution | Effet |
|---|---|---|---|
| Diamètre intérieur, coude | Ø16 mm, coude vif | **Ø25 mm, coude cintré R = 2D** | |
| Vitesse moyenne | 8,3 m/s (hors règle de l'art) | **3,4 m/s** (dans la plage 3 à 5 m/s) | ÷ 2,4 |
| Perte de charge de la ligne | 5,2 bar | **0,45 bar** | ÷ 11 |
| Puissance perdue en chaleur | 861 W | **76 W** | − 785 W |
| Échauffement du réservoir sans refroidisseur | 19 °C/h | **1,7 °C/h** | |
| Énergie économisée (4 000 h/an) | | **3,1 MWh/an** par circuit | |

## 7. Préconisations

* Remplacer la ligne de pression par du tube Ø30 × 2,5 (Ø25 intérieur), cintré R ≥ 2 D.
* Dans les blocs forés, chanfreiner ou arrondir les intersections de perçages, ou remplacer les équerres par des coudes à grand rayon.
* Garder les vitesses de la règle de l'art : 0,5 à 1,5 m/s à l'aspiration, 2 à 4 m/s au retour, 3 à 5 m/s en pression.
* Vérifier ensuite le refroidisseur : il n'a plus à évacuer que la chaleur des organes (pompe, distributeurs), pas celle de la tuyauterie.

## 8. Conclusion

- L'huile chauffe parce que la ligne Ø16 mm fait circuler l'huile à 8,3 m/s et que les coudes vifs la font décoller : 5,2 bar perdus et 861 W de chaleur.
- La ligne Ø25 mm à coudes cintrés, à débit égal, perd 11 fois moins (0,45 bar, 76 W).
- La CFD retrouve la loi de Blasius à 5 % près et le coefficient de coude des tables.

**Limites :** viscosité constante (l'échauffement réel la fait baisser, ce qui réduit un peu les pertes), paroi lisse, extrapolation de la ligne par superposition des pertes ; les singularités réelles (raccords, distributeur) s'ajoutent.

## 9. Fichiers

| Fichier | Contenu |
|---|---|
| `E12_probleme.mph`, `E12_solution.mph` | Modèles COMSOL (sur le PC) |
| `scripts/E12_analyse.py` | Pertes de charge, coefficient de coude, extrapolation à la ligne, graphiques |
| `scripts/E12_anim_particules.py` | Animation des particules à partir du champ de vitesse exporté de COMSOL (*Point 3D*, grille de 0,5 mm) |
