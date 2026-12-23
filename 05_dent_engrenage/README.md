# Note de calcul : dent d'engrenage cassée au pied (E16)

**Logiciel :** COMSOL Multiphysics 2027 (Mécanique du solide 2D, contact), exploité avec Python
**Domaine :** transmissions de puissance, engrenages, fatigue

## 1. Objet

Le pignon d'un réducteur de convoyeur perd une dent après quelques mois de service. La cassure part toujours du même endroit : le raccordement au pied de la dent, du côté du flanc qui pousse.

Cette note doit :
* expliquer pourquoi la dent casse au pied et à quel moment de la rotation elle souffre le plus ;
* vérifier la tenue en fatigue de la denture d'origine ;
* proposer une denture qui tient, sans changer le réducteur (même entraxe, mêmes arbres).

| Secteur | Engrenages concernés | Enjeu |
|---|---|---|
| Manutention, mines | Réducteurs de convoyeurs, broyeurs | Chocs au démarrage, arrêts coûteux |
| Éolien | Multiplicateurs | Fatigue à très grand nombre de cycles |
| Automobile | Boîtes de vitesses | Masse minimale, durée de vie garantie |

## 2. Données d'entrée et hypothèses

- **Chargement :** couple de 400 N·m sur le pignon (moteur de 60 kW à 1 450 tr/min).
- **Sens de rotation :** le **pignon moteur** (20 dents, en bas sur les figures) tourne dans le **sens trigonométrique** ; il entraîne la **roue menée** (40 dents, en haut), qui tourne dans le **sens horaire**. Au point de contact, les deux dentures défilent dans le même sens (vers la gauche des images). Ce sens fixe le flanc qui pousse, donc le côté du pied de dent qui est tendu.
- **Conditions aux limites :** alésage de la roue bloqué (il représente la charge entraînée) ; alésage du pignon rigide, tourné d'un petit angle imposé.
- **Matériau :** acier 18CrNiMo7-6 cémenté-trempé, $`E = 210`$ GPa, $`\nu = 0{,}3`$, limite de fatigue en pied $`\sigma_{F,lim} = 500`$ MPa (ISO 6336-5, qualité MQ).
- **Comportement :** élastique linéaire, déformations planes (denture droite de 30 mm de large), contact sans frottement, calcul statique à chaque position.
- **Critère de dimensionnement :** coefficient de sécurité en fatigue de flexion $`S_F \geq 1{,}5`$ (ISO 6336-3), soit une contrainte au pied admissible de **404 MPa**.

## 3. Modèle éléments finis

| Paire complète et sens de rotation | Profils des deux dentures |
|---|---|
| ![Paire complète](results/E16_paire_vue.png) | ![Profils](results/E16_profils.png) |
| Pignon 20 dents (sens trigonométrique) et roue 40 dents (sens horaire) | Denture d'origine A (rouge) et denture optimisée C (vert) |

**Lecture de la paire complète :** les deux roues sont modélisées en entier, avec leurs moyeux. Les flèches donnent le sens de rotation de chacune. Toute la denture est bleu foncé (peu chargée) sauf au point d'engrènement : seules les deux ou trois dents en prise travaillent à un instant donné.

**Lecture des profils :** les dentures ne sont pas dessinées à la main, mais **par simulation du taillage** (script Python) : un outil en forme de crémaillère roule sur la pièce et enlève la matière, comme en atelier. On obtient donc la vraie forme du pied de dent. La denture C a un pied plus épais (déport + 0,3) et un raccordement plus arrondi (outil à rayon de tête plus grand) : c'est exactement la zone où la dent casse.

![Maillage](results/E16_maillage.png)

**Lecture du maillage :** à gauche, la paire complète ; le cadre rouge marque la zone d'engrènement agrandie à droite. Les éléments sont petits (0,1 mm) là où la contrainte varie vite : sur les flancs qui se touchent et dans les raccordements de pied, où la fissure démarre. Ils grossissent dans les jantes et autour des alésages, peu sollicités, pour limiter le temps de calcul. Un maillage trop grossier au pied lisserait le pic de contrainte et sous-estimerait le risque de rupture ; un maillage trop grossier sur les flancs donnerait un contact instable et un mauvais partage de la charge.

