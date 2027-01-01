# Projet COMSOL Multiphysics

Ce dépôt rassemble des études de simulation que j'ai menées sous COMSOL Multiphysics et, pour les plus récentes, sous Code_Aster (SALOME-MECA), comme on le ferait dans un bureau d'études. Chaque étude part d'une défaillance concrète : une pièce qui casse, fuit, vibre ou chauffe. La simulation sert à en trouver la cause, puis à vérifier qu'une modification de la pièce corrige le défaut sans en créer un autre ailleurs.

*Gaston Kamdem Tchomthoua, ingénieur Conception et Simulation numérique.*

## Cinq études

Un pylône qui tombe au vent, une jambe de train qui plastifie à l'atterrissage, une chape de vérin qui cède sous 40 kN : à chaque fois, je cherche la cause dans le calcul, je la recoupe à la main, puis je recalcule la pièce corrigée avec les mêmes charges. Les animations sont tirées directement des résultats.

| | |
|---|---|
| <img src="7_Projets_SALOME_Code_Aster/Pylone_500kV/animations/pylone_probleme_solution.gif" width="420"> | **[Pylône 500 kV (Code_Aster)](7_Projets_SALOME_Code_Aster/Pylone_500kV)**<br>Quel vent fait tomber un pylône de ligne très haute tension ? Calcul non linéaire jusqu'à la ruine : le montant du pied flambe à 221 km/h. Avec un pied élargi de 12 à 18 m et des montants plus épais, sans barre ajoutée, le pylône tient jusqu'à 279 km/h (+59 % de pression de vent). |
| <img src="Starship_Multiphysics_COMSOL/Animations/Starship_lancement_COMSOL.gif" width="420"> | **[Starship / Super Heavy](Starship_Multiphysics_COMSOL)**<br>La tour de lancement (Code_Aster) et les parois du lanceur (COMSOL), du pas de tir à la séparation des étages : statique, modes propres, flambement, réservoirs pressurisés. |
| <img src="2_Dynamique_et_vibrations/P04_train_atterrissage/results/P04_atterrissage_comparaison_iso.gif" width="420"> | **[P04 : train d'atterrissage](2_Dynamique_et_vibrations/P04_train_atterrissage)**<br>L'amortisseur talonne et la jambe plastifie (2,68 g). Une aiguille de dosage ramène l'effort à 1,54 g et toute la jambe sous la limite d'élasticité, sans toucher à la structure. |
| <img src="Crash_Test_Deux_Vehicules/Animations/Crash_deux_vehicules_deformables_0-10ms_COMSOL.gif" width="420"> | **[Collision frontale de deux berlines](Crash_Test_Deux_Vehicules)**<br>Dynamique explicite avec plasticité et contact : comment la structure avant absorbe l'énergie du choc. |
| <img src="1_Statique_et_assemblages/Chape_en_U/animations/chape_solution_animation.gif" width="420"> | **[Chape en U de vérin](1_Statique_et_assemblages/Chape_en_U)**<br>La chape plastifie sous 40 kN. Oreilles élargies, congé R10 et semelle de 20 mm : coefficient de sécurité de 0,83 à 1,69 pour 1 kg de plus. |

## Démarche commune

Toutes les études suivent le même plan, dont l'exemple de référence est la [clé M8](1_Statique_et_assemblages/cle_M8_flexion) :

1. **Le problème** : la défaillance observée et la question technique à laquelle l'étude répond.
2. **Les données** : dimensions, matériaux, charges, hypothèses et critère de dimensionnement.
3. **Le modèle** : géométrie, maillage et conditions aux limites, montrés sur le modèle.
4. **Le diagnostic** : résultats du modèle initial et mécanisme de la défaillance.
5. **La vérification à la main** : un calcul analytique (RDM, norme, modèle simplifié) qui confirme l'ordre de grandeur, avec l'écart chiffré.
6. **La solution** : la pièce modifiée, recalculée dans exactement les mêmes conditions et comparée à l'originale.
7. **La conclusion** : préconisations, puis la reproduction pas à pas dans l'interface de COMSOL.

Les valeurs affichées sont toutes issues des calculs COMSOL. Lorsqu'une hypothèse ou une solution n'a pas été calculée, le README de l'étude le signale.

## Les études

### 1. Statique et assemblages

| Étude | Problème traité | Compétences mobilisées |
|---|---|---|
| [Clé M8](1_Statique_et_assemblages/cle_M8_flexion) | Une clé mixte M8 se déforme quand l'opérateur force sur l'écrou. | Validation d'une pièce, choix du matériau |
| [Chape en U de vérin](1_Statique_et_assemblages/Chape_en_U) | Une chape d'ancrage de vérin plastifie à l'alésage et au pied des oreilles sous 40 kN : oreilles élargies, congé R10 et semelle de 20 mm ramènent le coefficient de sécurité de 0,83 à 1,69. | Concentration de contrainte, oreille chargée par un axe, comparaison de variantes |
| [E01 : console de tuyauterie](1_Statique_et_assemblages/E01_console_tuyauterie) | Une console murale plie sous le poids d'un tuyau. | Concentration de contrainte, comparaison de deux renforts |
| [E02 : bride boulonnée](1_Statique_et_assemblages/E02_bride_etancheite) | Une bride fuit alors que ses vis sont serrées. | Précharge de vis, rotation de bride, étanchéité |
| [E03 : fond de réservoir](1_Statique_et_assemblages/E03_reservoir_fond) | Un réservoir reste déformé après son épreuve hydraulique. | Axisymétrie, plasticité, charge et décharge |
| [E03 bis : cuve complète](1_Statique_et_assemblages/E03b_cuve_3D) | Une cuve échoue à son épreuve hydraulique. | Coques 3D, piquages, berceaux, renforts locaux |
| [P01 : cadre de vélo](1_Statique_et_assemblages/P01_cadre_velo) | Un cadre en aluminium fissure au nœud de selle. | Liaisons réalistes, chemin des efforts, quatre solutions comparées |

### 2. Dynamique et vibrations

| Étude | Problème traité | Compétences mobilisées |
|---|---|---|
| [E04 : châssis de motopompe](2_Dynamique_et_vibrations/E04_chassis_motopompe) | Une motopompe fait vibrer tout son châssis. | Modes propres, résonance, réponse au balourd |
| [E15 : rotor](2_Dynamique_et_vibrations/E15_rotor_vitesse_critique) | La roue d'un rotor touche son carter au démarrage. | Vitesse critique, réponse au balourd, orbite |
| [E15 bis : frottement aube-carter](2_Dynamique_et_vibrations/E15b_contact_aube_carter) | Des aubes plastifient en frottant contre le carter. | Contact en dynamique explicite |
| [P04 : train d'atterrissage](2_Dynamique_et_vibrations/P04_train_atterrissage) | À l'atterrissage, l'amortisseur talonne et la jambe plastifie. | Essai de chute en dynamique transitoire, amortissement |
| [Collision frontale de deux berlines](Crash_Test_Deux_Vehicules) | Deux véhicules de masses différentes se percutent de face : la structure avant doit absorber l'énergie du choc. | Dynamique explicite, plasticité, contact, demi-modèle symétrique |

### 3. Fatigue et transmissions

| Étude | Problème traité | Compétences mobilisées |
|---|---|---|
| [E16 : dent d'engrenage](3_Fatigue_et_transmissions/E16_dent_engrenage) | Un pignon perd ses dents en service. | Engrènement avec contact, fatigue, ISO 6336 |
| [P05 : hublots de fuselage](3_Fatigue_et_transmissions/P05_fuselage_hublots) | La peau d'un avion fissure autour des hublots. | Coques, vitrages sur joint, charges de vol, durée de vie en fatigue |

### 4. Mécanique des fluides numérique (CFD)

| Étude | Problème traité | Compétences mobilisées |
|---|---|---|
| [E12 : circuit hydraulique](4_Mecanique_des_fluides_CFD/E12_circuit_hydraulique) | L'huile d'une presse chauffe et perd de la pression. | Écoulement turbulent, pertes de charge, démarrage de pompe |
| [P06 : yacht de 25 m](4_Mecanique_des_fluides_CFD/P06_yacht_25m) | Les pieds des montants du hard-top fissurent en navigation. | CFD de carène, similitude de Froude, dynamique du bateau dans la houle |
| [E08 : variateur](4_Mecanique_des_fluides_CFD/E08_variateur) | Un variateur se met en défaut de surchauffe en été. | Écoulement non isotherme (air + radiateur), convection forcée, contournement des ailettes |
| [E37 : pompage de pâte](4_Mecanique_des_fluides_CFD/E37_pompage_pate) | Une pompe de 10 bar n'arrive pas à pousser une pâte dans 50 m de tuyau. | Fluide non newtonien à seuil, balayage paramétrique du débit |
| [E38 : té de mélange](4_Mecanique_des_fluides_CFD/E38_te_melange) | Une conduite d'eau chaude fissure en aval d'un piquage d'eau froide. | Écoulement turbulent non isotherme, mélange, fatigue thermique |
| [E23 : pompe](4_Mecanique_des_fluides_CFD/E23_pompe) | Une pompe d'eau chaude cavite et fait un bruit de graviers. | Écoulement turbulent, pertes de charge, NPSH disponible |

La [présentation de la catégorie](4_Mecanique_des_fluides_CFD) explique ce qu'est la CFD et à quoi elle sert.

### 5. Thermique et multiphysique

| Étude | Problème traité | Compétences mobilisées |
|---|---|---|
| [P03 : fer à repasser](5_Thermique_et_multiphysique/P03_fer_a_repasser) | La semelle roussit le linge alors que la pointe reste froide. | Effet Joule couplé à la thermique, thermostat, chauffe transitoire |

### 6. Structures composites et aéronautiques

| Étude | Problème traité | Compétences mobilisées |
|---|---|---|
| [P02 : hélicoptère léger](6_Structures_composites_et_aeronautiques/P02_fuselage_helicoptere) | Le mât, les cadres et le réservoir fatiguent sous l'effet du rotor. | Composite pli par pli, dynamique transitoire, rotors en rotation |
| [Starship / Super Heavy](Starship_Multiphysics_COMSOL) | La tour de lancement doit tenir seule sous son poids et sous un ouragan (Code_Aster) ; les parois du lanceur doivent tenir du pas de tir à la séparation des étages (COMSOL). | Treillis de poutres, vent ASCE 7, flambement (Code_Aster) ; similitude de réplique, coques sous pression, réponse à l'allumage (COMSOL) |

### 7. Projets SALOME-MECA (Code_Aster)

Les projets calculés avec Code_Aster, le solveur libre d'EDF, sont regroupés dans le dossier [7_Projets_SALOME_Code_Aster](7_Projets_SALOME_Code_Aster). Ils suivent la même démarche que les études COMSOL.

| Étude | Problème traité | Compétences mobilisées |
|---|---|---|
| [Pylône 500 kV](7_Projets_SALOME_Code_Aster/Pylone_500kV) | Quel vent fait tomber un pylône de ligne très haute tension ? Ruine par flambement du montant au pied à 221 km/h ; avec le pied élargi à 18 m et des montants plus épais, le pylône tient jusqu'à 279 km/h. | Poutres multifibres, grands déplacements et plasticité, défauts initiaux, pilotage jusqu'à la ruine, dynamique implicite, vérification EN 1993 |
| [Crochet de levage 10 t](7_Projets_SALOME_Code_Aster/Crochet_levage_10t) | Un crochet de grue sort de l'épreuve à 2 × CMU ouvert et marqué. Une section trapézoïdale de même masse repousse la première plastification de 1,33 à 1,98 × CMU. | Solide 3D, contact barre / bec, plasticité avec décharge, poutre courbe de Winkler-Bach |

La tour de lancement du projet [Starship](Starship_Multiphysics_COMSOL) (partie A) a aussi été calculée avec Code_Aster, après l'expiration de la licence COMSOL ; elle reste dans le dossier du projet Starship.

## Compétences

| Domaine | Ce qui a été mis en œuvre | Études |
|---|---|---|
| Statique et assemblages | Contact, liaisons collées, précharge de vis, étanchéité (EN 1591, EN 13555), liaisons réalistes | E02, P01 |
| Appareils à pression | Axisymétrie, plasticité avec décharge, renforts d'ouvertures, EN 13445-3 | E03, E03 bis |
| Vibrations et rotors | Analyse modale, réponse en fréquence amortie, vitesses critiques, balourd, ISO 10816-3 | E04, E15 |
| Dynamique rapide | Dynamique explicite, contact, plasticité, choc entre véhicules | E15 bis, Collision |
| Fatigue | Concentration de contrainte, ISO 6336, Smith-Watson-Topper, durée de vie en nombre de vols | E01, E16, P05 |
| Aéronautique et spatial | Charges aérodynamiques et de rotor, composites (Tsai-Hill), réservoirs pressurisés sous accélération | P02, P05, Starship |
| Fluides | CFD turbulente k-ε, pertes de charge, NPSH et cavitation, mélange non isotherme, fluide à seuil (Herschel-Bulkley), similitude de Froude, mouvements en houle | E12, E23, E37, E38, P06 |
| Multiphysique | Couplage électrothermique, écoulement non isotherme (air + radiateur), régime transitoire | P03, E08 |
| Code_Aster (SALOME-MECA) | Poutres multifibres, grands déplacements, plasticité, flambement, pilotage jusqu'à la ruine, dynamique non linéaire, contact 3D | Pylône 500 kV, crochet 10 t, tour Starship |
| Vérification | Calcul analytique de contrôle (RDM, normes, bilans d'énergie et de quantité de mouvement) | Toutes |
| Post-traitement | Graphes et animations exportés de COMSOL, pilotage par l'API Java et Python (MPh) ; ParaView pour les résultats Code_Aster | Toutes |
