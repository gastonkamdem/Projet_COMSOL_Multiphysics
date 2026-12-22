# Note de calcul – E15 : Dynamique des rotors et interaction rotor/stator

**Logiciel :** COMSOL Multiphysics 2027 · **Domaine :** mécanique des structures, dynamique des rotors, simulation numérique

## 1. Objet

Les turbines, compresseurs et turbocompresseurs tournent vite et vibrent. Cette étude traite deux phénomènes :
1. **Étape A** – la réponse d'un rotor à son balourd et le risque de résonance ;
2. **Étape B** – le contact entre une roue aubagée en rotation et son carter, et ses conséquences sur la résistance des aubes.

### Applications industrielles
| Secteur | Machines concernées |
|---|---|
| Énergie | Turbines à gaz, alternateurs |
| Aéronautique | Turboréacteurs, turbopropulseurs |
| Pétrole et gaz | Compresseurs centrifuges |
| Automobile | Turbocompresseurs |
| Industrie | Pompes, machines tournantes |

### Problème mécanique
| Question | Réponse |
|---|---|
| Que se passe-t-il ? | Le balourd fait décrire au disque une orbite qui grandit fortement près de la vitesse critique |
| Pourquoi ? | Le balourd crée une force tournante m·e·Ω² ; à la résonance, seul l'amortissement limite l'orbite |
| Où ? | Au disque, au milieu de l'arbre, là où la flèche est maximale |
| Quel risque ? | Orbite > jeu radial → frottement aube/carter, échauffement, plastification ou rupture d'aube |

---

## 2. Étape A – Comportement dynamique du rotor

**Problématique :** le rotor peut-il fonctionner à 8 600 tr/min sans vibrations excessives ni contact avec son carter ?

### 2.1 Données d'entrée et hypothèses

Modèle : **rotor de Jeffcott** (arbre flexible, disque central, deux paliers), adapté à des **supports suspendus et amortis**.

| Nom | Expression | Valeur | Description |
|---|---|---|---|
| L | donnée | 300 mm | Entraxe des paliers |
| d | donnée | 20 mm | Diamètre de l'arbre |
| D | donnée | 150 mm | Diamètre du disque |
| h | donnée | 20 mm | Épaisseur du disque |
| E | donnée | 210 GPa | Module d'Young de l'acier |
| ρ | donnée | 7 850 kg/m³ | Masse volumique de l'acier |
| m_d | relevé COMSOL | 2,774 kg | Masse du disque |
| m_a | relevé COMSOL | 0,912 kg | Masse de l'arbre et des bagues intérieures hors disque |
| m_s | relevé COMSOL | 5,577 kg | Masse des 2 supports suspendus (paliers, platines, vis) |
| k | donnée | 1·10⁷ N/m | Raideur radiale de suspension d'un support |
| c | donnée | 1 000 N·s/m | Amortissement radial d'un support |
| e | donnée | 20 µm | Excentricité du centre de masse du disque (≈ qualité G2.5) |
| N | donnée | 8 600 tr/min | Vitesse de service |
| Ω | 2π·N / 60 | 900,6 rad/s | Vitesse angulaire de service |
| j | donnée | 0,5 mm | Jeu radial roue/carter disponible |

**Architecture 3D :** socle fixe → platine inférieure → 2 ressorts + 1 amortisseur verticaux → platine supérieure boulonnée, guidée par un bâti → palier à semelle **UCP204** (2 vis M10) → roulement **UC204** → arbre Ø20 → disque Ø150.
Cotes UCP204 (catalogue Schaeffler) : H = 33,3 mm ; L = 127 mm ; J = 95 mm ; A = 38 mm ; H1 = 14 mm ; H2 = 65 mm.

**Matériaux :**
| Composant | Matériau | Propriétés |
|---|---|---|
| Arbre, disque, paliers, platines | Acier | E = 210 GPa ; ν = 0,3 ; ρ = 7 850 kg/m³ |
| Rangée de billes | Couche équivalente orthotrope | Raide en radial (20 GPa), souple en cisaillement : guide l'arbre sans l'encastrer |

