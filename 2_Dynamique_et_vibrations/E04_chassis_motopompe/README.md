# E04 : châssis de motopompe qui vibre en service

## 1. Le problème
Une motopompe neuve de 30 kW est posée sur un châssis mécanosoudé. Le bureau d'études a renforcé le châssis par **deux traverses, placées sous la pompe**. À la mise en service, le châssis vibre et les roulements du moteur s'usent vite. La vitesse de 1 620 tr/min est imposée par le point de fonctionnement de la pompe : on ne peut pas la changer.

**Enjeu** : une vibration en zone C de la norme ISO 10816-3 interdit le fonctionnement continu ; les roulements, l'accouplement et la garniture de la pompe s'usent prématurément.

> **Question technique** : les traverses sont-elles au bon endroit, et comment ramener la vibration au niveau d'une machine neuve **sans toucher à la machine, à sa vitesse ni à la masse du châssis** ?

**Objectif** : premier mode du châssis au moins 20 % au-dessus de la fréquence de service (27 Hz), et vibration en zone A.

## 2. Données et hypothèses
| Donnée | Valeur |
|---|---|
| Châssis | 1 600 × 700 mm, tôle de dessus de 10 mm, 2 longerons de 160 mm (âmes 8 mm, semelles 10 mm), 4 pattes d'ancrage |
| Traverses | 2 tôles de 10 mm, hauteur 160 mm (masse du châssis : 169 kg) |
| Machines | moteur 30 kW 4 pôles de 210 kg ; pompe de 160 kg |
| Excitation | balourd du moteur, qualité G6.3 sur 45 kg de masse tournante, à 1 620 tr/min (27,0 Hz) |
| Hypothèses | coques, acier élastique linéaire, machines en masses ajoutées, ancrages rigides, facteur de perte η = 0,02 |

Paramètres COMSOL : [parametres.txt](comsol/parametres.txt).

## 3. Modèle : géométrie, conditions aux limites, maillage
![Géométrie et ce qui distingue les deux châssis](results/E04_ce_qui_change.png)

![Conditions aux limites](results/E04_conditions_limites.png)

| Où (sélection) | Nœud COMSOL (Coque) | Réglage |
|---|---|---|
| Emprises du moteur et de la pompe | **Masse ajoutée** | 210 kg et 160 kg, répartis sur l'emprise |
| Emprise du moteur | **Charge sur la frontière**, case *Charge harmonique* | effort tournant du balourd |
| 4 pattes d'ancrage | **Contrainte fixe** | scellement au sol |
| Tout le châssis | **Amortissement** › facteur de perte | 0,02 |

![Maillage](results/E04_maillage.png)

Maillage : triangles de coque sur la surface moyenne des tôles, même réglage pour le problème et la solution.

## 4. Résultats du modèle initial (traverses côté pompe)
![Modèle initial en service](results/E04_vibration_initial.gif)

![Modèle initial à 27 Hz](results/E04_resultat_initial.png)

| Grandeur (COMSOL) | Valeur |
|---|---|
| Premier mode | **30,3 Hz : 12 % au-dessus du service** (objectif 20 %) |
| Vitesse vibratoire à 27 Hz | **4,1 mm/s : zone C**, service limité |

**Résonance** : quand la fréquence de rotation approche une fréquence propre, la vibration est amplifiée. Ici le premier mode est la tôle sous le moteur, que rien ne tient : le balourd du moteur l'excite directement, et la vitesse de service est à 12 % seulement de ce mode.

## 5. Vérification analytique (oscillateur à 1 degré de liberté)
| Variable | Description | Valeur |
|---|---|---|
| $m_r$ | masse tournante | 45 kg |
| $G$ | qualité d'équilibrage | 6,3 mm/s |
| $\Omega$ | pulsation de service, $2\pi N/60$ | 169,6 rad/s |
| $\eta$ | facteur de perte | 0,02 |
| $f_1$ | premier mode (COMSOL) | 30,3 Hz (problème) ; 35,1 Hz (solution) |

$$F_u = m_r\,G\,\Omega \qquad r=\frac{f_N}{f_1} \qquad H=\frac{1}{\sqrt{(1-r^2)^2+\eta^2}}$$

| Grandeur | Problème | Solution |
|---|---|---|
| Effort de balourd $F_u$ | 48 N | 48 N |
| $r$ | 0,890 | 0,770 |
| Amplification $H$ | 4,8 | 2,5 |
| Rapport problème / solution | 1 ddl : **2,6** | COMSOL : **17** |

