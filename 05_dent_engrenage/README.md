# E16 : Une dent d'engrenage casse au pied

**Logiciel :** COMSOL Multiphysics 2027 (Mécanique du solide 2D, contact), exploité avec Python
**Domaine :** transmissions de puissance, engrenages, fatigue

## 1. Présentation du projet

Le pignon d'un réducteur de convoyeur perd une dent après quelques mois de service. La cassure part toujours du même endroit : le raccordement au pied de la dent, du côté du flanc qui pousse. J'ai modélisé **la paire complète d'engrenages**, pignon et roue, avec le contact réel entre les dents, et j'ai fait tourner l'engrenage pas à pas pour suivre une dent pendant tout son passage dans la zone d'engrènement. Deux dentures sont comparées : la denture d'origine et une denture optimisée.

## 2. Contexte et applications industrielles

| Secteur | Engrenages concernés | Enjeu |
|---|---|---|
| Manutention, mines | Réducteurs de convoyeurs, broyeurs | Chocs au démarrage, arrêts coûteux |
| Éolien | Multiplicateurs | Fatigue à très grand nombre de cycles |
| Automobile | Boîtes de vitesses | Masse minimale, durée de vie garantie |
| Machines-outils, robots | Réducteurs de précision | Pas de rupture admise |

La rupture au pied de dent est, avec l'écaillage des flancs, l'un des deux grands modes de défaillance des engrenages. La norme ISO 6336-3 fixe son calcul.

## 3. Objectifs et démarche

| Question | Réponse cherchée |
|---|---|
| Pourquoi la dent casse-t-elle au pied ? | Niveau et position de la contrainte maximale |
| À quel moment de la rotation la dent souffre-t-elle le plus ? | Partage réel de la charge entre les dents |
| Comment l'éviter sans changer le réducteur ? | Denture optimisée, chiffrée et vérifiée |

Démarche : dessin des dentures par simulation du taillage, modèle de la paire complète avec contact, rotation pas à pas, vérification ISO 6336, comparaison des deux dentures.

---

## 4. Le phénomène simulé

### 4.1 Denture d'origine