| Donnée | Valeur | Choix |
|---|---|---|
| Pignon | $`z_1 = 20`$, module $`m = 3`$ mm, angle de pression $`\alpha = 20°`$, largeur $`b = 30`$ mm | Pignon d'entrée du réducteur |
| Roue | $`z_2 = 40`$ | Rapport de réduction 2 |
| Entraxe | 90,1 mm | 0,1 mm de plus que la valeur théorique : jeu de fonctionnement |
| Arêtes de tête | Arrondies à 0,25 mm | Comme une denture réelle ébavurée |
| Contact | Pénalité, sans frottement, sur les flancs des dents de la zone d'engrènement | Calcule quelles dents se touchent et comment l'effort se partage |
| Rotation | Pas de 2,25° du pignon, la roue suit dans le rapport 2 | Suit une dent pendant tout son passage |
| Maillage | Triangles quadratiques : environ 137 000 (137 941 pour A, 136 812 pour C) ; 0,1 mm sur les dentures en prise | Contact et pied de dent finement décrits |

### Physique du problème et conditions aux limites

**Physique :** mécanique du solide 2D en déformations planes, statique, matériau élastique linéaire, avec contact entre les dentures. L'engrenage tourne en réalité ; le calcul le représente par une suite de positions, chacune résolue en statique.

![Conditions aux limites](results/E16_conditions_limites.png)

**Lecture de la figure :** à gauche, la paire complète avec le sens de rotation en service ; à droite, le zoom sur la zone d'engrènement, où sont définies les surfaces de contact. Chaque couleur est une condition appliquée sur des bords précis.

| Couleur | Bords | Condition dans COMSOL | Comment elle est appliquée | Sens physique |
|---|---|---|---|---|
| Rouge | Alésage de la roue (Ø70) | Contrainte fixe | Déplacements nuls | L'arbre de la roue menée, retenu par la charge du convoyeur |
| Orange | Alésage du pignon (Ø24) | Connecteur rigide, rotation imposée | Le bord reste indéformable et tourne d'un angle $`\varphi_P`$ autour du centre du pignon, en 6 paliers de 0,8 à 2,8 mrad | Le moteur pousse le pignon contre la roue ; le couple transmis $`M`$ est le résultat du calcul |
| Bleu et vert | Flancs de la roue et du pignon dans la zone d'engrènement | Paire de contact, pénalité, sans frottement | Les deux surfaces ne peuvent pas s'interpénétrer ; l'effort de contact n'existe que là où elles se touchent | Transmission de l'effort de dent à dent ; le calcul trouve seul combien de dents portent la charge |
| Gris | Autres bords | Libre | Aucun effort | Dents hors engrènement, jantes |
| (hypothèse) | Toute la paire | Déformations planes, épaisseur $`b = 30`$ mm | Pas de déformation selon la largeur | Denture droite, large devant le module |

**Pourquoi imposer une rotation plutôt qu'un couple ?** Quand une dent entre ou sort du contact, un couple imposé fait « tomber » le pignon dans le jeu et le calcul diverge. Une petite rotation imposée garde le pignon en position ; le couple transmis $`M`$ est relevé à chaque palier :

```math
M = b \oint_{\Gamma_C} T_n \left( x\,n_y - y\,n_x \right) \mathrm{d}s
```

avec $`T_n`$ la pression de contact, $`(n_x, n_y)`$ la normale au flanc et $`\Gamma_C`$ les flancs en contact.

**Méthode de chargement :** à chaque position, l'angle imposé au pignon est augmenté en 6 paliers ; COMSOL donne le couple transmis et la contrainte au pied à chaque palier, puis les résultats sont interpolés au couple nominal de 400 N·m (script Python). Ce pilotage en rotation est plus stable qu'un couple imposé quand les dents entrent et sortent du contact.

## 4. Phénomènes étudiés

