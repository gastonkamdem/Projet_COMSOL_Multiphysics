# P02 : hélicoptère léger en vol, tenue de la chaîne rotor → cellule

**Question centrale** : comment identifier les faiblesses structurelles de l'hélicoptère, prédire leur évolution sous les sollicitations de vol et concevoir une architecture qui offre de meilleures marges de tenue mécanique et de fatigue ?

Démarche suivie : **paramétrer → concevoir → modéliser → mailler → définir la physique → calculer → diagnostiquer → vérifier → optimiser → valider → prédire**.

> **Statut des résultats.** *Calculé* : valeurs issues des calculs COMSOL (statique et transitoire, modèles initial et optimisé). *Hypothèse* : charges aérodynamiques, admissibles des matériaux, masses. *Extrapolé* : partie X, signalé à chaque fois. *Non obtenu* : fréquences propres et atterrissage dur.

---

## Partie I – Définition du problème et paramètres de conception

### I.1 Système et objectifs
En vol, l'hélicoptère est **suspendu au moyeu de son rotor principal**. Le poids, la ressource et la vibration du rotor (4 fois par tour pour 4 pales) passent par une seule chaîne : mât → paliers → carter de boîte → bâti → barres de suspension → cadres et plancher. Le rotor anticouple charge le bout de la poutre de queue. L'étude doit trouver les pièces qui plastifient ou cassent en fatigue, puis proposer une structure plus sûre **dans les mêmes conditions de vol**.

### I.2 Paramètres de dimensionnement
| Paramètre | Symbole | Valeur | Source |
|---|---|---|---|
| Masse maximale | $M$ | 2 250 kg | hypothèse (hélicoptère léger) |
| Occupants (2 pilotes + 4 passagers) | $m_{pax}$ | 6 × 85 kg | hypothèse |
| Carburant, moteur, boîte de transmission | – | 400 kg, 150 kg, 330 kg | hypothèses |
| Avionique, batterie, hydraulique | – | 40 kg, 30 kg, 15 kg | hypothèses |
| Rotor principal | – | 4 pales, rayon 5,35 m (Ø 10,7 m), corde 0,30 m, 410 tr/min | hypothèse |
| Rotor anticouple | – | 2 pales, 2 200 tr/min, poussée 2,6 kN | hypothèse |
| Vitesse de vol, vent latéral | $V_c,\ V_w$ | 69 m/s (250 km/h), 15 m/s | cas de calcul |
| Souffle du rotor sur le toit et la poutre | $DL$ | 190 Pa | hypothèse |
| Facteur de charge (ressource) | $n$ | 2,5 | cas de calcul |
| Vibration du rotor à 4 fois par tour | – | 0,3 g vertical, 0,15 g latéral, 0,10 g longitudinal | hypothèse |
| Fréquence d'excitation 4/tour | $f_{4\Omega}$ | 4 × 410/60 = 27,3 Hz | calcul |

**Rôle des paramètres** : $n$ et les masses fixent la charge statique ; la vibration à 4 fois par tour fixe l'amplitude de contrainte, donc la fatigue ; la vitesse de vol fixe la pression de l'air sur la peau.

### I.3 Matériaux et admissibles (hypothèses)
| Pièces | Matériau | Re (MPa) | Rm (MPa) | Limite de fatigue (MPa) |
|---|---|---|---|---|
| Mât, paliers, barres, arbres, goussets | Acier 4340 | 860 | 1 000 | 260 |
| Carter de boîte, bâti, sièges, patins, réservoir | Aluminium 2024 | 325 | 470 | 100 |
| Cadres, plateforme, poutre, dérive, capotage | Carbone (stratifié équivalent) | 400 | 600 | 160 |
| Cloison pare-feu | Titane | – | – | – |
| Peau, portes, encadrements | Carbone/époxy pli par pli [0/45/−45/90]s | Tsai-Hill : X 1 500, Y 50, S 70 MPa | | |
| Vitres | Acrylique étiré | 70 | 75 | 20 |

---

## Partie II – Architecture géométrique de l'assemblage
![Figure 1 – Modèle 3D](results/P02_vol_esthetique.gif)

