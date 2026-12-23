# P02 : fuselage d'hélicoptère en composite carbone, coque multicouche

> **Problème.** La cellule d'un hélicoptère léger est une peau carbone/époxy de 8 plis (2 mm) drapée **[0/90/0/90]s**, avec une grande porte latérale à **coins presque vifs** (R 20 mm). En manœuvre limite (3,5 g, 1 200 kg en cabine, poussée du rotor de queue), les plis cassent aux coins de porte (**indice de rupture 10,7**), à la jonction avec la poutre de queue (**3,0**) et au bord de la fixation de la boîte de transmission principale, la BTP (**1,16**).
>
> **Solution.** Même cellule, même porte, mêmes charges. On change la structure seulement : peau **[0/45/-45/90]s** (mêmes 8 plis, même masse), coins de porte **R 150 mm** et **doubleurs de 4 plis ±45°** autour de la porte, de la fixation BTP et à la jonction de la poutre. Tous les indices passent **sous 1** (maxi 0,92), pour **+5,4 kg** (+5 % de la structure).

## La solution adoptée, avant les résultats

![Ce qui change](results/P02_ce_qui_change.png)

En vert : les zones à 12 plis (peau + doubleur). Partout ailleurs, la peau garde 8 plis ; seule leur orientation change. Le plancher sandwich est identique.

## Le résultat

![Problème et solution](results/P02_probleme_solution.png)

![Déformée animée](results/P02_deformation.gif)

---

## 1. Objet

Vérifier la cellule composite d'un hélicoptère léger en manœuvre limite, avec des **éléments coques multicouches** (un empilement de plis par zone), et la renforcer là où les plis cassent.

## 2. Données et hypothèses

| Grandeur | Notation | Valeur | Statut |
|---|---|---|---|
| Cabine (ellipsoïde) | $a \times b \times c$ | 2 200 × 800 × 900 mm (demi-axes) | ordre de grandeur, hélicoptère 5-6 places |
| Poutre de queue (cône) | $L_b,\ r_{b1} \to r_{b2}$ | 5 500 mm ; Ø 840 → 300 mm | hypothèse |
| Porte latérale | | 1 200 × 900 mm, un seul côté | hypothèse |
| Pli UD carbone/époxy | $E_1,\ E_2,\ G_{12},\ \rho$ | 135 GPa ; 10 GPa ; 5 GPa ; 1 600 kg/m³ | T300/914, ordre de grandeur |
| Résistances du pli | $X_t,\ X_c,\ Y_t,\ Y_c,\ S_{12}$ | 1 500 ; 1 200 ; 50 ; 250 ; 70 MPa | idem |
| Pli, peau | $t_p$, 8 plis | 0,25 mm ; 2 mm | hypothèse |
| Plancher | | sandwich 2 × 0,5 mm carbone + nid d'abeille 20 mm | identique dans les deux cas |
| Facteur de charge | $n$ | 3,5 | manœuvre limite, ordre de grandeur des règlements CS-27 |
| Charge sur le plancher | $m_P$ | 1 200 kg | passagers + équipements |
| Poussée du rotor de queue | $F_{RQ}$ | 2 500 N | hypothèse |

Hypothèses : ni cadres ni lisses (la peau porte seule, comme une coque monocoque) ; porte ouverte, sans reprise d'effort ; la BTP est un encastrement sur un disque de Ø 700 mm au sommet de la cabine (c'est par elle que le rotor porte l'hélicoptère) ; calcul linéaire statique.

Tous les fichiers sont fournis : [parametres.txt](comsol/parametres.txt) et [stratifies.txt](comsol/stratifies.txt) (empilements et propriétés des matériaux).

## 3. Modèle

### 3.1 Coque multicouche

Une peau composite est un empilement de plis unidirectionnels : chaque pli est très rigide dans le sens de ses fibres (135 GPa) et faible en travers (10 GPa). On la modélise par sa **surface moyenne** ; l'empilement (orientation et épaisseur de chaque pli) est une propriété de la surface. COMSOL en déduit la rigidité de membrane et de flexion, puis recalcule les contraintes **pli par pli**.