**Engrènement et rapport de conduite.** Pendant la rotation, le point de contact entre deux dents glisse le long du flanc. Le rapport de conduite $`\varepsilon_\alpha`$ indique combien de paires de dents sont en prise en moyenne. Ici $`\varepsilon_\alpha = 1{,}64`$ : deux dents se partagent l'effort la plupart du temps, mais **une seule dent porte tout l'effort** pendant une partie du passage.

**Flexion de la dent.** La dent se comporte comme une petite poutre encastrée dans la jante. L'effort de la roue la fait fléchir : son pied est tendu du côté du flanc qui pousse et comprimé de l'autre.

**Concentration de contrainte.** Au raccordement entre le flanc et le fond de dent, la forme change brusquement : la contrainte y est bien plus forte que la contrainte de flexion moyenne. Plus le raccordement est serré, plus le pic est élevé.

**Fatigue.** Chaque dent est chargée une fois par tour, soit 2 millions de cycles par jour à 1 450 tr/min. Une contrainte répétée, même inférieure à la limite élastique, finit par amorcer une fissure au point le plus tendu, qui progresse à chaque tour jusqu'à la rupture.

**Déport de denture.** Lors du taillage, on éloigne l'outil du centre du pignon (déport $`x > 0`$) : la dent est plus épaisse au pied. La roue reçoit le déport opposé ($`-x`$) pour garder le même entraxe.

**Grenaillage de précontrainte.** On projette à grande vitesse de petites billes d'acier sur le pied de dent. Le métal tassé en surface reste comprimé ; or une fissure de fatigue a besoin de traction pour s'ouvrir : son départ est retardé.

## 5. Résultats : denture d'origine (problème)

### 5.1 Animation de l'engrènement

