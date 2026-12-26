# P02 : hélicoptère léger en vol, structure qui fatigue sous son rotor

## 1. Problématique industrielle
En vol, tout l'hélicoptère est **suspendu au moyeu de son rotor**. Le poids, la ressource à 2,5 g et la vibration du rotor (4 fois par tour) passent par la même chaîne : mât, paliers, boîte de transmission, bâti, barres de suspension, cadres et plancher. Le rotor anticouple pousse en bout de poutre.

**Enjeu** : une pièce de cette chaîne qui casse en fatigue, c'est la perte de l'appareil. Le bureau d'études doit trouver les pièces critiques et les renforcer sans reporter la contrainte ailleurs ni alourdir inutilement.

> **Question technique** : quelles pièces plastifient ou cassent en fatigue en vol, et quelle structure modifiée les rend sûres **dans les mêmes conditions de vol** ?


## 2. Données d'entrée et hypothèses
| Donnée | Valeur |
|---|---|
| Appareil | hélicoptère léger, masse maximale 2 250 kg (2 pilotes + 4 passagers) ; rotor principal à 4 pales, Ø 10,7 m, 410 tr/min ; rotor anticouple à 2 pales, 2 200 tr/min |
| Vol | 250 km/h, vent latéral 15 m/s, ressource 2,5 g |
| Matériaux | acier 4340 (mât, paliers, barres), aluminium 2024 (boîte, bâti, sièges), carbone (cadres, poutre), peau carbone/époxy [0/45/−45/90]s, vitres acrylique |
| Hypothèses | coques, élastique linéaire ; pression de l'air par coefficients de corps profilé (pas de calcul d'écoulement) ; amortissement de Rayleigh 2 % |

## 3. Modèle : géométrie 3D, conditions aux limites, maillage
![Modèle 3D en vol](results/P02_vol_esthetique.gif)

![Conditions aux limites](results/P02_conditions_limites.png)

| Où (sélection) | Nœud COMSOL (Coque) | Réglage |
|---|---|---|
| Moyeu du rotor | **Contrainte fixe** | l'appareil est suspendu au rotor |
| Toute la structure | **Charge de gravité** | inertie 2,5 g + vibration à 4/tour |
| Sièges, réservoir, moteur, boîte, baies | **Charge surfacique**, type *Force totale* | masses : 6 × 85 kg, 400, 150, 330, 40, 30, 15 kg |
| Peau, vitres, capotage | **Charge surfacique**, type pression | air à 250 km/h + vent latéral + souffle du rotor |
| Moyeu anticouple | **Charge surfacique**, *Force totale* | 2,6 kN ± 10 % à 4/tour |
| Pales du rotor principal | Composant séparé | centrifuge + portance + inertie, non linéaire, 12 azimuts |

![Modèle maillé](results/P02_modele_maille.png)

Maillage : environ 100 000 triangles de coque quadratiques (1,2 million de degrés de liberté), raffinés à 18 mm sur le mât et les paliers.

## 4. Résultats du modèle initial (calcul COMSOL transitoire)
![Modèle initial en vol](results/P02_vol_initial.gif)

*Rotors en rotation ; mât en rouge au raccord du moyeu.*

| Pièce critique | σ max en vol | Fatigue (Goodman) | Verdict |
|---|---|---|---|
| Mât rotor (raccord vif au moyeu) | **521 MPa** | 1,57 | zone rouge |
| Cadres (pieds des barres) | 387 MPa | **0,93** | rupture en fatigue |
| Réservoir posé sur la peau | 262 MPa | **0,82** | rupture en fatigue |
| Plateforme de boîte | 299 MPa | 1,27 | marge insuffisante |

**Fatigue** : une pièce casse après un grand nombre de cycles même sous sa limite d'élasticité. Facteur de Goodman $n = 1/(\sigma_a/\sigma_D+\sigma_m/R_m)$ : si $n < 1$, la pièce casse.

## 5. Vérification analytique (mât)
| Variable | Description | Valeur |
|---|---|---|
| $T$ | portance, $T = n\,M\,g$ | 2,5 × 2 250 × 9,81 = 55,2 kN |
| $D \times t$ | mât initial | 100 × 6 mm |
| $\sigma_{ax}$ | contrainte axiale, $T / A$ | 31 MPa |