**Conditions aux limites et liaisons :**
| Élément | Condition | Signification physique |
|---|---|---|
| Socle, bâti, ressorts, amortisseurs | Fixes (représentation) | Leur effet est porté par la loi ressort-amortisseur |
| Supports (palier + platine) | Corps rigides, rotation bloquée | Le bâti de guidage n'autorise qu'une translation |
| Suspension | F_s = −k·u − c·u̇ en y et z, raideur axiale 10⁸ N/m | Ressorts + amortisseur sous chaque platine |
| Roulements | Bague extérieure liée au logement, bague intérieure liée à l'arbre | Guidage radial, rotation libre, pas d'encastrement |
| Disque | Solidaire de l'arbre | Tourne avec l'arbre |
| Balourd | Force volumique tournante ρ·e·Ω²·(e_y − i·e_z) sur le disque | Force centrifuge du balourd |

**Hypothèses :** élasticité linéaire, petits déplacements, régime harmonique établi, effet gyroscopique négligé (disque au milieu, mode de flexion symétrique).

### 2.2 Modèle éléments finis
![Modèle 3D légendé](results/A_vue_legendee.png)

Assemblage paramétré sous COMSOL. Maillage : tétraèdres, 76 266 éléments, fins sur l'ensemble mobile, grossiers sur le socle et les ressorts.

**Études :** fréquences propres, puis réponse en fréquence de 6 000 à 12 900 tr/min.

### 2.3 Résultats du modèle obtenu
![Animation A](results/A_rotor_Jeffcott.gif)

#### Phénomènes observés sur l'animation
Ce modèle de Jeffcott reproduit, sur un banc simple, les quatre phénomènes qui gouvernent les machines tournantes industrielles :

| Phénomène | Ce qu'on voit | Explication mécanique | Valeur |
|---|---|---|---|
| **1. Balourd** | Le point G (centre de masse) n'est pas sur l'axe de rotation | Le centre de masse du disque est décalé de l'excentricité e ; en tournant, il crée la force centrifuge F_u = m_d·e·Ω² qui tourne avec l'arbre | e = 20 µm ; F_u = 45 N à 8 600 tr/min |
| **2. Flexion dynamique de l'arbre** | L'arbre se cintre (rouge au milieu, bleu aux paliers) | La force de balourd fléchit l'arbre entre les deux paliers ; la flèche est maximale au disque | 70 µm au disque, 15 µm aux paliers |
| **3. Résonance et vitesse critique** | L'amplitude explose quand la vitesse approche 9 530 tr/min (courbe ci-dessous) | Quand la fréquence de rotation égale la fréquence propre de flexion, la flèche n'est plus limitée que par l'amortissement | f₁ = 158,9 Hz ; orbite × 7,7 entre 8 600 tr/min et la critique |
| **4. Trajectoire orbitale** | Le centre du disque décrit un cercle (encart « Orbite du disque ») | L'arbre fléchi tourne sur lui-même : son centre décrit une orbite, ici circulaire et dans le sens de rotation (précession directe) car les supports ont la même raideur en y et z | rayon 70 µm en service, 542 µm à la critique, jeu 500 µm |
![Réponse au balourd](results/A_reponse_balourd.png)

| Grandeur | Résultat COMSOL |
|---|---|
| 1re fréquence propre (flexion, y et z identiques) | 158,9 Hz |
| 1re vitesse critique | 9 530 tr/min |
| 2e fréquence propre (supports en opposition) | 330,4 Hz |
| Orbite du disque à 8 600 tr/min | 0,070 mm (cercle, précession directe) |
| Orbite à la résonance | **0,54 mm > j = 0,5 mm** |

### 2.4 Justification analytique
Équation du mouvement : **M·q̈ + C·q̇ + K·q = F(t)**. Le système est ramené à deux masses : le disque (m₁) porté par l'arbre (k_a), et les supports (m₂) portés par la suspension (2k).