![Engrènement, denture d'origine](results/E16_engrenement_A.gif)

**Comment lire l'animation :**
1. **À gauche :** la paire complète. Flèche rouge : le pignon moteur tourne dans le sens trigonométrique ; flèche bleue : la roue menée tourne dans le sens horaire. Le cercle rouge suit la dent étudiée.
2. **À droite :** le zoom sur cette dent, avec les dents de la roue qui appuient sur son flanc gauche (petite tache bleu foncé : contact comprimé).
3. **Sous le zoom :** le nombre de dents en prise et la part d'effort portée par la dent étudiée ; le cartouche rappelle que, au contact, les deux dentures défilent vers la gauche.
4. **En bas :** la contrainte au pied au fil de la rotation ; le cercle rouge suit l'instant affiché, le pointillé est la limite admissible.

**Ce qu'on observe :** quand la dent devient seule en prise, une tache rouge apparaît au raccordement du pied, côté flanc qui pousse : 516 MPa, au-dessus de l'admissible. C'est le lieu exact d'amorçage des fissures relevé sur les dents cassées.

### 5.2 Contrainte au pied pendant l'engrènement

![Contrainte au pied pendant l'engrènement](results/E16_contrainte_engrenement.png)

**Ce que montre le graphe :** la contrainte de traction au pied de la dent étudiée, au couple nominal, de son entrée en prise (à gauche) à sa sortie (à droite), pour les deux dentures.

**Lecture technologique :**
* La contrainte **double brutalement** quand la dent devient seule en prise : c'est cette marche, répétée à chaque tour, qui fatigue le pied.
* Denture A (rouge) : pic de 516 MPa, au-dessus de l'admissible de 404 MPa. Denture C (vert) : 366 MPa, en dessous sur tout le passage.
* Entre deux passages, la contrainte retombe à zéro : le pied subit un cycle complet de traction à chaque tour, le cas le plus sévère en fatigue.

**Prédiction :** une usure, une erreur de pas ou un défaut d'alignement qui réduit le partage de charge allonge la zone à une seule dent : la denture A dépasserait 550 MPa et casserait encore plus tôt.

### 5.3 Partage de la charge entre les dents

![Partage de la charge](results/E16_partage_charge.png)

**Ce que montre le graphe :** la part de l'effort total portée par la dent étudiée, calculée par le contact (et non imposée).

**Lecture technologique :**
* La dent porte 40 % de l'effort en entrant en prise, puis de plus en plus, jusqu'à 100 % quand sa voisine sort du contact.
* Sous charge, les dents fléchissent et la dent suivante touche plus tôt que ne le prévoit la géométrie : la zone à une seule dent est plus courte. Un calcul sans contact ne voit pas cet effet.
* Les deux dentures montent toutes deux à 100 % : le partage de charge est semblable. Le gain de la denture C (vert) vient donc de la forme de son pied, pas d'un meilleur partage.

**Interprétation industrielle :** les logiciels de calcul d'engrenages (KISSsoft, Romax) font ce calcul de partage pour définir les corrections de profil (dépouille de tête) qui adoucissent l'entrée en prise et réduisent les chocs.

### 5.4 Lecture des couleurs

La couleur est la **première contrainte principale**, c'est-à-dire la traction maximale en chaque point, de 0 (bleu) à 500 MPa (rouge). C'est la grandeur qui ouvre une fissure de fatigue.

| Zone | Couleur | Signification mécanique | Signification technologique |
|---|---|---|---|
| Pied du pignon, côté flanc qui pousse | Rouge (A), jaune-vert (C) | Pied tendu par la flexion, amplifié par la concentration de contrainte | Lieu d'amorçage de la fissure : la dent casse ici |
| Point de contact entre les dents | Petite tache bleu foncé | Contact localement comprimé | Use le flanc (autre mode de défaillance), ne casse pas la dent |
| Pied de la dent de la roue | Jaune | La roue fléchit aussi | Moins critique : la dent de la roue, plus épaisse au pied, résiste mieux |
| Jantes et moyeux | Bleu foncé | Peu sollicités | Pas de risque |

**Le rouge veut-il dire rupture immédiate ?** Non : 516 MPa reste sous la limite élastique d'un acier cémenté. Le danger est la répétition : des millions de cycles à ce niveau amorcent une fissure. Le critère est donc $`S_F`$.

## 6. Justification analytique (ISO 6336-3, méthode B)

Modèle : dent isolée en flexion, chargée au point le plus défavorable, avec un facteur de forme et un facteur de concentration de contrainte.

```math
F_t = \frac{2\,T_1}{d_1}
\qquad
\sigma_{F0} = \frac{F_t}{b\,m}\,Y_F\,Y_S
\qquad
S_F = \frac{\sigma_{F,lim}\,Y_{ST}}{K\,\sigma_F}
\qquad
\varepsilon_\alpha = \frac{\sqrt{r_{a1}^2 - r_{b1}^2} + \sqrt{r_{a2}^2 - r_{b2}^2} - a\,\sin\alpha}{\pi\,m\,\cos\alpha}
```

| Nom | Expression | Valeur | Description |
|---|---|---|---|
| $`T_1`$ | donnée | 400 N·m | Couple sur le pignon |
| $`d_1`$ | $`m\,z_1`$ | 60 mm | Diamètre primitif du pignon |
| $`F_t`$ | $`2\,T_1/d_1`$ | 13 333 N | Effort tangentiel sur la dent |
| $`r_a`$, $`r_b`$ | $`r_b = r\cos\alpha`$ | | Rayons de tête et de base ; $`a`$ : entraxe |
| $`\varepsilon_\alpha`$ | formule ci-dessus | 1,64 | Rapport de conduite |
| $`Y_F`$ | ISO 6336-3 | 1,79 (A) ; 1,27 (C) | Facteur de forme de la dent |
| $`Y_S`$ | ISO 6336-3 | 2,00 (A) ; 2,12 (C) | Facteur de concentration de contrainte au raccordement |
| $`\sigma_{F0}`$ | $`F_t\,Y_F\,Y_S/(b\,m)`$ | 529 MPa (A) ; 400 MPa (C) | Contrainte au pied selon la norme |
| $`K`$ | $`K_A\,K_v\,K_{F\beta} = 1{,}25 \times 1{,}10 \times 1{,}20`$ | 1,65 | Facteur de charge : chocs du convoyeur, effet dynamique, défaut d'alignement |
| $`\sigma_{F,lim}\,Y_{ST}`$ | ISO 6336-5 | 1 000 MPa | Limite de fatigue en pied de l'acier cémenté |
| $`\sigma_{adm}`$ | $`1\,000/(1{,}5\,K)`$ | 404 MPa | Contrainte admissible pour $`S_F = 1{,}5`$ |
| $`\sigma_{Sim}`$ | relevé COMSOL | 516 MPa (A) ; 366 MPa (C) | Contrainte maximale au pied, paire complète |
| $`\varepsilon`$ | $`\lvert \sigma_{Sim} - \sigma_{F0} \rvert / \sigma_{F0}`$ | 2,5 % (A) ; 8,5 % (C) | Écart simulation / norme |

L'ordre de grandeur est validé. COMSOL est légèrement plus bas que la norme parce qu'il calcule le partage réel de la charge, alors que la norme suppose la dent seule au point le plus défavorable. Le dimensionnement est mené sur $`\sigma_{Sim}`$.

Calcul reproductible : [iso6336.py](scripts/iso6336.py)

## 7. Vérification de la tenue et choix de la denture

### 7.1 Comparaison dans les mêmes conditions

La comparaison est faite **toutes choses égales par ailleurs** : seule la forme de la denture change, pour que l'écart de contrainte soit dû uniquement à elle.

| Paramètre | Denture A (d'origine) | Denture C (optimisée) |
|---|---|---|
| Couple, sens de rotation | 400 N·m ; pignon trigonométrique, roue horaire | identique |
| Module, nombres de dents, largeur, entraxe | 3 mm ; 20 et 40 ; 30 mm ; 90,1 mm | identique |
| Matériau, conditions aux limites, contact | 18CrNiMo7-6 ; roue bloquée, pignon entraîné ; pénalité | identique |
| Maillage, pas de rotation | 0,1 mm ; 2,25° | identique |
| **Rayon de tête de l'outil de taillage** | **0,1 × m = 0,3 mm** | **0,38 × m = 1,14 mm** |
| **Déport pignon / roue** | **0 / 0** | **+ 0,3 / − 0,3** |

### 7.2 Animation de la denture optimisée

![Engrènement, denture optimisée](results/E16_engrenement_C.gif)

**Ce qu'on observe :** même sens de rotation, même couple, même lecture que l'animation 5.1. Quand la dent est seule en prise, le pied devient jaune-vert au lieu de rouge : 366 MPa, sous l'admissible. Le pied plus épais fléchit moins et le raccordement arrondi étale la contrainte.

### 7.3 Comparaison avant / après

![Comparaison avant et après](results/E16_comparaison_avant_apres.gif)

**Comment lire l'animation :** le cadre bleu rappelle ce qui est identique et ce qui change. Les deux zooms montrent la dent étudiée **au même instant de son engrènement**, avec le sens de rotation de chaque roue (↻ roue menée, sens horaire ; ↺ pignon moteur, sens trigonométrique). En bas, les deux courbes de contrainte sont tracées en fonction de l'avancement de la dent (0 % : entrée en prise, 100 % : sortie) ; les cercles suivent l'instant affiché.

**Ce que montre la comparaison :** pendant tout le passage, la courbe verte reste sous la rouge et sous la limite admissible. Au moment le plus chargé, la tache au pied passe du rouge (516 MPa) au jaune-vert (366 MPa) : − 29 %, pour la seule modification de l'outil de taillage.

### 7.4 Zone critique au moment le plus chargé

![Pied de dent A et C](results/E16_zoom_pied_A_C.png)

**Lecture :** sur la denture A, la tache rouge est petite et intense : le raccordement serré concentre la contrainte sur une très petite surface. Sur la denture C, le raccordement plus large étale la contrainte, d'où une tache plus diffuse et moins intense.

**Interprétation industrielle :** la position de la tache rouge coïncide avec l'origine des cassures sur les dents rompues (faciès de fatigue avec lignes d'arrêt partant du raccordement) : c'est une rupture par fatigue de flexion, et non une surcharge unique.

### 7.5 Verdict

| Nom | Expression | Denture A | Denture C |
|---|---|---|---|
| $`\sigma_{Sim}`$ | relevé COMSOL | 516 MPa | 366 MPa |
| $`K\,\sigma_{Sim}`$ | $`1{,}65\,\sigma_{Sim}`$ | 851 MPa | 604 MPa |
| $`S_F`$ | $`1\,000/(K\,\sigma_{Sim})`$ | **1,18** | **1,66** |
| $`S_F`$ avec grenaillage | limite de fatigue + 20 % | 1,41 | 1,99 |
| Verdict | $`S_F \geq 1{,}5`$ | **Non conforme** : rupture probable en service | **Conforme** |

Même grenaillée, la denture A reste insuffisante : la forme de la dent doit être corrigée.

## 8. Préconisations

**Solution retenue : denture optimisée C.** Le réducteur, l'entraxe et les arbres sont conservés ; $`S_F`$ passe de 1,18 à 1,66.

| Action | Effet |
|---|---|
| Outil de taillage à rayon de tête plein (0,38 × m) | Raccordement plus arrondi : moins de concentration de contrainte |
| Déport + 0,3 sur le pignon, − 0,3 sur la roue | Pied de dent plus épais, même entraxe |
| En option : grenaillage du pied de dent | Marge supplémentaire ($`S_F = 1{,}99`$), pour un convoyeur à chocs sévères |

**Mise en œuvre :**
* Commander les pignons de remplacement avec un outil à rayon de tête plein (« full radius »), et la roue avec un déport $`-0{,}3`$.
* Contrôler la portée de denture au montage (bleu de Prusse) : un mauvais alignement augmente $`K_{F\beta}`$ et réduirait le gain.
* Sens de rotation : le calcul vaut pour le pignon moteur tournant dans le sens trigonométrique. Si le convoyeur tourne dans les deux sens, c'est l'autre flanc qui pousse et l'autre côté du pied qui est tendu ; la denture étant symétrique, la conclusion reste valable.

## 9. Conclusion

- La dent casse par **fatigue de flexion**, au raccordement du pied, du côté du flanc qui pousse, quand elle est **seule en prise** : 516 MPa, $`S_F = 1{,}18`$.
- Dans les mêmes conditions, la **denture optimisée** (raccordement arrondi et déport + 0,3) ramène la contrainte à 366 MPa : $`S_F = 1{,}66`$, **conforme**.
- Le calcul éléments finis et la norme ISO 6336 concordent à moins de 9 %.

**Limites :**
* Modèle 2D : la répartition de la charge sur la largeur est prise en compte par $`K_{F\beta}`$.
* Quelques positions n'ont pas convergé : celles où une nouvelle paire de dents entre en contact par son arête de tête, dont la fin exacte de la zone à une seule dent. D'après un modèle simplifié à 3 dents, la contrainte y serait 5 à 10 % plus haute, ce qui ne change pas les conclusions.
* Calcul statique sans frottement à chaque position : les effets dynamiques sont représentés par $`K_v`$.

## 10. Fichiers et environnement

COMSOL Multiphysics 2027 (Mécanique du solide 2D, contact, balayages paramétriques) ; Python (NumPy, Shapely, Matplotlib, Pillow).

| Fichier | Contenu |
|---|---|
| `scripts/gear_pair.py` | Dessin du pignon et de la roue par simulation du taillage |
| `scripts/iso6336.py` | Facteurs $`Y_F`$ et $`Y_S`$ selon ISO 6336-3, méthode B |
| `scripts/pair_post.py` | Interpolation des résultats COMSOL au couple nominal |
| `scripts/graphes_paire.py`, `scripts/figs_paire.py` | Graphiques et figures |
| `scripts/anim_pair.py`, `scripts/anim_comparaison.py`, `scripts/sens.py` | Animations commentées et flèches du sens de rotation |
| `results/E16_paire_A_400Nm.csv`, `results/E16_paire_C_400Nm.csv` | Contrainte au pied et part de charge pour chaque position |
