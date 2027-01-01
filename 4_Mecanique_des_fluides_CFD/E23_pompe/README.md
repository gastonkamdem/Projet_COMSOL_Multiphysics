# E23 : pompe qui fait un bruit de graviers

## 1. Le problème
Une pompe centrifuge aspire de l'eau chaude à 80 °C dans un bac ouvert placé 3 m plus bas, à 30 m³/h. Elle fait un **bruit de graviers**, vibre, et sa roue se creuse de petits cratères après quelques mois.

C'est le signe de la **cavitation** : à l'entrée de la roue (l'« œil »), la pression descend près de la pression de vapeur de l'eau. Des bulles de vapeur se forment, puis implosent contre les aubes. À 80 °C, l'eau bout déjà à 47,4 kPa : il reste peu de marge.

> **Question technique** : quelle pression reste-t-il à l'œil de la roue avec l'aspiration actuelle, et comment redessiner la tuyauterie d'aspiration, avec la même pompe, le même débit et le même bac ?

**Critère** : le **NPSH disponible** (hauteur de pression au-dessus de la vapeur à l'entrée de la pompe) doit dépasser le **NPSH requis** par la pompe. Celui-ci vaut ici 2,5 m à 30 m³/h ; c'est une hypothèse d'étude, l'ordre de grandeur d'une petite pompe centrifuge standard.

## 2. Données et hypothèses
| Nom | Description | Valeur |
|---|---|---|
| $Q_v$ | Débit de la pompe | 30 m³/h |
| Eau à 80 °C | $\rho$ = 972 kg/m³, $\mu$ = 3,55·10⁻⁴ Pa·s, pression de vapeur $p_v$ = 47,4 kPa | — |
| Bac | Ouvert (101,3 kPa), entrée du tuyau 0,5 m sous la surface | — |
| Dénivelé | Entrée du tuyau 3,15 m sous l'axe de la pompe | — |
| Œil de la roue | Diamètre 50 mm (identique dans les deux cas) | 4,24 m/s |
| Problème | Aspiration DN65, coude vif (à onglet) à 1,9 D de la pompe, réduction courte | — |
| Solution | Aspiration DN100, coude à grand rayon ($R$ = 1,5 D), 3 D de ligne droite, cône de réduction de 150 mm | — |
| Écoulement | Turbulent (Re ≈ 300 000 à 450 000), k-ε, stationnaire ; pression absolue $p_{abs} = p_{in} + (p - \bar p_{in}) - \rho g\,(z - z_{in})$ | — |

## 3. Modèle éléments finis
| Où | Nœud COMSOL | Ce qu'il représente |
|---|---|---|
| Bas du tuyau (z = −3 m) | **Entrée**, vitesse $Q_v/(\pi D^2/4)$ | L'eau aspirée dans le bac |
| Œil de la roue | **Sortie**, pression 0 (relative) | L'entrée de la pompe |
| Parois | Paroi, lois de paroi | Tuyauterie |
| Tout le volume | **Variables** `pabs` et `npsh` | Pression absolue (avec le poids de la colonne d'eau) et NPSH disponible |

Maillage tétraédrique avec couches limites : 41 800 éléments pour le problème, 24 000 pour la solution.

## 4. Résultats du problème, puis comparaison avec la solution
La solution ne touche qu'à la tuyauterie d'aspiration : diamètre DN100 au lieu de DN65, coude à grand rayon, ligne droite et cône de réduction progressif devant la pompe. La pompe, le débit, le bac et la hauteur d'aspiration restent les mêmes.

![Pression absolue, problème et solution](results/E23_plan_probleme_solution.png)

![Aspiration, problème et solution](animations/E23_aspiration_probleme_solution.gif)

*Pression absolue sur la paroi (55 – 80 kPa), calcul COMSOL. Seule la rotation de la caméra est une animation (cinématique).*

**Lecture** :
- **Problème** : l'eau monte en perdant la pression de la colonne (environ 30 kPa sur 3 m), puis en perd encore en passant le coude vif. On voit une zone bleue le long de l'intérieur du coude, où l'écoulement décolle. Elle en perd enfin en accélérant dans la réduction courte. À l'œil, il ne reste que **59,8 kPa**, à 12 kPa seulement de la vapeur.
- **Solution** : à 1,06 m/s au lieu de 2,51 m/s, le tuyau et le coude ne perdent presque rien. La pression reste au rouge jusqu'au cône, et il reste **66,0 kPa** à l'œil.

| Grandeur (calcul COMSOL) | Problème (DN65, coude vif) | Solution (DN100, grand rayon) |
|---|---|---|
| Pertes et accélération, entrée du tuyau → œil | 11,7 kPa | 9,3 kPa |
| Pression absolue moyenne à l'œil | 59,8 kPa | **66,0 kPa** |
| Pression absolue minimale dans l'aspiration | 58,3 kPa | 64,9 kPa |
| **NPSH disponible** à l'œil | **2,22 m** < 2,5 m requis | **2,87 m** > 2,5 m requis |
| Non-uniformité de vitesse à l'œil $u_{max}/\bar u$ | 1,17 | 1,04 |

Avec l'aspiration d'origine, le NPSH disponible est **inférieur** au NPSH requis : la pompe cavite, d'où le bruit de graviers. Avec la nouvelle aspiration, il le dépasse de 0,37 m. En plus, l'eau arrive à l'œil avec une vitesse presque uniforme (1,04 au lieu de 1,17), ce qui évite que certaines aubes soient plus chargées que d'autres.

## 5. Vérification analytique
Variables : $v$ est la vitesse dans le tuyau de diamètre $D$ ; $f$ le coefficient de frottement (formule de Haaland, tube lisse) ; $L$ la longueur du tuyau ; $K$ le coefficient de perte du coude (1,1 pour un coude à onglet, 0,17 pour un coude à $R$ = 1,5 D) ; $v_0$ = 4,24 m/s la vitesse à l'œil ; $\Delta z$ = 3,15 m le dénivelé.

$$p_{oeil} = p_{in} - \rho g\,\Delta z - \left(f\frac{L}{D} + K\right)\frac{\rho v^2}{2} - \frac{\rho}{2}\left(v_0^2 - v^2\right), \qquad NPSH_d = \frac{p_{oeil} - p_v}{\rho g} + \frac{v_0^2}{2g}$$

| Grandeur | Problème : analytique / COMSOL | Solution : analytique / COMSOL |
|---|---|---|
| Pertes et accélération | 11,1 / 11,7 kPa | 8,6 / 9,3 kPa |
| NPSH disponible | 2,27 / 2,22 m | 2,94 / 2,87 m |

Le calcul à la main retrouve les résultats de COMSOL à 0,7 kPa près. La petite différence vient des pertes dans la réduction, que le calcul à la main ne compte pas.

Calcul reproductible : [verification_analytique.py](verification/verification_analytique.py)

## 6. Préconisations
- **Tuyauterie d'aspiration** : un diamètre plus grand que l'orifice de la pompe (DN100 pour un orifice de 50 mm), avec une réduction conique progressive, de préférence excentrée (dessus plat) pour ne pas piéger d'air. Prévoir au moins 3 à 5 D de ligne droite avant la pompe, et aucun coude vif.
- **Marge** : 0,37 m de marge reste faible pour de l'eau à 80 °C. Si possible, remonter le niveau du bac ou abaisser la pompe : chaque mètre gagné ajoute 1 m de NPSH disponible.
- **Suite de l'étude** : vérifier le NPSH requis réel sur la courbe du constructeur ; simuler la roue en rotation pour voir où la vapeur apparaît sur les aubes, avec le modèle de cavitation de COMSOL.

## 7. Conclusion
- **Cause** : avec l'aspiration DN65 et son coude vif, il ne reste que 2,22 m de NPSH à l'œil de la roue, moins que les 2,5 m requis : la pompe cavite.
- **Solution** : aspiration DN100, coude à grand rayon et réduction progressive. Le NPSH disponible monte à 2,87 m et l'eau arrive plus uniformément, avec la même pompe et le même débit.
- **Vérification** : Bernoulli avec pertes de charge retrouve les pertes et le NPSH de COMSOL à 0,7 kPa près.

## Annexe : refaire l'étude dans COMSOL, clic par clic
1. **Assistant de modèle** › 3D › Écoulement de fluide › Écoulement monophasique › **Turbulent, k-ε** › *Stationnaire avec initialisation de la distance à la paroi*. Unité de longueur : mm.
2. **Définitions globales › Paramètres** › *Charger depuis un fichier* : [parametres.txt](comsol/parametres.txt).
3. **Géométrie** :
   - problème : **Cylindre** vertical r = 32,5 mm de z = −3000 à 182,5 mm, **Cylindre** horizontal (coude à onglet), **Cône** de 32,5 à 25 mm sur 60 mm, **Cylindre** r = 25 (œil), puis **Union** ;
   - solution : **Cylindre** vertical r = 50, **Tore** (rayon majeur 150, rayon mineur 50, angle 90°, axe y, rotation 90°), **Cylindre** horizontal de 300 mm, **Cône** de 50 à 25 mm sur 150 mm, **Cylindre** r = 25, puis **Union**.
4. **Matériaux** › *Matériau vierge* : masse volumique `rhow`, viscosité 3,55·10⁻⁴ Pa·s.
5. **Écoulement turbulent** :
   - **Entrée** en bas, vitesse normale `Qv/(pi*(Din/2)^2)` ;
   - **Sortie** sur l'œil, pression 0.
6. **Définitions** :
   - **Moyenne** `aveI` sur l'entrée et `aveO` sur la sortie ;
   - **Variables** : `pabs = pin+p-aveI(p)-rhow*g_const*(z+3000[mm])` et `npsh = (pabs-pv)/(rhow*g_const)+(Qv/(pi*(25[mm])^2))^2/(2*g_const)`.
7. **Maillage** : *Contrôlé par la physique*, *Extra grossier*.
8. **Étude › Calculer** (3 à 5 min).
9. **Résultats** :
   - *Coupe* zx de `pabs` en kPa ;
   - *Surface* de `pabs` sur les parois ;
   - *Évaluation globale* de `aveO(npsh)` et `aveO(pabs)`.
10. **Solution** : construire la géométrie DN100 et mettre `Din` = 100 mm.

Modèles COMSOL : conservés sur le poste de travail. Toutes les images et l'animation sont des exports COMSOL ; seuls les titres et les étiquettes ont été ajoutés.
