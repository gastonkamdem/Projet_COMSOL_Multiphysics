# E15 : Dynamique des rotors et interaction rotor-stator

**Logiciel :** COMSOL Multiphysics 2027
**Domaine :** mécanique des structures, dynamique des rotors, simulation numérique

## 1. Présentation du projet

J'ai étudié deux phénomènes qui pilotent la durée de vie des machines tournantes :

* **Étude A :** la réponse d'un rotor à son balourd et le risque de résonance.
* **Étude B :** le contact entre une roue aubagée en rotation et son carter, et ses conséquences sur la résistance des aubes.

Les deux modèles ont été construits entièrement dans COMSOL, puis vérifiés par un calcul analytique.

## 2. Contexte et applications industrielles

| Secteur | Machines concernées | Enjeu |
|---|---|---|
| Énergie | Turbines à gaz, alternateurs | Passage des vitesses critiques au démarrage |
| Aéronautique | Turboréacteurs, turbopropulseurs | Contact aube/carter, certification |
| Pétrole et gaz | Compresseurs centrifuges | Marge sur la critique (norme API 684) |
| Automobile | Turbocompresseurs | Jeu roue/carter, rotation à très haute vitesse |
| Industrie | Pompes, ventilateurs, broches | Vibrations, usure des paliers |

## 3. Objectifs et démarche générale

| Question | Étude |
|---|---|
| Le rotor peut-il tourner à 8 600 tr/min sans vibrations excessives ni contact ? | A |
| Que subissent les aubes si le contact a lieu ? | B |

Démarche : géométrie 3D, matériaux, physique, liaisons, conditions aux limites, chargement, maillage, études, puis vérification analytique et proposition d'une solution chiffrée.

---

## 4. Étude A : comportement dynamique du rotor

Le **rotor de Jeffcott** est le modèle de base de la dynamique des rotors : un arbre flexible, un disque au milieu et deux paliers. Je l'ai adapté à un banc réaliste, avec des paliers normalisés posés sur des **supports suspendus et amortis**.

