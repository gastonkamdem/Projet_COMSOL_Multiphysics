# P06 : yacht de 25 m en navigation, contraintes dans la structure

![Animation de navigation](results/P06_animation_navigation.gif)

*Yacht de 25 m (maquette 1:50) en navigation, entièrement calculé et rendu dans COMSOL : démarrage, accélération jusqu'à 25 nœuds, virage, houle. Les couleurs donnent la contrainte de von Mises du calcul éléments finis, transposée à l'échelle réelle. Vidéo en meilleure qualité : [P06_animation_navigation.mp4](results/P06_animation_navigation.mp4).*

## 1. Problématique industrielle
Un yacht à moteur de 25 m navigue à 25 nœuds, vire et traverse une houle de 1 m. Le bateau porte un flybridge (pont supérieur) en porte-à-faux, coiffé d'un hard-top posé sur 4 montants en inox.

**Enjeu** : sur ce type de bateau, les fissures du gelcoat et les infiltrations apparaissent en service aux pieds des montants et aux jonctions de la superstructure. Elles coûtent un passage au chantier et, à terme, une réparation de structure.

> **Question technique** : où se concentrent les contraintes pendant une navigation réelle (accélération, virage, houle), et quel ordre de grandeur atteignent-elles sur le bateau réel ?

## 2. Données d'entrée et hypothèses
| Donnée | Maquette 1:50 | Échelle réelle | Statut |
|---|---|---|---|
| Longueur, largeur | 500 × 120 mm | 25 × 6 m | donnée |
| Tirant d'eau, creux | 30 mm, 50 mm | 1,5 m, 2,5 m | donnée |
| Déplacement (calculé par COMSOL) | 0,966 kg | 121 t | calcul |
| Coque, pont, rouf | composite verre-époxy, 1,5 mm, E = 17 GPa | | hypothèse |
| Cloisons | composite, 2 mm | | hypothèse |
| Montants du hard-top | inox 316L, paroi 0,6 mm, E = 193 GPa | | hypothèse |
| Vitesse maximale | 1,819 m/s | 25 nœuds | donnée |
| Houle | A = 10 mm, λ = 500 mm | H = 1 m, λ = 25 m | hypothèse |
| Comportement | élastique linéaire, quasi statique | | hypothèse |

Toutes les cotes sont saisies en mm. La maquette respecte la **similitude de Froude** : même nombre de Froude que le bateau réel, donc mêmes vagues et mêmes mouvements.

| Variable | Description | Valeur |
|---|---|---|
| $\lambda$ | échelle | 50 |
| $V_m$, $V_r$ | vitesse de la maquette, du bateau réel | m/s |
| $t_m$, $t_r$ | temps sur la maquette, sur le bateau réel | s |

$$V_m = \frac{V_r}{\sqrt{\lambda}} \qquad t_r = t_m\,\sqrt{\lambda}$$

Application : $V_m = 25 \times 0{,}5144 / \sqrt{50} = 1{,}819$ m/s.

## 3. Modèle : géométrie, conditions aux limites, maillage
![Modèle 3D](results/P06_modele_3D.png)

*Figure 1 – Géométrie COMSOL : carène, rouf, flybridge, hard-top sur 4 montants, plate-forme de bain, hélices, arbres et safrans.*

L'étude enchaîne trois modèles COMSOL :

| Étape | Modèle | Ce qu'il calcule |
|---|---|---|
| 1 | CFD k-ε « double corps » ([P06v2_yacht_CFD.mph](comsol/P06v2_yacht_CFD.mph)) | pression de l'eau sur la carène, résistance à 5, 12, 18 et 25 nœuds |
| 2 | Dynamique, EDO globales ([P06v2_yacht_dynamique.mph](comsol/P06v2_yacht_dynamique.mph)) | trajectoire, vitesse, cap, pilonnement, tangage, roulis pendant 62 s |
| 3 | Structure en coques ([P06v2_yacht_structure_sans_solution.mph](comsol/P06v2_yacht_structure_sans_solution.mph)) | contraintes à chaque instant (311 instants, tous les 0,2 s réels) |

![Conditions aux limites](results/P06_conditions_limites.png)

*Figure 2 – Chargements appliqués sur la structure, vue de dessous.*

