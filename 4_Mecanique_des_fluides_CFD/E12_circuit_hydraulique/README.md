# Note de calcul : un circuit hydraulique chauffe et perd de la pression (E12)

**Logiciel :** COMSOL Multiphysics 2027, module CFD (*Computational Fluid Dynamics*, mécanique des fluides numérique : écoulement turbulent k-ε, 3D, stationnaire). Présentation de la CFD et de son intérêt : [README de la catégorie](../README.md)
**Domaine :** hydraulique industrielle, pertes de charge, échauffement de l'huile

## 1. Objet

Sur une presse hydraulique, l'huile monte à plus de 70 °C en quelques heures et la pression disponible au vérin est inférieure à la pression de la pompe. La ligne de pression a été réalisée en tube Ø16 mm intérieur avec des coudes percés à angle vif dans des blocs forés. Cette note chiffre la perte de charge par simulation CFD, la convertit en chaleur, puis vérifie une ligne redimensionnée dans les mêmes conditions.

![Vitesse de l'huile, problème et solution](results/E12_vitesse_probleme_solution.png)

**Lecture :** coupe du tube dans son plan de symétrie, même échelle de couleur et de longueur. Problème : l'huile arrive à 8,3 m/s ; dans le coude vif, elle décolle de la paroi intérieure (zone bleue : tourbillons, aucune vitesse utile) et se plaque en jet contre la paroi extérieure (rouge : 14,5 m/s). Cette agitation transforme la pression en chaleur. Solution : 3,4 m/s, le coude cintré guide l'huile sans décollement.

![Démarrage de la pompe, calcul instationnaire COMSOL](results/E12_demarrage.gif)

**Lecture de l'animation :** calcul COMSOL **instationnaire** du démarrage de la pompe (la vanne s'ouvre en 50 ms), suivi pendant 0,3 s, au ralenti. Couleur : vitesse de l'huile dans le plan de symétrie. Points noirs : particules d'huile lâchées en continu à l'entrée et transportées par l'écoulement calculé (*Suivi de particules* de COMSOL). En bas : pression à l'entrée du tronçon, le curseur suit le temps. Problème : dès 60 ms le jet rouge se plaque contre la paroi extérieure et une zone morte bleue apparaît le long de la paroi intérieure ; la pression monte à 2,5 bar pendant l'ouverture. Solution : les particules suivent le coude à vitesse régulière, la pression ne dépasse pas 0,94 bar.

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

