# Projet COMSOL Multiphysics

Des études de bureau d'études réalisées sous COMSOL Multiphysics. Chacune part d'un **problème industriel réel** (une pièce qui casse, fuit, vibre ou chauffe), en trouve la cause par la simulation, puis vérifie une **solution** dans exactement les mêmes conditions.

**Chaque étude suit la même démarche de bureau d'études** (référence : [clé M8](1_Statique_et_assemblages/cle_M8_flexion)) :

**Comprendre le problème → Modéliser → Calculer → Diagnostiquer → Vérifier à la main → Comparer des solutions → Valider dans les mêmes conditions → Préconiser.**

1. problématique industrielle et question technique ;
2. données d'entrée, hypothèses et critère de dimensionnement ;
3. modèle numérique : géométrie, maillage, conditions aux limites ;
4. résultats du modèle initial et mécanisme de défaillance ;
5. vérification analytique (RDM, normes, modèles simplifiés), avec l'écart chiffré ;
6. solutions comparées, en vérifiant qu'aucune ne déplace le problème ;
7. modèle optimisé recalculé dans les mêmes conditions ;
8. conclusion et préconisations, puis en annexe la reproduction clic par clic dans COMSOL.

Les résultats affichés sont ceux des calculs COMSOL. Les hypothèses et les solutions non calculées sont signalées comme telles.

## Projets par catégorie

### 1. Statique et assemblages

| Étude | Le problème | Ce qu'on apprend |
|---|---|---|
| [Clé M8](1_Statique_et_assemblages/cle_M8_flexion) | Une clé se tord quand l'opérateur force | Valider une pièce, choisir le matériau |
| [E01 : console de tuyauterie](1_Statique_et_assemblages/E01_console_tuyauterie) | Une console murale plie sous le poids d'un tuyau | Concentration de contrainte, deux renforts comparés |
| [E02 : bride boulonnée](1_Statique_et_assemblages/E02_bride_etancheite) | Une bride fuit alors que les vis sont serrées | Précharge de vis, rotation de bride, étanchéité |
| [E03 : fond de réservoir](1_Statique_et_assemblages/E03_reservoir_fond) | Un réservoir reste gonflé après son épreuve | Axisymétrie, plasticité, charge et décharge |
| [E03 bis : cuve complète](1_Statique_et_assemblages/E03b_cuve_3D) | Une cuve ne passe pas son épreuve hydraulique | Coques 3D, piquages, berceaux, renforts locaux |
| [P01 : cadre de vélo](1_Statique_et_assemblages/P01_cadre_velo) | Un cadre en aluminium fissure au nœud de selle | Vraies liaisons, chemin des efforts, 4 solutions comparées |

### 2. Dynamique et vibrations