![Engrènement, denture d'origine](results/E16_engrenement_A.gif)

### 4.2 Denture optimisée

![Engrènement, denture optimisée](results/E16_engrenement_C.gif)

### 4.3 Comparaison avant / après

![Comparaison avant et après](results/E16_comparaison_avant_apres.gif)

*Même pignon, même couple, même instant de l'engrènement : à gauche la denture d'origine (problème), à droite la denture optimisée (solution). En bas, les deux courbes de contrainte au pied ; les cercles suivent l'instant affiché.*

**Ce que montre la comparaison :** au moment où la dent est seule en prise, la tache au pied passe du rouge (516 MPa) au jaune-vert (366 MPa). La courbe verte reste sous la limite admissible pendant tout l'engrènement, la rouge la dépasse : la sécurité en fatigue passe de 1,18 (rupture probable) à 1,66 (conforme).

**Comment lire les animations :**
1. **À gauche, la paire complète.** Le pignon (20 dents, en bas) est entraîné par le moteur ; il fait tourner la roue (40 dents, en haut). Le cercle rouge suit **la dent étudiée** pendant qu'elle traverse la zone d'engrènement.
2. **À droite, le zoom sur cette dent.** On voit sa forme, les dents de la roue qui appuient sur elle, et le **pied de la dent**, là où la fissure démarre.
3. **Sous les images, l'étape de l'engrènement.** Selon l'instant, la dent partage l'effort avec sa voisine (deux dents en prise) ou le porte presque seule (une seule dent en prise).
4. **En bas, le graphe.** Il trace la contrainte au pied de la dent étudiée au fil de la rotation ; le cercle rouge indique l'instant affiché. La ligne pointillée est la limite admissible.

À comparer entre les deux animations : la couleur au pied de la dent quand elle est seule en prise (rouge pour la denture d'origine, jaune-vert pour la denture optimisée) et la hauteur du pic sur le graphe.

### 4.4 Définitions

**Engrènement et rapport de conduite.** Pendant la rotation, le point de contact entre deux dents glisse du pied vers la tête de la dent du pignon. Le rapport de conduite $`\varepsilon_\alpha`$ indique combien de paires de dents sont en prise en moyenne. Ici $`\varepsilon_\alpha = 1{,}64`$ : la charge est partagée entre deux dents la plupart du temps, mais **une seule dent porte tout l'effort** pendant une partie du passage.

**Flexion de la dent.** La dent se comporte comme une petite poutre encastrée dans la jante. L'effort de la roue la fait fléchir : son pied est tendu du côté du flanc qui pousse et comprimé de l'autre côté.

**Concentration de contrainte.** Au raccordement entre le flanc et le fond de dent, la forme change brusquement. La contrainte y est bien plus forte que la contrainte de flexion « moyenne » : plus l'arrondi de ce raccordement est serré, plus le pic est élevé.

**Fatigue.** Chaque dent est chargée une fois par tour : à 1 450 tr/min, cela fait 2 millions de cycles par jour. Une contrainte trop forte, même inférieure à la limite élastique, finit par amorcer une fissure au point le plus tendu. La fissure progresse ensuite un peu à chaque tour, jusqu'à la rupture de la dent.

**Déport de denture.** Lors du taillage, on peut éloigner l'outil du centre du pignon (déport $`x > 0`$). La dent obtenue est plus épaisse au pied. On donne à la roue le déport opposé ($`-x`$) pour garder le même entraxe.

**Grenaillage de précontrainte.** C'est un traitement de surface : on projette à grande vitesse de petites billes d'acier sur le pied de dent. Chaque bille tasse le métal en surface, qui reste ensuite comprimé. Une fissure de fatigue a besoin de traction pour s'ouvrir : cette compression permanente retarde son départ. C'est un renfort supplémentaire courant sur les engrenages, les ressorts et les arbres.

### 4.5 Phénomènes observés sur le modèle simulé

| Phénomène | Ce qu'on voit | Valeur calculée (denture d'origine) |
|---|---|---|
| **Partage de charge** | La dent porte d'abord 40 à 57 % de l'effort, puis 100 % quand sa voisine quitte le contact | Calculé par le contact, pas imposé |
| **Flexion de la dent** | La contrainte au pied monte quand la dent devient seule en prise | De 260 à 516 MPa |
| **Concentration de contrainte** | Tache rouge au raccordement, côté flanc qui pousse | Pic de 516 MPa |
| **Effet de l'optimisation** | Tache jaune-vert, plus diffuse, sur la denture optimisée | 366 MPa, soit − 29 % |

### 4.6 Lecture des couleurs

**Ce que représente la couleur :** la première contrainte principale, c'est-à-dire la **traction** maximale en chaque point, de 0 (bleu) à 500 MPa (rouge), au couple nominal de 400 N·m. C'est la grandeur qui ouvre une fissure de fatigue.

| Zone | Couleur | Signification mécanique | Signification technologique |
|---|---|---|---|
| Pied du pignon, côté flanc qui pousse | Rouge (A), jaune-vert (C) | Pied tendu par la flexion, amplifié par la concentration de contrainte | **Lieu d'amorçage de la fissure** : c'est là que la dent casse |
| Point de contact entre les dents | Petite tache bleu foncé | Contact localement comprimé | Le contact use le flanc (autre mode de défaillance), il ne casse pas la dent |
| Pied de la dent de la roue | Jaune | La roue fléchit aussi | Moins critique : avec 40 dents, la dent de la roue est plus épaisse au pied que celle du pignon |
| Jantes et moyeux | Bleu foncé | Peu sollicités | Pas de risque |

**Le rouge veut-il dire rupture immédiate ?** Non. 516 MPa reste loin de la limite élastique d'un acier cémenté (environ 800 à 1 000 MPa à cœur, davantage en surface). Le danger est la **répétition** : des millions de cycles à ce niveau suffisent à amorcer une fissure. Le critère est donc le coefficient de sécurité en fatigue $`S_F`$.

## 5. Construction du modèle dans COMSOL

### 5.1 Géométrie : dentures dessinées par simulation du taillage

Les dentures sont **dessinées par programme** (script Python) : un outil en forme de crémaillère normalisée roule sur la pièce et enlève la matière, exactement comme en atelier. On obtient la forme réelle de la dent, y compris l'arrondi du pied, qui décide de la contrainte. Le contour est ensuite importé dans COMSOL.

| Paire complète | Profils comparés |
|---|---|
| ![Paire complète](results/E16_paire_vue.png) | ![Profils](results/E16_profils.png) |
| Pignon 20 dents et roue 40 dents, avec moyeux | Denture d'origine (A) et denture optimisée (C) |

| Donnée | Valeur | Choix |
|---|---|---|
| Pignon | $`z_1 = 20`$, module $`m = 3`$ mm, $`\alpha = 20°`$, largeur $`b = 30`$ mm, alésage Ø24 | Pignon d'entrée du réducteur |
| Roue | $`z_2 = 40`$, alésage Ø70 | Rapport de réduction 2 |
| Entraxe | 90,1 mm | 0,1 mm de plus que la valeur théorique : jeu de fonctionnement |
| Arêtes de tête | Arrondies à 0,25 mm | Comme sur une denture réelle ébavurée |
| Maillage | 137 941 triangles, 0,1 mm sur les dentures en prise | Contact et pied de dent finement décrits |

| Denture | Rayon de tête de l'outil | Déport pignon / roue |
|---|---|---|
| A (d'origine) | 0,1 m = 0,3 mm | 0 / 0 |
| C (optimisée) | 0,38 m = 1,14 mm | + 0,3 / − 0,3 |

### 5.2 Matériau

| Pièces | Matériau | Propriétés |
|---|---|---|
| Pignon et roue | 18CrNiMo7-6 cémenté-trempé | $`E = 210`$ GPa ; $`\nu = 0{,}3`$ ; $`\sigma_{F,lim} = 500`$ MPa (ISO 6336-5, qualité MQ) |

### 5.3 Physique et conditions aux limites

| Élément | Condition dans COMSOL | Rôle |
|---|---|---|
| Hypothèse 2D | Déformations planes, épaisseur $`b`$ | Denture droite de 30 mm, 10 fois plus large que le module |
| Roue | Alésage bloqué | Représente la charge entraînée |
| Pignon | Alésage rigide, tourné d'un petit angle imposé | Le moteur pousse le pignon contre la roue |
| Dentures en prise | Contact sans frottement (pénalité) | Calcule quelles dents se touchent et comment l'effort se partage |
| Position de l'engrenage | Rotation pas à pas de 2,25° du pignon (la roue suit dans le rapport 2) | Suit la dent étudiée pendant tout son passage |

### 5.4 Méthode de chargement

Pour chaque position, l'angle imposé au pignon est augmenté en 6 paliers. COMSOL donne à chaque palier le couple transmis $`M`$ et la contrainte au pied. Les résultats sont ensuite **interpolés au couple nominal de 400 N·m** (script Python). Cette méthode, pilotée en rotation, est beaucoup plus stable qu'un couple imposé directement quand les dents entrent et sortent du contact.

### 5.5 Paramètres du problème

| Symbole | Expression | Valeur | Description |
|---|---|---|---|
| $`T_1`$ | donnée | 400 N·m | Couple sur le pignon (moteur de 60 kW à 1 450 tr/min) |
| $`d_1`$ | $`m\,z_1`$ | 60 mm | Diamètre primitif du pignon |
| $`F_t`$ | $`2\,T_1/d_1`$ | 13 333 N | Effort tangentiel |
| $`F_n`$ | $`F_t/\cos\alpha`$ | 14 189 N | Effort normal sur la dent |
| $`K_A`$ | donnée | 1,25 | Facteur d'application (chocs modérés du convoyeur) |
| $`K_v`$ | donnée | 1,10 | Facteur dynamique |
| $`K_{F\beta}`$ | donnée | 1,20 | Répartition de la charge sur la largeur (défaut d'alignement) |
| $`K`$ | $`K_A\,K_v\,K_{F\beta}`$ | 1,65 | Facteur de charge global |
| $`Y_{ST}`$ | donnée | 2 | Facteur de correction de l'éprouvette (ISO 6336) |
| $`S_{F,min}`$ | donnée | 1,5 | Sécurité minimale visée en fatigue |

## 6. Formulations mathématiques

### 6.1 Efforts sur la dent

```math
F_t = \frac{2\,T_1}{d_1} = \frac{2 \times 400}{0{,}060} = 13\,333~\text{N}
\qquad
F_n = \frac{F_t}{\cos\alpha} = 14\,189~\text{N}
```

### 6.2 Rapport de conduite

```math
\varepsilon_\alpha = \frac{\sqrt{r_{a1}^2 - r_{b1}^2} + \sqrt{r_{a2}^2 - r_{b2}^2} - a\,\sin\alpha}{\pi\,m\,\cos\alpha} = 1{,}64
```

$`r_a`$ : rayons de tête, $`r_b = r\cos\alpha`$ : rayons de base, $`a`$ : entraxe.

### 6.3 Contrainte au pied selon ISO 6336-3 (méthode B)

```math
\sigma_{F0} = \frac{F_t}{b\,m}\;Y_F\,Y_S
```

$`Y_F`$ : facteur de forme de la dent, $`Y_S`$ : facteur de concentration de contrainte au raccordement. Je les ai calculés pour chaque denture par la procédure de la norme (script `iso6336.py`).

| Denture | $`Y_F`$ | $`Y_S`$ | $`\sigma_{F0}`$ |
|---|---|---|---|
| A | 1,79 | 2,00 | 529 MPa |
| C | 1,27 | 2,12 | 400 MPa |

### 6.4 Coefficient de sécurité en fatigue

```math
S_F = \frac{\sigma_{F,lim}\,Y_{ST}}{K\,\sigma_F}
```

$`\sigma_F`$ : contrainte au pied au couple nominal ; $`\sigma_{F,lim}\,Y_{ST} = 1\,000`$ MPa pour l'acier cémenté. La sécurité visée $`S_{F,min} = 1{,}5`$ correspond à une contrainte admissible de $`1\,000 / (1{,}5 \times 1{,}65) = 404`$ MPa.

## 7. Résultats et interprétations

### 7.1 Comparaison ISO 6336 et COMSOL

| Contrainte maximale au pied | ISO 6336 | COMSOL (paire complète) | Écart |
|---|---|---|---|
| Denture A | 529 MPa | 516 MPa | − 2,5 % |
| Denture C | 400 MPa | 366 MPa | − 8,5 % |

Les deux approches concordent. COMSOL est légèrement plus bas parce qu'il calcule le partage réel de la charge, alors que la norme considère la dent seule au point le plus défavorable.

### 7.2 Contrainte au pied pendant l'engrènement

![Contrainte au pied pendant l'engrènement](results/E16_contrainte_engrenement.png)

**Lecture technologique :**
* La contrainte **double brutalement** quand la dent devient seule en prise. C'est cette marche, répétée à chaque tour, qui fatigue le pied de dent.
* Denture A : 516 MPa, bien au-dessus de la limite admissible de 404 MPa. Denture C : 366 MPa, en dessous.
* Entre deux passages, la contrainte retombe à zéro : le pied de dent subit un cycle complet de traction à chaque tour, le cas le plus sévère en fatigue.

**Prédiction :** une erreur de pas, une usure ou un défaut d'alignement qui supprime le partage de charge prolongerait la zone à une seule dent : la denture A dépasserait alors 550 MPa et la rupture serait encore plus rapide.

### 7.3 Partage de la charge entre les dents

![Partage de la charge](results/E16_partage_charge.png)

**Lecture technologique :**
* Le partage n'est pas « moitié-moitié » : la dent porte 40 % de l'effort en entrant, puis de plus en plus, jusqu'à 100 % quand sa voisine sort du contact. Le contact le calcule à partir de la flexion réelle des dents.
* Sous charge, les dents fléchissent et la dent suivante touche plus tôt : la zone à une seule dent est plus courte que la théorie géométrique. Un calcul sans contact ne peut pas voir cet effet.

**Interprétation industrielle :** les logiciels de calcul d'engrenages (KISSsoft, Romax) font ce même calcul de partage de charge pour définir les corrections de profil (dépouille de tête) qui adoucissent l'entrée en prise et réduisent les chocs.

### 7.4 Zone critique : comparaison des deux dentures

![Pied de dent A et C](results/E16_zoom_pied_A_C.png)

**Lecture des couleurs :** sur la denture A, la tache rouge est petite et intense : le raccordement serré concentre la contrainte sur une très petite surface. Sur la denture C, le raccordement plus large et le pied plus épais étalent la contrainte : la tache devient jaune-vert et le pic tombe de 516 à 366 MPa.

**Interprétation industrielle :** la position de la tache rouge correspond à l'origine des cassures observées sur les dents rompues (faciès de fatigue avec lignes d'arrêt partant du raccordement). C'est la signature d'une rupture par fatigue de flexion, et non d'une surcharge unique.

### 7.5 Sécurité en fatigue

| Denture | Contrainte COMSOL | $`K\,\sigma_F`$ | $`S_F`$ | Verdict |
|---|---|---|---|---|
| A d'origine | 516 MPa | 851 MPa | **1,18** | Insuffisant : rupture probable en service |
| C optimisée | 366 MPa | 604 MPa | **1,66** | **Conforme** ($`\geq 1{,}5`$) |
| C + grenaillage du pied | 366 MPa | 604 MPa | 1,99 | Marge supplémentaire (limite de fatigue + 20 %) |

## 8. Solution retenue

La denture optimisée C suffit à elle seule : $`S_F`$ passe de 1,18 à 1,66.

| Action | Effet |
|---|---|
| Outil de taillage avec un rayon de tête plein (0,38 m) | Raccordement plus arrondi au pied : moins de concentration de contrainte |
| Déport + 0,3 sur le pignon, − 0,3 sur la roue | Pied de dent plus épais, même entraxe |
| En option : grenaillage du pied de dent | Surface en compression : marge supplémentaire contre la fatigue |

**Mise en œuvre :**
* Commander les pignons de remplacement avec un outil à rayon de tête plein (« full radius »).
* Recalculer la roue avec un déport $`-0{,}3`$ pour garder l'entraxe de 90 mm.
* Contrôler à la mise en service la portée de denture (bleu de Prusse) : un mauvais alignement augmente $`K_{F\beta}`$ et réduirait le gain.

## 9. Bilan et limites

| Point | Conclusion |
|---|---|
| Cause de la rupture | Fatigue de flexion au pied, au raccordement serré, côté flanc qui pousse |
| Moment critique | Quand la dent est seule en prise : elle porte alors tout l'effort |
| Solution | Rayon de pied adouci et déport positif : $`S_F`$ de 1,18 à 1,66 |

**Limites :**
* Modèle 2D : la répartition de la charge sur la largeur est prise en compte par le facteur $`K_{F\beta}`$.
* Quelques positions n'ont pas convergé : celles où une nouvelle paire de dents entre en contact par son arête de tête. La fin exacte de la zone à une seule dent en fait partie ; d'après un modèle simplifié à 3 dents, la contrainte y serait 5 à 10 % plus haute que le maximum calculé, ce qui ne change pas les conclusions.
* Contact sans frottement, calcul statique à chaque position : les effets dynamiques sont représentés par le facteur $`K_v`$.

## 10. Compétences mobilisées

* Dessin exact d'une denture par simulation du taillage (Python, Shapely).
* Modèle 2D d'une paire d'engrenages complète avec contact, rotation pas à pas et pilotage en déplacement.
* Analyse de l'engrènement : rapport de conduite, partage de charge calculé, contrainte au pied.
* Calcul ISO 6336-3 (méthode B) et comparaison avec les éléments finis.
* Post-traitement et animations en Python.

## 11. Environnement logiciel

* COMSOL Multiphysics 2027 : Mécanique du solide 2D, contact, balayages paramétriques.
* Python (NumPy, Shapely, Matplotlib, Pillow) : génération des dentures, calcul ISO 6336, interpolation au couple nominal, graphiques et animations.

| Fichier | Contenu |
|---|---|
| `scripts/gear_pair.py` | Dessin du pignon et de la roue par simulation du taillage |
| `scripts/iso6336.py` | Facteurs $`Y_F`$ et $`Y_S`$ selon ISO 6336-3, méthode B |
| `scripts/pair_post.py` | Interpolation des résultats COMSOL au couple nominal |
| `scripts/graphes_paire.py`, `scripts/figs_paire.py`, `scripts/anim_pair.py`, `scripts/anim_comparaison.py` | Graphiques, figures et animations commentées |
| `results/E16_paire_A_400Nm.csv`, `results/E16_paire_C_400Nm.csv` | Contrainte au pied et part de charge pour chaque position |
