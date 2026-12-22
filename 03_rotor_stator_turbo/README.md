# E15 – Interaction rotor/stator d'un turbocompresseur

**Problème industriel.** Au passage d'une vitesse critique, l'orbite d'une roue de turbomachine peut dépasser le jeu radial roue/carter. Les aubes frottent alors sur le carter, s'usent, chauffent et peuvent rompre.
**Question posée :** quelle est la vitesse critique du rotor, l'orbite à 8 600 tr/min respecte-t-elle le jeu, et que subissent les aubes si le contact se produit ?

| Étape | Modèle COMSOL | Résultat clé |
|---|---|---|
| **A** | Rotor de Jeffcott 3D sur paliers UCP204 suspendus et guidés (domaine fréquentiel) | Critique 9 530 tr/min ; orbite 0,07 mm à 8 600 tr/min ; **0,54 mm > jeu au passage de la critique** |
| **B** | Roue à aubes en rotation dans son carter, contact (dynamique explicite) | Pics de 930 à 1 190 MPa pendant le frottement, **> Re = 880 MPa** |

---

## Étape A – Rotor de Jeffcott sur paliers suspendus

![Rotor de Jeffcott 3D](results/A_rotor_Jeffcott.gif)

### Architecture

Socle fixe → platine inférieure → **2 ressorts + 1 amortisseur** verticaux → **platine supérieure boulonnée**, guidée par un **bâti** (translation seule) → **palier à semelle UCP204** fixé par 2 vis M10 → roulement UC204 → **arbre Ø20** → **un disque** au milieu.

Cotes UCP204 (catalogue Schaeffler) : H = 33,3 mm ; L = 127 mm ; J = 95 mm ; A = 38 mm ; H1 = 14 mm ; H2 = 65 mm ; lumières 13 × 19 mm. Roulement UC204 : d = 20 mm, D = 47 mm, B = 31 mm.

### Données

| Variable | Description | Valeur |
|---|---|---|
| L | entraxe des paliers | 0,300 m |
| d | diamètre de l'arbre | 20 mm |
| D, h | diamètre et épaisseur du disque | 150 mm, 20 mm |
| m_d | masse du disque (COMSOL) | 2,774 kg |
| m_a | masse de l'arbre et des bagues intérieures hors disque (COMSOL) | 0,912 kg |
| m_s | masse des 2 supports guidés : paliers, platines et vis (COMSOL) | 5,577 kg |
| E, ρ | acier | 210 GPa, 7 850 kg/m³ |
| k, c | raideur et amortissement de suspension d'un support, radial (y, z) | 1·10⁷ N/m, 1 000 N·s/m |
| e | excentricité de balourd (≈ G2.5) | 20 µm |
| N | vitesse de service | 8 600 tr/min (143,3 Hz) |
| j | jeu radial roue/carter | 0,5 mm |

### Modèle COMSOL

- Mécanique du solide 3D, 76 266 éléments.
- **Supports** : corps rigides en translation, avec la rotation bloquée par le bâti de guidage. Ils sont portés par la loi ressort + amortisseur (k, c) dans les directions y et z, et tenus axialement par le guidage.
- **Roulement** : la rangée de billes est raide en radial et souple en cisaillement. Elle guide l'arbre sans l'encastrer, et seule la bague extérieure appuie dans le logement.
- **Balourd** : force volumique tournante sur le disque, ρ·e·Ω² (e_y − i·e_z).
- **Représentation** : le socle, les ressorts, l'amortisseur et le bâti sont dessinés et maillés grossièrement. Ils restent fixes : la loi k–c porte leur effet.
- Études : fréquences propres, puis réponse en fréquence de 6 000 à 12 900 tr/min.

### Vérification analytique

Masse équivalente du disque : m₁ = m_d + (17/35)·m_a = 3,217 kg
Masse équivalente des supports : m₂ = m_s + (18/35)·m_a = 6,046 kg
Raideur de l'arbre sur appuis rigides, déduite de la fréquence COMSOL f_r = 181,2 Hz : k_a = m₁·(2π f_r)² = 4,17·10⁶ N/m (Jeffcott 48EI/L³ = 2,93·10⁶ N/m : le disque et les bagues raidissent la portée).

