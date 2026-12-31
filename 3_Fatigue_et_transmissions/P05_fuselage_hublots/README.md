# P05 : peau de fuselage qui fissure en fatigue autour des hublots

## 1. Le problème
À chaque vol, la cabine d'un avion de ligne monocouloir est pressurisée puis dépressurisée, et le fuselage plie sous le poids de l'avion. Ces cycles répétés font naître des fissures de fatigue dans la peau, autour des hublots. L'étude localise la zone où la fissure s'amorce, estime la durée de vie et valide une modification du cadre de hublot.

> **Question technique** : où la fissure de fatigue naît-elle autour des hublots, et quelle modification du cadre de hublot permet d'atteindre 60 000 vols ?

**Objectif** : 60 000 vols sans fissure, avec les mêmes charges de pressurisation et de flexion.

## 2. Données et hypothèses
- **Structure** : peau en aluminium 2024-T3 de 1,6 mm, cadres tous les 533 mm, lisses, cadre de renfort autour de chaque hublot.
- **Vitre** : acrylique étiré de 8 mm, posée sur un joint en élastomère ; elle ne porte pas la peau.
- **Charges de vol** (voir le profil de vol ci-dessous) : pression cabine 0,59 bar, flexion et effort tranchant du fuselage en vol stabilisé.
- **Rafales** : chaque vol compte 10 petites rafales (0,1 g), 1 moyenne (0,3 g) et 0,1 forte (0,5 g).
- **Comportement** : élastique linéaire, éléments coques ; on calcule une moitié du fuselage (symétrie).
- **Fatigue** : critère de Smith-Watson-Topper avec correction de Neuber, facteur d'entaille du trou de rivet **K_f = 1,5**, facteur de dispersion **3**.

![Profil de vol](results/P05_mission.png)

## 3. Modèle numérique (géométrie, maillage, conditions aux limites)
![Modèle et conditions aux limites](results/P05_modele_conditions.png)

| Où | Dans COMSOL |
|---|---|
| Peau et vitres | **Chargement surfacique** : pression cabine |
| Vitre | coque acrylique sur un joint souple, posé sur le rebord du cadre de hublot |
| Bouts du tronçon | **Chargement sur arête** : flexion et effort tranchant du fuselage |
| Plan vertical du fuselage | **Symétrie** |
| 2 points | **Déplacement imposé** : bloque seulement les mouvements d'ensemble |

Maillage : triangles, environ 105 000 éléments, plus fins autour des hublots.

| Maillage du problème | Maillage de la solution |
|---|---|
| ![Maillage problème](results/P05_maillage_probleme.png) | ![Maillage solution](results/P05_maillage_solution.png) |

## 4. Résultats du modèle initial
![Problème et solution](results/P05_probleme_solution.png)

La **zone critique** est aux **coins du cadre de hublot**, là où l'épaisseur passe d'un coup du renfort à la peau nue : c'est le premier rang de rivets, d'où part la fissure. La contrainte y atteint 292 MPa en vol, ce qui limite la durée de vie à environ 8 500 vols, loin des 60 000 visés. La vitre, elle, reste peu chargée (17 MPa) : elle flotte sur son joint et ne reprend pas les efforts de la peau.

## 5. Vérification analytique (cylindre mince sous pression)
Loin des hublots, la peau travaille comme un cylindre mince sous pression, plus l'effort tranchant du fuselage sur le côté.

