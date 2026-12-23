# Projet COMSOL Multiphysics

Simulations par éléments finis réalisées sous COMSOL Multiphysics, chacune partant d'un **problème industriel réel** et aboutissant à une **solution optimisée**, simulée et comparée au problème dans les mêmes conditions.

**Méthode commune à chaque note de calcul :** objet ; données et hypothèses ; modèle (géométrie, maillage, physique et conditions aux limites telles qu'appliquées dans l'interface COMSOL) ; résultats commentés ; justification analytique ; vérification problème / solution ; préconisations ; conclusion.

## Projets par catégorie

### 1. Statique et assemblages

| Étude | Problème industriel | Ce qui est démontré |
|---|---|---|
| [Clé mixte M8](1_Statique_et_assemblages/cle_M8_flexion) | Une clé plastifie quand l'opérateur force | Statique linéaire, vérification RDM, choix du matériau (50CrV4) |
| [E01 : console de tuyauterie DN200](1_Statique_et_assemblages/E01_console_tuyauterie) | Un support mural fissure dans l'angle | Concentration de contrainte, deux solutions comparées (tôle épaissie, congé plein) |
| [E03 : réservoir sous pression DN1000](1_Statique_et_assemblages/E03_reservoir_fond) | Un fond de réservoir reste gonflé après l'épreuve | Axisymétrique, élastoplasticité, montée / décharge, EN 13445 ; fond elliptique 2:1 à même épaisseur : pic − 61 %, aucune déformation permanente |
| [E03 bis : cuve horizontale complète en 3D](1_Statique_et_assemblages/E03b_cuve_3D) | Où une cuve sous pression avec piquages, brides et berceaux est-elle la plus sollicitée ? | Coque 3D complète, ouvertures, cornes de berceaux, surface de remplacement EN 13445 ; renforts locaux : maxi 916 → 240 MPa, toutes les zones améliorées |
| [E02 : bride DN100 PN16](1_Statique_et_assemblages/E02_bride_etancheite) | Une bride fuit alors que les vis sont serrées | Assemblage boulonné 3D, précharge, rotation de bride ; solution : mêmes vis, joint × 2, tube − 45 %, vis − 10 %, étanche au-delà de 40 bar |

### 2. Dynamique et vibrations

| Étude | Problème industriel | Ce qui est démontré |
|---|---|---|
| [E04 : châssis de motopompe](2_Dynamique_et_vibrations/E04_chassis_motopompe) | Une motopompe fait vibrer tout son châssis | Analyse modale et réponse au balourd, ISO 10816-3 ; même machine, même vitesse, seule la structure change : 1er mode 27 → 124 Hz, 48 → 0,05 mm/s |
| [E15 : rotor / stator de turbocompresseur](2_Dynamique_et_vibrations/E15_rotor_stator_turbo) | La roue touche son carter | Rotor de Jeffcott sur paliers, vitesse critique (écart analytique 0,1 %), contact aube / carter en dynamique explicite |

### 3. Fatigue et transmissions

