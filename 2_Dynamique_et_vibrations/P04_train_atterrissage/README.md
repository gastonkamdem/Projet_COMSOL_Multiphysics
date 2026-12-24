# P04 : train d'atterrissage oléopneumatique, essai de chute

> **Problème.** Un avion d'affaires (4 t par jambe de train principal) touche la piste à 3,05 m/s. L'amortisseur oléopneumatique a un diaphragme percé d'un trou de 28 mm : l'huile passe trop facilement, l'amortisseur **talonne** (il arrive en butée à 350 mm de course). L'effort au sol monte à **2,68 fois le poids** et la jambe en acier dépasse sa limite d'élasticité (**1 085 MPa** pour 860 MPa admissibles).
>
> **Solution.** Même avion, même vitesse, même jambe, même azote, même diaphragme. On ajoute une **aiguille de dosage** conique qui referme progressivement le passage de l'huile (Ø équivalent 20 → 14 mm). L'effort au sol reste sur un palier de **1,54 g** et la course s'arrête à 318 mm. Le rendement passe de 38 % à **87 %** et la contrainte maximale tombe à **623 MPa** (marge 1,38).

## La solution adoptée, avant les résultats

![Ce qui change](results/P04_ce_qui_change.png)

## Le résultat

![Animation de l'atterrissage](results/P04_atterrissage.gif)

![Problème et solution](results/P04_probleme_solution.png)

---

## 1. Objet

Simuler en dynamique l'essai de chute d'une jambe de train oléopneumatique, comparer trois lois d'amortissement, puis vérifier la tenue de la jambe à l'effort maximal obtenu.

## 2. Données et hypothèses

| Grandeur | Notation | Valeur | Statut |
|---|---|---|---|
| Masse reprise par la jambe | $M$ | 4 000 kg | avion d'affaires de 9 t (hypothèse) |
| Masse non suspendue (roue, frein, tige) | $m_w$ | 80 kg | hypothèse |
| Vitesse verticale à l'impact | $v_0$ | 3,05 m/s (10 ft/s) | cas limite des règlements CS-25 |
| Portance | | égale au poids pendant l'impact | hypothèse réglementaire |
| Piston | $D_p$ | 100 mm | hypothèse |
| Azote : pression de gonflage, volume, exposant | $p_0,\ V_0,\ n$ | 1,5 MPa ; 3,5 L ; 1,3 | jambe détendue ; compression rapide |
| Huile : masse volumique, coefficient de débit | $\rho,\ C_d$ | 870 kg/m³ ; 0,7 | valeurs usuelles |
| Course disponible | $s_{max}$ | 350 mm | hypothèse |
| Pneu (raideur) | $k_t$ | 1,2 MN/m | ordre de grandeur |
| Jambe : acier 40NiCrMo7 trempé-revenu | $E,\ R_e$ | 205 GPa ; 860 MPa | hypothèse |

Tous les fichiers sont fournis : [parametres.txt](comsol/parametres.txt), [variables.txt](comsol/variables.txt) et les séries temporelles calculées ([serie_0.csv](comsol/serie_0.csv), [serie_1.csv](comsol/serie_1.csv), [serie_2.csv](comsol/serie_2.csv)).

## 3. Modèle

### 3.1 Physique de l'amortisseur oléopneumatique

L'amortisseur oléopneumatique combine deux effets dans le même cylindre :

- **Ressort à gaz** : l'azote enfermé est comprimé par la course $s$. Son effort croît fortement en fin de course ; il porte l'avion au sol.
- **Amortissement hydraulique** : l'huile est forcée à travers un orifice. Son effort croît comme le carré de la vitesse ; c'est lui qui absorbe l'énergie de l'impact.

On définit $A_p$ l'aire du piston, $A_o$ l'aire de passage de l'huile et $\dot s$ la vitesse de compression :

$$
F_{gaz} = p_0 A_p \left(\frac{V_0}{V_0 - A_p\,s}\right)^{n}, \qquad
F_{huile} = \frac{\rho\,A_p^3}{2\,(C_d\,A_o)^2}\,\dot s\,|\dot s|, \qquad
F_{butée} = k_b\,\max(s - s_{max},\,0)
$$

Le modèle a deux degrés de liberté : $x_1$ (avion) et $x_2$ (roue), avec $s = x_1 - x_2$ et l'effort du pneu $F_t = k_t\,x_2$. Comme la portance équilibre le poids, ces efforts sont seuls en jeu :

$$
M\,\ddot x_1 = -(F_{gaz} + F_{huile} + F_{butée}), \qquad m_w\,\ddot x_2 = F_{gaz} + F_{huile} + F_{butée} - F_t
$$

**Talonnage** : quand la course atteint la butée, l'énergie restante est arrêtée par un contact métal-métal, très raide, d'où un pic d'effort.

**Aiguille de dosage** : tige conique fixée au fût, qui traverse le trou du diaphragme. Plus la jambe s'enfonce, plus l'aiguille est épaisse dans le trou et plus le passage restant est petit. On règle ainsi l'effort hydraulique pour qu'il compense la montée du ressort à gaz.

### 3.2 Les trois lois d'amortissement comparées

| Cas | Passage de l'huile | Rôle |
|---|---|---|
| Problème | trou libre Ø 28 mm | conception d'origine (sous-amortie) |
| Variante | trou libre Ø 14 mm | sur-amortie : on a seulement réduit le trou |
| Solution | trou Ø 28 mm + aiguille Ø 19,6 → 24,2 mm, soit un passage équivalent Ø 20 → 14 mm sur 300 mm | passage variable |

### 3.3 Tenue de la jambe

![Maillage et conditions aux limites](results/P04_maillage_conditions.png)

| Condition | Où | Pourquoi |
|---|---|---|
| ① Encastrement | face supérieure du fût | fixation à la structure de l'avion (tourillon) |
| ② Effort de la roue | extrémité de la fusée | effort vertical maxi de l'étude dynamique + 25 % vers l'arrière (traînée de mise en rotation de la roue) |
| Paliers | entre fût et tige | liaison collée (les jeux des paliers sont négligés) |

### 3.4 Reproduire le modèle dans COMSOL, clic par clic

**Dynamique de la chute**

1. **Nouveau modèle** : Assistant de modèle › 3D › Mathématiques › EDO et EAD › **EDO et EAD globales** › Temporel › Terminer.
2. **Paramètres** › Charger depuis un fichier › `parametres.txt` ; Définitions › **Variables** › Charger depuis un fichier › `variables.txt`.
3. **Équations globales** : deux lignes. Nom `x1`, équation `M*x1tt+Fs`, valeur initiale 0, dérivée initiale `v0` ; nom `x2`, équation `mw*x2tt-Fs+Ft`, 0, `v0`. Unités : variable dépendante « Déplacement », terme source « Force ».
4. **Étude 1** : Temporel, `range(0,0.0002,0.6)` s ; clic droit › **Balayage paramétrique** : `dA` = 28 14 20 mm et `dB` = 28 14 14 mm (mêmes positions dans les deux listes) › Calculer.
5. **Résultats** : Groupe de graphiques 1D › **Graphe global** `Ft/(M*g_const)` et `s` en fonction du temps, un tracé par cas.

**Tenue de la jambe** (même fichier)

6. **Géométrie** (unité mm) : **Cylindres** fût (`Do`, `Di`, `Lo`, haut en z = 0) et tige (`dpo`, `dpi`, `Lpi`, recouvrement `Lov`) creusés par **Différence** ; deux bagues de palier (Ø `Di`/`dpo`, 40 mm) au bas du fût et en haut de la tige ; **Cylindre** fusée Ø `da`, longueur `La`, axe y, près du bas de la tige ; **Union** sans frontières intérieures.
7. **Matériau** : acier, E = 205 GPa, ν = 0,29, ρ = 7 850 kg/m³.
8. **Ajouter une physique** › Mécanique du solide : **Encastrement** sur la face z = 0 ; **Chargement sur frontière** sur la face d'extrémité de la fusée, type **Force totale** (`kD*Fv` ; 0 ; `Fv`).
9. **Maillage** : Physique, taille Fin (18 450 tétraèdres).
10. **Étude 2** : Stationnaire (décocher les équations globales) › Calculer ; Surface `solid.mises` (MPa, 0 à 860, table Traffic).
11. **Solution** : `dA` = 20 mm, `dB` = 14 mm, `Fv` = 60 534 N › Calculer les deux études.

## 4. Résultats commentés

![Dynamique](results/P04_dynamique.png)

| Grandeur | Ø 28 mm (problème) | Ø 14 mm (variante) | Aiguille (solution) |
|---|---|---|---|
| Effort au sol maxi / poids | **2,68** (talonnage à 0,23 s) | 2,35 (pic à 0,07 s) | **1,54** (palier) |
| Course maxi | **350 mm (butée)** | 258 mm | 318 mm |
| Rendement de l'amortisseur $\eta$ | 38 % | 74 % | **87 %** |
| Contrainte maxi dans la jambe | **1 085 MPa** | — | **623 MPa** |
| Raccord fusée / tige | 859 MPa | — | 494 MPa |

**Rendement** : $\eta = \dfrac{\int F_t\,dx_1}{F_{max}\,x_{1,max}}$, rapport entre l'énergie absorbée et l'aire du rectangle effort maxi × course. Un amortisseur idéal (effort constant) a $\eta$ = 100 %.

![Bilan](results/P04_bilan.png)

- **Trou de 28 mm** : au début, l'huile passe sans freiner ; seul l'azote retient l'avion. L'énergie n'est pas absorbée et la jambe talonne : 20 kN passent par la butée, avec un choc dans la structure.
- **Trou de 14 mm** : l'huile freine trop fort au moment où la vitesse est maximale, d'où un pic de 2,35 g dès 0,07 s. Réduire le trou ne fait que déplacer le problème.
- **Aiguille** : le passage est grand quand la vitesse est grande (impact), puis se referme quand la vitesse baisse et que l'azote se comprime. L'effort reste sur un palier de 1,5 g ; c'est le rendement le plus élevé pour la course disponible.
- **Jambe** : la contrainte suit l'effort ; le maxi est au palier bas du fût et au raccord fusée / tige, deux angles vifs. La solution ne modifie pas la jambe : elle la décharge.

## 5. Justification analytique

**Course nécessaire.** L'énergie cinétique de l'avion, $E = \tfrac12 M v_0^2$ = ½ × 4 000 × 3,05² = **18 605 J**, est absorbée sur la course $x_{1,max}$ avec le rendement $\eta$ :

$$
x_{1,max} = \frac{E}{\eta\,F_{max}} = \frac{18\,605}{0{,}87 \times 60\,534} = 0{,}353\ \text{m}
$$

COMSOL donne **365 mm** (écart 3 %, l'énergie de la roue et du pneu n'étant pas comptée dans la formule).

**Flexion de la fusée.** Le moment au raccord, avec le bras de levier $b$ = 191 mm entre la tige et le centre de roue, et le module de flexion d'un cylindre plein $Z = \pi d_a^3/32$ :

$$
\sigma_{nom} = \frac{F_v\,b\,\sqrt{1+k_D^2}}{\pi d_a^3/32} = \frac{105\,306 \times 0{,}191 \times 1{,}031}{\pi \times 0{,}070^3/32} = 616\ \text{MPa}
$$

COMSOL donne 859 MPa dans l'angle vif du raccord : **coefficient de concentration de contrainte** $K_t$ ≈ 1,4. Pour la solution : 354 MPa nominaux, 494 MPa calculés (même $K_t$).

## 6. Vérification problème / solution, toutes choses égales par ailleurs

Même masse, même vitesse d'impact, même portance, même azote (pression et volume), même pneu, même diaphragme Ø 28 mm, même jambe, même acier, même maillage. Change seulement l'aiguille de dosage dans le passage de l'huile. Toutes les grandeurs s'améliorent : effort, course, rendement, contrainte.

## 7. Préconisations

1. **Aiguille de dosage** profilée sur le diagramme effort-course visé, et non trou fixe : objectif $\eta$ ≥ 85 %.
2. **Garder une marge de course** (ici 32 mm) pour les cas plus sévères : atterrissage dur, pneu dégonflé, azote froid.
3. **Arrondir les angles vifs** de la jambe (raccord fusée / tige, épaulement du palier) pour ramener $K_t$ vers 1,1.
4. Valider par **essai de chute** au banc (CS 25.723) et vérifier la jambe en **fatigue** sur le spectre d'atterrissages.

## 8. Conclusion

Avec un trou fixe de 28 mm, l'amortisseur talonne : 2,68 g au sol et une jambe au-delà de sa limite d'élasticité. Réduire le trou à 14 mm crée un autre pic (2,35 g). Une aiguille de dosage, qui referme le passage au fil de la course, donne un palier de 1,54 g et un rendement de 87 %, avec la même jambe ramenée à 623 MPa. Le modèle est vérifié par le bilan d'énergie (3 %) et par la flexion de la fusée.

---

Fichiers : modèles `P04_probleme.mph` et `P04_solution.mph` (non versionnés) ; figures produites par [scripts/P04_figures.py](scripts/P04_figures.py).