**Indice de rupture** (critère d'Azzi-Tsai-Hill) : nombre sans unité calculé dans chaque pli à partir des contraintes dans le repère des fibres ($\sigma_1$ le long des fibres, $\sigma_2$ en travers, $\tau_{12}$ le cisaillement) :

$$
FI = \left(\frac{\sigma_1}{X}\right)^2 - \frac{\sigma_1 \sigma_2}{X^2} + \left(\frac{\sigma_2}{Y}\right)^2 + \left(\frac{\tau_{12}}{S_{12}}\right)^2
$$

avec $X$ = $X_t$ ou $X_c$ et $Y$ = $Y_t$ ou $Y_c$ selon le signe de la contrainte. Le pli casse si $FI \ge 1$.

![Maillage et conditions aux limites](results/P02_maillage_conditions.png)

### 3.2 Physique du problème et conditions aux limites

| Condition | Où | Pourquoi |
|---|---|---|
| ① Encastrement | disque Ø 700 mm au sommet de la cabine | la BTP porte tout l'hélicoptère en vol |
| ② Masse ajoutée de 1 200 kg | plancher | passagers et équipements, répartis |
| ③ Force de 2 500 N, latérale | bout de la poutre de queue | poussée du rotor anti-couple |
| ④ Gravité × 3,5 | toute la structure et la masse ajoutée | manœuvre limite : tout pèse 3,5 fois son poids |

### 3.3 Reproduire le modèle dans COMSOL, clic par clic

Module nécessaire : **Composite Materials** (pour les matériaux multicouches).

1. **Nouveau modèle** : Assistant de modèle › 3D › Mécanique des structures › **Coque** › Stationnaire › Terminer. Géométrie 1 › Unité de longueur : **mm**.
2. **Paramètres** : Définitions globales › Paramètres 1 › **Charger depuis un fichier** › `parametres.txt`.
3. **Géométrie** (clic droit sur Géométrie 1) :
   - **Ellipsoïde** : demi-axes `a`, `b`, `c`, centre (0 ; 0 ; 0).
   - **Cône** : rayon de base `rb1`, hauteur `Lb`, rayon du haut `rb2` ; position (`xb` ; 0 ; `zb`) ; axe : vecteur (1 ; 0 ; 0).
   - **Union** des deux.
   - Porte : **Plan de travail** (plan rapide zx) › dans le plan, **Rectangle** de coin (`xd1` ; `zd1`) et de taille `xd2-xd1` × `zd2-zd1` › **Congé** sur les 4 sommets, rayon `rd` ; **Extrusion** de `-(b+200[mm])` (vers y > 0).
   - Contour des zones renforcées : même opération avec un rectangle agrandi de `wD` de chaque côté, congé `rd+wD`, extrusion de `-(b+200[mm])`.
   - Booléens › **Différence** : Union − extrusion de la porte.
   - **Plans de travail** de partition : xy en z = `zf` (plancher) ; yz en x = −1 500 mm et x = 1 300 mm (cloisons) ; yz en x = `xb+2*wD` (fin du renfort de jonction).
   - **Cylindre** r = `rM`, h = `2*c`, axe z (zone de la BTP) ; **Cylindre** r = `rM+wD`, h = `2*c`, base en z = 600 mm (couronne).
   - Booléens › **Partition d'objets** : objet = la Différence ; outils = les 4 plans de travail, les 2 cylindres et l'extrusion du contour › Construire tout.
4. **Sélections** (Définitions › Sélections) :
   - **Explicite** « Tous domaines » › **Adjacent** (sortie : frontières, extérieures seulement) = la peau.
   - **Boîte** autour de la porte (arêtes et faces entièrement à l'intérieur) = parois de découpe, à retirer de la coque.
   - **Boîte** fine en z = `zf` = plancher ; **Boîtes** fines en x = −1 500 et 1 300 mm = cloisons.
   - **Cylindre** r = `rM+1[mm]`, de z = 600 mm à `2*c` ∩ peau = fixation BTP.
   - Zones renforcées = (peau ∩ Boîte autour du contour de porte − parois de porte) + (peau ∩ Cylindre `rM+wD+1[mm]` − fixation BTP) + (peau ∩ Boîte de x = 1 299 mm à `a+1[mm]`).
   - **Boîte** en bout de poutre (x > 6 999 mm) = bout de poutre.
5. **Matériaux** (Définitions globales › Matériaux) :
   - **Matériau vierge** « Pli UD carbone/époxy » : propriétés **Orthotrope** (E, ν, G) et masse volumique de [stratifies.txt](comsol/stratifies.txt). Idem « Âme Nomex ».
   - **Matériau multicouche** ×3 (peau courante, plancher, zones renforcées) : dans le tableau, une ligne par pli : Matériau, Rotation, Épaisseur `tp`. Empilements du problème dans `stratifies.txt`.
   - Composant 1 › Matériaux › **Lien vers un matériau multicouche** ×3 : peau hors zones renforcées → multicouche 1 ; plancher → 2 ; zones renforcées → 3. Système de coordonnées : **Système de coordonnées de frontière** (0° = axe x du fuselage).
6. **Physique** (Coque, sélection : peau + plancher + cloisons, sans les parois de porte) :

   | Nœud | Sélection | Réglage |
   |---|---|---|
   | **Matériau élastique linéaire, multicouche** | toute la coque | Modèle : Orthotrope ; valeurs « Depuis le matériau » |
   | › sous-nœud **Sécurité** | toute la coque sauf plancher | Critère : **Azzi-Tsai-Hill** ; résistances de `stratifies.txt` (défini par l'utilisateur) |
   | **Encastrement** | fixation BTP | — |
   | **Gravité** | toutes | g = (0 ; 0 ; `-nG*g_const`) |
   | **Masse ajoutée** | plancher | Type : masse totale ; `mPay` |
   | **Chargement surfacique** | bout de poutre | Force par unité de surface : (0 ; `Ftr/(pi*rb2^2)` ; 0) |

7. **Maillage** : Taille › personnalisée, maxi **80 mm**, mini 3 mm ; **Triangle libre** sur la coque ; sous-nœud **Taille** sur les arêtes de la porte : maxi **4 mm**.
8. **Étude** : Stationnaire › Calculer (environ 1 min).
9. **Résultats** : Jeu de données › **Matériau multicouche** ; Surface `shell.llem1.sf1.f_i` (0 à 1, table de couleurs Traffic) ; Maximum sur volume du même indice pour la valeur sur tous les plis.
10. **Solution** : `rd` = 150 mm ; multicouche 1 en 0/45/−45/90/90/−45/45/0 ; multicouche 3 en 12 plis (voir `stratifies.txt`) ; Construire tout, Calculer.

## 4. Résultats commentés

**Concentration de contrainte** : autour d'une découpe, l'effort qui ne peut plus traverser le trou contourne ses bords ; il se resserre dans les coins, d'autant plus que leur rayon est petit.

| Grandeur | Problème | Solution |
|---|---|---|
| Indice de rupture, coins de porte | **10,7** | **0,73** |
| Indice de rupture, jonction poutre de queue | **3,01** | **0,92** |
| Indice de rupture, bord de la fixation BTP | **1,16** | **0,60** |
| Déplacement maxi (linteau de porte) | 138 mm | 56 mm |
| Bout de poutre : flèche latérale / verticale | 50 / 36 mm | 33 / 21 mm |
| Bout de poutre : rotation autour de son axe | 0,91° | 0,39° |
| Masse de la structure | 104,1 kg | 109,5 kg |

![Déformée](results/P02_deformee.png)

![Bilan](results/P02_bilan.png)

- **Coins de porte** : la porte coupe la peau qui porte la cabine. L'effort contourne l'ouverture par le linteau et se concentre aux coins. Avec R 20 mm, le pic est dans le coin même ; il augmente encore quand on raffine le maillage (7,8 à 12 mm, 10,7 à 4 mm). Un coin presque vif est une **singularité** : le seul chiffre fiable est « largement au-dessus de 1 ». Avec R 150 mm, l'indice ne bouge plus au raffinement (0,75 → 0,73).
- **Jonction de la poutre** : l'ellipsoïde et le cône se raccordent par une arête vive, qui reçoit tout le moment de flexion de la poutre (poids × 3,5 et poussée du rotor de queue).
- **Pourquoi ±45°** : les charges d'un fuselage (torsion de la poutre, contournement de la porte) font travailler la peau en cisaillement. Un drapage 0/90 n'a dans ce sens que la rigidité de la résine ; les plis à ±45° y mettent les fibres.
- Les cartes montrent la face extérieure de la peau ; les indices du tableau sont le maximum sur les 8 (ou 12) plis.

## 5. Justification analytique

**Équilibre vertical.** On définit la masse de la structure $m_S = \rho\, t\, A$ zone par zone : peau 8 plis $\rho t$ = 1 600 × 0,002 = 3,2 kg/m² sur $A$ = 29,49 m² ; plancher 1 600 × 0,001 + 48 × 0,020 = 2,56 kg/m² sur 3,82 m².

$$
m_S = 3{,}2 \times 29{,}49 + 2{,}56 \times 3{,}82 = 104{,}2\ \text{kg}, \qquad R_z = n\, g\,(m_P + m_S) = 3{,}5 \times 9{,}807 \times 1304{,}2 = 44\,765\ \text{N}
$$

COMSOL donne une réaction de **44 761 N** à la fixation BTP (**écart 0,01 %**). Pour la solution, le doubleur ajoute 4 plis sur 3,30 m², soit 5,3 kg : 44 946 N attendus, **44 944 N** calculés. La réaction latérale vaut **2 499,6 N** pour 2 500 N appliqués.

**Rigidité en cisaillement de la peau** (théorie classique des stratifiés). La rigidité de membrane $A_{66}$ d'un empilement est la somme, pli par pli, du module de cisaillement de chaque pli tourné de son angle $\theta_k$, multiplié par son épaisseur :

$$
G_{xy} = \frac{A_{66}}{h} = \frac{1}{h}\sum_k \bar{Q}_{66}(\theta_k)\, t_p
$$

Pour [0/90]s, $\bar{Q}_{66} = G_{12}$ dans tous les plis, donc $G_{xy}$ = **5,0 GPa**. Pour [0/45/−45/90]s, on obtient $G_{xy}$ = **20,0 GPa**. La peau devient 4 fois plus rigide en cisaillement. La rotation de la poutre est 2,3 fois plus faible (0,91° → 0,39°) : moins que 4, car une partie vient de la flexion, et la rigidité suivant x passe de 72,9 à 52,4 GPa.

## 6. Vérification problème / solution, toutes choses égales par ailleurs

Même cellule, même porte (1 200 × 900 mm), même plancher, même pli, mêmes charges, même maillage (4 mm aux bords de porte). Changent seulement : l'orientation des 8 plis de la peau, le rayon des coins (20 → 150 mm) et 4 plis ±45° sur 3,3 m² de zones renforcées. Les trois zones critiques, la déformée et la rotation de la poutre s'améliorent toutes. Seule la masse augmente : +5,4 kg (+5 %).

## 7. Préconisations

1. **Drapage quasi-isotrope** (0/±45/90) par défaut sur une peau de fuselage : elle travaille en cisaillement ; un 0/90 seul est à proscrire.
2. **Coins de porte arrondis** (R ≥ 1/6 de la petite dimension) et **encadrement** par des plis ±45° autour de toute découpe.
3. **Plis de renfort** (doubleurs) aux introductions d'efforts : fixation BTP, jonction poutre de queue, attaches de train. Les arrêter en escalier (2 à 3 mm par pli) pour éviter le délaminage.
4. Valider ensuite en **fatigue** et en **tolérance aux dommages** (impact, délaminage), dimensionnantes pour les composites.

## 8. Conclusion

Avec les mêmes 8 plis, un drapage 0/90 laisse la cellule casser à la porte, à la jonction de la poutre et à la fixation BTP. En réorientant les plis à ±45°, en arrondissant les coins de porte et en ajoutant 5,4 kg de doubleurs aux trois introductions d'efforts, tous les plis restent sous la rupture (indice maxi 0,92). Le modèle est vérifié par l'équilibre des réactions (écart 0,01 %) et par la théorie des stratifiés.

---

Fichiers : modèles `P02_probleme.mph` et `P02_solution.mph` (non versionnés, 200 Mo) ; figures produites par [scripts/P02_figures.py](scripts/P02_figures.py) à partir des images exportées de COMSOL.