| Étude | Problème industriel | Ce qui est démontré |
|---|---|---|
| [E16 : dent d'engrenage](3_Fatigue_et_transmissions/E16_dent_engrenage) | Une dent casse au pied | Paire pignon / roue avec contact, partage de charge, ISO 6336 ; sécurité en fatigue de 1,18 à 1,66 |

### 4. Mécanique des fluides numérique (CFD)

**CFD** : *Computational Fluid Dynamics*, en français **mécanique des fluides numérique (MFN)** : le volume de fluide est maillé et le logiciel résout les équations de Navier-Stokes pour obtenir en chaque point la vitesse, la pression et la température. Intérêt industriel : voir et chiffrer ce qui se passe à l'intérieur des conduites et des machines (décollements, pertes de charge, échauffement, cavitation, mélange) et comparer des solutions sans prototype. Définitions, intérêt et programme de la campagne : [4_Mecanique_des_fluides_CFD](4_Mecanique_des_fluides_CFD).

| Étude | Problème industriel | Ce qui est démontré |
|---|---|---|
| [E12 : circuit hydraulique](4_Mecanique_des_fluides_CFD/E12_circuit_hydraulique) | Un circuit hydraulique chauffe et perd de la pression | CFD turbulente k-ε 3D stationnaire et instationnaire (démarrage de la pompe), décollement dans un coude vif, pertes de charge (écart Blasius 5 %) ; solution : perte ÷ 11, 785 W de chaleur en moins, pic de démarrage ÷ 2,6 |

### 5. Projets de portfolio

| Étude | Problème | Ce qui est démontré |
|---|---|---|
| [P01 : cadre de vélo](5_Projets_portfolio/P01_cadre_velo) | Un cadre en aluminium fissure au nœud de selle | Mécanique du solide 3D, concentration de contrainte aux raccords soudés ; haubans recentrés + manchon : 707 → 228 MPa, sécurité 0,39 → 1,21 |
| [P02 : fuselage d'hélicoptère composite](5_Projets_portfolio/P02_fuselage_helicoptere) | Les plis carbone cassent aux coins de porte, à la jonction de la poutre et à la fixation BTP | Coques multicouches, critère de rupture pli par pli, théorie des stratifiés ; drapage ±45° + coins R 150 + doubleurs : indice de rupture 10,7 → 0,92 |
| [P03 : fer à repasser](5_Projets_portfolio/P03_fer_a_repasser) | La semelle roussit le tissu (285 °C) et la pointe reste froide (108 °C) | Effet Joule couplé à la thermique, thermostat, régime établi et chauffe ; résistance allongée + semelle 6 mm + thermostat au centre : 159-219 °C, 79 % de la surface utile |
| [P04 : train d'atterrissage](5_Projets_portfolio/P04_train_atterrissage) | L'amortisseur talonne à l'atterrissage (2,68 g) et la jambe dépasse sa limite d'élasticité | Dynamique transitoire à 2 degrés de liberté (équations globales), 3 lois d'amortissement, contrainte 3D de la jambe ; aiguille de dosage : 1,54 g, rendement 38 → 87 %, 1 085 → 623 MPa |
| [P05 : fuselage avec hublots](5_Projets_portfolio/P05_fuselage_hublots) | Un fuselage pressurisé fissure aux coins des hublots | Coques minces, non-linéarité géométrique, validation pR/t à 1 % ; coins arrondis + cadre de hublot : 723 → 245 MPa, sécurité 0,48 → 1,41 |

## Compétences

| Compétence | Où elle est mise en œuvre |
|---|---|
| Modélisation 3D paramétrée, symétries de secteur et de miroir | E02, E15 |
| Contact (pénalité), liaisons collées, assemblages boulonnés | E02, E15, E16 |
| Précharge de vis, rotation de bride, critère d'étanchéité EN 1591 / EN 13555 | E02 |
| Dynamique des rotors : modes, vitesses critiques, balourd, dynamique explicite | E15 |
| Vibrations de structures : analyse modale, réponse en fréquence amortie, critères ISO 10816-3 | E04 |
| Engrenages : taillage simulé, engrènement, ISO 6336-3 | E16 |
| Fatigue, concentration de contrainte, critères normatifs | E01, E16 |
| Appareils à pression : axisymétrie, plasticité avec décharge, coques 3D, renforts d'ouvertures, berceaux, EN 13445-3 | E03, E03 bis |
| CFD turbulente (k-ε) stationnaire et instationnaire, suivi de particules, pertes de charge, bilan thermique d'un circuit | E12 |
| Vérification analytique (RDM, modèles à deux masses, normes, Darcy-Weisbach) | toutes les études |
| Post-traitement et animations en Python (NumPy, Matplotlib), pilotage de COMSOL (MPh) | toutes les études |
