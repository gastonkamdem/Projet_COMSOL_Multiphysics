# Projet COMSOL Multiphysics

Simulations par éléments finis réalisées sous COMSOL Multiphysics, chacune partant d'un **problème industriel réel** et aboutissant à une **solution optimisée**, simulée et comparée au problème dans les mêmes conditions.

**Méthode commune à chaque note de calcul :** objet ; données et hypothèses ; modèle (géométrie, maillage, physique et conditions aux limites telles qu'appliquées dans l'interface COMSOL) ; résultats commentés ; justification analytique ; vérification problème / solution ; préconisations ; conclusion.

## Projets par catégorie

### 1. Statique et assemblages

| Étude | Problème industriel | Ce qui est démontré |
|---|---|---|
| [Clé mixte M8](1_Statique_et_assemblages/cle_M8_flexion) | Une clé plastifie quand l'opérateur force | Statique linéaire, vérification RDM, choix du matériau (50CrV4) |
| [E01 : console de tuyauterie DN200](1_Statique_et_assemblages/E01_console_tuyauterie) | Un support mural fissure dans l'angle | Concentration de contrainte, deux solutions comparées (tôle épaissie, congé plein) |
| [E02 : bride DN100 PN16](1_Statique_et_assemblages/E02_bride_etancheite) | Une bride fuit alors que les vis sont serrées | Assemblage boulonné 3D, précharge, rotation de bride ; solution : joint × 2, tube − 41 %, vis − 26 %, étanche au-delà de 40 bar |

### 2. Dynamique et vibrations

| Étude | Problème industriel | Ce qui est démontré |
|---|---|---|
| [E15 : rotor / stator de turbocompresseur](2_Dynamique_et_vibrations/E15_rotor_stator_turbo) | La roue touche son carter | Rotor de Jeffcott sur paliers, vitesse critique (écart analytique 0,1 %), contact aube / carter en dynamique explicite |

### 3. Fatigue et transmissions

| Étude | Problème industriel | Ce qui est démontré |
|---|---|---|
| [E16 : dent d'engrenage](3_Fatigue_et_transmissions/E16_dent_engrenage) | Une dent casse au pied | Paire pignon / roue avec contact, partage de charge, ISO 6336 ; sécurité en fatigue de 1,18 à 1,66 |

### 4. Mécanique des fluides (CFD)

Campagne en cours.

## Compétences

| Compétence | Où elle est mise en œuvre |
|---|---|
| Modélisation 3D paramétrée, symétries de secteur et de miroir | E02, E15 |
| Contact (pénalité), liaisons collées, assemblages boulonnés | E02, E15, E16 |
| Précharge de vis, rotation de bride, critère d'étanchéité EN 1591 / EN 13555 | E02 |
| Dynamique des rotors : modes, vitesses critiques, balourd, dynamique explicite | E15 |
| Engrenages : taillage simulé, engrènement, ISO 6336-3 | E16 |
| Fatigue, concentration de contrainte, critères normatifs | E01, E16 |
| Vérification analytique (RDM, modèles à deux masses, normes) | toutes les études |
| Post-traitement et animations en Python (NumPy, Matplotlib), pilotage de COMSOL (MPh) | toutes les études |