| Nom | Expression | Valeur | Description |
|---|---|---|---|
| I | π·d⁴ / 64 | 7,85·10⁻⁹ m⁴ | Moment quadratique de l'arbre |
| k_J | 48·E·I / L³ | 2,93·10⁶ N/m | Raideur de Jeffcott (arbre sur appuis simples) |
| f_r | relevé COMSOL, supports bloqués | 181,2 Hz | Fréquence du rotor sur appuis rigides |
| m₁ | m_d + (17/35)·m_a | 3,217 kg | Masse équivalente du disque |
| m₂ | m_s + (18/35)·m_a | 6,046 kg | Masse équivalente des supports |
| k_a | m₁·(2π·f_r)² | 4,17·10⁶ N/m | Raideur réelle de l'arbre (le disque et les bagues raidissent la portée) |
| M | [m₁ 0 ; 0 m₂] | – | Matrice de masse |
| K | [k_a −k_a ; −k_a k_a+2k] | – | Matrice de raideur |
| f₁, f₂ | det(K − ω²·M) = 0 | **159,0 Hz ; 329,9 Hz** | Fréquences propres analytiques |
| F_u | m_d·e·Ω² | 45,0 N | Force de balourd à 8 600 tr/min |
| X₁ | \|(K + iΩC − Ω²M)⁻¹·F\|, C = [0 0 ; 0 2c] | **67 µm** | Orbite du disque à 8 600 tr/min |
| X₁,max | même expression à la résonance | **530 µm** | Orbite maximale |

| Grandeur | Analytique | COMSOL | Écart |
|---|---|---|---|
| f₁ | 159,0 Hz | 158,9 Hz | 0,1 % |
| f₂ | 329,9 Hz | 330,4 Hz | 0,2 % |
| Orbite à 8 600 tr/min | 67 µm | 70 µm | 4,5 % |
| Orbite à la résonance | 530 µm | 542 µm | 2,2 % |

Le modèle 3D est validé.

### 2.5 Modèle optimisé
**Solution retenue : arbre Ø20 → Ø23 mm.** La raideur de flexion varie en d⁴ : elle augmente de 75 % pour 32 % de masse d'arbre en plus.

| Nom | Expression | Ø20 (initial) | Ø23 (optimisé) | Description |
|---|---|---|---|---|
| k_a | k_a,20·(23/20)⁴ | 4,17·10⁶ N/m | 7,29·10⁶ N/m | Raideur de l'arbre |
| m₁ | m_d + (17/35)·m_a | 3,217 kg | 3,360 kg | Masse équivalente du disque |
| f₁ | det(K − ω²·M) = 0 | 159,0 Hz | **184,1 Hz** | 1re fréquence propre |
| N_c | 60·f₁ | 9 540 tr/min | **11 040 tr/min** | Vitesse critique |
| Marge | (N_c − N) / N | 11 % | **28 %** | Marge sur la critique (API 684 : 15 à 20 % mini) |
| X₁ | orbite à 8 600 tr/min | 67 µm | **20 µm** | Orbite en service |
| X₁,max | orbite à la critique | 530 µm | **221 µm** | Orbite au passage de la critique |
| Verdict | X₁,max < j = 500 µm | **Non conforme** | **Conforme** | Contact roue/carter |

Ces valeurs sont calculées avec le modèle à deux masses, validé sur le cas Ø20 (écarts de 0,1 à 4,5 % avec COMSOL). Le calcul COMSOL du modèle Ø23 viendra les confirmer.

---

## 3. Étape B – Interaction rotor/stator

**Problématique :** quelles sont les conséquences mécaniques d'un contact entre les têtes d'aubes et le carter ?