![Animation de l'étude A](results/A_rotor_Jeffcott.gif)

*Réponse au balourd à 8 600 tr/min. Couleur : amplitude de vibration en µm. Déformée amplifiée 150 fois. Encart : orbite du centre du disque.*

### Phénomènes observés

| Phénomène | Ce qu'on voit | Explication mécanique |
|---|---|---|
| **Balourd** | Le centre de masse G n'est pas sur l'axe de rotation | L'excentricité e crée une force centrifuge qui tourne avec l'arbre |
| **Flexion dynamique de l'arbre** | L'arbre se cintre : maximum au disque, minimum aux paliers | La force de balourd fléchit l'arbre entre ses deux appuis |
| **Résonance et vitesse critique** | L'amplitude croît fortement quand on approche 9 530 tr/min | La fréquence de rotation rejoint la fréquence propre de flexion |
| **Trajectoire orbitale** | Le centre du disque décrit un cercle | L'arbre fléchi tourne sur lui-même : son centre suit une orbite, ici circulaire car les supports ont la même raideur en y et z |

**Lecture de la couleur :** le disque est uniformément rouge parce qu'il est rigide et se déplace d'un bloc de 70 µm, en haut de l'échelle de 0 à 80 µm. Le rouge indique une **amplitude de déplacement**, pas une contrainte ni une rupture.

## 5. Construction du modèle A dans COMSOL

### 5.1 Géométrie 3D

La géométrie a été construite et paramétrée dans COMSOL, puis assemblée en deux groupes : l'ensemble mobile (rotor, roulements, paliers, platines) et la représentation fixe (socle, ressorts, amortisseurs, bâti).

| Modèle 3D | Maillage |
|---|---|
| ![Modèle 3D](results/A_modele_3D.png) | ![Maillage](results/A_maillage.png) |
| Gris clair : rotor. Bleu : supports. Gris foncé : représentation fixe | Tétraèdres, 76 266 éléments |

| Composant | Dimensions | Choix |
|---|---|---|
| Arbre | Ø20 mm, longueur 330 mm, entraxe des paliers L = 300 mm | Arbre flexible du modèle de Jeffcott |
| Disque | Ø150 × 20 mm, au milieu de l'arbre | Masse principale, porte le balourd |
| Palier à semelle | UCP204 : H = 33,3 mm ; L = 127 mm ; J = 95 mm ; A = 38 mm ; H1 = 14 mm ; H2 = 65 mm | Cotes du catalogue Schaeffler |
| Roulement | UC204 : d = 20 mm ; D = 47 mm ; B = 31 mm | Bague intérieure, rangée de billes, bague extérieure |
| Platines et bâti | Platine 70 × 160 × 20 mm, bâti de guidage à fenêtre | Supports suspendus guidés |
| Suspension | 2 ressorts hélicoïdaux + 1 amortisseur par support | Souplesse et amortissement des supports |

Le logement du palier est dégagé autour de la bague intérieure : seule la bague extérieure appuie, comme sur un montage réel. Sans ce dégagement, l'arbre était encastré et la fréquence propre doublait.

### 5.2 Matériaux

| Composant | Matériau | Propriétés |
|---|---|---|
| Arbre, disque, paliers, platines | Acier | E = 210 GPa ; ν = 0,3 ; ρ = 7 850 kg/m³ |
| Rangée de billes | Couche équivalente orthotrope (repère cylindrique) | E_radial = 20 GPa, cisaillement 1 000 fois plus faible : elle guide l'arbre sans l'encastrer |

### 5.3 Physique, liaisons et conditions aux limites

Interface : **Mécanique du solide**, en domaine fréquentiel.

| Élément | Condition dans COMSOL | Rôle |
|---|---|---|
| Socle, bâti, ressorts, amortisseurs | Hors physique, représentation | Leur effet est porté par la loi de suspension |
| Supports (palier + platine + vis) | Matériau rigide, rotation bloquée | Le bâti de guidage n'autorise qu'une translation |
| Suspension | Attache par ressort sous chaque platine : k en y et z, 10⁸ N/m en axial, amortissement c | Ressorts + amortisseur |
| Roulements | Bague extérieure liée au logement, bague intérieure liée à l'arbre | Guidage radial, rotation libre |
| Disque | Solidaire de l'arbre | Tourne avec l'arbre |

### 5.4 Chargement

Le balourd est appliqué comme une force volumique tournante sur le disque : $f_v = \rho\,e\,\Omega^2\,(\vec e_y - i\,\vec e_z)$. La partie imaginaire décale la composante z d'un quart de tour : la force tourne avec l'arbre.

### 5.5 Études numériques

| Étude | Réglage | But |
|---|---|---|
| Fréquences propres | 10 modes, recherche autour de 20 Hz | Identifier les modes et la vitesse critique |
| Domaine fréquentiel | 35 fréquences de 100 à 215 Hz (6 000 à 12 900 tr/min), raffinées autour de la critique | Courbe d'amplitude en fonction de la vitesse |

### 5.6 Paramètres du problème

| Nom | Expression | Valeur | Description |
|---|---|---|---|
| L | donnée | 0,300 m | Entraxe des paliers |
| d | donnée | 20 mm | Diamètre de l'arbre |
| E | donnée | 210 GPa | Module d'Young de l'acier |
| m_d | relevé COMSOL | 2,774 kg | Masse du disque |
| m_a | relevé COMSOL | 0,912 kg | Masse de l'arbre et des bagues intérieures hors disque |
| m_s | relevé COMSOL | 5,577 kg | Masse des deux supports suspendus |
| k | donnée | 1·10⁷ N/m | Raideur radiale de suspension d'un support |
| c | donnée | 1 000 N·s/m | Amortissement radial d'un support |
| e | donnée | 20 µm | Excentricité du centre de masse (qualité d'équilibrage ≈ G2.5) |
| N | donnée | 8 600 tr/min | Vitesse de service |
| Ω | 2πN/60 | 900,6 rad/s | Vitesse angulaire de service |
| j | donnée | 0,5 mm | Jeu radial roue/carter |

## 6. Formulations mathématiques (étude A)

**Équation du mouvement**

$$M\ddot q + C\dot q + K q = F(t)$$

M : matrice de masse (kg), C : matrice d'amortissement (N·s/m), K : matrice de raideur (N/m), q : déplacements (m), F : forces appliquées (N). C'est l'équation que COMSOL résout sur le modèle 3D.

**Force de balourd**

$$F_u = m_d\, e\, \Omega^2$$

À 8 600 tr/min : F_u = 2,774 × 20·10⁻⁶ × 900,6² = **45,0 N**. Elle croît avec Ω² : doubler la vitesse quadruple la force.

**Loi de suspension**

$$F_s = -k\,u - c\,\dot u$$

u : déplacement du support (m). Le ressort rappelle le support, l'amortisseur dissipe l'énergie et limite le pic de résonance.

**Modèle équivalent à deux masses**

| Nom | Expression | Valeur | Description |
|---|---|---|---|
| I | πd⁴/64 | 7,85·10⁻⁹ m⁴ | Moment quadratique de l'arbre |
| k_J | 48EI/L³ | 2,93·10⁶ N/m | Raideur de Jeffcott sur appuis simples |
| f_r | relevé COMSOL, supports bloqués | 181,2 Hz | Fréquence du rotor sur appuis rigides |
| m₁ | m_d + (17/35)·m_a | 3,217 kg | Masse équivalente du disque |
| m₂ | m_s + (18/35)·m_a | 6,046 kg | Masse équivalente des supports |
| k_a | m₁(2πf_r)² | 4,17·10⁶ N/m | Raideur réelle de l'arbre, plus forte que k_J car le disque et les bagues raidissent la portée |

$$M=\begin{bmatrix} m_1 & 0\\ 0 & m_2\end{bmatrix}\qquad K=\begin{bmatrix} k_a & -k_a\\ -k_a & k_a+2k\end{bmatrix}\qquad C=\begin{bmatrix} 0 & 0\\ 0 & 2c\end{bmatrix}$$

**Fréquences propres**

$$\det(K-\omega^2 M)=0$$

**Orbite forcée du disque**

$$X_1 = \left|\left(K + i\Omega C - \Omega^2 M\right)^{-1} F\right|_1 \quad\text{avec}\quad F=\begin{bmatrix}F_u\\0\end{bmatrix}$$

## 7. Résultats et interprétations (étude A)

### 7.1 Comparaison analytique et COMSOL

| Grandeur | Analytique | COMSOL | Écart |
|---|---|---|---|
| 1re fréquence propre (flexion) | 159,0 Hz | 158,9 Hz | 0,1 % |
| 1re vitesse critique | 9 540 tr/min | 9 530 tr/min | 0,1 % |
| 2e fréquence propre (supports en opposition) | 329,9 Hz | 330,4 Hz | 0,2 % |
| Orbite à 8 600 tr/min | 67 µm | 70 µm | 4,5 % |
| Orbite à la résonance | 530 µm | 542 µm | 2,2 % |

Les écarts restent sous 5 % : le modèle 3D est cohérent avec la théorie.

### 7.2 Réponse au balourd

![Réponse au balourd](results/A_reponse_balourd.png)

*Amplitude du disque et du palier en fonction de la vitesse, e = 20 µm.*

**Lecture technologique :**
* À 8 600 tr/min l'orbite vaut 0,07 mm, sept fois moins que le jeu : le fonctionnement nominal est sûr.
* La vitesse critique n'est qu'à 11 % au-dessus du service. La norme API 684 demande au moins 15 % : la conception n'est **pas conforme** à cette règle.
* Au passage de la critique, l'orbite atteint 0,54 mm et dépasse le jeu : **un contact roue/carter devient possible**.
* Le palier ne bouge que de 15 µm en service : la suspension filtre bien les efforts transmis au socle.

**Prédiction :** l'orbite est proportionnelle à e. Si l'équilibrage se dégrade de G2.5 à G6.3 (usure, encrassement, perte d'une masselotte), e est multiplié par 2,5 environ : l'orbite en service passerait à environ 0,18 mm, et une survitesse de 10 % amènerait le contact.

### 7.3 Modèle optimisé : arbre Ø23

La raideur de flexion varie en d⁴ : passer de Ø20 à Ø23 la multiplie par 1,75, pour seulement 32 % de masse d'arbre en plus. Le modèle optimisé a été recalculé entièrement dans COMSOL.

![Comparaison Ø20 et Ø23](results/A_comparaison_D20_D23.png)

*Même échelle de couleur et même déformée : à 8 600 tr/min, le disque passe du rouge (70 µm) au vert (24 µm).*

![Comparaison des réponses](results/A_comparaison_reponse.png)

*La zone orange marque ±15 % autour du service : aucune vitesse critique ne doit s'y trouver.*

| Grandeur | Ø20 (initial) | Ø23 (optimisé) | Gain |
|---|---|---|---|
| 1re fréquence propre (COMSOL) | 158,9 Hz | **180,5 Hz** | +14 % |
| Vitesse critique | 9 530 tr/min | **10 830 tr/min** | +1 300 tr/min |
| Marge sur la critique | 11 % | **26 %** | conforme API 684 |
| Orbite à 8 600 tr/min | 70 µm | **24 µm** | divisée par 2,9 |
| Orbite à la critique | 542 µm | **256 µm** | divisée par 2,1 |
| Verdict au passage de la critique | **contact possible** | **pas de contact** | |

Le modèle à deux masses prévoyait 184,1 Hz pour le Ø23 : l'écart avec COMSOL est de 2 %.

**Lecture technologique :** avec l'arbre Ø23, la machine peut traverser sa critique sans toucher le carter. La marge de 26 % laisse de la place pour une survitesse ou une dérive de l'équilibrage. Ø23 n'est pas un alésage de roulement normalisé : en pratique, je retiendrais un arbre Ø25 avec des paliers UCP205, encore plus raide, à vérifier par le même calcul.

---

## 8. Étude B : interaction rotor-stator

Question : **que subissent les aubes si l'orbite dépasse le jeu ?** Cette étude est un **scénario de contact à excentricité imposée**. L'excentricité de 0,8 mm est supérieure au jeu de 0,5 mm, comme au passage de la critique en étude A. Ce n'est pas un couplage dynamique direct avec l'étude A.

![Animation de l'étude B](results/B_rotor_stator.gif)

*Roue à 6 aubes tournant à 8 600 tr/min dans son carter. Couleur : contrainte de von Mises en MPa, de 0 à Re = 880 MPa.*

## 9. Construction du modèle B dans COMSOL

| Modèle 3D | Maillage |
|---|---|
| ![Modèle 3D B](results/B_modele_3D.png) | ![Maillage B](results/B_maillage.png) |
| Gris : roue (moyeu + 6 aubes). Bleu : carter | Tétraèdres, 31 573 éléments |

| Intervention | Ce qui a été fait | Pourquoi |
|---|---|---|
| Géométrie | Moyeu (rayon 30 mm, alésage de rayon 10 mm), 6 aubes de 3 mm, carter annulaire (rayon intérieur 75,5 mm, extérieur 85 mm) | Roue simplifiée, jeu radial de 0,5 mm |
| Matériaux | Roue en Ti-6Al-4V, carter en acier | Matériau typique des roues de compresseur |
| Physique | **Dynamique explicite**, non-linéarité géométrique | La roue tourne de 129° : grande rotation, contact rapide |
| Rotation | Déplacement imposé à l'alésage : rotation Ω + excentricité e₀ atteinte en 0,4 ms | Arbre qui tourne et décrit son orbite |
| Vitesse initiale | Champ de vitesse de rotation sur la roue | Éviter un choc artificiel au démarrage |
| Carter | Encastré sur sa face extérieure | Stator fixé au bâti |
| Contact | Paire tête d'aube / alésage du carter, **méthode de pénalité** (facteur 0,01) | Le contact apparaît dès que la tête d'aube atteint le carter |
| Résolution | Temps de 0 à 2,5 ms, sortie tous les 0,025 ms | Couvrir l'approche, le contact et la rotation |

| Nom | Expression | Valeur | Description |
|---|---|---|---|
| R_h | donnée | 30 mm | Rayon du moyeu |
| R_t | donnée | 75 mm | Rayon en tête d'aube |
| e₀ | donnée | 0,8 mm | Excentricité imposée |
| N | donnée | 8 600 tr/min | Vitesse de rotation |
| Ω | 2πN/60 | 900,6 rad/s | Vitesse angulaire |
| t_f | donnée | 2,5 ms | Durée simulée |
| E | donnée | 114 GPa | Module d'Young du Ti-6Al-4V |
| ρ | donnée | 4 430 kg/m³ | Masse volumique du Ti-6Al-4V |
| Re | donnée | 880 MPa | Limite d'élasticité du Ti-6Al-4V |

## 10. Formulations mathématiques (étude B)

**Contrainte centrifuge à la base de l'aube**

$$\sigma_c = \frac{\rho\,\Omega^2}{2}\left(R_t^2 - R_h^2\right) = \frac{4\,430 \times 900{,}6^2}{2}\left(0{,}075^2 - 0{,}030^2\right) = 8{,}5\ \text{MPa}$$

Elle donne le niveau de contrainte attendu avant contact.

**Contrôle de la rotation**

$$\theta = \Omega\,t_f = 129^\circ \qquad c_\theta = 2R_t\sin(\theta/2) = 135{,}4\ \text{mm}$$

c_θ : corde parcourue par la tête d'aube, comparée au déplacement calculé.

**Critère de résistance**

$$\sigma_{VM} \le R_e$$

σ_VM : contrainte équivalente de von Mises. Au-delà de Re, le matériau plastifie.

## 11. Résultats et interprétations (étude B)

![Vue légendée de l'étude B](results/B_vue_legendee.png)

| Grandeur | Analytique | COMSOL | Interprétation |
|---|---|---|---|
| Contrainte avant contact | 8,5 MPa | 7 à 19 MPa | Effort centrifuge seul, amplifié par la dynamique |
| Corde parcourue en 2,5 ms | 135,4 mm | 136,2 mm (écart 0,6 %) | La rotation imposée est correcte |
| Pics pendant le contact | | **930 à 1 190 MPa** | Supérieurs à Re = 880 MPa |

**Lecture technologique :**
* Avant le contact, l'aube travaille à 1 à 2 % de sa limite : l'effort centrifuge seul ne pose aucun problème.
* Pendant le contact, les pics dépassent Re de 6 à 35 % : la tête d'aube **risque une plastification locale**.
* Le calcul est élastique : il signale le risque mais ne donne pas la déformation permanente réelle.

**Prédiction industrielle :** des frottements répétés à chaque passage de la critique arrondiraient la tête d'aube, ouvriraient le jeu et feraient chuter le rendement du compresseur. À terme, ils pourraient amorcer une fissure de fatigue en pied d'aube.

---

## 12. Bilan technique et limites

| Étude | Conclusion |
|---|---|
| A | Service sûr (0,07 mm), mais critique trop proche (11 %) ; contact possible au passage de la critique |
| A optimisée | Arbre Ø23 : critique à 10 830 tr/min (marge 26 %), plus de contact même à la critique |
| B | Si le contact a lieu, les pics (930 à 1 190 MPa) dépassent Re : risque de plastification des têtes d'aubes |

**Autres solutions possibles :** meilleur équilibrage (qualité G1, orbite divisée par environ 3), paliers amortis, revêtement abradable dans le carter, passage rapide de la critique au démarrage.

**Limites :**
* Étude A : effet gyroscopique négligé, justifié pour un disque centré. Les ressorts et le bâti sont représentés par une loi équivalente.
* Étude B : matériau élastique, frottement non modélisé, excentricité imposée. Un modèle élastoplastique avec frottement est nécessaire pour chiffrer la déformation permanente.
* Résultats numériques non validés expérimentalement.

## 13. Compétences mobilisées

* Modélisation 3D paramétrée d'un assemblage mécanique avec composants normalisés.
* Dynamique des rotors : balourd, vitesse critique, orbite, analyse modale, réponse en fréquence.
* Modélisation des liaisons : roulement équivalent, suspension ressort-amortisseur, corps rigides guidés.
* Contact en dynamique explicite avec grandes rotations.
* Vérification analytique et optimisation chiffrée d'une conception.

## 14. Environnement logiciel

* COMSOL Multiphysics 2027 : Mécanique du solide, Dynamique explicite.
* Python (NumPy, Matplotlib) : modèle analytique à deux masses et graphiques.

| Fichier | Contenu |
|---|---|
| `scripts/E15_A_build_1_geometrie.java`, `scripts/E15_A_build_2_physique.java` | Scripts COMSOL de reconstruction de la base du modèle A |
| `results/A_reponse.txt`, `results/A_reponse_D23.txt` | Réponse au balourd : fréquence, amplitudes, phases (Ø20 et Ø23) |
