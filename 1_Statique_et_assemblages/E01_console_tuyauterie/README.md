# E01 : console murale qui plie sous le poids d'un tuyau

## 1. Le problème
Dans une chaufferie, une conduite d'eau DN200 repose tous les 5 m sur des consoles murales en acier. Après la mise en eau, l'aile des consoles s'affaisse et ne revient plus : l'acier a plastifié.

> **Question technique** : pourquoi la console se déforme-t-elle définitivement, et comment la renforcer sans gêner le tuyau ni les chevilles ?

**Objectif** : obtenir un coefficient de sécurité d'au moins 1,5 sur la limite élastique, avec le moins de matière possible.

## 2. Données et hypothèses
| Donnée | Valeur |
|---|---|
| Tuyau DN200 plein d'eau | 75 kg/m, consoles tous les 5 m, soit **F = 3 677 N** par console |
| Bras de levier (mur → axe du tuyau) | 300 mm |
| Console | cornière soudée de 150 mm de large, aile de 12 mm, platine fixée par 4 chevilles |
| Matériau | acier de construction (bibliothèque COMSOL), limite élastique retenue Re = 235 MPa (S235) |
| Critère | σ_VM ≤ Re / 1,5 = **157 MPa** |
| Hypothèses | statique, élastique linéaire, chevilles rigides, poids du tuyau réparti sur la bande d'appui |

![Application](results/schema_application.png)

## 3. Modèle numérique
| Géométrie 3D | Maillage et conditions aux limites |
|---|---|
| ![Géométrie](results/model_3D.png) | ![Maillage](results/maillage.png) |
| Profil en L, congé, perçages, bande de charge | Tétraèdres quadratiques, raffinés dans l'angle et autour des trous |

| Où | Condition COMSOL |
|---|---|
| 4 trous de la platine (chevilles) | Contrainte fixe |
| Bande sous le tuyau | Charge sur la frontière, force totale = 3 677 N |
| Trous de l'étrier | libres |

## 4. Résultats du modèle initial
![Dessin initial](results/avant_12mm.png)

La contrainte maximale se trouve **dans l'angle entre l'aile et la platine** : 331,7 MPa, soit 41 % de plus que la limite élastique (Re = 235 MPa). Le coefficient de sécurité tombe à 0,71. L'angle plastifie donc dès la mise en eau, ce qui explique que l'aile reste affaissée. Le trou d'étrier dépasse lui aussi Re, avec 251,7 MPa.

## 5. Vérification analytique (poutre en flexion)
| Variable | Description | Valeur (initial) |
|---|---|---|
| $F$ | poids du tuyau par console | 3 677 N |
| $L$ | bras de levier entre la section critique et l'axe du tuyau | 0,288 m |
| $b$ | largeur de l'aile | 0,150 m |
| $e$ | épaisseur de l'aile | 0,012 m |

$$M_f = F\,L \qquad I = \frac{b\,e^3}{12} \qquad \sigma_{RDM} = \frac{M_f\,e/2}{I} = \frac{6\,F\,L}{b\,e^2}$$

| Cas | $M_f$ (N·m) | $\sigma_{RDM}$ (MPa) | $\sigma_{COMSOL}$ (MPa) | Écart |
|---|---|---|---|---|
| Initial (e = 12 mm) | 1 059 | 294,2 | 331,7 | 12,7 % |
| Solution 1 (e = 18 mm) | 1 037 | 128,0 | 132,3 | 3,3 % |
| Solution 2 (congé plein, e = 14 mm) | 574 | 117,1 | 121,7 | 3,9 % |

La RDM sous-estime l'angle initial de 13 %, car elle ne voit pas la concentration de contrainte du raccord. L'écart tombe à 3-4 % quand l'angle est renforcé. Script : [verification_analytique.py](verification/verification_analytique.py).

## 6. Solutions comparées (mêmes charges et appuis)
| Solution | Modification | σ angle (MPa) | σ trou (MPa) | Re/σ | Effort admissible | Verdict |
|---|---|---|---|---|---|---|
| Initial | aile 12 mm | 331,7 | 251,7 | 0,71 | 1 737 N | **non conforme** |
| S1 | tôle épaissie à 18 mm partout | 132,3 | 120,4 | 1,78 | 4 355 N | conforme |
| S2 | **congé plein** sous l'aile, tôle de 14 mm | 121,7 | 192,9 | 1,93 (angle), 1,22 (trou) | 4 480 N | **retenue** |

Les deux solutions rendent l'angle conforme. **S2 est retenue** : elle donne la meilleure marge dans l'angle avec une tôle plus mince que S1 (14 mm au lieu de 18 mm), car la matière ajoutée par le congé se trouve exactement là où le moment de flexion est maximal.

## 7. Modèle optimisé et validation
| Solution 1 : tôle épaissie | Solution 2 : congé plein (retenue) |
|---|---|
| ![S1](results/solution1_18mm.png) | ![S2](results/solution2_conge_plein.png) |

- L'angle passe de 331,7 à **121,7 MPa** (−63 %).
- L'effort admissible passe de 1 737 N à **4 480 N**, soit 1,22 fois le poids du tuyau plein, limité par le trou d'étrier.

**Point de vigilance** : une fois l'angle renforcé, c'est le trou d'étrier qui devient le point le plus chargé de S2 (192,9 MPa). Sa marge, Re/σ = 1,22, reste sous l'objectif de 1,5 : la préconisation ci-dessous la corrige.

## 8. Conclusion et préconisations
- **Cause** : l'aile de 12 mm travaille en flexion pure au ras de la platine. L'angle dépasse Re de 41 % sous le poids du tuyau plein.
- **Solution** : congé plein sous l'aile, tôle de 14 mm. La contrainte d'angle est divisée par 2,7.
- **Recommandations** :
  - ébavurer et chanfreiner le trou d'étrier, ou l'éloigner de 20 mm du mur, pour remonter sa marge au-delà de 1,5 ;
  - vérifier l'arrachement des chevilles dans le béton et la dilatation thermique du tuyau.

## Annexe : refaire l'étude dans COMSOL, clic par clic
1. Assistant de modèle › 3D › **Mécanique du solide** › Stationnaire.
2. Géométrie : profil en L dans un plan de travail, congé, Extrusion, perçages, puis partition de la bande de charge.
3. Matériaux › Acier de construction.
4. Mécanique du solide › Contrainte fixe (trous de chevilles), puis Charge sur la frontière › Force totale (bande).
5. Maillage › Tétraédrique libre, avec une Taille plus fine dans le congé et autour des trous.
6. Calculer, puis Résultats › Surface « solid.mises », échelle bornée à Re.
7. Solutions : changer l'épaisseur ou le profil du congé, cliquer sur Construire tout, puis recalculer.