**Ce qu'on maille en CFD :** le **fluide**, c'est-à-dire le volume d'huile à l'intérieur du tube. Le tube d'acier n'est pas maillé : on ne calcule pas ses contraintes, sa paroi intérieure sert seulement de condition aux limites (*Paroi* : l'huile y a une vitesse nulle). C'est l'inverse d'un calcul de structure, où l'on maille la pièce et non l'air qui l'entoure. On maille la moitié du tube, coupée par son plan de symétrie.

![Maillages du problème et de la solution](results/E12_maillages.png)

**Lecture :** en haut, le maillage fin du calcul stationnaire, qui donne les pertes de charge de la note. Des couches de prismes très fines le long de la paroi décrivent la couche limite, où naît le frottement, et les mailles sont resserrées dans le coude, où l'écoulement décolle. En bas, le maillage allégé (8 fois moins d'éléments, sans couches de prismes) du calcul instationnaire de démarrage. Il est assez précis pour montrer l'écoulement qui s'établit (4 à 8 % d'écart sur la perte de charge), et le calcul passe de plusieurs heures à 4 minutes.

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

### 4.1 Démarrage de la pompe (calcul instationnaire)

**Phénomène :** au démarrage, l'huile au repos doit être mise en mouvement. Pendant l'accélération, la pompe fournit en plus du frottement la pression qui accélère toute la colonne d'huile : c'est l'**effet d'inertie**, d'autant plus fort que la vitesse visée est grande.

```math
\Delta p_{acc} = \rho\,L\,\frac{dU}{dt}
```

| Nom | Description | Valeur |
|---|---|---|
| $`\rho`$ | masse volumique de l'huile | 860 kg/m³ |
| $`L`$ | longueur du tronçon simulé | 0,8 m |
| $`U`$ | vitesse moyenne visée | 8,3 m/s (problème) ; 3,4 m/s (solution) |
| $`t_r`$ | durée d'ouverture de la vanne | 50 ms |

**Ce qui change dans COMSOL par rapport au calcul stationnaire :** même modèle, mêmes conditions aux limites, avec trois réglages en plus.

| Nœud dans l'interface COMSOL | Réglage | Sens physique |
|---|---|---|
| *Définitions globales > Paramètres* | `tr = 0.05[s]`, `trans = 1` | Durée d'ouverture de la vanne |
| *Écoulement turbulent > Entrée* | Vitesse moyenne `U0*(trans*flc2hs(t/tr-0.5,0.5)+(1-trans))` | La vitesse passe de 0 à `U0` en 50 ms, sans à-coup (`trans = 0` redonne le calcul stationnaire) |
| *Étude 2 > Dépendant du temps* | Temps `range(0,0.005,0.3)`, balayage auxiliaire `trans = 1`, tolérance relative 0,01 | Calcul de 0 à 0,3 s, résultats toutes les 5 ms |
| *Maillage 2* | Taille *Plus grossière* (21 000 et 28 000 éléments) | 0,02 s demandait 29 min sur le maillage fin ; avec ce maillage, le calcul complet prend 4 min |
| *Résultats > Groupe 3D > Suivi de particules* | 9 points sur un diamètre de l'entrée, lâchés toutes les 4 ms | Particules d'huile de l'animation |

| Grandeur | Problème | Solution |
|---|---|---|
| Pic de pression à l'entrée pendant le démarrage | **2,48 bar** à 30 ms | **0,94 bar** à 25 ms |
| Pression établie (maillage allégé / maillage fin) | 0,885 / 0,848 bar | 0,078 / 0,072 bar |
| Écoulement établi après | 60 ms | 60 ms |

**Vérification :** la rampe `flc2hs` a une pente maximale égale à 1,875 fois sa pente moyenne, d'où $`\Delta p_{acc,max} = 1{,}875\,\rho\,L\,U/t_r`$ = 2,14 bar (problème) et 0,88 bar (solution). On y ajoute le frottement à mi-vitesse, soit environ 0,3 et 0,05 bar : on retrouve 2,5 et 0,93 bar, comme COMSOL.

**Lecture :** pendant l'ouverture, le problème demande 2,8 fois sa pression de service, car il faut accélérer l'huile jusqu'à 8,3 m/s. La solution, à 3,4 m/s, demande 2,6 fois moins de pression au démarrage. Après 60 ms, l'écoulement est établi et redonne le calcul stationnaire à 4 % (problème) et 8 % (solution) près, écart dû au maillage allégé : les pertes de charge de la note restent celles du maillage fin.

**Conséquences technologiques :** à chaque démarrage, les pics de pression sollicitent les raccords, les flexibles et le limiteur de pression ; une ligne à 8,3 m/s fait ouvrir le limiteur plus souvent et vieillit plus vite. Réduire la vitesse est la mesure la plus efficace, avant d'agir sur la rampe d'ouverture (distributeur proportionnel, démarrage progressif de la pompe). **Limite :** l'huile est supposée incompressible ; une fermeture brusque de vanne (coup de bélier) demande un modèle compressible (interface *Écoulement en conduites* avec onde de pression).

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
- Au démarrage, le calcul instationnaire montre un pic de 2,5 bar pour le problème contre 0,94 bar pour la solution.
- La CFD retrouve la loi de Blasius à 5 % près et le coefficient de coude des tables.

**Limites :** viscosité constante (l'échauffement réel la fait baisser, ce qui réduit un peu les pertes), paroi lisse, extrapolation de la ligne par superposition des pertes ; les singularités réelles (raccords, distributeur) s'ajoutent.

## 9. Fichiers

| Fichier | Contenu |
|---|---|
| `E12_probleme.mph`, `E12_solution.mph` | Modèles COMSOL (sur le PC) |
| `scripts/E12_analyse.py` | Pertes de charge, coefficient de coude, extrapolation à la ligne, graphiques |
| `scripts/E12_anim_demarrage.py` | Assemblage de l'animation de démarrage à partir des images COMSOL (*Export > Animation*, séquence d'images) et de la pression d'entrée |
| `results/E12_demarrage.csv` | Pression d'entrée et vitesse moyenne en fonction du temps, problème et solution |
