# P01 : cadre de vélo en aluminium 6061-T6, résistance et dimensionnement

> **Problème.** Un cadre de vélo en tubes d'aluminium soudés fissure au **nœud de selle**, là où les haubans rejoignent le tube de selle. Le calcul COMSOL du cadre complet montre pourquoi : les haubans sont soudés **en bord** du tube de selle, presque tangents. La soudure porte sur une arête vive et la contrainte y dépasse la limite d'élasticité : coefficient de sécurité **0,39**.
>
> **Solution.** Même cadre, mêmes tubes, mêmes efforts : les haubans sont recentrés de 7 mm pour pénétrer franchement le tube de selle, et un manchon de renfort de 2,5 mm est ajouté au nœud de selle. La contrainte maximale passe de 707 à **228 MPa** : sécurité **1,21**.

## La solution adoptée, avant les résultats

![Ce qui change](results/P01_ce_qui_change.png)

Seul le nœud de selle change : position des haubans et manchon de renfort. Tubes, diamètres, épaisseurs, aluminium, efforts et appuis sont identiques.

## Le résultat

![Problème et solution](results/P01_probleme_solution.png)

---

## 1. Objet

Vérifier la résistance d'un cadre de vélo de ville sous un cas de charge documenté, localiser la zone critique et la corriger sans alourdir le cadre.

## 2. Données et hypothèses

| Grandeur | Notation | Valeur | Source / statut |
|---|---|---|---|
| Module d'Young, Poisson, masse volumique | $E,\ \nu,\ \rho$ | 68,9 GPa ; 0,33 ; 2700 kg/m³ | 6061-T6, ASM Handbook |
| Limite d'élasticité | $R_e$ | 276 MPa | 6061-T6, ASM Handbook (hors zone affectée par la soudure) |
| Tube de direction, supérieur, diagonal, de selle | Ø × e | 44 × 2,0 ; 38 × 1,4 ; 40 × 1,4 ; 31,8 × 1,5 mm | hypothèse (cadre de ville) |
| Bases, haubans | Ø × e | 22 × 1,4 ; 16 × 1,2 mm | hypothèse |
| Effort sur la selle | $F_s$ | 1200 N | hypothèse : cycliste 100 kg, coefficient dynamique 1,2 |
| Effort au pédalier | $F_p$ | 1100 N | ordre de grandeur de l'essai de pédalage ISO 4210-6 |
| Effort au guidon | $F_h$ | 400 N | hypothèse |

