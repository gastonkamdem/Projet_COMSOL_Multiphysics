# E04 : une motopompe fait vibrer tout son châssis

## 1. Problématique industrielle
Une motopompe neuve de 30 kW, posée sur un châssis mécanosoudé, fait vibrer toute l'installation, et les roulements s'usent en quelques mois. La vitesse de 1 620 tr/min est imposée par le point de fonctionnement de la pompe : on ne peut pas la changer.

> **Question technique** : pourquoi ce châssis vibre-t-il autant, et comment le corriger **sans toucher à la machine ni à sa vitesse** ?

**Objectif** : placer le premier mode du châssis au moins 20 % au-dessus de la fréquence de service (27 Hz), et ramener la vibration au niveau d'une machine neuve.

## 2. Données d'entrée et hypothèses
| Donnée | Valeur |
|---|---|
| Châssis | 1 600 × 700 mm, tôle de dessus de 10 mm, 2 longerons de 160 mm (âmes de 8 mm, semelles de 10 mm), 4 pattes d'ancrage |
| Machines | moteur 30 kW 4 pôles de 210 kg, pompe pleine de 160 kg |
| Excitation | balourd de qualité G6.3 sur 45 kg de masse tournante, à 1 620 tr/min (27,0 Hz) |
| Matériau | acier |
| Amortissement | facteur de perte η = 0,02 |
| Hypothèses | coques, élastique linéaire, machines en masses ajoutées, ancrages rigides |

Paramètres COMSOL : [parametres.txt](comsol/parametres.txt).

## 3. Modèle numérique
| Ce qui change (problème / solution) | Conditions aux limites |
|---|---|
| ![Ce qui change](results/E04_ce_qui_change.png) | ![Conditions aux limites](results/E04_conditions_limites.png) |

| Où | Condition COMSOL |
|---|---|
| Emprises du moteur et de la pompe | Masse ajoutée |
| 4 pattes d'ancrage | Contrainte fixe |
| Emprise du moteur | Charge harmonique tournante (balourd) |
| Tout le châssis | Amortissement par facteur de perte |

**Maillage** : triangles de coque sur les surfaces moyennes des tôles. La géométrie, le maillage et les conditions sont identiques pour les deux cas, seules les traverses sont ajoutées.

![Maillage du châssis (12 106 éléments de coque)](results/E04_maillage.png)

## 4. Résultats du modèle initial
| Mode (COMSOL) | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| Fréquence propre (Hz) | **27,02** | 32,14 | 59,24 | 77,25 |

Le premier mode tombe **exactement sur la vitesse de service** (27,00 Hz). C'est une **résonance** : la fréquence d'excitation coïncide avec une fréquence propre, et la réponse n'est plus limitée que par l'amortissement. La vitesse vibratoire atteint 47,5 mm/s à 27 Hz, en zone « dommages » des normes de vibration des machines. C'est ce qui use les roulements.

## 5. Vérification analytique (oscillateur à 1 degré de liberté)
| Variable | Description | Valeur |
|---|---|---|
| $m_r$ | masse tournante | 45 kg |
| $G$ | qualité d'équilibrage | 6,3 mm/s |
| $\Omega$ | pulsation de service, $2\pi\,N/60$ | 169,6 rad/s |
| $\eta$ | facteur de perte | 0,02 |
| $f_1$ | premier mode (COMSOL) | 27,02 Hz (problème), 124,14 Hz (solution) |

$$F_u = m_r\,G\,\Omega \qquad r=\frac{f_N}{f_1} \qquad H=\frac{1}{\sqrt{(1-r^2)^2+\eta^2}} \qquad \frac{x_{prob}}{x_{sol}}=\frac{H_{prob}}{H_{sol}}\left(\frac{f_{1,sol}}{f_{1,prob}}\right)^2$$

| Grandeur | Problème | Solution |
|---|---|---|
| Effort de balourd $F_u$ | 48 N | 48 N |
| Rapport de fréquences $r$ | 0,999 | 0,217 |
| Amplification dynamique $H$ | 49,9 | 1,0 |
| Rapport des vibrations problème/solution | **1 003 (analytique)** | **879 (COMSOL)** |

L'oscillateur à 1 ddl explique le facteur 1 000 entre les deux châssis : × 50 par la sortie de résonance, × 21 par le gain de raideur. Script : [E04_verification_analytique.py](verification/E04_verification_analytique.py).

## 6. Solutions comparées (calculs COMSOL)
| Solution | Masse du châssis | f₁ | Verdict |
|---|---|---|---|
| Acier, châssis creux (problème) | 152 kg | 27,0 Hz | résonance |
| Fonte, châssis creux | 139 kg | 19,6 Hz | moins raide, mode plus bas |
| Aluminium, châssis creux | 52 kg | 16,0 Hz | moins raide, mode plus bas |
| **Acier + 4 traverses sous les pattes** | **207 kg** | **124,1 Hz** | **retenue** |
| Acier, plaque pleine | 1 321 kg | 217,3 Hz | efficace, mais 6,4 fois plus de matière |

![Variantes](results/E04_variantes.png)

## 7. Modèle optimisé et validation
![Problème à gauche, solution à droite](results/E04_probleme_solution.png)
![Animation](results/E04_vibration.gif)
![Réponse en fréquence](results/E04_reponse.png)

| Grandeur (COMSOL) | Problème | Solution |
|---|---|---|
| Premier mode | 27,0 Hz | **124,1 Hz (4,6 fois la vitesse de service)** |
| Vitesse vibratoire à 27 Hz | 47,5 mm/s | **0,054 mm/s** |
| Masse du châssis | 152 kg | 207 kg (+55 kg) |

## 8. Conclusion et préconisations
- **Cause** : le premier mode du châssis coïncide avec la rotation (27 Hz). Le balourd normal d'une machine neuve est amplifié 50 fois.
- **Solution** : 4 traverses sous les pattes, sur le chemin des efforts. Le mode monte à 124 Hz et la vibration est divisée par 880, pour +55 kg.
- **Recommandations** :
  - valider sur site par un essai au marteau de choc avant la mise en service ;
  - vérifier le scellement des ancrages, que le modèle suppose rigides ;
  - garder la règle : premier mode > 1,2 × la fréquence de rotation.

## Annexe : refaire l'étude dans COMSOL
1. Assistant de modèle › 3D › **Coque** › **Fréquence propre**.
2. Définitions globales › Paramètres : importer [parametres.txt](comsol/parametres.txt).
3. Géométrie : tôle, longerons, traverses (un plan de travail par tôle), puis Union.
4. Matériau acier, et épaisseurs dans les nœuds Coque › Épaisseur et décalage.
5. Coque › Masse ajoutée (emprises), Contrainte fixe (pattes), Charge sur la frontière harmonique (balourd), Amortissement › Facteur de perte.
6. Étude 1 Fréquence propre. Étude 2 **Domaine fréquentiel** de 5 à 60 Hz.
7. Tracer la déformée modale, puis la vitesse vibratoire en fonction de la fréquence (graphique 1D).