| Couleur | Où (sélection) | Nœud COMSOL (Coque) | Réglage |
|---|---|---|---|
| bleu | carène mouillée | **Fondation élastique** | raideur ρ·g par unité de surface : l'eau porte le bateau |
| bleu | carène mouillée | **Chargement sur frontière**, pression suiveuse | pression hydrostatique + pression CFD (mise à l'échelle de la vitesse) + houle |
| orange | arrière de la carène | **Chargement sur frontière** | poussée des hélices, portance du safran, masses des appendices |
| vert | fond | **Chargement sur frontière** | masses des moteurs et des réservoirs |
| tout | toute la structure | **Chargement sur domaine** | poids propre + forces d'inertie (accélérations du modèle dynamique) |
| rouge | montants | **Épaisseur** 0,6 mm, inox | liaison du hard-top au flybridge |

![Maillage](results/P06_maillage.png)

*Figure 3 – 32 163 triangles de coque, de 0,4 à 6 mm, plus fins aux jonctions et aux montants.*

## 4. Résultats
### 4.1 Mouvement du bateau (modèle dynamique)
| Vitesse | Cap |
|---|---|
| ![](results/P06_vitesse.png) | ![](results/P06_cap.png) |

- **Vitesse** : 25 nœuds atteints en 24 s, puis constants. La poussée équilibre alors la résistance calculée par la CFD.
- **Cap** : le safran braqué à 10° de 30,5 à 41 s fait tourner le bateau de 66°.

![Roulis et tangage](results/P06_roulis_tangage.png)

*Figure 4 – Roulis et tangage.*

- **Virage** : le bateau gîte jusqu'à 13,7°. La force centrifuge s'applique au centre de gravité, au-dessus de la carène qui le retient.
- **Houle** : de 42 à 56 s, le bateau tangue de ±3° à la période de rencontre des vagues. Le mouvement s'amortit dès que la houle cesse.

### 4.2 Contraintes dans la structure
| Croisière à 25 nœuds | Virage, vue de dessus |
|---|---|
| ![](results/P06_croisiere_25nd.png) | ![](results/P06_virage_vue_dessus.png) |

| Sous la carène, dans la houle | Zone critique : pieds de montants |
|---|---|
| ![](results/P06_vue_sous_carene.png) | ![](results/P06_zone_critique.png) |

![Contrainte maximale](results/P06_contrainte_max.png)

*Figure 5 – Contrainte maximale au pied des montants, transposée à l'échelle réelle.*

| Zone | Maquette 1:50 | Bateau réel (× 50) | Ce qui la charge |
|---|---|---|---|
| **Pieds de montants du hard-top** | 2,15 à 2,77 MPa | **106 à 138 MPa** | tout le hard-top passe par 4 petites surfaces |
| Bord du flybridge, jonction avec le rouf | 0,10 à 0,15 MPa | 5 à 7,5 MPa | porte-à-faux chargé par les montants |
| Carène, entre les cloisons | 0,02 à 0,05 MPa | 1 à 2,5 MPa | pression de l'eau, panneaux appuyés sur les cloisons |

**Lecture du graphe** :
- **À l'accélération (5 à 24 s)**, la contrainte baisse jusqu'à 106 MPa. L'inertie pousse le hard-top vers l'arrière, ce qui compense en partie la flexion des montants due au poids.
- **Dans la houle (42 à 56 s)**, elle oscille à chaque vague et culmine à **138 MPa à 45,4 s**. Ce chargement est cyclique : c'est lui qui décide de la tenue en fatigue.

**Pourquoi le haut du bateau est le plus chargé** :
- **Masses hautes** : quand le bateau tourne autour de son centre de gravité, l'accélération d'un point vaut $a = r\,\ddot{\theta}$. Les masses les plus hautes ($r$ grand) subissent donc les plus fortes forces d'inertie.
- **Appuis ponctuels** : tout le hard-top repose sur 4 appuis seulement.
- **Jonctions brusques** : les parois se rejoignent à angle vif et l'épaisseur passe brusquement de 0,6 à 1,5 mm.

## 5. Vérifications
**Flottaison**

| Variable | Description | Valeur |
|---|---|---|
| $\rho$ | masse volumique de l'eau | 1 000 kg/m³ |
| $V$ | volume de carène intégré par COMSOL | 965 672 mm³ |
| $m$ | masse de la structure + équipements + lest | 0,966 kg |

$$\Delta = \rho\,V = 1000 \times 965\,672\times10^{-9} = 0{,}966~\text{kg} = m$$

Le bateau flotte à son tirant d'eau de 30 mm. À l'échelle réelle, $0{,}966 \times 50^3 = 121$ t, plausible pour un yacht de 25 m.

**Transposition des contraintes à l'échelle réelle**

| Variable | Description |
|---|---|
| $F$ | force (poids, pression de l'eau, inertie) |
| $S$ | section qui reprend la force |
| $\sigma_m$, $\sigma_r$ | contrainte sur la maquette, sur le bateau réel |

$$F \propto \rho\,g\,L^3 \;\Rightarrow\; F_r = \lambda^3 F_m \qquad S_r = \lambda^2 S_m \qquad \sigma_r = \frac{F_r}{S_r} = \lambda\,\sigma_m = 50\,\sigma_m$$

La forme de la répartition des contraintes ne change pas avec l'échelle (calcul élastique linéaire, géométrie semblable). Les zones critiques sont donc les mêmes sur le bateau réel.

**Comparaison aux limites des matériaux**
- **Inox 316L** (limite élastique 200 à 290 MPa) : coefficient de sécurité de 1,5 à 2 seulement au pied des montants. Une soudure d'inox chargée à chaque vague tient en fatigue bien en dessous de cette limite. C'est le point faible réel, cohérent avec les fissures observées en service.
- **Composite** (résistance 100 à 300 MPa) : les 5 à 7,5 MPa du flybridge sont faibles en statique. Les angles vifs restent à surveiller en fatigue.

## 6. Ce qui est calculé, estimé ou de l'ordre du rendu
| Élément | Origine |
|---|---|
| Couleurs de contrainte, valeur dans l'étiquette, graphe de la figure 5 | calcul de structure COMSOL (311 instants) × 50 |
| Avance, cap, pilonnement, tangage, roulis | modèle dynamique COMSOL (EDO globales) |
| Résistance à l'avancement, pression sur la carène | CFD COMSOL k-ε double corps |
| Houle (1 m, 25 m) | onde régulière imposée, identique dans le calcul et l'animation |
| Masses ajoutées, amortissements, efficacité du safran, masses des équipements | **estimés** (ordres de grandeur) |
| Sillage en V | théorie linéaire de Kelvin évaluée dans COMSOL (bonne longueur d'onde, angle de 19,5°), **amplitude estimée**, pas de calcul 3D de surface libre |
| Ciel, reflets, ombres, rides de l'eau | rendu COMSOL (environnement « Ciel », apparence « Eau »), sans valeur de calcul |
| Assemblage des images en vidéo | ffmpeg (aucune image modifiée) |

## 7. Limites du modèle
- **Épaisseurs** : à l'échelle réelle, la maquette correspond à une coque de 75 mm et des montants de 30 mm. Un vrai yacht a des peaux sandwich de 10 à 20 mm avec raidisseurs. En flexion, la contrainte varie en $1/t^2$, où $t$ est l'épaisseur : les valeurs du tableau sont donc une **borne basse**.
- **Tossage** : les impacts de l'avant sur la vague à 25 nœuds ne sont pas modélisés. Sur un vrai bateau rapide, ils dimensionnent le fond avant (norme ISO 12215-5).
- **Vent** : le vent sur le hard-top n'est pas pris en compte.
- **Angles vifs** : le pic calculé aux angles vifs dépend du maillage (singularité). La localisation est fiable, la valeur exacte du pic ne l'est pas.
- **Frottement de l'eau** : le frottement visqueux ne suit pas la similitude de Froude (effet d'échelle de Reynolds). Son effet sur les contraintes est faible.

## 8. Conclusion
- **Zone critique** : le pied des montants du hard-top, avec 106 à 138 MPa sur le bateau réel et un pic dans la houle. C'est le point faible : peu de marge face à l'inox et un chargement cyclique à chaque vague.
- **Zone secondaire** : le bord du flybridge en porte-à-faux et sa jonction avec le rouf.
- **Pistes de renfort** à comparer dans les mêmes conditions de navigation :
  - platines élargies et contre-plaques sous les pieds de montants ;
  - raidisseurs sous le bord du flybridge ;
  - congés de raccordement aux jonctions ;
  - montants plus gros ou plus nombreux.
- **À faire** : refaire le calcul à l'échelle 1 avec un stratifié réel, les pressions de tossage de l'ISO 12215-5 et une vérification en fatigue.

## Annexe : refaire l'étude dans COMSOL, clic par clic
**A. Résistance et pression de l'eau (CFD)**
1. Assistant de modèle › 3D › Écoulement fluide › **Écoulement turbulent, k-ε** › Stationnaire. Unité de longueur : mm.
2. Géométrie : *Importer* `P06v2_yacht_detaille.step`. Dessiner un **Bloc** autour de la carène, avec le dessus du bloc au niveau de la flottaison (z = 30 mm). Faire une **Différence** bloc − bateau.
3. Physique :
   - **Entrée** : vitesse `U` ;
   - **Sortie** : pression 0 ;
   - **Symétrie** sur le dessus du bloc (la surface de l'eau devient un miroir : c'est le modèle « double corps »).
4. Étude : **Balayage paramétrique** `U` = 0,364 ; 0,873 ; 1,309 ; 1,819 m/s.
5. Résultats › Valeurs dérivées › **Intégration surfacique** de `-spf.T_stressx` sur la carène pour la résistance. **Exporter** la pression sur la carène à 1,819 m/s : `P06v2_pression_CFD_carene_25nd.txt`.

**B. Mouvement du bateau**
1. Assistant de modèle › 0D › Mathématiques › **EDO et EAD globales** › Temporel.
2. Paramètres : masse, GMt, GMl, masses ajoutées, amortissements (fichier `P06v2_yacht_dynamique.mph`).
3. **Équations globales** `X, Y, psi, U, r, zh, th, ph` (avance, dérive, cap, vitesse, vitesse de lacet, pilonnement, tangage, roulis). La résistance vient de la CFD par une **Interpolation** linéaire.
4. Étude temporelle de 0 à 8,77 s de maquette (62 s réels). Exporter le tableau : `P06v2_dynamique_COMSOL.txt`.

**C. Structure**
1. Composant 3D, physique **Coque**. Géométrie : `P06v2_yacht_modele.mph`.
2. **Épaisseur** : 1,5 mm par défaut ; ajouter des nœuds *Épaisseur* à 2 mm sur les cloisons et à 0,6 mm sur les montants.
3. Matériaux : composite (E = 17 GPa, ν = 0,28, ρ = 1 850 kg/m³) ; inox 316L sur les montants.
4. Définitions › **Interpolation** :
   - `dyn` depuis `P06v2_dynamique_COMSOL.txt` (une fonction par colonne) ;
   - `pc` depuis `P06v2_pression_CFD_carene_25nd.txt`.
5. Physique (figure 2) :
   - **Fondation élastique** sur la carène mouillée ;
   - **Chargement sur frontière** de type pression suiveuse ;
   - **Chargement sur domaine** pour le poids et l'inertie ;
   - charges ponctuelles réparties à l'arrière et sur le fond.
6. Maillage : **Triangulaire libre**, taille max 6 mm, min 0,4 mm.
7. Étude **Stationnaire** avec **Balayage paramétrique** `tr` = range(0, 0,2, 62).
8. Résultats : **Surface** `shell.mises*lam` (contrainte réelle), 0 à 7,5 MPa ; **Maximum surfacique** sur tous les instants.

**D. Animation**
1. Groupe de graphiques 3D :
   - Surface `shell.mises*lam` avec un sous-nœud **Déformation** qui applique la position et les angles du bateau calculés en B ;
   - sous-nœud **Apparence du matériau** pour le rendu.
2. Eau : deuxième composant avec un plan à z = 30 mm, Surface avec **Déformation** = houle + sillage, **Apparence du matériau** › *Eau*.
3. Vue : **Environnement** › *Ciel*, *Skybox* activé, ombres et occlusion ambiante activées.
4. **Exporter** › **Image** à chaque instant, la caméra suivant le bateau.

Fichiers COMSOL : [comsol](comsol). Le modèle de structure est fourni sans solution (1,6 Go avec les 311 solutions) : relancer l'étude pour le recalculer. Données : [data](data).