*Figure 1 – Modèle 3D en vol (modèle initial, rendu illustratif) : rotor principal à 4 pales, rotor anticouple à 2 pales sur la dérive, train à patins.*

| Ensemble | Pièces représentées | Dimension clé (modèle initial) |
|---|---|---|
| Rotor principal | moyeu, 4 pales (composant séparé) | moyeu Ø 520 mm |
| Mât et paliers | mât tubulaire, palier supérieur, palier inférieur dans le carter | mât Ø 100 × 6 mm ; palier supérieur à z = 2,12 m |
| Transmission | carter de boîte, bâti (2 longrines), 4 barres de suspension, moteur | barres de 4 mm |
| Cellule | peau composite, cadres, cloisons, plancher sandwich, raidisseurs, plateforme de boîte | peau 1,5 mm ; cadres 3 mm ; plancher 12 mm |
| Aménagement | 2 sièges pilotes, 4 sièges passagers, réservoir, baies avionique et électrique | – |
| Queue | poutre, arbre de queue sur paliers, renvoi d'angle à 90°, dérive, stabilisateur, rotor anticouple | poutre 3 mm |
| Train | patins tubulaires | 3 mm |

**Cheminement des efforts** : portance du rotor → moyeu → mât (flexion) → paliers → carter → barres de suspension → pieds de barres sur les cadres → plancher et peau. Le réservoir posé sur la peau du ventre charge directement la peau.

**Simplifications** : géométrie construite avec gmsh ([script de géométrie](scripts/build2.py)) ; toutes les pièces en coques (surfaces moyennes) ; pas de rivets ni de boulons (liaisons continues) ; pales du rotor principal calculées à part et superposées pour l'affichage.

---

## Partie III – Discrétisation par éléments finis
![Figure 2 – Maillage](results/P02_modele_maille.png)

*Figure 2 – Maillages initial (97 863 éléments) et optimisé (100 114 éléments).*

| Grandeur | Valeur |
|---|---|
| Type d'éléments | coques triangulaires quadratiques |
| Degrés de liberté | 1,21 million |
| Raffinement | 18 mm sur le mât, les paliers et le moyeu (zones les plus chargées) |
| Difficulté | jonctions en T entre coques (pieds de barres, capotage/poutre) : contrainte surestimée localement |

Une étude de convergence n'a pas été faite (limite mémoire de 8 Go) : les valeurs aux jonctions en T sont des ordres de grandeur.

---

## Partie IV – Définition des conditions aux limites
![Figure 3 – Conditions aux limites](results/P02_conditions_limites.png)

*Figure 3 – Conditions aux limites appliquées sur le modèle (peau en transparence).*

| Zone | Nœud COMSOL (Coque) | Valeur | Repère | Justification | Statut |
|---|---|---|---|---|---|
| Moyeu du rotor | Contrainte fixe | – | – | appareil suspendu au rotor | modélisation |
| Toute la structure | Charge de gravité | (−0,1 cos 4ψ ; 0,15 sin 4ψ ; −(2,5 + 0,3 sin 4ψ)) g | global | inertie en ressource + vibration du rotor | hypothèse |
| Sièges, réservoir, moteur, boîte, baies | Charge surfacique, Force totale | masses du § I.2 × accélération | global | masses non modélisées en volume | hypothèse |
| Peau, vitres, capotage, poutre | Charge surfacique (pression) | vol à 250 km/h + vent latéral + souffle | normale locale | air sur la coque | estimé |
| Moyeu anticouple | Charge surfacique, Force totale | 2,6 kN ± 10 % à 4 fois par tour | global | poussée anticouple | hypothèse |
| Pales du rotor principal | composant séparé | centrifuge + portance + inertie, non linéaire, 12 azimuts | tournant | efforts réels de pale | calculé |
| Toute la structure | Amortissement de Rayleigh | α = 2,09 s⁻¹, β = 1,06·10⁻⁴ s (2 %) | – | dissipation structurale | hypothèse |
| Instant initial | Valeurs initiales | équilibre statique en vol (étude 1) | – | départ sans choc numérique | modélisation |

---