Système à 2 masses (disque sur l'arbre, supports sur la suspension 2k) :

  det( [k_a, −k_a ; −k_a, k_a + 2k] − ω²·diag(m₁, m₂) ) = 0

| Grandeur | Analytique | COMSOL 3D | Écart |
|---|---|---|---|
| 1re critique (flexion, y et z identiques) | 159,0 Hz | **158,9 Hz (9 530 tr/min)** | 0,1 % |
| 2e mode (supports en opposition) | 329,9 Hz | 330,4 Hz | 0,2 % |

### Résultat

![Réponse au balourd](results/A_reponse_balourd.png)

| Vitesse | Orbite du disque | Comparaison au jeu de 0,5 mm |
|---|---|---|
| **8 600 tr/min (service)** | **0,070 mm** (orbite circulaire directe) | conforme, mais seulement 10 % sous la critique |
| 9 530 tr/min (critique) | **0,54 mm** | **dépasse le jeu → contact roue/carter** |

**Conclusion A.** En service le rotor est conforme, mais la marge sur la critique n'est que de 10 %. La norme API 684 recommande au moins 15 à 20 %. Une survitesse ou un balourd dégradé conduit au frottement étudié en B.
**Solutions chiffrées (modèle de Jeffcott) :**
- arbre Ø20 → Ø23 : critique ≈ +20 % ;
- amortissement c × 2,7 : orbite à la critique ≈ 0,25 mm ;
- équilibrage G1 (e = 7 µm) : orbite ≈ 0,19 mm ;
- revêtement abradable dans le carter.

---

## Étape B – Frottement aube/carter en dynamique explicite

![Animation B](results/B_rotor_stator.gif)

### Données

| Variable | Description | Valeur |
|---|---|---|
| N_b | nombre d'aubes | 6 |
| R_h, R_t | rayon du moyeu, rayon en tête d'aube | 30 mm, 75 mm |
| e_b | épaisseur d'aube | 3 mm |
| j | jeu radial | 0,5 mm |
| e₀ | excentricité imposée (orbite > jeu, issue de A) | 0,8 mm |
| Ω | vitesse de rotation | 900,6 rad/s |
| E, ρ, Re | Ti-6Al-4V | 114 GPa, 4 430 kg/m³, 880 MPa |

**Modèle COMSOL** : interface Dynamique explicite, non-linéarité géométrique, contact par pénalité entre la tête d'aube et l'alésage du carter. La rotation est imposée à l'alésage du moyeu, le carter est encastré, et la fenêtre de calcul couvre 2,5 ms.

### Vérifications

- Contrainte centrifuge à la base de l'aube : σ = ρ Ω² (R_t² − R_h²)/2 = 4 430 × 900,6² × (0,075² − 0,030²)/2 = **8,5 MPa**. COMSOL donne 7 à 19 MPa avant le contact, l'écart venant de l'amplification dynamique.
- Rotation : la corde parcourue en 2,5 ms vaut c = 2R sin(θ/2) avec θ = 129°, soit **135,4 mm**. COMSOL donne 136,2 mm.

### Résultat

- Pendant le frottement, les pics de contrainte atteignent **930 à 1 190 MPa**, au-dessus de Re = 880 MPa : la tête d'aube plastifie.
- Ordre de grandeur : la compression de l'aube E·δ/L vaut **760 MPa**.

**Conclusion.** Le contact rotor/stator est inacceptable sans protection. Il faut garder la critique éloignée du service et intégrer un abradable dans le carter.

**Limites.** Matériau élastique, frottement non modélisé, excentricité imposée à partir du résultat de A au lieu d'un couplage rotor/stator complet.

---

## Fichiers

| Fichier | Contenu |
|---|---|
| `scripts/E15_A_build_1_geometrie.java`, `scripts/E15_A_build_2_physique.java` | Scripts COMSOL de reconstruction de A (base de géométrie et de physique) |
| `results/` | Animations, courbes, données de la réponse au balourd (A_reponse.txt) |
