# E02 : Une bride fuit alors que les vis sont serrées

**Logiciel :** COMSOL Multiphysics 2027 (Mécanique du solide)
**Domaine :** assemblages boulonnés, étanchéité, tuyauterie

## 1. Présentation du projet

Sur une ligne d'eau DN100 PN16, une bride fuit pendant l'épreuve hydraulique. Les vis M16 ont pourtant été serrées à la clé dynamométrique au couple prescrit de 100 N·m. J'ai modélisé l'assemblage complet (tube, bride, joint, vis) pour comprendre pourquoi la fuite apparaît et pour proposer une correction chiffrée.

## 2. Contexte et applications industrielles

| Secteur | Assemblages concernés | Enjeu |
|---|---|---|
| Chimie, pétrochimie | Brides de tuyauteries et d'appareils | Fuites de produits dangereux, émissions diffuses |
| Énergie, vapeur | Brides de lignes chaudes | Relaxation du joint, fuites après démarrage |
| Eau, incendie | Réseaux PN10 à PN25 | Épreuves hydrauliques non conformes |
| Agroalimentaire, pharmacie | Raccords démontables | Étanchéité après chaque démontage |

Les fuites de brides sont l'une des premières causes d'arrêt non programmé en maintenance industrielle. La norme EN 1591-1 et la démarche ASME PCC-1 encadrent leur calcul et leur montage.

## 3. Objectifs et démarche

| Question | Réponse cherchée |
|---|---|
| Pourquoi une bride serrée au bon couple peut-elle fuir ? | Lien entre couple, précharge et serrage du joint |
| À quelle pression la fuite apparaît-elle ? | Pression de fuite calculée |
| Comment la supprimer sans changer de bride ? | Solution chiffrée et vérifiée |

Démarche : géométrie 3D, matériaux, liaisons, serrage des vis, mise en pression, critère d'étanchéité, vérification analytique, puis solution.

---

## 4. Le phénomène simulé

![Animation de la mise en pression](results/E02_mise_en_pression.gif)

*Mise en pression de 0 à 40 bar, vue de dessous (bride opposée retirée). À gauche : vis serrées à 100 N·m sur filetage sec. À droite : même couple sur filetage lubrifié. La jauge compare la contrainte moyenne du joint au seuil d'étanchéité.*

### 4.1 Définitions

**Précharge.** C'est l'effort de traction que l'on crée dans une vis en la serrant. La vis s'allonge un peu, comme un ressort tendu, et plaque les deux brides sur le joint. Tout le fonctionnement de l'assemblage repose sur cet effort, pas sur le couple.

**Couple de serrage et coefficient de frottement.** La clé dynamométrique mesure le couple $`T`$, pas la précharge $`F_p`$. Environ 90 % du couple est consommé par le frottement dans le filetage et sous l'écrou. Le coefficient de couple $`K`$ résume ce frottement : un filetage sec ou oxydé a un $`K`$ élevé (≈ 0,3), un filetage lubrifié un $`K`$ faible (≈ 0,15). À couple égal, la précharge peut donc varier du simple au double.

**Contrainte de serrage du joint.** C'est la pression de contact $`\sigma_g`$ entre le joint et les brides. Le joint fibre est un matériau poreux : il n'est étanche que s'il est assez comprimé pour fermer ses pores et épouser les stries des faces de bride.

**Seuil d'étanchéité $`Q_{S,min}`$.** C'est la contrainte minimale que le joint doit conserver en service pour rester étanche à un taux de fuite donné. Elle est mesurée par le fabricant selon la norme EN 13555.

**Effet de fond.** La pression agit sur toute la section intérieure et tend à écarter les deux brides. Cet effort retire de la compression au joint.

**Rotation de bride.** Les vis sont à l'extérieur du joint et la pression agit à l'intérieur : la bride fléchit et pivote légèrement autour du joint. Le bord extérieur du joint est écrasé, le bord intérieur, côté fluide, se décomprime.

**Relaxation du joint.** Sous charge constante, un joint fibre flue : il s'écrase lentement et la précharge des vis diminue de 10 à 30 % dans les premières heures, surtout à chaud.

### 4.2 Phénomènes observés sur le modèle simulé