## Partie V – Stratégie de calcul
| Étude | Pourquoi | Réglages |
|---|---|---|
| Stationnaire (vol à 2,5 g) | contrainte moyenne, tri des solutions | solveur direct PARDISO hors cœur |
| Temporelle | amplitude de contrainte due au rotor, donc la fatigue | α-généralisée, pas de 3,05 ms sur 73,2 ms (2 périodes de l'excitation 4/tour) |
| Pales (composant séparé) | efforts réels transmis au moyeu | stationnaire non linéaire, 12 azimuts |
| Fatigue | tenue sur un grand nombre de vols | Goodman : $n_G = 1/(\sigma_a/\sigma_D + \sigma_m/R_m)$, avec $\sigma_a$ et $\sigma_m$ calculés |
| Composite | rupture de la peau | indice de Tsai-Hill pli par pli |
| Modale | risque de résonance avec 27,3 Hz | **non obtenue** : modèle de 1,2 million de degrés de liberté, trop lourd pour la mémoire du poste de calcul |

---

## Partie VI – Résultats et diagnostic du modèle initial
![Figure 4 – Modèle initial en vol](results/P02_vol_initial.gif)

*Figure 4 – Contrainte de von Mises en vol, modèle initial (calcul COMSOL transitoire, rotors en rotation, déformée × 3).*

| Pièce | σ max en vol (MPa) | Re/σ | Goodman $n_G$ | Verdict |
|---|---|---|---|---|
| Cadres (pieds des barres) | 387 | 1,03 | **0,93** | rupture en fatigue |
| Réservoir posé sur la peau | 262 | 1,24 | **0,82** | rupture en fatigue |
| Cloison arrière | 330 | 1,21 | 1,21 | marge insuffisante |
| Plateforme de boîte | 299 | 1,34 | 1,27 | marge insuffisante |
| Mât rotor | **521** | 1,65 | 1,57 | pièce la plus chargée |
| Sièges pilotes | 221 | 1,47 | 1,41 | marge insuffisante |
| Barres de suspension | 349 | 2,46 | 1,82 | tient |

Source : [dynamique_I_O.csv](donnees/dynamique_I_O.csv) (41 pièces).

1. **Mât** – *grandeur* : von Mises 521 MPa au raccord avec le moyeu. *Phénomène* : flexion due à la portance et à l'inertie, concentrée au raccord vif. *Conséquence* : marge de 1,65 seulement sur une pièce dont la rupture est catastrophique.
2. **Cadres** – *grandeur* : 387 MPa, $n_G$ = 0,93. *Phénomène* : les barres concentrent l'effort de la boîte sur un petit pied de cadre ; la vibration 4/tour fait varier cet effort à chaque passage de pale. *Conséquence* : fissure de fatigue du cadre avant la fin de vie.
3. **Réservoir** – *grandeur* : 262 MPa, $n_G$ = 0,82. *Phénomène* : 400 kg de carburant posés sur la peau du ventre, qui fléchit. *Conséquence* : fissure de fatigue sur un réservoir de carburant.
4. **Déplacements** par rapport au moyeu : carter de boîte 28,5 mm, plancher 91 mm, bout de queue 315 mm. La boîte pivote sur son mât : la chaîne est trop souple.

---

## Partie VII – Vérification analytique
| Variable | Description | Valeur (initial ; optimisé) |
|---|---|---|
| $T$ | portance, $T = n\,M\,g$ | 2,5 × 2 250 × 9,81 = 55,2 kN |
| $D,\ d$ | diamètres extérieur et intérieur du mât | 100 et 88 mm ; 150 et 134 mm |
| $A$ | section, $\frac{\pi}{4}(D^2-d^2)$ | 1 772 mm² ; 3 569 mm² |
| $W$ | module de flexion, $\frac{\pi}{32}\frac{D^4-d^4}{D}$ | 39 300 mm³ ; 120 300 mm³ |
| $\sigma_{ax}$ | contrainte axiale, $T/A$ | 31 MPa ; 16 MPa |

| Grandeur | Initial | Optimisé | Lecture |
|---|---|---|---|
| Part axiale dans σ max | 31 / 521 = 6 % | 16 / 238 = 7 % | le mât travaille en **flexion** |
| Moment implicite $\sigma_{VM}\,W$ | 20,5 kN·m | 28,6 kN·m | le mât optimisé reprend plus de moment (palier remonté, congé) : la contrainte baisse de 54 %, et non de 67 % comme le rapport des modules |

L'approche analytique confirme le mode de travail (flexion) et l'ordre de grandeur ; elle ne remplace pas le calcul de la chaîne complète.

---

## Partie VIII – Recherche et comparaison des solutions
Chaque essai est calculé en statique (vol à 2,5 g), dans les mêmes conditions. Il est rejeté s'il **déplace** la contrainte vers une autre pièce.

| Essai | Problème ciblé | Modification | Résultat COMSOL | Décision |
|---|---|---|---|---|
| S1 | mât, cadres | mât Ø 150 × 8, congé conique, palier remonté, renforts locaux, congé dorsal de dérive | mât 520 → 228 MPa, mais barres 299 → 313 MPa, dérive 4 → 39 MPa | rejetée : contrainte déplacée |
| S2 | report sur barres et dérive | S1 + barres renforcées, doubleur au pied de poutre | dérive encore 34 MPa, pare-feu 37 → 44 MPa | rejetée |
| **S3** | toute la chaîne | S2 sans congé dorsal, pare-feu 1,5 mm, **réservoir suspendu au plancher**, cadre de jonction cabine/poutre, plancher local | aucune pièce moins bonne qu'au départ en statique | **retenue** |

![Figure 5 – Taux d'utilisation](results/P02_statique_taux_utilisation.png)

*Figure 5 – Taux d'utilisation statique pièce par pièce, initial et optimisé ([statique.csv](donnees/statique.csv)).*

S3 traite la cause (section et raccord du mât, palier qui reprend le moment, pieds de barres élargis, réservoir qui ne charge plus la peau) au lieu de renforcer la seule pièce la plus chargée.

---

## Partie IX – Modèle optimisé et validation comparative
![Figure 6 – Ce qui change](results/P02_ce_qui_change.png)

*Figure 6 – Pièces modifiées (rouge : initial, vert : optimisé) : mât Ø 150 × 8 mm avec congé conique sur 0,20 m, palier supérieur remonté de 2,12 à 2,35 m, barres de 4 à 6 mm avec goussets, réservoir suspendu au plancher.*

Mêmes charges, mêmes appuis, même vitesse de rotor, même vol ; problème à gauche, solution à droite, même échelle :

![Figure 7 – Comparaison en vol](results/P02_vol_simulation.gif)

| Pièce | σ max (MPa) initial → optimisé | Re/σ | Goodman $n_G$ |
|---|---|---|---|
| Mât rotor | 521 → **238** | 1,65 → **3,61** | 1,57 → **2,73** |
| Cadres | 387 → **270** | 1,03 → **1,48** | 0,93 → **1,31** |
| Réservoir | 262 → **130** | 1,24 → **2,50** | 0,82 → **1,92** |
| Plateforme de boîte | 299 → **201** | 1,34 → **1,99** | 1,27 → **1,80** |
| Cloison arrière | 330 → **266** | 1,21 → **1,51** | 1,21 → **1,46** |
| Barres de suspension | 349 → **280** | 2,46 → **3,07** | 1,82 → **2,05** |
| Palier supérieur | 311 → **198** | 2,77 → **4,34** | 2,08 → **3,00** |
| Carter de boîte | 141 → **46** | 2,30 → **7,13** | 1,96 → **5,70** |

| Grandeur | Initial | Optimisé |
|---|---|---|
| Déplacement du carter de boîte | 28,5 mm | **4,3 mm** |
| Déplacement du plancher | 91 mm | **15 mm** |
| Déplacement du bout de queue | 315 mm | **77 mm** |
| Masse des pièces (hors peau composite) | 633 kg | 795 kg (**+162 kg**) |

![Figure 8 – Contraintes au cours du temps](results/P02_dynamique_courbes.png)

*Figure 8 – Contrainte des pièces critiques pendant le calcul transitoire, initial et optimisé.*

**Points restant à traiter** (calculés) : capotage 131 → 135 MPa, baie avionique 30 → 35 MPa, commandes de vol 45 → 50 MPa (sécurité toujours ≥ 3) ; patins stables (Goodman 1,39 → 1,36) ; peau : Tsai-Hill > 1 aux jonctions capotage/poutre (76 → 44) et au ventre (37 → 18).

---

## Partie X – Prédiction et préconisations
**Facteur de charge limite (extrapolation linéaire du calcul statique)** : en élasticité linéaire, la contrainte d'inertie est proportionnelle au facteur de charge. Le facteur qui amènerait chaque pièce à sa limite d'élasticité vaut $n_{lim} = 2{,}5 \times R_e / \sigma_{2,5}$. *Extrapolation : la pression de l'air ne suit pas $n$, la valeur est indicative.*

| Pièce | $n_{lim}$ initial | $n_{lim}$ optimisé |
|---|---|---|
| Mât | 4,1 | 9,4 |
| Cadres | 3,5 | 5,9 |
| Réservoir | 4,6 | 8,2 |
| Barres | 7,2 | 8,8 |

Avec le modèle initial, une ressource à 3,5 g plastifierait les cadres ; le modèle optimisé repousse ce seuil à 5,9 g.

**Risque de résonance** : l'excitation à 4 fois par tour vaut 27,3 Hz. Les fréquences propres n'ont pas été obtenues : c'est le premier calcul à faire avant de conclure.

**Préconisations** :
- **Dimensionnement** : retenir S3 ; doubleur de stratifié aux jonctions de peau (Tsai-Hill > 1) ; capotage de 2,5 mm et fixation renforcée de la baie avionique ; allègement des pièces peu chargées (Re/σ > 5) pour réduire les +162 kg.
- **Calculs complémentaires** : fréquences propres (diagramme de Campbell), atterrissage dur, convergence du maillage aux jonctions.
- **Maintenance** : inspection des pieds de barres et du raccord du mât (plus faibles facteurs de Goodman) ; essai de fatigue du montage du mât.

---

## Partie XI – Conclusion technique
- **Problème** : en vol à 2,5 g, la chaîne mât → paliers → bâti → cadres est sous-dimensionnée.
- **Causes** : mât de Ø 100 qui travaille en flexion avec un raccord vif (521 MPa) ; pieds de barres qui concentrent l'effort sur les cadres ; réservoir posé sur la peau.
- **Pièces critiques** : cadres (Goodman 0,93) et réservoir (0,82), qui cassent en fatigue ; mât, pièce la plus chargée.
- **Solution retenue (S3)**, choisie parmi 3 solutions calculées : mât Ø 150 × 8 à congé conique, palier remonté, barres de 6 mm avec goussets, réservoir suspendu au plancher.
- **Gains calculés** : mât −54 % ; cadres et réservoir repassent au-dessus de 1 en fatigue (1,31 et 1,92) ; déplacement de la boîte divisé par 6,6.
- **Limites** : coques sans convergence de maillage aux jonctions ; charges aérodynamiques estimées ; fréquences propres et atterrissage dur non calculés ; +162 kg.

## Annexe – Refaire l'étude dans COMSOL, clic par clic
1. **Maillage › Importer** › `helico2_init.bdf` (Nastran) › cocher *Créer des sélections* › Construire tout ; regrouper les sélections par pièce (Définitions › *Sélection explicite*, voir `donnees/groups_init.json`).
2. **Matériaux** › *Matériau vide* pour l'acier, l'aluminium, le carbone, le titane et l'acrylique ; peau : *Matériau multicouche* de 8 plis [0/45/−45/90]s de 0,19 mm.
3. **Physique › Coque** : un nœud *Épaisseur et décalage* par pièce ; peau : *Matériau élastique linéaire multicouche* ; *Amortissement* › Rayleigh.
4. **Conditions aux limites** (clic droit sur Coque), comme le tableau de la partie IV.
5. **Études** : *Stationnaire*, puis *Dépendant du temps* de 0 à 0,0732 s (valeurs initiales = étude 1), solveur PARDISO hors cœur.
6. **Résultats** : *Surface* `shell.mises`, *Déformation* × 3 ; *Maximum surfacique* par sélection sur tous les pas de temps.
7. **Modèle optimisé** : importer `helico2_opt.bdf` et refaire les étapes 2 à 6 avec les mêmes charges.

Scripts : [scripts](scripts) ; données : [donnees](donnees).
