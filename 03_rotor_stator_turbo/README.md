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
| Pétrole et gaz | Compresseurs centrifuges | Marge sur la vitesse critique (norme API 684) |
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

### 4.1 Définitions

**Balourd.** Un rotor est dit déséquilibré quand son centre de masse $`G`$ ne se trouve pas exactement sur son axe de rotation. La distance entre les deux est l'**excentricité** $`e`$. En tournant, cette masse décentrée crée une force centrifuge qui tourne avec l'arbre : c'est la **force de balourd**. Elle existe sur toute machine réelle, car aucune pièce n'est parfaitement usinée ni parfaitement homogène. Les normes d'équilibrage (ISO 21940) fixent l'excentricité admissible par une classe de qualité, par exemple G2.5.

**Flexion dynamique.** La force de balourd s'applique au disque, au milieu de l'arbre. L'arbre, maintenu par les deux paliers, fléchit comme une poutre sur deux appuis. Comme la force tourne, la flèche tourne aussi : l'arbre reste cintré et tourne sur lui-même dans cette position.

**Fréquence propre.** C'est la fréquence à laquelle une structure vibre naturellement si on l'écarte de sa position puis qu'on la lâche. Elle dépend de sa raideur et de sa masse : $`f = \frac{1}{2\pi}\sqrt{k/m}`$.

**Résonance.** Quand une force périodique excite une structure à l'une de ses fréquences propres, chaque cycle ajoute de l'énergie au précédent. L'amplitude grandit alors fortement, et seul l'amortissement la limite.

**Vitesse critique.** C'est la vitesse de rotation à laquelle la fréquence de rotation du rotor est égale à une fréquence propre de flexion. Le balourd excite alors l'arbre exactement à résonance. La vitesse critique s'obtient par $`N_c = 60\,f_1`$, avec $`N_c`$ en tr/min et $`f_1`$ la première fréquence propre de flexion en Hz.

**Orbite.** C'est la trajectoire décrite par le centre de l'arbre (ou du disque) dans le plan perpendiculaire à l'axe. Si les supports ont la même raideur dans toutes les directions, l'orbite est un cercle parcouru dans le sens de rotation : on parle de **précession directe**. Son rayon est l'amplitude de vibration à comparer au jeu radial.

### 4.2 Phénomènes observés sur le modèle simulé

| Phénomène | Ce qu'on voit sur l'animation | Valeur calculée |
|---|---|---|
| **Balourd** | Le point $`G`$ est décalé de l'axe de rotation | $`e = 20~\mu\text{m}`$, force de 45 N à 8 600 tr/min |
| **Flexion dynamique de l'arbre** | L'arbre se cintre : maximum au disque, minimum aux paliers | 70 µm au disque, 15 µm aux paliers |
| **Résonance et vitesse critique** | L'amplitude croît fortement à l'approche de 9 530 tr/min (courbe en 7.2) | orbite multipliée par 7,7 entre 8 600 tr/min et la vitesse critique |
| **Orbite** | Le centre du disque décrit un cercle (encart) | rayon 70 µm en service, 542 µm à la vitesse critique |

### 4.3 Lecture des couleurs de l'animation

**Ce que représente la couleur :** l'amplitude de vibration $`U`$ (en µm), c'est-à-dire de combien chaque point s'écarte de sa position de repos, de 0 µm (bleu) à 80 µm (rouge). Ce n'est **ni une contrainte, ni un endommagement**.

| Zone | Couleur | Amplitude | Signification mécanique | Signification technologique |
|---|---|---|---|---|
| Disque | Rouge uniforme | ≈ 70 µm | Le disque est beaucoup plus raide que l'arbre : il ne se déforme pas, il est **déplacé d'un bloc** par la flexion de l'arbre | C'est le point qui s'approche le plus du carter : c'est là qu'il faut comparer l'amplitude au jeu |
| Arbre | Dégradé du rouge au bleu | 70 → 15 µm | Profil de flèche d'une poutre sur deux appuis : maximum au milieu, minimum aux paliers | L'arbre travaille en **flexion alternée** : chaque point de sa surface passe en traction puis en compression à chaque tour, ce qui le sollicite en fatigue |
| Paliers et platines | Bleu | ≈ 15 µm | La suspension absorbe le mouvement : les supports bougent 5 fois moins que le disque | Peu d'effort transmis au socle et aux fondations : bon filtrage des vibrations |
| Socle et bâti | Gris | 0 | Hors calcul (représentation) | |