| Nom | Expression | Valeur | Description |
|---|---|---|---|
| ΔP | donnée | 0,059 MPa | Pression différentielle cabine |
| R | donnée | 1 975 mm | Rayon du fuselage |
| t | donnée | 1,6 mm | Épaisseur de peau |
| V | donnée | 180 kN | Effort tranchant du fuselage en vol |
| σ_θ | ΔP × R / t | 72,8 MPa | Contrainte circonférentielle |
| σ_x | ΔP × R / (2 t) | 36,4 MPa | Contrainte longitudinale |
| τ | V / (π R t) | 18,1 MPa | Cisaillement sur le côté du fuselage |
| σ_RDM | √(σ_θ² + σ_x² − σ_θ σ_x + 3 τ²) | **70,4 MPa** | Von Mises de la peau courante |
| σ_Sim | relevé COMSOL, peau courante | **77,6 MPa** | Entre deux hublots, loin des coins |
| ε | \|σ_Sim − σ_RDM\| / σ_RDM | 10 % | Écart simulation / théorie |
| K_t | σ_coin / σ_RDM | 4,1 | Concentration de contrainte au coin (dessin d'origine) |

L'ordre de grandeur est validé ; le relevé COMSOL est un peu plus fort car la peau fléchit légèrement entre deux lisses (effet de coussin sous pression), ce que la formule du cylindre ignore.

Calcul de durée de vie reproductible : [fatigue.py](scripts/fatigue.py).

## 6. Solutions comparées et validation en fatigue (mêmes conditions)
Chaque modification a d'abord été calculée **seule** dans COMSOL, avec les mêmes charges, puis les deux ensemble. La contrainte est le maximum de von Mises dans les deux baies centrales (loin des bouts chargés), en vol et sous flexion seule.

| Variante | Rayon des coins | Bord du cadre | σ_max en vol | σ_max sous flexion (par g) | Vols avant fissure | Verdict |
|---|---|---|---|---|---|---|
| Dessin d'origine | 20 mm | franc | 292 MPa | 163 MPa | 8 500 | **non conforme** |
| S1 : coins arrondis seuls | 80 mm | franc | 280 MPa | 104 MPa | 11 700 | non conforme |
| S2 : cadre effilé seul | 20 mm | effilé sur 40 mm | 271 MPa | 163 MPa | 15 100 | non conforme |
| **S3 : les deux** | **80 mm** | **effilé sur 40 mm** | **206 MPa** | **81 MPa** | **180 000** | **conforme** |

Chaque modification seule laisse un pic de contrainte : le grand rayon garde la marche d'épaisseur au bord du cadre, et le bord effilé garde le coin serré. Il faut les deux pour descendre sous 210 MPa. La solution ne coûte pas de masse : 83,0 kg contre 83,3 kg pour le tronçon calculé (demi-fuselage de 4 baies, vitres comprises, calcul COMSOL). Durées de vie : K_f = 1,5 et dispersion ×3, avec [fatigue.py](scripts/fatigue.py).

![Durée de vie](results/P05_duree_de_vie.png)

## 7. Préconisations
**Solution retenue** : coins de hublot de **80 mm** de rayon et cadre de renfort au **bord effilé** sur 40 mm, sans changer la peau, la vitre ni la taille du hublot.

**Fabrication** : rivets du premier rang posés serrés, trous alésés, pour garder K_f ≤ 1,5.

**Suivi en service** : inspections programmées des coins de hublots (tolérance aux dommages) et essai de fatigue en vraie grandeur.

## 8. Conclusion
- Le dessin d'origine fissure au premier rang de rivets du cadre de hublot après **environ 8 500 vols**, loin des 60 000 exigés.
- Avec des coins arrondis et un bord de cadre effilé, la contrainte maximale baisse de 30 % et la durée de vie atteint **environ 179 000 vols**.
- C'est la leçon du de Havilland Comet (1954) : un hublot se dessine avec de grands rayons et des renforts progressifs.

## Annexe : refaire l'étude dans COMSOL, clic par clic
1. Assistant de modèle › 3D › **Coque** › Stationnaire ; unité mm.
2. Paramètres et variables › Charger depuis un fichier : [parametres.txt](comsol/parametres.txt), [variables.txt](comsol/variables.txt).
3. Géométrie comme sur l'image : demi-cylindre de peau, hublots (rectangles à coins `rc`), rebord, joint et vitre, cadres et lisses.
4. Coque › Épaisseur : une par pièce ; pour la peau, la variable `dW` met la surépaisseur du cadre autour de chaque hublot.
5. Matériaux : aluminium 2024-T3, acrylique (vitre), élastomère (joint).
6. Conditions aux limites comme dans le tableau du § 3.
7. Tracé : von Mises vu de l'intérieur, vitres en transparence (Surface + sous-nœud **Transparence**).
8. Solution : `rc` = 80 mm, `wT` = 40 mm, Construire tout, recalculer.

Modèles `P05_probleme.mph` et `P05_solution.mph` (sur le PC). Figures : [scripts](scripts).
