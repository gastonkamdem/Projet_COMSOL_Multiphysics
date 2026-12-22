# E16 : Une dent d'engrenage casse au pied

**Logiciel :** COMSOL Multiphysics 2027 (Mécanique du solide, 2D déformations planes)
**Domaine :** transmissions de puissance, engrenages, fatigue

## 1. Présentation du projet

Le pignon d'un réducteur de convoyeur perd une dent après quelques mois de service. La cassure part toujours du même endroit : le raccordement en pied de dent, côté flanc chargé. J'ai généré le profil exact de la denture tel que l'outil le taille, calculé la contrainte en pied pendant tout l'engrènement, puis comparé trois dentures pour trouver une correction chiffrée.

## 2. Contexte et applications industrielles

| Secteur | Engrenages concernés | Enjeu |
|---|---|---|
| Manutention, mines | Réducteurs de convoyeurs, broyeurs | Chocs au démarrage, arrêts coûteux |
| Éolien | Multiplicateurs | Fatigue à très grand nombre de cycles |
| Automobile | Boîtes de vitesses | Masse minimale, durée de vie garantie |
| Machines-outils, robots | Réducteurs de précision | Pas de rupture admise |

La rupture en pied est, avec l'écaillage des flancs, l'un des deux grands modes de défaillance des engrenages. La norme ISO 6336-3 fixe son calcul.

## 3. Objectifs et démarche

| Question | Réponse cherchée |
|---|---|
| Pourquoi la dent casse-t-elle au pied ? | Contrainte et zone critique |
| À quel moment de l'engrènement la dent souffre-t-elle le plus ? | Position la plus défavorable du contact |
| Comment l'éviter sans changer le réducteur ? | Correction de denture chiffrée |

Démarche : génération du profil par simulation du taillage, modèle 2D, déplacement de la charge le long du flanc, vérification ISO 6336, comparaison de trois dentures.

---

## 4. Le phénomène simulé