**Le rouge est-il dangereux ?** Pas en lui-même. Le rouge signifie seulement « proche du maximum de l'échelle choisie (80 µm) ». Le vrai critère est le rapport entre l'orbite et le jeu roue/carter :

```math
\frac{X_1}{j} = \frac{70~\mu\text{m}}{500~\mu\text{m}} = 14~\%
```

À 8 600 tr/min, le disque utilise donc 14 % du jeu disponible : le fonctionnement est sûr. Avec une échelle de couleur réglée de 0 au jeu (500 µm), le même disque apparaîtrait bleu clair. En revanche, à la vitesse critique, l'orbite (542 µm) dépasserait le haut de cette échelle : c'est là que se trouve le danger.

## 5. Construction du modèle A dans COMSOL

### 5.1 Géométrie 3D

La géométrie a été construite et paramétrée dans COMSOL, puis assemblée en deux groupes : l'ensemble mobile (rotor, roulements, paliers, platines) et la représentation fixe (socle, ressorts, amortisseurs, bâti).

| Modèle 3D | Maillage |
|---|---|
| ![Modèle 3D](results/A_modele_3D.png) | ![Maillage](results/A_maillage.png) |
| Gris clair : rotor. Bleu : supports. Gris foncé : représentation fixe | Tétraèdres, 76 266 éléments |

**Lecture du maillage :** les mailles sont fines sur les paliers, les ressorts et les amortisseurs, petites pièces qui fixent la raideur des supports, donc les vitesses critiques. L'arbre et le disque, de forme simple, ont des mailles plus grandes, et le socle encore plus. Pour une étude de vibrations, le maillage doit surtout reproduire la masse et la raideur de chaque pièce : un écart de raideur des supports se retrouverait directement sur la vitesse critique prédite.

| Composant | Dimensions | Choix |
|---|---|---|
| Arbre | Ø20 mm, longueur 330 mm, entraxe des paliers 300 mm | Arbre flexible du modèle de Jeffcott |
| Disque | Ø150 × 20 mm, au milieu de l'arbre | Masse principale, porte le balourd |
| Palier à semelle | UCP204 : H = 33,3 mm ; L = 127 mm ; J = 95 mm ; A = 38 mm ; H1 = 14 mm ; H2 = 65 mm | Cotes du catalogue Schaeffler |
| Roulement | UC204 : d = 20 mm ; D = 47 mm ; B = 31 mm | Bague intérieure, rangée de billes, bague extérieure |
| Platines et bâti | Platine 70 × 160 × 20 mm, bâti de guidage à fenêtre | Supports suspendus guidés |
| Suspension | 2 ressorts hélicoïdaux + 1 amortisseur par support | Souplesse et amortissement des supports |

Le logement du palier est dégagé autour de la bague intérieure : seule la bague extérieure appuie, comme sur un montage réel. Sans ce dégagement, l'arbre était encastré et la fréquence propre doublait.

### 5.2 Matériaux

| Composant | Matériau | Propriétés |
|---|---|---|
| Arbre, disque, paliers, platines | Acier | $`E = 210`$ GPa ; $`\nu = 0{,}3`$ ; $`\rho = 7\,850`$ kg/m³ |
| Rangée de billes | Couche équivalente orthotrope (repère cylindrique) | $`E_r = 20`$ GPa en radial, cisaillement 1 000 fois plus faible : elle guide l'arbre sans l'encastrer |

### 5.3 Physique, liaisons et conditions aux limites

Interface : **Mécanique du solide**, en domaine fréquentiel.

| Élément | Condition dans COMSOL | Rôle |
|---|---|---|
| Socle, bâti, ressorts, amortisseurs | Hors physique, représentation | Leur effet est porté par la loi de suspension |
| Supports (palier + platine + vis) | Matériau rigide, rotation bloquée | Le bâti de guidage n'autorise qu'une translation |
| Suspension | Attache par ressort sous chaque platine : $`k`$ en $`y`$ et $`z`$, $`10^8`$ N/m en axial, amortissement $`c`$ | Ressorts + amortisseur |
| Roulements | Bague extérieure liée au logement, bague intérieure liée à l'arbre | Guidage radial, rotation libre |
| Disque | Solidaire de l'arbre | Tourne avec l'arbre |