### 3.1 Données d'entrée et hypothèses
| Nom | Expression | Valeur | Description |
|---|---|---|---|
| N_b | donnée | 6 | Nombre d'aubes |
| R_h | donnée | 30 mm | Rayon du moyeu |
| R_t | donnée | 75 mm | Rayon en tête d'aube |
| e_b | donnée | 3 mm | Épaisseur d'aube |
| j | donnée | 0,5 mm | Jeu radial aube/carter |
| e₀ | donnée | 0,8 mm | Excentricité imposée (> j, cas de l'étape A au passage de la critique) |
| N | donnée | 8 600 tr/min | Vitesse de rotation |
| Ω | 2π·N / 60 | 900,6 rad/s | Vitesse angulaire |
| E | donnée | 114 GPa | Module d'Young du Ti-6Al-4V |
| ρ | donnée | 4 430 kg/m³ | Masse volumique du Ti-6Al-4V |
| Re | donnée | 880 MPa | Limite d'élasticité du Ti-6Al-4V |

**Conditions aux limites :**
| Élément | Condition | Signification physique |
|---|---|---|
| Carter | Encastrement | Stator fixé au bâti |
| Moyeu (alésage) | Rotation imposée Ω + excentricité e₀ atteinte en 0,4 ms | Arbre qui tourne et décrit son orbite |
| Roue | Vitesse initiale de rotation | Pas de choc au démarrage du calcul |
| Tête d'aube / carter | Contact par pénalité | Frottement accidentel |

**Physique :** dynamique explicite, non-linéarité géométrique (grande rotation), contact. Matériau élastique, durée simulée 2,5 ms.

### 3.2 Modèle éléments finis
![Modèle B légendé](results/B_vue_legendee.png)

Moyeu, 6 aubes et carter annulaire. Maillage : 31 573 tétraèdres.

### 3.3 Résultats du modèle obtenu
![Animation B](results/B_rotor_stator.gif)

| Grandeur | Résultat COMSOL |
|---|---|
| Contrainte avant contact | 7 à 19 MPa |
| Pics de contrainte pendant le contact | **930 à 1 190 MPa** |
| Limite d'élasticité | 880 MPa |

### 3.4 Justification analytique
| Nom | Expression | Valeur | Description |
|---|---|---|---|
| σ_c | ρ·Ω²·(R_t² − R_h²) / 2 | 8,5 MPa | Contrainte centrifuge à la base de l'aube, avant contact |
| t_f | donnée | 2,5 ms | Durée simulée |
| θ | Ω·t_f | 129° | Angle parcouru pendant le calcul |
| c_θ | 2·R_t·sin(θ/2) | 135,4 mm | Corde parcourue par la tête d'aube |

| Grandeur | Analytique | COMSOL |
|---|---|---|
| Contrainte avant contact | 8,5 MPa | 7 à 19 MPa (amplification dynamique) |
| Corde parcourue | 135,4 mm | 136,2 mm (écart 0,6 %) |

Les pics de contact dépassent Re : **risque de plastification locale des têtes d'aubes.**

---

## 4. Préconisations
| Levier | Action | Effet |
|---|---|---|
| Vitesse critique | Arbre Ø20 → Ø23 (modèle optimisé) | Critique à 11 040 tr/min, orbite en service ÷ 3,3 |
| Équilibrage | Qualité G1 (e = 7 µm) | Orbite divisée par ≈ 3 (X ∝ e) |
| Amortissement | Paliers amortis (film d'huile) | Pic de résonance réduit |
| Jeu / carter | Revêtement abradable | En cas de contact, le revêtement s'use, pas l'aube |
| Exploitation | Passer la critique sans s'y arrêter | Le pic n'a pas le temps de s'établir |

## 5. Conclusion
- **Étape A :** en service l'orbite (0,07 mm) respecte le jeu, mais la critique n’est qu’à 11 % au-dessus ; au passage de la critique, l'orbite (0,54 mm) dépasse le jeu.
- **Étape B :** si le contact a lieu, les pics de contrainte (930 à 1 190 MPa) dépassent la limite élastique du titane.
- **Modèle optimisé (arbre Ø23) :** critique repoussée à 11 040 tr/min (marge 28 %), orbite de 221 µm au passage de la critique : le contact roue/carter n'est plus possible.

### Limites de l'étude
- Matériau élastique en B : un modèle élastoplastique avec frottement est nécessaire pour chiffrer les déformations permanentes.
- Excentricité imposée en B à partir de A, au lieu d'un couplage rotor/stator complet.
- Effet gyroscopique non pris en compte en A (justifié pour un disque centré).

## 6. Compétences mobilisées
Modélisation 3D paramétrée · dynamique des rotors · analyse modale et réponse en fréquence · contact en dynamique explicite · vérification analytique · COMSOL Multiphysics 2027.

## Fichiers
| Fichier | Contenu |
|---|---|
| `scripts/E15_A_build_1_geometrie.java`, `scripts/E15_A_build_2_physique.java` | Scripts COMSOL de reconstruction de la base du modèle A |
| `results/` | Images, animations et données de la réponse au balourd (`A_reponse.txt`) |