| Étude | Le problème | Ce qu'on apprend |
|---|---|---|
| [E04 : châssis de motopompe](2_Dynamique_et_vibrations/E04_chassis_motopompe) | Une motopompe fait vibrer tout son châssis | Modes propres, résonance, réponse au balourd |
| [E15 : vitesse critique d'un rotor](2_Dynamique_et_vibrations/E15_rotor_vitesse_critique) | La roue touche son carter au démarrage | Modes propres, réponse au balourd, orbite |
| [E15b : frottement aube / carter](2_Dynamique_et_vibrations/E15b_contact_aube_carter) | Les aubes plastifient au contact | Contact en dynamique explicite |
| [P04 : train d'atterrissage](2_Dynamique_et_vibrations/P04_train_atterrissage) | L'amortisseur talonne, la jambe plastifie à l'atterrissage | Train complet avec roues, essai de chute en dynamique transitoire, amortissement de Rayleigh |

### 3. Fatigue et transmissions

| Étude | Le problème | Ce qu'on apprend |
|---|---|---|
| [E16 : dent d'engrenage](3_Fatigue_et_transmissions/E16_dent_engrenage) | Un pignon perd ses dents | Engrènement avec contact, fatigue, norme ISO 6336 |
| [P05 : hublots de fuselage](3_Fatigue_et_transmissions/P05_fuselage_hublots) | La peau d'avion fissure autour des hublots | Coques, vitres sur joint, charges de vol, durée de vie en fatigue |

### 4. Mécanique des fluides numérique (CFD)

| Étude | Le problème | Ce qu'on apprend |
|---|---|---|
| [E12 : circuit hydraulique](4_Mecanique_des_fluides_CFD/E12_circuit_hydraulique) | L'huile d'une presse chauffe et perd de la pression | Écoulement turbulent, pertes de charge, démarrage de pompe |
| [P06 : yacht de 25 m en navigation](4_Mecanique_des_fluides_CFD/P06_yacht_25m) | Le pied des montants du hard-top fissure en navigation | CFD de carène, similitude de Froude, dynamique du bateau, structure en coques dans la houle, animation réaliste dans COMSOL |

Qu'est-ce que la CFD et à quoi elle sert : [présentation de la catégorie](4_Mecanique_des_fluides_CFD).

### 5. Thermique et multiphysique

| Étude | Le problème | Ce qu'on apprend |
|---|---|---|
| [P03 : fer à repasser](5_Thermique_et_multiphysique/P03_fer_a_repasser) | La semelle roussit le linge et la pointe reste froide | Effet Joule couplé à la thermique, thermostat, chauffe transitoire |

### 6. Structures composites et aéronautiques

| Étude | Le problème | Ce qu'on apprend |
|---|---|---|
| [P02 : hélicoptère léger en vol](6_Structures_composites_et_aeronautiques/P02_fuselage_helicoptere) | Mât, cadres et réservoir fatiguent sous le rotor | Hélicoptère complet en coques, composite pli par pli, dynamique transitoire, rotors en rotation |
| [Starship / Super Heavy au lancement](Starship_Multiphysics_COMSOL) | Où et quand les parois du lanceur sont-elles le plus chargées, du pas de tir à la séparation ? | Maquette 1:100, similitude de réplique, coques sous pression, statique en vol, réponse temporelle à l'allumage, animation |
| [Collision frontale de deux berlines](Crash_Test_Deux_Vehicules) | Absorption de l'énergie de choc par la structure avant de deux véhicules de masses différentes | Dynamique explicite, plasticité, contact général, demi-modèle symétrique, animation |

## Compétences

| Compétence | Où elle est mise en œuvre |
|---|---|
| Modélisation 3D paramétrée, symétries de secteur et de miroir | E02, E15 |
| Contact (pénalité), liaisons collées, assemblages boulonnés | E02, E15b, E16 |
| Précharge de vis, rotation de bride, critère d'étanchéité EN 1591 / EN 13555 | E02 |
| Dynamique des rotors : modes, vitesses critiques, balourd, dynamique explicite | E15, E15b |
| Vibrations de structures : analyse modale, réponse en fréquence amortie, critères ISO 10816-3 | E04 |
| Engrenages : taillage simulé, engrènement, ISO 6336-3 | E16 |
| Fatigue, concentration de contrainte, critères normatifs | E01, E16 |
| Appareils à pression : axisymétrie, plasticité avec décharge, coques 3D, renforts d'ouvertures, berceaux, EN 13445-3 | E03, E03 bis |
| CFD turbulente (k-ε) stationnaire et instationnaire, suivi de particules, pertes de charge, bilan thermique d'un circuit | E12 |
| Liaisons réalistes par connecteurs rigides, chemin des efforts dans une structure soudée | P01 |
| Composites : matériau multicouche pli par pli, indice de rupture de Tsai-Hill | P02 |
| Dynamique transitoire d'un assemblage complet (rotor, mât, paliers, bâti), fatigue du mât | P02 |
| Charges aéronautiques : pression aérodynamique, rotor, facteurs de charge, atterrissage dur | P02, P05 |
| Fatigue en nombre de vols (Smith-Watson-Topper, Neuber, rafales) | P05 |
| Multiphysique électrothermique : effet Joule, thermostat, régime transitoire | P03 |
| Dynamique transitoire d'un amortisseur oléopneumatique | P04 |
| Hydrodynamique navale : similitude de Froude, CFD double corps, mouvements en houle (EDO globales), transposition des contraintes à l'échelle réelle | P06 |
| Lanceurs : similitude de réplique, réservoirs pressurisés à charge hydrostatique sous accélération, réponse transitoire à l'allumage | Starship |
| Vérification analytique (RDM, modèles à deux masses, normes, Darcy-Weisbach, bilans) | toutes les études |
| Post-traitement et animations en Python (NumPy, Matplotlib), pilotage de COMSOL (MPh) | toutes les études |