### 5.4 Chargement

Le balourd est appliqué comme une force volumique tournante sur le disque :

```math
\vec f_v = \rho\, e\, \Omega^2 \left(\vec e_y - i\,\vec e_z\right)
```

La partie imaginaire décale la composante $`z`$ d'un quart de tour : la force tourne avec l'arbre.

### 5.5 Études numériques

| Étude | Réglage | But |
|---|---|---|
| Fréquences propres | 10 modes, recherche autour de 20 Hz | Identifier les modes et la vitesse critique |
| Domaine fréquentiel | 35 fréquences de 100 à 215 Hz (6 000 à 12 900 tr/min), raffinées autour de la vitesse critique | Courbe d'amplitude en fonction de la vitesse |

### 5.6 Paramètres du problème

| Symbole | Expression | Valeur | Description |
|---|---|---|---|
| $`L`$ | donnée | 0,300 m | Entraxe des paliers |
| $`d`$ | donnée | 20 mm | Diamètre de l'arbre |
| $`E`$ | donnée | 210 GPa | Module d'Young de l'acier |
| $`m_d`$ | relevé COMSOL | 2,774 kg | Masse du disque |
| $`m_a`$ | relevé COMSOL | 0,912 kg | Masse de l'arbre et des bagues intérieures hors disque |
| $`m_s`$ | relevé COMSOL | 5,577 kg | Masse des deux supports suspendus |
| $`k`$ | donnée | $`1\times10^{7}`$ N/m | Raideur radiale de suspension d'un support |
| $`c`$ | donnée | 1 000 N·s/m | Amortissement radial d'un support |
| $`e`$ | donnée | 20 µm | Excentricité du centre de masse (qualité d'équilibrage ≈ G2.5) |
| $`N`$ | donnée | 8 600 tr/min | Vitesse de service |
| $`\Omega`$ | $`2\pi N/60`$ | 900,6 rad/s | Vitesse angulaire de service |
| $`j`$ | donnée | 0,5 mm | Jeu radial roue/carter |

## 6. Formulations mathématiques (étude A)

### 6.1 Équation du mouvement

```math
\mathbf{M}\,\ddot{\mathbf{q}} + \mathbf{C}\,\dot{\mathbf{q}} + \mathbf{K}\,\mathbf{q} = \mathbf{F}(t)
```

$`\mathbf{M}`$ : matrice de masse (kg), $`\mathbf{C}`$ : matrice d'amortissement (N·s/m), $`\mathbf{K}`$ : matrice de raideur (N/m), $`\mathbf{q}`$ : vecteur des déplacements (m), $`\mathbf{F}`$ : vecteur des forces (N). C'est l'équation que COMSOL résout sur le modèle 3D.

### 6.2 Force de balourd

```math
F_u = m_d\, e\, \Omega^2 = 2{,}774 \times 20\cdot10^{-6} \times 900{,}6^2 = 45{,}0~\text{N}
```

Elle croît avec $`\Omega^2`$ : doubler la vitesse quadruple la force.

### 6.3 Loi de suspension

```math
F_s = -k\,u - c\,\dot u
```

$`u`$ : déplacement du support (m). Le ressort rappelle le support, l'amortisseur dissipe l'énergie et limite le pic de résonance.

### 6.4 Modèle équivalent à deux masses

Pour vérifier COMSOL, le banc est ramené à deux masses : le disque ($`m_1`$), porté par l'arbre de raideur $`k_a`$, et les supports ($`m_2`$), portés par la suspension de raideur $`2k`$.

| Symbole | Expression | Valeur | Description |
|---|---|---|---|
| $`I`$ | $`\dfrac{\pi d^4}{64}`$ | $`7{,}85\times10^{-9}`$ m⁴ | Moment quadratique de l'arbre |
| $`k_J`$ | $`\dfrac{48\,E\,I}{L^3}`$ | $`2{,}93\times10^{6}`$ N/m | Raideur de Jeffcott (arbre sur appuis simples) |
| $`f_r`$ | relevé COMSOL, supports bloqués | 181,2 Hz | Fréquence du rotor sur appuis rigides |
| $`m_1`$ | $`m_d + \dfrac{17}{35}\,m_a`$ | 3,217 kg | Masse équivalente du disque |
| $`m_2`$ | $`m_s + \dfrac{18}{35}\,m_a`$ | 6,046 kg | Masse équivalente des supports |
| $`k_a`$ | $`m_1\,(2\pi f_r)^2`$ | $`4{,}17\times10^{6}`$ N/m | Raideur réelle de l'arbre, plus forte que $`k_J`$ car le disque et les bagues raidissent la portée |

Matrices de masse, de raideur et d'amortissement :

```math
\mathbf{M} =
\begin{bmatrix}
m_1 & 0 \\
0 & m_2
\end{bmatrix}
\qquad
\mathbf{K} =
\begin{bmatrix}
k_a & -k_a \\
-k_a & k_a + 2k
\end{bmatrix}
\qquad
\mathbf{C} =
\begin{bmatrix}
0 & 0 \\
0 & 2c
\end{bmatrix}
```

### 6.5 Fréquences propres

```math
\det\left(\mathbf{K} - \omega^2\,\mathbf{M}\right) = 0
\quad\Longrightarrow\quad
f_i = \frac{\omega_i}{2\pi}
```

### 6.6 Orbite forcée du disque

```math
\begin{bmatrix} X_1 \\ X_2 \end{bmatrix}
=
\left(\mathbf{K} + i\,\Omega\,\mathbf{C} - \Omega^2\,\mathbf{M}\right)^{-1}
\begin{bmatrix} F_u \\ 0 \end{bmatrix}
```

Le module de $`X_1`$ donne le rayon d'orbite du disque, celui de $`X_2`$ l'amplitude des supports.

## 7. Résultats et interprétations (étude A)

### 7.1 Comparaison analytique et COMSOL

| Grandeur | Analytique | COMSOL | Écart |
|---|---|---|---|
| Première fréquence propre de flexion $`f_1`$ | 159,0 Hz | 158,9 Hz | 0,1 % |
| Vitesse critique $`N_c`$ | 9 540 tr/min | 9 530 tr/min | 0,1 % |
| Deuxième fréquence propre $`f_2`$ (supports en opposition) | 329,9 Hz | 330,4 Hz | 0,2 % |
| Orbite du disque $`X_1`$ à 8 600 tr/min | 67 µm | 70 µm | 4,5 % |
| Orbite du disque $`X_1`$ à la vitesse critique | 530 µm | 542 µm | 2,2 % |

Les écarts restent sous 5 % : le modèle 3D est cohérent avec la théorie.

### 7.2 Réponse au balourd

![Réponse au balourd](results/A_reponse_balourd.png)

*Amplitude du disque et du palier en fonction de la vitesse, $`e = 20~\mu\text{m}`$.*

**Lecture technologique :**
* À 8 600 tr/min l'orbite vaut 0,07 mm, sept fois moins que le jeu : le fonctionnement nominal est sûr.
* La vitesse critique n'est qu'à 11 % au-dessus du service. La norme API 684 demande au moins 15 % : la conception n'est **pas conforme** à cette règle.
* Au passage de la vitesse critique, l'orbite atteint 0,54 mm et dépasse le jeu : **un contact roue/carter devient possible**.
* Le palier ne bouge que de 15 µm en service : la suspension filtre bien les efforts transmis au socle.

**Prédiction :** l'orbite est proportionnelle à $`e`$. Si l'équilibrage se dégrade de G2.5 à G6.3 (usure, encrassement, perte d'une masselotte), $`e`$ est multiplié par 2,5 environ : l'orbite en service passerait à environ 0,18 mm, et une survitesse de 10 % amènerait le contact.

### 7.3 Modèle optimisé : arbre Ø23

La raideur de flexion varie en $`d^4`$ : passer de Ø20 à Ø23 la multiplie par $`(23/20)^4 = 1{,}75`$, pour seulement 32 % de masse d'arbre en plus. Le modèle optimisé a été recalculé entièrement dans COMSOL.

![Animation du modèle optimisé Ø23](results/A_rotor_Jeffcott_D23.gif)

*Modèle optimisé à 8 600 tr/min, avec la même vue, la même échelle de couleur (0 à 80 µm) et la même amplification de la déformée (×150) que l'animation du Ø20. Encart : orbite de 24 µm, comparée au jeu de 500 µm.*

**Lecture de l'animation :**
* **Disque vert-cyan au lieu de rouge :** son amplitude tombe à 24 µm, au tiers bas de l'échelle. Le disque se déplace toujours d'un bloc, mais 2,9 fois moins.
* **Arbre plus uniforme :** la flèche est plus faible, et l'écart de couleur entre le milieu de l'arbre et les paliers se réduit. La flexion alternée, donc la fatigue de l'arbre, diminue.
* **Paliers toujours bleus :** la suspension isole toujours les supports, et le socle reçoit peu d'effort.
* **Orbite presque réduite à un point dans l'encart :** le disque n'utilise que 5 % du jeu. Il reste une grande réserve avant le contact, même si l'équilibrage se dégrade.

![Comparaison Ø20 et Ø23](results/A_comparaison_D20_D23.png)

*Même échelle de couleur (0 à 80 µm) et même amplification de la déformée : à 8 600 tr/min, le disque passe du rouge (70 µm) au vert (24 µm).*

**Ce que signifie le changement de couleur :**
* **Mécaniquement :** le disque vibre 2,9 fois moins. L'arbre Ø23 est 1,75 fois plus raide en flexion, donc sa vitesse critique s'éloigne de la vitesse de service. L'amplification dynamique, c'est-à-dire le facteur entre la flèche dynamique et la flèche statique, diminue fortement. Sur un modèle simplifié à un degré de liberté, $`A = \dfrac{1}{1 - (N/N_c)^2}`$ passe de 5,4 ($`N/N_c = 0{,}90`$) à 2,7 ($`N/N_c = 0{,}79`$).
* **Pour l'arbre :** la flexion alternée diminue, donc la sollicitation en fatigue aussi.
* **Pour le jeu :** le disque n'utilise plus que 5 % du jeu en service (24 µm sur 500 µm), contre 14 % auparavant.
* **Technologiquement :** les roulements et la suspension reçoivent des efforts plus faibles, ce qui allonge leur durée de vie. La machine est moins bruyante, et elle tolère mieux une dégradation de l'équilibrage avant d'atteindre une alarme vibratoire.
* **Ce qui ne change pas :** la couleur des paliers reste bleue. Les supports étaient déjà bien isolés par la suspension.

![Comparaison des réponses](results/A_comparaison_reponse.png)

*La zone orange marque ±15 % autour du service : aucune vitesse critique ne doit s'y trouver.*

| Grandeur | Ø20 (initial) | Ø23 (optimisé) | Gain |
|---|---|---|---|
| $`f_1`$ (COMSOL) | 158,9 Hz | **180,5 Hz** | +14 % |
| $`N_c`$ | 9 530 tr/min | **10 830 tr/min** | +1 300 tr/min |
| Marge $`(N_c - N)/N`$ | 11 % | **26 %** | conforme API 684 |
| Orbite à 8 600 tr/min | 70 µm | **24 µm** | divisée par 2,9 |
| Orbite à la vitesse critique | 542 µm | **256 µm** | divisée par 2,1 |
| Verdict au passage de la vitesse critique | **contact possible** | **pas de contact** | |

Le modèle à deux masses prévoyait 184,1 Hz pour le Ø23 : l'écart avec COMSOL est de 2 %.

**Lecture technologique :** avec l'arbre Ø23, la machine peut traverser sa vitesse critique sans toucher le carter. La marge de 26 % laisse de la place pour une survitesse ou une dérive de l'équilibrage. Ø23 n'est pas un alésage de roulement normalisé : en pratique, je retiendrais un arbre Ø25 avec des paliers UCP205, encore plus raide, à vérifier par le même calcul.

---

## 8. Étude B : interaction rotor-stator

Question : **que subissent les aubes si l'orbite dépasse le jeu ?** Cette étude est un **scénario de contact à excentricité imposée**. L'excentricité de 0,8 mm est supérieure au jeu de 0,5 mm, comme au passage de la vitesse critique en étude A. Ce n'est pas un couplage dynamique direct avec l'étude A.

![Animation de l'étude B](results/B_rotor_stator.gif)

*Roue à 6 aubes tournant à 8 600 tr/min dans son carter. Couleur : contrainte de von Mises en MPa, de 0 à $`R_e = 880`$ MPa.*

**Lecture des couleurs de l'animation :** ici, contrairement à l'étude A, la couleur représente une **contrainte**, donc le risque pour le matériau. Le haut de l'échelle est volontairement fixé à la limite d'élasticité $`R_e`$ : une zone rouge signifie que le matériau est à sa limite ou l'a dépassée.

| Instant | Couleur | Signification mécanique | Signification technologique |
|---|---|---|---|
| Avant le contact | Bleu sur toute la roue | Seul l'effort centrifuge agit, 7 à 19 MPa, soit 1 à 2 % de $`R_e`$ | En fonctionnement normal, les aubes sont très peu sollicitées |
| Au contact | Taches rouges en tête et en pied de l'aube qui frotte | Choc local : la tête d'aube est poussée et l'aube fléchit comme une poutre encastrée dans le moyeu ; pics de 930 à 1 190 MPa, supérieurs à $`R_e`$ | Plastification locale probable : la tête d'aube s'écrase, le pied d'aube devient un site d'amorçage de fissure |
| Après le contact | Retour au bleu, avec des oscillations | L'aube vibre librement après le choc | Chaque frottement répété ajoute un cycle de fatigue |
| Carter | Bleu avec des points vifs au contact | Le carter, plus massif, reçoit des chocs locaux | Usure ou rayure de l'alésage : c'est ce que limite un revêtement abradable |

**Définitions utiles :**
* **Rotor / stator :** le rotor est la partie qui tourne (ici la roue), le stator la partie fixe (ici le carter).
* **Contact rotor-stator :** frottement des têtes d'aubes sur le carter quand l'orbite dépasse le jeu radial.
* **Contrainte de von Mises :** contrainte équivalente qui résume l'état de contrainte 3D en une seule valeur, comparable à la limite d'élasticité.
* **Limite d'élasticité $`R_e`$ :** contrainte au-delà de laquelle le matériau garde une déformation permanente (plastification).

## 9. Construction du modèle B dans COMSOL

| Modèle 3D | Maillage |
|---|---|
| ![Modèle 3D B](results/B_modele_3D.png) | ![Maillage B](results/B_maillage.png) |
| Gris : roue (moyeu + 6 aubes). Bleu : carter | Tétraèdres, 31 573 éléments |

**Lecture du maillage :** les mailles sont les plus fines dans le moyeu et à la base des aubes, là où la force centrifuge crée la contrainte maximale. Les aubes minces sont maillées sur leur épaisseur pour bien décrire leur flexion, et la jante extérieure a des mailles plus grandes. Un maillage trop grossier à la base des aubes sous-estimerait le pic de contrainte, donc la marge avant rupture.

| Intervention | Ce qui a été fait | Pourquoi |
|---|---|---|
| Géométrie | Moyeu (rayon 30 mm, alésage de rayon 10 mm), 6 aubes de 3 mm, carter annulaire (rayon intérieur 75,5 mm, extérieur 85 mm) | Roue simplifiée, jeu radial de 0,5 mm |
| Matériaux | Roue en Ti-6Al-4V, carter en acier | Matériau typique des roues de compresseur |
| Physique | **Dynamique explicite**, non-linéarité géométrique | La roue tourne de 129° : grande rotation, contact rapide |
| Rotation | Déplacement imposé à l'alésage : rotation $`\Omega`$ + excentricité $`e_0`$ atteinte en 0,4 ms | Arbre qui tourne et décrit son orbite |
| Vitesse initiale | Champ de vitesse de rotation sur la roue | Éviter un choc artificiel au démarrage |
| Carter | Encastré sur sa face extérieure | Stator fixé au bâti |
| Contact | Paire tête d'aube / alésage du carter, **méthode de pénalité** (facteur 0,01) | Le contact apparaît dès que la tête d'aube atteint le carter |
| Résolution | Temps de 0 à 2,5 ms, sortie tous les 0,025 ms | Couvrir l'approche, le contact et la rotation |

| Symbole | Expression | Valeur | Description |
|---|---|---|---|
| $`R_h`$ | donnée | 30 mm | Rayon du moyeu |
| $`R_t`$ | donnée | 75 mm | Rayon en tête d'aube |
| $`e_0`$ | donnée | 0,8 mm | Excentricité imposée |
| $`N`$ | donnée | 8 600 tr/min | Vitesse de rotation |
| $`\Omega`$ | $`2\pi N/60`$ | 900,6 rad/s | Vitesse angulaire |
| $`t_f`$ | donnée | 2,5 ms | Durée simulée |
| $`E`$ | donnée | 114 GPa | Module d'Young du Ti-6Al-4V |
| $`\rho`$ | donnée | 4 430 kg/m³ | Masse volumique du Ti-6Al-4V |
| $`R_e`$ | donnée | 880 MPa | Limite d'élasticité du Ti-6Al-4V |

## 10. Formulations mathématiques (étude B)

### 10.1 Contrainte centrifuge à la base de l'aube

```math
\sigma_c = \frac{\rho\,\Omega^2}{2}\left(R_t^2 - R_h^2\right)
= \frac{4\,430 \times 900{,}6^2}{2}\left(0{,}075^2 - 0{,}030^2\right)
= 8{,}5~\text{MPa}
```

Elle donne le niveau de contrainte attendu avant contact.

### 10.2 Contrôle de la rotation

```math
\theta = \Omega\, t_f = 129^\circ
\qquad
c_\theta = 2\,R_t \sin\!\left(\frac{\theta}{2}\right) = 135{,}4~\text{mm}
```

$`c_\theta`$ : corde parcourue par la tête d'aube, comparée au déplacement calculé par COMSOL.

### 10.3 Critère de résistance

```math
\sigma_{VM} \le R_e
```

$`\sigma_{VM}`$ : contrainte équivalente de von Mises. Au-delà de $`R_e`$, le matériau plastifie.

## 11. Résultats et interprétations (étude B)

![Vue légendée de l'étude B](results/B_vue_legendee.png)

| Grandeur | Analytique | COMSOL | Interprétation |
|---|---|---|---|
| Contrainte avant contact | $`\sigma_c = 8{,}5`$ MPa | 7 à 19 MPa | Effort centrifuge seul, amplifié par la dynamique |
| Corde parcourue en 2,5 ms | $`c_\theta = 135{,}4`$ mm | 136,2 mm (écart 0,6 %) | La rotation imposée est correcte |
| Pics pendant le contact | | **930 à 1 190 MPa** | Supérieurs à $`R_e = 880`$ MPa |

**Lecture technologique :**
* Avant le contact, l'aube travaille à 1 à 2 % de sa limite : l'effort centrifuge seul ne pose aucun problème.
* Pendant le contact, les pics dépassent $`R_e`$ de 6 à 35 % : la tête d'aube **risque une plastification locale**.
* Le calcul est élastique : il signale le risque mais ne donne pas la déformation permanente réelle.

**Prédiction industrielle :** des frottements répétés à chaque passage de la vitesse critique arrondiraient la tête d'aube, ouvriraient le jeu et feraient chuter le rendement du compresseur. À terme, ils pourraient amorcer une fissure de fatigue en pied d'aube.

---

## 12. Bilan technique et limites

| Étude | Conclusion |
|---|---|
| A | Service sûr (0,07 mm), mais vitesse critique trop proche (11 %) ; contact possible à son passage |
| A optimisée | Arbre Ø23 : vitesse critique à 10 830 tr/min (marge 26 %), plus de contact même à la vitesse critique |
| B | Si le contact a lieu, les pics (930 à 1 190 MPa) dépassent $`R_e`$ : risque de plastification des têtes d'aubes |

**Autres solutions possibles :** meilleur équilibrage (qualité G1, orbite divisée par environ 3), paliers amortis, revêtement abradable dans le carter, passage rapide de la vitesse critique au démarrage.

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
* Python : pilotage de COMSOL avec MPh, modèle analytique à deux masses (NumPy), graphiques et animations (Matplotlib, Pillow).

| Fichier | Contenu |
|---|---|
| `scripts/E15_modele_deux_masses.py` | Vérification analytique : matrices M, K, C, fréquences propres, orbite, arbre Ø20 et Ø23 |
| `scripts/E15_A_modele_rotor.py` | Construction du modèle A dans COMSOL depuis Python (bibliothèque MPh) : paramètres, géométrie, matériaux, physique, maillage, études |
| `results/A_reponse.txt`, `results/A_reponse_D23.txt` | Réponse au balourd : fréquence, amplitudes, phases (Ø20 et Ø23) |