La contrainte axiale ne fait que 6 % des 521 MPa calculés : le mât travaille surtout en **flexion**, ce que montre le calcul (raccord au moyeu en rouge).

## 6. Solutions comparées (calculs COMSOL, vol à 2,5 g)
| Essai | Modification | Résultat | Décision |
|---|---|---|---|
| S1 | mât Ø 150 × 8, congé conique, palier remonté, renforts | mât 520 → 228 MPa, mais barres 299 → 313 MPa | rejetée : contrainte déplacée |
| S2 | S1 + barres 8 mm, doubleur de poutre | pare-feu 37 → 44 MPa | rejetée |
| **S3** | S2 + réservoir suspendu au plancher, cadre de jonction cabine/poutre, plancher local | aucune pièce moins bonne qu'au départ | **retenue** |

![Taux d'utilisation pièce par pièce](results/P02_statique_taux_utilisation.png)

## 7. Solution retenue : ce qui change, puis comparaison dans les mêmes conditions
![Ce qui change](results/P02_ce_qui_change.png)

Mêmes charges, mêmes appuis, même vitesse de rotor, même vol. Problème à gauche, solution à droite, même échelle de couleurs :

![Vol simulé : initial à gauche, optimisé à droite](results/P02_vol_simulation.gif)

| Pièce | σ max initial → optimisé | Goodman initial → optimisé |
|---|---|---|
| Mât rotor | 521 → **238 MPa** | 1,57 → **2,73** |
| Cadres | 387 → **270 MPa** | 0,93 → **1,31** |
| Réservoir | 262 → **130 MPa** | 0,82 → **1,92** |
| Plateforme de boîte | 299 → **201 MPa** | 1,27 → **1,80** |
| Déplacement du bout de queue | 315 → **77 mm** | – |
| Masse (hors peau) | 633 → 795 kg (+162 kg) | – |

![Contraintes au cours du temps](results/P02_dynamique_courbes.png)

Restent à reprendre : capotage et baie avionique (légère hausse en dynamique, sécurité ≥ 3), jonctions de peau (Tsai-Hill > 1), fréquences propres et atterrissage dur.

## 8. Conclusion
- **Cause** : chaîne mât → paliers → bâti → cadres sous-dimensionnée ; mât à 521 MPa en flexion, cadres et réservoir cassent en fatigue.
- **Solution (S3)** : mât Ø 150 × 8 à congé conique, palier remonté, barres de 8 mm, goussets, réservoir suspendu au plancher. Mât −54 %, cadres et réservoir sûrs en fatigue.

## Annexe : refaire l'étude dans COMSOL, clic par clic
1. **Maillage › Importer** › `helico2_init.bdf` (Nastran) › cocher *Créer des sélections* › Construire tout. Regrouper les sélections par pièce (Définitions › *Sélection explicite*, voir `donnees/groups_init.json`).
2. **Matériaux** › *Matériau vide* pour acier, aluminium, carbone, acrylique ; peau : *Matériau multicouche* 8 plis [0/45/−45/90]s de 0,19 mm.
3. **Physique › Coque** : un nœud *Épaisseur et décalage* par pièce ; peau : *Matériau élastique linéaire multicouche* ; *Amortissement* Rayleigh (α = 2,09 s⁻¹, β = 1,06·10⁻⁴ s).
4. **Conditions aux limites** (clic droit sur Coque), comme le tableau du § 3 : *Contrainte fixe* sur le moyeu ; *Charge de gravité* ; *Charge surfacique* (Force totale) pour chaque masse ; *Charge surfacique* (pression) sur la peau.
5. **Études** : *Stationnaire* (équilibre en vol), puis *Dépendant du temps* de 0 à 0,0732 s (valeurs initiales = étude 1), solveur PARDISO hors cœur.
6. **Résultats** : *Surface* `shell.mises` avec *Déformation* × 3 ; *Maximum surfacique* par sélection sur tous les pas de temps pour les courbes.
7. **Solution** : importer `helico2_opt.bdf` et refaire les étapes 2 à 6 avec les mêmes charges.

Scripts : `scripts/` (géométrie, collisions du rotor anticouple, rendus et animations) ; données : `donnees/`.