![Animation de l'engrènement](results/E16_engrenement.gif)

*La charge de la roue menée parcourt le flanc du pignon, du pied vers la tête. À gauche : denture d'origine. À droite : denture corrigée avec pied grenaillé. La jauge donne le coefficient de sécurité en fatigue.*

### 4.1 Définitions

**Engrènement et rapport de conduite.** Pendant la rotation, le point de contact entre deux dents glisse du pied vers la tête du pignon. Le rapport de conduite $`\varepsilon_\alpha`$ indique combien de paires de dents sont en prise en moyenne. Ici $`\varepsilon_\alpha = 1{,}64`$ : la charge est partagée entre deux dents la plupart du temps, mais **une seule dent porte tout l'effort** pendant une partie du cycle.

**Point le plus défavorable (HPSTC).** C'est le point le plus haut du flanc où une seule dent est en prise. L'effort y est complet et le bras de levier déjà grand : la flexion de la dent est maximale.

**Flexion de la dent.** La dent se comporte comme une petite poutre encastrée dans la jante. L'effort de contact la fait fléchir : le pied est tendu du côté du flanc chargé et comprimé de l'autre côté.

**Concentration de contrainte.** Au raccordement entre le flanc et le fond de dent, la forme change brusquement. La contrainte y est bien plus forte que la contrainte de flexion « moyenne » : plus le rayon de raccordement est petit, plus le pic est élevé.

**Fatigue.** Chaque dent est chargée une fois par tour : à 1 450 tr/min, cela fait 2 millions de cycles par jour. Une contrainte trop forte, même inférieure à la limite élastique, finit par amorcer une fissure au point le plus tendu. La fissure progresse ensuite à chaque tour, jusqu'à la rupture de la dent.

**Déport de denture.** En décalant l'outil vers l'extérieur lors du taillage (déport $`x > 0`$), on obtient une dent plus épaisse au pied, sans changer l'entraxe si la roue reçoit un déport opposé.

**Grenaillage de précontrainte.** Projection de billes d'acier sur le pied de dent. Il crée une couche superficielle en compression qui retarde l'amorçage des fissures de fatigue.

### 4.2 Phénomènes observés sur le modèle simulé

| Phénomène | Ce qu'on voit | Valeur calculée |
|---|---|---|
| **Partage de charge** | La contrainte saute quand on passe de deux dents à une seule dent en prise | 260 MPa puis 520 MPa (denture A) |
| **Flexion de la dent** | La contrainte croît quand le contact monte vers la tête | De 520 à 573 MPa sur la zone à une dent |
| **Concentration de contrainte** | Tache rouge concentrée au raccordement, côté flanc chargé | Pic de 573 MPa au raccordement |
| **Effet de la correction** | Tache plus petite et moins intense sur la denture C | 478 MPa, soit − 17 % |

### 4.3 Lecture des couleurs de l'animation

**Ce que représente la couleur :** la première contrainte principale, c'est-à-dire la **traction** maximale en chaque point, de 0 (bleu) à 600 MPa (rouge). C'est la grandeur qui ouvre une fissure de fatigue.

| Zone | Couleur | Signification mécanique | Signification technologique |
|---|---|---|---|
| Raccordement côté flanc chargé | Rouge (A), jaune (C) | Pied tendu par la flexion, amplifié par la concentration de contrainte | **Lieu d'amorçage de la fissure** : c'est là que la dent casse |
| Point de contact | Petite tache bleu foncé | Contact localement comprimé | Le contact ne casse pas la dent ; il use le flanc (autre mode : écaillage) |
| Côté opposé du pied | Bleu | Zone comprimée par la flexion | Une fissure ne s'y amorce pas |
| Dents voisines et jante | Bleu foncé | Peu sollicitées | Pas de risque |

**Le rouge veut-il dire rupture immédiate ?** Non. 573 MPa reste loin de la limite élastique d'un acier cémenté (≈ 800 à 1 000 MPa à cœur, davantage en surface). Le danger est la **répétition** : des millions de cycles à ce niveau suffisent à amorcer une fissure. Le critère est donc le coefficient de sécurité en fatigue $`S_F`$, affiché par la jauge.

## 5. Construction du modèle dans COMSOL

### 5.1 Géométrie : profil taillé

Le profil n'est pas dessiné à la main : il est **généré par simulation du taillage** (script Python), en faisant rouler un outil-crémaillère normalisé sur le pignon et en retirant la matière balayée. On obtient la développante exacte et le raccordement réel créé par le rayon de tête de l'outil.

| Profils comparés | Maillage du pied de dent |
|---|---|
| ![Profils](results/E16_profils.png) | ![Maillage](results/E16_maillage.png) |
| Trois dentures taillées avec trois outils | Triangles quadratiques, 51 673 éléments |

| Donnée | Valeur | Choix |
|---|---|---|
| Pignon | $`z_1 = 20`$, module $`m = 3`$ mm, $`\alpha = 20°`$, largeur $`b = 30`$ mm | Pignon d'entrée du réducteur |
| Roue | $`z_2 = 40`$, rapport 2, entraxe 90 mm | Définit le trajet du contact |
| Outil | Crémaillère ISO 53 : saillie 1,25 m, rayon de tête $`\rho_{a0}`$ variable | Paramètre étudié |
| Modèle | Secteur de 3 dents, jante jusqu'au rayon 15,75 mm | La dent centrale est chargée, ses voisines tiennent compte de la rigidité réelle |

| Denture | Rayon de tête de l'outil | Déport | Particularité |
|---|---|---|---|
| A (d'origine) | 0,1 m = 0,3 mm | 0 | Raccordement serré, léger dégagement de pied |
| B | 0,38 m = 1,14 mm | 0 | Raccordement adouci |
| C (corrigée) | 0,38 m = 1,14 mm | + 0,3 | Pied plus épais et adouci |

### 5.2 Matériau

| Pièce | Matériau | Propriétés |
|---|---|---|
| Pignon | 18CrNiMo7-6 cémenté-trempé | $`E = 210`$ GPa ; $`\nu = 0{,}3`$ ; $`\sigma_{F,lim} = 500`$ MPa (ISO 6336-5, qualité MQ) |

### 5.3 Physique et conditions aux limites

| Élément | Condition dans COMSOL | Rôle |
|---|---|---|
| Hypothèse 2D | Déformations planes, épaisseur $`b`$ | Denture droite de 30 mm, 10 fois plus large que le module |
| Alésage de la jante | Encastrement | Liaison avec l'arbre |
| Flanc de la dent centrale | Pression normale au profil, répartie sur 0,6 mm autour du point de contact | Effort de la dent de la roue, dirigé selon la ligne d'action, sans frottement |
| Position du contact $`r_0`$ | Balayage paramétrique du pied vers la tête | Reproduit l'engrènement |
| Part de charge | 1 sur la zone à une seule dent, 0,5 sur les zones à deux dents | Partage de charge entre paires de dents |

### 5.4 Paramètres du problème

| Symbole | Expression | Valeur | Description |
|---|---|---|---|
| $`T_1`$ | donnée | 400 N·m | Couple sur le pignon (moteur de 60 kW à 1 450 tr/min) |
| $`d_1`$ | $`m\,z_1`$ | 60 mm | Diamètre primitif |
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

### 6.2 Trajet du contact et rapport de conduite

```math
\varepsilon_\alpha = \frac{\sqrt{r_{a1}^2 - r_{b1}^2} + \sqrt{r_{a2}^2 - r_{b2}^2} - a\,\sin\alpha}{\pi\,m\,\cos\alpha}
```

$`r_a`$ : rayons de tête, $`r_b = r\cos\alpha`$ : rayons de base, $`a`$ : entraxe. Application : $`\varepsilon_\alpha = 1{,}64`$. Le point le plus défavorable (HPSTC) est au rayon $`r_{HPSTC} = 30{,}46`$ mm pour les dentures A et B, et $`31{,}30`$ mm pour C.

### 6.3 Formule de Lewis (ordre de grandeur)

```math
\sigma_{Lewis} = \frac{F_t}{b\,m\,Y_L} = \frac{13\,333}{30 \times 3 \times 0{,}322} = 460~\text{MPa}
```

$`Y_L`$ : facteur de forme de Lewis pour $`z = 20`$. La formule ignore la concentration de contrainte et le partage de charge.

### 6.4 Méthode ISO 6336-3 (méthode B)

```math
\sigma_{F0} = \frac{F_t}{b\,m}\;Y_F\,Y_S
\qquad
S_F = \frac{\sigma_{F,lim}\,Y_{ST}}{K\,\sigma_F}
```

$`Y_F`$ : facteur de forme au point HPSTC, $`Y_S`$ : facteur de concentration de contrainte. Je les ai calculés pour chaque denture par la procédure de la norme (épaisseur et rayon du raccordement à la section critique à 30°).

| Denture | $`Y_F`$ | $`Y_S`$ | $`\sigma_{F0}`$ ISO |
|---|---|---|---|
| A | 1,79 | 2,00 | 529 MPa |
| B | 1,59 | 1,82 | 429 MPa |
| C | 1,27 | 2,12 | 400 MPa |

## 7. Résultats et interprétations

### 7.1 Comparaison analytique et COMSOL

| Grandeur au point HPSTC | Lewis | ISO 6336 | COMSOL | Écart COMSOL / ISO |
|---|---|---|---|---|
| Denture A | 460 MPa | 529 MPa | 573 MPa | + 8 % |
| Denture B | | 429 MPa | 516 MPa | + 20 % |
| Denture C | | 400 MPa | 478 MPa | + 20 % |

La méthode ISO, empirique, est calée sur des dentures standard : elle suit bien la denture A mais sous-estime l'effet du raccordement réel des dentures B et C. Le calcul par éléments finis, qui voit la forme exacte taillée par l'outil, est plus prudent : c'est lui que je retiens.

### 7.2 Contrainte en pied pendant l'engrènement

![Contrainte en pied pendant l'engrènement](results/E16_contrainte_engrenement.png)

**Lecture technologique :**
* La contrainte **double brutalement** au passage à une seule dent en prise. C'est cette marche, répétée à chaque tour, qui fatigue la dent.
* Le maximum est atteint en haut de la zone à une dent (HPSTC), et non pas en tête de dent : en tête, la charge est de nouveau partagée.
* Denture A : 573 MPa, au-delà des deux limites admissibles. Denture B : 516 MPa. Denture C : 478 MPa, sous la limite du pied grenaillé (485 MPa).

**Prédiction :** une erreur de pas ou une usure qui supprime le partage de charge (une dent porte seule de bout en bout) porterait la denture A à près de 700 MPa en tête : la rupture serait encore plus rapide. Un rapport de conduite plus élevé (denture plus fine, à module plus petit) étendrait au contraire les zones à deux dents.

### 7.3 Zone critique : comparaison des dentures A et C

![Pied de dent A et C](results/E16_zoom_pied_A_C.png)

**Lecture des couleurs :** la tache rouge de la denture A est étroite et intense : le raccordement de petit rayon concentre la contrainte sur une très petite surface. Sur la denture C, le raccordement plus large et le pied plus épais étalent la contrainte : la tache devient jaune et plus diffuse, le pic tombe de 573 à 478 MPa.

**Interprétation industrielle :** la position de la tache rouge correspond exactement à l'origine des cassures observées sur les dents rompues (faciès de fatigue avec lignes d'arrêt partant du raccordement). C'est la signature d'une rupture par fatigue de flexion, et non d'une surcharge unique.

### 7.4 Sécurité en fatigue

| Denture | Contrainte COMSOL | $`K\,\sigma_F`$ | $`\sigma_{F,lim}\,Y_{ST}`$ | $`S_F`$ | Verdict |
|---|---|---|---|---|---|
| A d'origine | 573 MPa | 945 MPa | 1 000 MPa | **1,06** | Rupture probable en service |
| B rayon adouci | 516 MPa | 851 MPa | 1 000 MPa | 1,18 | Insuffisant |
| C rayon + déport | 478 MPa | 789 MPa | 1 000 MPa | 1,27 | Insuffisant |
| C + grenaillage | 478 MPa | 789 MPa | 1 200 MPa | **1,52** | **Conforme** ($`\geq 1{,}5`$) |

Le grenaillage est compté avec un gain de 20 % sur la limite de fatigue en pied, valeur courante pour un acier cémenté (à confirmer avec le traitement réel).

## 8. Solution retenue

Aucune modification isolée ne suffit : il faut combiner **la géométrie** (moins de concentration de contrainte) et **l'état de surface** (plus de résistance à la fatigue).

| Action | Effet | Gain |
|---|---|---|
| Outil avec rayon de tête 0,38 m | Raccordement adouci | − 10 % de contrainte |
| Déport + 0,3 sur le pignon, − 0,3 sur la roue | Pied plus épais, même entraxe | − 7 % supplémentaires |
| Grenaillage du pied après cémentation | Couche en compression | + 20 % de résistance |
| **Ensemble** | $`S_F`$ passe de 1,06 à 1,52 | Durée de vie illimitée visée |

**Mise en œuvre :**
* Commander les pignons de remplacement avec un outil à rayon de tête plein (« full radius »), au lieu de l'outil à petit rayon qui laissait un dégagement en pied.
* Recalculer la roue avec un déport $`-0{,}3`$ pour garder l'entraxe de 90 mm.
* Spécifier le grenaillage du pied de dent (intensité à définir avec le traiteur thermique).
* Contrôler à la mise en service la portée de denture (bleu de Prusse) : un mauvais alignement augmente $`K_{F\beta}`$ et annulerait une partie du gain.

## 9. Bilan et limites

| Point | Conclusion |
|---|---|
| Cause de la rupture | Fatigue de flexion en pied, au raccordement de petit rayon, côté flanc chargé |
| Moment critique | Zone à une seule dent en prise, au point HPSTC |
| Solution | Raccordement plein, déport positif et grenaillage : $`S_F`$ de 1,06 à 1,52 |

**Limites :**
* Modèle 2D : la répartition de la charge sur la largeur est prise en compte par le facteur $`K_{F\beta}`$, pas par le calcul.
* Le partage de charge est imposé (50 % / 100 %) ; un calcul de contact entre les deux roues donnerait la transition réelle, plus progressive.
* Matériau élastique, contraintes résiduelles de cémentation et de grenaillage non modélisées : leur effet est inclus par les limites de fatigue normalisées.

## 10. Compétences mobilisées

* Génération exacte d'un profil de denture par simulation du taillage (Python, Shapely).
* Modélisation 2D en déformations planes et balayage de la position du contact.
* Analyse de l'engrènement : rapport de conduite, partage de charge, point HPSTC.
* Calcul ISO 6336-3 (méthode B) et comparaison avec les éléments finis.
* Diagnostic de rupture par fatigue et définition d'une correction de denture.

## 11. Environnement logiciel

* COMSOL Multiphysics 2027 : Mécanique du solide 2D, balayage paramétrique.
* Python (NumPy, Shapely, Matplotlib, Pillow) : génération des profils, calcul ISO 6336, graphiques et animation.

| Fichier | Contenu |
|---|---|
| `scripts/gear_profile.py` | Génération du profil de denture taillé par outil-crémaillère |
| `scripts/iso6336.py` | Facteurs $`Y_F`$ et $`Y_S`$ selon ISO 6336-3, méthode B |
| `results/E16_contrainte_pied.csv` | Contrainte en pied pour chaque position du contact et chaque denture |
