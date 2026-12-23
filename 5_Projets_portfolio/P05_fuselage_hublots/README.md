# P05 : tronçon de fuselage pressurisé avec hublots, en éléments coques

> **Problème.** Sur un tronçon de fuselage en aluminium 2024-T3 (Ø 3,95 m, peau de 1,6 mm, cadres et lisses), les hublots sont découpés avec des **coins presque vifs** (rayon 20 mm) et **sans cadre de renfort**. Sous la pression de cabine (0,59 bar), la contrainte aux coins atteint **723 MPa**, deux fois la limite d'élasticité : c'est le mécanisme des accidents du Comet en 1954.
>
> **Solution.** Même hublot (230 × 330 mm), même peau, mêmes cadres et lisses, même pression : coins arrondis à **80 mm** et **cadre de hublot** (peau portée à 5,6 mm sur 80 mm autour de l'ouverture). La contrainte maximale tombe à **245 MPa** : sécurité 0,48 → 1,41.

## La solution adoptée, avant les résultats

![Ce qui change](results/P05_ce_qui_change.png)

Seuls changent le rayon des coins et l'épaisseur de peau autour de chaque hublot (jaune). L'ouverture vitrée garde ses dimensions.

## Le résultat

![Problème et solution](results/P05_probleme_solution.png)

---

## 1. Objet

Calculer la concentration de contrainte autour des hublots d'un fuselage pressurisé, avec une modélisation en **éléments coques**, et dimensionner le renfort d'ouverture.

## 2. Données et hypothèses

| Grandeur | Notation | Valeur | Source / statut |
|---|---|---|---|
| Rayon du fuselage | $R$ | 1975 mm | ordre de grandeur monocouloir (hypothèse) |
| Peau, cadres, lisses | $t_k,\ t_F,\ t_S$ | 1,6 ; 2,0 ; 1,6 mm | hypothèse |
| Pas des cadres | | 533 mm (21 in) | valeur usuelle |
| Hublot | $a_W \times b_W$ | 230 × 330 mm | ordre de grandeur |
| Pression différentielle cabine | $\Delta p$ | 0,59 bar (8,6 psi) | valeur usuelle en croisière |
| Aluminium 2024-T3 | $E,\ \nu,\ \rho,\ R_e$ | 73,1 GPa ; 0,33 ; 2780 kg/m³ ; 345 MPa | MMPDS / ASM |

Hypothèses : cadres réduits à leur âme (80 × 2 mm) ; rivets non modélisés (liaisons collées) ; la vitre n'est pas maillée mais sa poussée ($\Delta p \times$ aire du hublot) est appliquée sur le bord de l'ouverture.

## 3. Modèle

### 3.1 Pourquoi des éléments coques

| Approche | Principe | Ici |
|---|---|---|
| Volumes 3D | on maille l'épaisseur réelle | 1,6 mm d'épaisseur pour 4 m de diamètre : des millions d'éléments |
| Surface moyenne | on garde seulement la surface médiane de chaque tôle | base géométrique des coques |
| **Coques** | surface moyenne + épaisseur donnée en propriété, avec membrane et flexion | **95 000 triangles**, épaisseur modifiable sans remailler |

![Modèle et maillage](results/P05_modele_maillage.png)

### 3.2 Physique du problème et conditions aux limites

| Condition | Où | Pourquoi |
|---|---|---|
| ① Pression de cabine 0,59 bar | toute la peau, vers l'extérieur | chargement principal |
| ② Poussée de la vitre | bord des 6 hublots, radiale | la vitre transmet sa pression à la peau |
| ③ Effet de fond $\Delta p R / 2$ | arête $x = L$ de la peau | traction axiale des fonds pressurisés |
| ④ Plan de symétrie | arête $x = 0$ : déplacement axial nul | tronçon pris dans un fuselage plus long |
| ⑤ 3 points | anti-mouvement de corps rigide | n'apportent aucun effort |
| Grandes déformations | étude stationnaire | une peau mince sous pression travaille en membrane ; en petites déformations, le bord libre du hublot fléchit de façon irréaliste |

### 3.3 Reproduire le modèle dans COMSOL, clic par clic

Fichiers à charger : [comsol/parametres.txt](comsol/parametres.txt) et [comsol/variables.txt](comsol/variables.txt).

1. **Nouveau modèle** : Assistant de modèle › 3D › Mécanique des structures › **Coque** › Stationnaire › Terminer. Géométrie 1 › Unité : **mm**.
2. **Paramètres** : Paramètres 1 › **Charger depuis un fichier** › `parametres.txt`. **Variables** : Définitions › Variables › **Charger depuis un fichier** › `variables.txt`.
3. **Géométrie** :
   - **Cylindre** : rayon `R`, hauteur `L`, axe x.
   - Hublots : **Plan de travail** zx en y = `-R-100[mm]` › **Rectangle** `bW` × `aW` centré en (0 ; 533) › **Congé** de rayon `rc` sur les 4 coins ; **Extrusion** de `2*R+200[mm]` ; répéter en x = 1066 et 1599.
   - Booléens › **Différence** : cylindre − extrusions.
   - Cadres : 4 **Plans de travail** yz en x = 266,5 + 533 k › Cercle `R` − Cercle `R-hF` (Différence).
   - Lisses : Plan de travail xy › Rectangle `L` × `hS` en y = `R-hS`, puis Transformations › **Rotation** autour de x, 24 fois tous les 15° à partir de −82,5°.
   - **Union** de tout, avec « Conserver les frontières intérieures » coché › Construire tout.
4. **Sélections** (Définitions › Sélections) : **Cylindre** (rayon `R+1[mm]`, rayon intérieur `R-1[mm]`, axe x, entièrement à l'intérieur) = peau ; **Boîte** fine autour de chaque cadre ; **Boîte** autour des bords de hublots (arêtes).
5. **Matériau** : Aluminium 2024-T3 (E = 73,1 GPa, ν = 0,33, ρ = 2780 kg/m³), sur la peau, les cadres et les lisses.
6. **Physique** (Coque, sélection : peau + cadres + lisses) :

   | Nœud | Sélection | Réglage |
   |---|---|---|
   | Épaisseur et décalage 1 | toutes | `dS` |
   | **Chargement surfacique** | peau | Type : **Pression suiveuse** ; valeur `-dP` (le signe dépend de l'orientation des normales : vérifier que la peau grossit) |
   | **Chargement sur arête** (vitre) | bords des hublots | Force par unité de longueur : (0 ; `dP*Aw/Pw*Y/R` ; `dP*Aw/Pw*Z/R`) |
   | **Chargement sur arête** (effet de fond) | arêtes de la peau en x = L | (`dP*R/2` ; 0 ; 0) |
   | **Déplacement imposé** (arêtes) | arêtes en x = 0 | x prescrit = 0 |
   | **Déplacement imposé** (points) × 3 | (0 ; 0 ; ± R) et (0 ; R ; 0) | y = 0, y = 0, z = 0 |

7. **Maillage** : Taille maxi **30 mm**, mini 2 mm ; **Triangle libre** sur la coque, sous-nœud **Taille** sur les arêtes des hublots : maxi **4 mm**.
8. **Étude** : Stationnaire › cocher **Inclure la non-linéarité géométrique** › Calculer (environ 30 min).
9. **Résultats** : Surface `max(shell.mises_top,shell.mises_bot)` (MPa, 0 à 345, Rainbow) ; Surface `dS` (épaisseurs).
10. **Solution** : `rc` = 80 mm, `renf` = 1, Construire tout, Calculer.

## 4. Résultats commentés

**Concentration de contrainte** : autour d'une ouverture, l'effort circonférentiel qui ne peut plus traverser le trou se resserre sur ses bords ; le facteur $K_t$ est le rapport entre la contrainte au bord et la contrainte loin du trou.

| Grandeur | Problème | Solution |
|---|---|---|
| von Mises maxi de la peau | **723 MPa** (coins) | **245 MPa** |
| Coefficient de sécurité $R_e / \sigma_{\max}$ | 0,48 | 1,41 |
| Bord du hublot | 723 MPa | 131 MPa |
| Peau loin des hublots | 133 MPa | 129 MPa |
| Cadres | 72 MPa | 55 MPa |
| Déplacement maxi | 15,9 mm | 7,7 mm |

- **Problème** : $K_t$ ≈ 723 / 72 ≈ 10. Le coin de 20 mm concentre l'effort ; à ce niveau, la peau plastifie à chaque vol et une fissure de fatigue démarre au coin.
- **Solution** : le rayon de 80 mm adoucit le contournement de l'effort, et le cadre de hublot (3,5 fois plus épais) le reprend sur une plus grande section. Toutes les pièces s'améliorent, y compris les cadres.
- Les bords crénelés du cadre de hublot sur les images viennent de l'épaisseur affectée élément par élément ; en fabrication, c'est une pièce usinée aux contours lisses.

## 5. Justification analytique

Contrainte circonférentielle d'une coque cylindrique mince :

$$
\sigma_\theta = \frac{\Delta p\, R}{t_k} = \frac{0{,}059 \times 1975}{1{,}6} = 72{,}8\ \text{MPa}, \qquad \sigma_x = \frac{\Delta p\, R}{2\,t_k} = 36{,}4\ \text{MPa}
$$

COMSOL donne $\sigma_\theta$ = **72,2 MPa** au sommet du fuselage, entre deux cadres : **écart 1 %**. Le modèle est validé.

## 6. Vérification problème / solution, toutes choses égales par ailleurs

Même tronçon, même peau, mêmes cadres et lisses, même hublot vitré (230 × 330 mm), même pression, même taille de maillage. Changent seulement le rayon des coins (20 → 80 mm) et le cadre de hublot (+ 4 mm sur 80 mm).

## 7. Préconisations

1. **Jamais de coins vifs** sur une découpe de structure pressurisée : rayon d'au moins le quart de la petite dimension de l'ouverture.
2. **Cadre de hublot** usiné ou forgé, riveté à la peau, qui restitue la section de matière enlevée.
3. **Fatigue** : un fuselage voit un cycle de pressurisation par vol ; vérifier les coins de hublot en fatigue (courbe S-N du 2024-T3) et en tolérance aux dommages, pas seulement en statique.
4. **Contrôle en service** : inspection par courants de Foucault des coins de hublots.

## 8. Conclusion

La coque mince d'un fuselage porte très bien la pression (72 MPa, vérifié à 1 %), mais chaque ouverture multiplie localement la contrainte par 10 si ses coins sont vifs. Un arrondi de 80 mm et un cadre de hublot ramènent le maximum de 723 à 245 MPa, sous la limite d'élasticité, avec un modèle coque de 95 000 éléments.

---

**Fichiers.** Modèles COMSOL : `P05_probleme.mph`, `P05_solution.mph`. Figures : [scripts/P05_figures.py](scripts/P05_figures.py).