L'oscillateur à 1 ddl n'explique qu'un facteur 2,6. Le reste vient de la **forme des modes** : dans la solution, le premier mode passe sous la pompe, loin du balourd du moteur, qui ne l'excite presque plus. Seul le calcul de la structure complète le montre. Script : [E04_verification_analytique.py](verification/E04_verification_analytique.py).

![Premiers modes](results/E04_modes.png)

## 6. Solutions comparées (calculs COMSOL, même vitesse)
| Solution | Masse du châssis | Premier mode | Vibration à 27 Hz | Verdict |
|---|---|---|---|---|
| Problème : 2 traverses sous la pompe | 169 kg | 30,3 Hz (+12 %) | 4,1 mm/s (zone C) | non conforme |
| **S1 : les 2 mêmes traverses sous le moteur** | **169 kg** | **35,1 Hz (+30 %)** | **0,24 mm/s (zone A)** | **retenue : même masse** |
| S2 : S1 + raidisseur longitudinal central | 189 kg (+20 kg) | 99,2 Hz | 0,06 mm/s | plus sûr, mais 20 kg de plus |
| S3 : 4 traverses + raidisseur central | 207 kg (+38 kg) | 124,1 Hz | 0,05 mm/s | surdimensionné |

S1 atteint l'objectif sans ajouter un gramme : il suffit de mettre les traverses sous la source de vibration.

## 7. Solution retenue : ce qui change, puis comparaison
Seule la position des deux traverses change (figure du § 3) : même tôle, mêmes longerons, mêmes ancrages, même machine, même vitesse.

![Problème à gauche, solution à droite](results/E04_vibration.gif)

![Comparaison à 27 Hz](results/E04_probleme_solution.png)

![Réponse en fréquence](results/E04_reponse.png)

| Grandeur (COMSOL) | Problème | Solution |
|---|---|---|
| Premier mode | 30,3 Hz | **35,1 Hz** |
| Vitesse vibratoire à 27 Hz | 4,1 mm/s (zone C) | **0,24 mm/s (zone A)** |
| Masse du châssis | 169 kg | **169 kg** |

## 8. Conclusion et préconisations
- **Cause** : les traverses sont sous la pompe alors que la source (le balourd) est le moteur ; la tôle libre sous le moteur a un mode à 30 Hz, à 12 % du service.
- **Solution** : déplacer les deux traverses sous les pattes du moteur. Vibration divisée par 17, premier mode à +30 %, masse inchangée.
- **Préconisations** :
  - renforcer d'abord sous la source d'excitation, ici le moteur ;
  - vérifier sur site les fréquences propres par un essai au marteau de choc ;
  - contrôler le scellement des ancrages, supposés rigides dans le calcul ;
  - si la pompe présente aussi un balourd notable, ajouter le raidisseur central (S2).

## Annexe : refaire l'étude dans COMSOL, clic par clic
1. Assistant de modèle › 3D › **Mécanique des structures › Coque** › étude **Fréquence propre** › Terminer.
2. Définitions globales › **Paramètres** › Charger depuis un fichier : [parametres.txt](comsol/parametres.txt).
3. Géométrie : un **Plan de travail** par tôle (dessus, âmes, semelles, traverses aux abscisses `xr1`, `xr2`), puis **Former l'union**.
4. Matériaux › Acier ; Coque › **Épaisseur et décalage** : 10 mm pour la tôle et les traverses, 8 mm pour les âmes.
5. Clic droit sur Coque : **Masse ajoutée** (emprises moteur et pompe) ; **Contrainte fixe** (pattes) ; **Charge sur la frontière** sur l'emprise du moteur, cocher *Charge harmonique* ; Matériau élastique › **Amortissement** › Facteur de perte 0,02.
6. Étude 1 : Fréquence propre (6 modes). Ajouter une étude › **Domaine fréquentiel** de 5 à 60 Hz par pas de 0,5 Hz.
7. Résultats : Surface `2*pi*freq*shell.disp/sqrt(2)` (vitesse efficace), échelle 0 à 4,5 mm/s ; **Graphique global** du maximum en fonction de la fréquence.
8. Solution : mettre `xr1`, `xr2` sous les pattes du moteur › Construire tout › Calculer.

Figures : [E04_figures_v2.py](scripts/E04_figures_v2.py).