Hypothèses : comportement élastique linéaire ; soudures parfaites (pas d'abattement de la zone affectée thermiquement, qui ramène en réalité le 6061 vers 110 MPa sans retraitement) ; efforts verticaux statiques.

## 3. Modèle

### 3.1 Géométrie et maillage

Cadre complet en **volumes 3D** : chaque tube est un cylindre creux ; l'union des cylindres extérieurs moins l'union des cylindres intérieurs donne des tubes soudés bout à bout, ouverts l'un dans l'autre comme un vrai cadre.

![Déformée et maillage](results/P01_deformee_maillage.png)

*Maillage : environ 280 000 tétraèdres, taille maxi 6 mm, mini 0,7 mm.*

### 3.2 Physique du problème et conditions aux limites

![Conditions aux limites](results/P01_conditions_limites.png)

| Condition | Où | Pourquoi |
|---|---|---|
| ① Encastrement | faces extérieures des deux pattes arrière | l'axe de roue serré bloque les pattes |
| ② Appui de la fourche | bas du tube de direction : vertical et latéral bloqués, libre dans l'axe du vélo | la roue avant porte le cadre sans l'empêcher de s'allonger |
| ③ Selle | haut du tube de selle | 1200 N vers le bas |
| ④ Guidon | haut du tube de direction | 400 N vers le bas |
| ⑤ Pédalier | deux faces du boîtier | 550 N vers le bas de chaque côté |

### 3.3 Reproduire le modèle dans COMSOL, clic par clic

Le fichier à charger est [comsol/parametres.txt](comsol/parametres.txt).

1. **Nouveau modèle** : Assistant de modèle › 3D › Mécanique des structures › **Mécanique du solide** › Stationnaire › Terminer. Géométrie 1 › Unité de longueur : **mm**.
2. **Paramètres** : Définitions globales › Paramètres 1 › **Charger depuis un fichier** › `parametres.txt`.
3. **Géométrie** : pour chaque tube, deux **Cylindres** de même position et même axe (onglet Géométrie › Cylindre) : un extérieur (rayon `rTT`…), un intérieur (rayon `rTT-tTT`…). Position = point de départ du tube, Axe : type **Vecteur**, composantes = point d'arrivée − point de départ, Hauteur = longueur du tube.

   | Tube | Départ (mm) | Arrivée (mm) |
   |---|---|---|
   | Direction | (385 ; 0 ; 555) | (431,4 ; 0 ; 412,3) |
   | Supérieur | (−141,8 ; 0 ; 480) | (391,2 ; 0 ; 536) |
   | Diagonal | (0 ; 0 ; 0) | (423,3 ; 0 ; 435,8) |
   | Selle | (0 ; 0 ; 0) | (−153 ; 0 ; 518) |
   | Boîtier | (0 ; −34 ; 0) | (0 ; 34 ; 0) |
   | Bases (× 2) | (−5 ; ± 28 ; 0) | (−404 ; ± 62 ; 70) |
   | Haubans (× 2), problème | (−138,8 ; **± 16** ; 470) | (−404 ; ± 62 ; 70) |
   | Haubans (× 2), solution | (−138,8 ; **± 9** ; 470) | (−404 ; ± 62 ; 70) |

   Pattes arrière : 2 **Blocs** 44 × 6 × 44 mm centrés en (−404 ; ± 65 ; 70). Solution seulement : manchon = Cylindre de rayon `rST+2.5[mm]`, hauteur 85 mm, position (−124,7 ; 0 ; 422,2), axe (−153 ; 0 ; 518).
   Puis Booléens › **Union** de tous les extérieurs (et pattes, manchon), décocher « Conserver les frontières intérieures » ; **Union** de tous les intérieurs ; **Différence** : extérieurs − intérieurs › Construire tout.
4. **Matériau** : Ajouter un matériau › Aluminium › 6061-T6 (ou saisir E = 68,9 GPa, ν = 0,33, ρ = 2700 kg/m³).
5. **Physique** (clic droit sur Mécanique du solide) :

   | Nœud | Sélection | Réglage |
   |---|---|---|
   | **Encastrement** | faces extérieures des 2 pattes arrière | aucun |
   | **Déplacement imposé** | 2 faces du bas du tube de direction | cocher y et z (valeur 0), laisser x libre |
   | **Charge sur la frontière** × 4 | haut du tube de selle ; haut du tube de direction ; chaque face du boîtier | Type de charge : **Force totale** ; z : `-Fs`, `-Fh`, `-Fp/2`, `-Fp/2` |

   Astuce : pour sélectionner une face d'extrémité, Définitions › Sélections › **Boîte** autour de l'extrémité, Condition : **Entité entièrement à l'intérieur de la boîte**.
6. **Maillage** : Taille › Personnalisé : maxi **6 mm**, mini **0,7 mm** › **Tétraèdre libre** › Construire tout.
7. **Étude** › Calculer.
8. **Résultats** : Surface `solid.mises` (MPa, plage 0 à 200, table Rainbow) ; Surface `solid.disp` avec **Déformation** ; Valeurs dérivées › Intégration sur surface `solid.RFz` sur l'appui de fourche pour la réaction.

## 4. Résultats commentés

**Concentration de contrainte** : augmentation locale de la contrainte là où la géométrie change brusquement (angle vif, raccord tangent) ; l'effort, qui contourne l'obstacle, se resserre sur une petite surface.

| Grandeur | Problème | Solution |
|---|---|---|
| von Mises maxi | **707 MPa** (pied des haubans) | **228 MPa** |
| Coefficient de sécurité $n = R_e/\sigma_{VM,\max}$ | 0,39 | 1,21 |
| Déplacement maxi | 0,32 mm | 0,33 mm |
| Réaction sur la fourche | 1221 N | 1222 N |

- **Tubes courants** : moins de 75 MPa partout ; les tubes ne sont pas sous-dimensionnés.
- **Nœud de selle, problème** : les haubans (Ø16) sont décalés de 16 mm de l'axe d'un tube de 15,9 mm de rayon : ils ne font que l'effleurer. La soudure porte sur une ligne, l'effort des haubans passe par une arête vive : pic de 707 MPa. Ce pic dépend de la finesse du maillage (singularité géométrique), mais plusieurs nœuds dépassent 230 MPa : la zone plastifie et fissure en fatigue, exactement là où les cadres réels cassent.
- **Solution** : recentrés, les haubans pénètrent le tube et la soudure fait le tour d'une vraie intersection ; le manchon double l'épaisseur locale. L'effort se répartit : 228 MPa, sous $R_e$.
- **Rigidité** : la flèche maxi reste 0,3 mm sous 2700 N (+ 0,01 mm avec la solution, négligeable) : le cadre est raide, le problème est purement local.

## 5. Justification analytique

Le cadre repose sur l'axe arrière ($x$ = −404 mm) et l'appui de fourche ($x$ = 431,4 mm), soit un empattement de calcul $L$ = 835,4 mm. Équilibre des moments autour de l'axe arrière :

$$
R_{av} = \frac{F_s\,(x_s + 404) + F_p\,(x_p + 404) + F_h\,(x_h + 404)}{L}
= \frac{1200 \times 251 + 1100 \times 404 + 400 \times 789}{835{,}4} = 1269\ \text{N}
$$

COMSOL donne **1221 N** (écart 4 %) : l'encastrement des pattes arrière reprend un petit moment que l'appui ponctuel du calcul manuel ignore. La somme des réactions vaut 2700 N, la somme des efforts appliqués : **le modèle est en équilibre**.

## 6. Vérification problème / solution, toutes choses égales par ailleurs

Mêmes tubes, même aluminium, mêmes efforts, mêmes appuis, même taille de maillage. Seuls changent la position des haubans (± 16 → ± 9 mm) et le manchon (+ 2,5 mm sur 85 mm, environ 25 g).

## 7. Préconisations

1. **Nœud de selle** : les haubans doivent pénétrer le tube de selle d'au moins un tiers de leur diamètre ; jamais de raccord tangent.
2. **Renfort local** : manchon ou gousset au nœud de selle, là où se rejoignent tube supérieur, tube de selle et haubans.
3. **Soudure du 6061** : la zone affectée thermiquement perd plus de la moitié de sa résistance ; prévoir une remise en solution et un revenu T6 après soudage, ou dimensionner avec $R_e$ ≈ 110 MPa.
4. **Contrôle** : essai de fatigue ISO 4210-6 (pédalage et effort horizontal) sur prototype, puis ressuage du nœud de selle.

## 8. Conclusion

Le cadre ne casse pas parce qu'il est trop léger, mais à cause d'un **détail de raccord** : des haubans soudés tangents au tube de selle. Le calcul 3D complet le localise, et un recentrage de 7 mm avec un manchon de 25 g fait passer la sécurité de 0,39 à 1,21. Limites : pas de calcul de fatigue ni de modes propres dans cette version, soudures supposées parfaites.

---

**Fichiers.** Modèles COMSOL : `P01_probleme.mph`, `P01_solution.mph`. Figures : [scripts/P01_figures.py](scripts/P01_figures.py), à partir des images exportées de COMSOL.