| Phénomène | Ce qu'on voit | Valeur calculée |
|---|---|---|
| **Précharge insuffisante** | Cas A : anneau surtout noir dès 0 bar | 21,4 kN par vis au lieu de 41,5 kN |
| **Rotation de bride** | Le joint est bien plus serré à l'extérieur qu'à l'intérieur | 6 MPa au bord intérieur, 25 MPa au bord extérieur (cas A) |
| **Effet de fond** | La zone noire s'élargit quand la pression monte | − 16,0 kN sur le joint à 16 bar |
| **Fuite** | La jauge du cas A passe sous le seuil | Pression de fuite : 18 bar |

### 4.3 Lecture des couleurs de l'animation

**Ce que représente la couleur :** la contrainte de compression du joint $`\sigma_g`$, de 15 MPa (bleu clair) à 50 MPa (rouge). **Le noir signale la partie du joint trop peu serrée** ($`\sigma_g < Q_{S,min}`$), par où le fluide peut pénétrer.

| Zone | Couleur | Signification mécanique | Signification technologique |
|---|---|---|---|
| Cas A, bord intérieur | Noir, large | La bride pivote et soulage l'intérieur du joint | Le fluide pénètre dans le joint, la largeur étanche se réduit |
| Cas A, bord extérieur | Bleu clair à vert | Seule une bande étroite reste au-dessus du seuil | Étanchéité tenue par quelques millimètres : à la moindre perte de serrage, fuite |
| Cas B, presque tout l'anneau | Jaune à rouge | Précharge doublée : tout le joint est fortement comprimé | Large réserve d'étanchéité, même à 40 bar |
| Cas B, liseré intérieur | Noir, fin | La rotation de bride existe toujours | Sans conséquence : la largeur étanche reste grande |

**Le noir est-il une fuite ?** Pas à lui seul. Le fluide entre dans la zone noire, mais il ne fuit vers l'extérieur que si la bande encore serrée devient trop étroite. Le critère retenu est donc la **contrainte moyenne** $`Q`$ du joint, affichée par la jauge.

## 5. Construction du modèle dans COMSOL

### 5.1 Géométrie 3D

| Modèle 3D | Maillage |
|---|---|
| ![Modèle 3D](results/E02_modele_3D.png) | ![Maillage](results/E02_maillage.png) |
| Assemblage reconstitué par symétrie (vue en coupe) | 25 888 tétraèdres, 124 578 degrés de liberté |

**Lecture du maillage :** seul le secteur de 22,5° est maillé. Les mailles sont fines là où se joue la fuite : 1,2 mm dans le joint, pour décrire la variation de son serrage sur sa largeur, et 2 mm dans la vis, qui transmet la précharge. La bride et le tube, qui servent surtout de raideur, ont des mailles de 5 mm. Un joint maillé trop grossièrement lisserait la chute de serrage sur son bord intérieur et retarderait la fuite prédite.

| Composant | Dimensions | Choix |
|---|---|---|
| Tube | DN100 : Ø114,3 × 6 mm, 200 mm modélisés | Tube soudé sur la bride |
| Bride | Bride plate EN 1092-1 type 01, PN16 : Ø220 × 20 mm, perçage 8 × Ø18 sur Ø180 | Bride la plus courante sur les réseaux d'eau |
| Joint | Joint plat fibre EN 1514-1 : Ø115 × Ø162 × 2 mm | Joint standard PN16 |
| Vis | 8 × M16 classe 8.8, section résistante 157 mm² | Visserie normalisée de la bride |
| Soudure | Soudure d'angle de 6 mm | Raccordement tube/bride |

**Symétries :** l'assemblage a 8 vis et deux brides identiques. Je ne calcule qu'un secteur de 22,5° (une demi-vis) et une seule bride, coupée au plan médian du joint. COMSOL reconstitue ensuite l'assemblage complet pour l'affichage. Le calcul est 32 fois plus léger, sans perte de précision.

![Secteur calculé dans l'assemblage](results/E02_secteur_dans_assemblage.png)

**Lecture :** le modèle 3D et le maillage sont **le même modèle**. Le secteur maillé (en cyan) est la seule partie réellement calculée ; l'assemblage gris est son image, reconstituée par COMSOL par rotation (16 secteurs) puis par miroir (deuxième bride). Toutes les vues en couleur de cette note (animation, coupe, joint vu de dessous) sont donc tracées à partir de la même solution que les graphes. J'ai relu les résultats directement dans le fichier COMSOL enregistré : précharge 21,46 kN (A) et 41,57 kN (B), serrage moyen du joint 16,77 → 15,20 MPa à 16 bar (A) et 32,40 MPa au montage (B), conformes aux valeurs publiées à 0,2 % près.

### 5.2 Matériaux

| Composant | Matériau | Propriétés |
|---|---|---|
| Bride, tube | Acier P250GH | $`E = 210`$ GPa ; $`\nu = 0{,}3`$ |
| Vis | Acier classe 8.8 | $`E = 210`$ GPa ; $`R_e = 640`$ MPa |
| Joint | Fibre comprimée | Module de compression $`E_g = 400`$ MPa ; $`\nu = 0{,}25`$ |

### 5.3 Physique du problème et conditions aux limites

**Physique :** mécanique du solide en statique linéaire (petites déformations, matériaux élastiques). Le problème est piloté par deux actions : la précharge des vis, puis la pression de l'eau.

![Conditions aux limites](results/E02_conditions_limites.png)

**Lecture de la figure :** chaque couleur est une condition appliquée sur des faces précises du secteur. Les deux vues (dessus et dessous) sont nécessaires : la précharge (rouge) et le plan du joint (vert) sont sur la face inférieure.

| Couleur | Faces | Nœud dans l'interface COMSOL | Réglages | Sens physique |
|---|---|---|---|---|
| Bleu | 6 faces de coupe du secteur (bride, tube, joint, vis, écrou) | *Mécanique du solide > Symétrie* | Aucun réglage : déplacement normal nul, glissement libre dans le plan | Le secteur se comporte comme s'il était entouré des 15 autres |
| Vert | Plan médian du joint | *Mécanique du solide > Symétrie* (2e nœud) | Aucun réglage | Remplace la bride opposée, identique |
| Rouge | Section médiane de la vis | *Mécanique du solide > Déplacement prescrit* | Cocher seulement la direction z : $`u_z`$ = `dB` ; x et y laissés libres | Serrage de l'écrou (étape 1), puis écrou bloqué (étape 2, même `dB`) |
| Orange | Paroi du tube, alésage de bride, bord intérieur du joint | *Mécanique du solide > Charge sur la frontière* | Type de charge : *Pression*, $`p`$ = `p` (pression suiveuse, perpendiculaire à la face déformée) | Pression de l'eau sur toutes les faces mouillées |
| Violet | Extrémité du tube | *Mécanique du solide > Charge sur la frontière* (2e nœud) | Type : *Force par unité de surface*, composante z = `p*ri^2/(ro^2-ri^2)` | Poussée de l'eau sur le fond de la ligne, qui tend à ouvrir la bride |
| Jaune | Écrou / bride et joint / bride | *Mécanique du solide > Continuité* | Paires d'identité créées par *Finaliser > Constituer un assemblage* : `Ecrou / bride` et `Joint / bride` | Liaisons collées : appui de l'écrou ; un joint en traction signalerait une ouverture |
| Gris | Autres faces | *Libre* (par défaut) | Aucun | Surfaces extérieures, trou de vis avec jeu |

**Pourquoi un raccourcissement imposé plutôt qu'un effort ?** Une vis serrée se comporte comme un ressort bloqué : quand la pression monte, son effort varie avec la déformation de la bride. Imposer un effort constant cacherait ce phénomène ; imposer puis bloquer le raccourcissement le reproduit, et le calcul donne directement la variation d'effort dans la vis (+ 0,3 %).

### 5.4 Chargement en deux étapes

1. **Serrage :** raccourcissement $`\delta_B`$ de la demi-vis, réglé pour obtenir la précharge visée.
2. **Mise en pression :** $`\delta_B`$ reste bloqué, comme une vis serrée dont l'écrou ne tourne plus. Pression $`p`$ de 0 à 40 bar sur les faces mouillées, plus l'effet de fond appliqué à l'extrémité du tube :

```math
\sigma_{fond} = p\,\frac{r_i^2}{r_o^2 - r_i^2}
```

### 5.5 Études numériques et reproduction dans l'interface COMSOL

**Géométrie** (*Géométrie 1*, unité mm) : profil de la bride, du tube et de la soudure dessiné dans un *Plan de travail*, puis *Révolution* de 22,5° autour de l'axe du tube ; même méthode pour le joint ; vis et écrou par deux *Cylindres* réunis (*Union*), puis coupés par un *Bloc* (*Intersection*) pour ne garder que la demi-vis du secteur. *Finaliser* : *Constituer un assemblage*, pour créer les paires d'identité écrou / bride et joint / bride.

**Maillage** : *Tétraèdres libres* ; *Taille* globale maximum 5 mm ; *Tailles* locales : 1,2 mm sur le joint, 2 mm sur la vis, 1,5 mm sur la face d'appui du joint.

| Étude | Réglage dans l'interface | But |
|---|---|---|
| Étude 1 : serrage | *Stationnaire*, *Balayage auxiliaire* sur `dB` : −0,01 et −0,02 mm | Mesurer la raideur de l'assemblage : effort dans la vis pour un raccourcissement connu |
| Étude 2 : mise en pression | *Stationnaire*, *Balayage auxiliaire* sur `dB` et `p`, type *Combinaison spécifiée* : `dB` = −0,1058 mm (cas A) puis −0,2117 mm (cas B), chacun avec `p` = 0, 4, … , 40 bar | Contrainte du joint, effort dans les vis, rotation de bride (22 calculs) |

**Réglage de la précharge sans script :** l'assemblage reste élastique, l'effort dans la vis est donc proportionnel au raccourcissement. Avec l'étude 1, on lit l'effort $`F_1`$ obtenu pour $`\delta_1 = -0{,}01`$ mm, puis :

```math
\delta_B = \delta_1 \, \frac{F_{cible}}{F_1}
```

**Grandeurs relevées** (*Résultats > Valeurs dérivées*) :

| Grandeur | Nœud | Sélection | Expression |
|---|---|---|---|
| Effort dans une vis $`F_B`$ | *Intégration surfacique* | Section médiane de la vis | `2*solid.sz` (le secteur ne contient qu'une demi-vis) |
| Serrage moyen du joint $`Q`$ | *Moyenne surfacique* | Plan médian du joint | `-solid.sz` |
| Pression de fuite | lecture du tableau $`Q(p)`$ | | pression pour laquelle $`Q = Q_{S,min}`$ = 15 MPa, par interpolation linéaire entre deux pressions |

### 5.6 Paramètres du problème

| Symbole | Expression | Valeur | Description |
|---|---|---|---|
| $`n`$ | donnée | 8 | Nombre de vis |
| $`d`$ | donnée | 16 mm | Diamètre nominal des vis |
| $`A_s`$ | donnée | 157 mm² | Section résistante d'une vis M16 |
| $`T`$ | donnée | 100 N·m | Couple de serrage prescrit |
| $`K_A`$ | donnée | 0,29 | Coefficient de couple, filetage sec (cas A) |
| $`K_B`$ | donnée | 0,15 | Coefficient de couple, filetage lubrifié (cas B) |
| $`d_{g1}`$ | donnée | 115 mm | Diamètre intérieur du joint |
| $`d_{g2}`$ | donnée | 162 mm | Diamètre extérieur du joint |
| $`A_g`$ | $`\frac{\pi}{4}\left(d_{g2}^2 - d_{g1}^2\right)`$ | 10 226 mm² | Surface du joint |
| $`Q_{S,min}`$ | donnée (fiche EN 13555 typique) | 15 MPa | Seuil d'étanchéité en service |
| $`p_s`$ | donnée | 16 bar | Pression de service |
| $`p_e`$ | $`1{,}5\,p_s`$ | 24 bar | Pression d'épreuve |

## 6. Formulations mathématiques

### 6.1 Du couple à la précharge

```math
F_p = \frac{T}{K\,d}
```

| Cas | Application numérique | COMSOL |
|---|---|---|
| A (sec) | $`F_p = \dfrac{100}{0{,}29 \times 0{,}016} = 21{,}6~\text{kN}`$ | 21,4 kN |
| B (lubrifié) | $`F_p = \dfrac{100}{0{,}15 \times 0{,}016} = 41{,}7~\text{kN}`$ | 41,5 kN |

### 6.2 Serrage du joint au montage

```math
Q_A = \frac{n\,F_p}{A_g}
```

Cas A : $`Q_A = \dfrac{8 \times 21\,450}{10\,226} = 16{,}8~\text{MPa}`$. Cas B : $`Q_A = 32{,}4~\text{MPa}`$. COMSOL donne 16,8 et 32,4 MPa.

### 6.3 Effet de fond et facteur de charge

```math
H = p\,\frac{\pi\,d_{g1}^2}{4}
\qquad
\Phi = \frac{\Delta F_{vis}}{H}
```

$`H`$ : effort qui écarte les brides (N). $`\Phi`$ : part de cet effort reprise par les vis, le reste $`(1-\Phi)\,H`$ décomprime le joint. À 16 bar, $`H = 16{,}6`$ kN et COMSOL donne $`\Delta F_{vis} = 0{,}58`$ kN pour les 8 vis, soit $`\Phi = 3{,}5~\%`$ : **presque tout l'effet de fond est pris sur le joint**.

### 6.4 Serrage résiduel en service et pression de fuite

```math
Q(p) = \frac{n\,F_p - (1-\Phi)\,H(p)}{A_g}
\qquad
Q(p_f) = Q_{S,min}
\;\Longrightarrow\;
p_f = \frac{n\,F_p - Q_{S,min}\,A_g}{(1-\Phi)\,\frac{\pi\,d_{g1}^2}{4}}
```

Cas A : $`p_f = \dfrac{171\,600 - 15 \times 10\,226}{0{,}965 \times 10\,387} = 1{,}82~\text{MPa} = 18{,}2~\text{bar}`$. COMSOL : 18,1 bar.

### 6.5 Contrainte dans les vis

```math
\sigma_{vis} = \frac{F_p}{A_s}
```

Cas A : 137 MPa (21 % de $`R_e`$). Cas B : 264 MPa (41 % de $`R_e`$). Les deux restent loin de la limite élastique.

## 7. Résultats et interprétations

### 7.1 Comparaison analytique et COMSOL

| Grandeur | Analytique | COMSOL | Écart |
|---|---|---|---|
| Serrage du joint au montage, cas A | 16,8 MPa | 16,8 MPa | 0,1 % |
| Serrage du joint au montage, cas B | 32,5 MPa | 32,4 MPa | 0,2 % |
| Serrage résiduel à 16 bar, cas A | 15,2 MPa | 15,2 MPa | 0,1 % |
| Pression de fuite, cas A | 18,2 bar | 18,1 bar | 0,6 % |

Les calculs à la main reprennent le facteur $`\Phi`$ fourni par COMSOL : ils vérifient l'équilibre des efforts, pas la répartition sur la largeur du joint, que seul le modèle 3D donne.

### 7.2 Serrage du joint pendant la mise en pression

![Contrainte moyenne du joint en fonction de la pression](results/E02_serrage_vs_pression.png)

**Lecture technologique :**
* Le serrage du joint baisse de façon linéaire avec la pression : − 0,1 MPa par bar, quelle que soit la précharge.
* Cas A : la courbe coupe le seuil à **18 bar**. En service (16 bar), il ne reste que 1 % de marge. **À l'épreuve (24 bar), la bride fuit** : c'est exactement le constat du chantier.
* Cas B : à 40 bar, le joint garde 28,7 MPa, presque le double du seuil.
* Les vis ne gagnent que 0,3 % d'effort : elles ne « voient » presque pas la pression. Augmenter la classe des vis ne servirait à rien, c'est la précharge qui manque.

**Prédiction :** avec une relaxation du joint de 20 % (valeur courante pour un joint fibre), le cas A tomberait à 13,4 MPa avant même la mise en pression : la bride fuirait dès la mise en service. Le cas B garderait 24,4 MPa à 16 bar.

### 7.3 Répartition du serrage sur la largeur du joint

![Profil de la contrainte du joint](results/E02_profil_joint.png)

**Lecture technologique :**
* Le serrage n'est pas uniforme : il est **4 fois plus fort au bord extérieur qu'au bord intérieur**. C'est la rotation de bride : 2 mrad (0,12°) dans le cas A, invisible à l'œil, mais décisive pour un joint de 2 mm.
* En service, cas A : plus de la moitié de la largeur du joint (57,5 à 69 mm) est sous le seuil. L'étanchéité ne tient plus que sur une bande de 12 mm.
* Le pic au bord extérieur (r ≈ 79 mm) est l'empreinte des vis.

**Interprétation industrielle :** une bride plate de 20 mm est souple. Plus la bride est souple, plus elle pivote, et plus le bord intérieur du joint perd de serrage. C'est pourquoi les brides à collerette (EN 1092-1 type 11), plus rigides, sont préférées dès que la pression ou la température montent.

### 7.4 Coupe déformée : mécanisme de la fuite

![Coupe déformée](results/E02_coupe_deformee.png)

**Lecture des couleurs :** contrainte de von Mises dans l'acier, de 0 à 200 MPa ; la déformée est amplifiée 80 fois.

| Zone | Couleur | Signification |
|---|---|---|
| Bride | Bleu | La bride est peu sollicitée (< 80 MPa) : elle ne casse pas, elle **pivote** |
| Raccordement tube/bride | Rouge | Flexion due à la rotation de bride : zone à surveiller en fatigue sur une ligne qui cycle en pression |
| Vis | Rouge d'un côté, vert de l'autre | La rotation de bride fait aussi fléchir la vis, en plus de la traction |
| Bord intérieur du joint | Écartement visible | Le joint se décomprime côté fluide : c'est l'entrée de la fuite |

## 8. Solution retenue

La bride, le joint et les vis sont conformes. **Le défaut est la précharge**, trop faible parce que le couple a été appliqué sur un filetage sec.

| Grandeur | Cas A : sec | Cas B : lubrifié | Gain |
|---|---|---|---|
| Précharge par vis | 21,4 kN | 41,5 kN | × 1,9 |
| Contrainte dans les vis | 137 MPa | 264 MPa | 41 % de $`R_e`$ : marge suffisante |
| Serrage du joint au montage | 16,8 MPa | 32,4 MPa | × 1,9 |
| Serrage du joint à 16 bar | 15,2 MPa | 30,9 MPa | marge × 2 |
| Pression de fuite | 18 bar | > 40 bar | épreuve à 24 bar validée |
| Verdict à l'épreuve | **Fuite** | **Étanche** | |

**Mise en œuvre :**
* **Lubrifier** filetages et faces d'appui des écrous (graisse au bisulfure de molybdène ou pâte cuivrée) et garder le couple de 100 N·m.
* **Serrer en croix** en 3 passes (30 %, 70 %, 100 % du couple), puis une passe circulaire finale, selon ASME PCC-1.
* **Resserrer** à couple après 4 heures ou après la première montée en température, pour compenser la relaxation du joint.
* Pour une ligne chaude ou soumise à des cycles : passer à une **bride à collerette** ou à un **joint spiralé**, moins sensibles à la rotation de bride et à la relaxation.

## 9. Bilan et limites

| Point | Conclusion |
|---|---|
| Cause de la fuite | Précharge moitié trop faible : 100 N·m sur filetage sec ne donne que 21 kN |
| Aggravation | Rotation de bride : le bord intérieur du joint ne reçoit que le quart du serrage du bord extérieur |
| Solution | Lubrification et serrage croisé : précharge doublée, pression de fuite au-delà de 40 bar |

**Limites :**
* Le joint est élastique linéaire et collé aux brides. Un joint réel a une loi de compression non linéaire et peut se décoller ; le calcul est valable tant que le joint reste comprimé, ce qui est le cas dans tous les résultats présentés.
* $`Q_{S,min}`$ = 15 MPa est une valeur typique : il faut utiliser la fiche EN 13555 du joint réellement monté.
* Température, fluage et relaxation du joint ne sont pas modélisés ; leur effet est estimé par la prédiction de la partie 7.2.
* L'écrou est représenté par un cylindre collé à la bride.

## 10. Compétences mobilisées

* Modélisation 3D d'un assemblage boulonné normalisé (EN 1092-1, EN 1514-1).
* Réduction du modèle par symétrie de secteur et symétrie plane.
* Précharge de vis par raccourcissement imposé, puis blocage pendant le chargement.
* Critère d'étanchéité à partir de la contrainte du joint (logique EN 1591-1).
* Vérification analytique et diagnostic de terrain (couple, frottement, précharge).

## 11. Environnement logiciel

* COMSOL Multiphysics 2027 : Mécanique du solide, balayage paramétrique, jeux de données secteur et miroir.
* Python (NumPy, Matplotlib, Pillow) : graphiques et animation.

| Fichier | Contenu |
|---|---|
| `scripts/E02_verification_analytique.py` | Couple, précharge, serrage du joint et pression de fuite |
| `scripts/graphes_E02.py`, `scripts/figs_E02.py`, `scripts/anim_E02.py` | Graphiques, images légendées et animation à partir des résultats COMSOL |
| `results/E02_balayage.csv` | Précharge, pression, effort dans une vis, contrainte moyenne du joint, minimums locaux, déplacements |
| `results/E02_profil_joint.csv` | Contrainte du joint sur sa largeur, pour les 22 calculs |
