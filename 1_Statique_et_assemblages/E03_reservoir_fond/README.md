# Note de calcul : un réservoir sous pression trop mince au fond (E03)

**Logiciel :** COMSOL Multiphysics 2027 (Mécanique du solide, 2D axisymétrique, plasticité)
**Domaine :** appareils à pression, fonds bombés, épreuve hydraulique

## 1. Objet

Un réservoir d'eau DN1000 en tôle de 6 mm passe son épreuve hydraulique à 14,3 bar sans fuite. Mais après l'épreuve, le contrôleur mesure que les fonds restent gonflés : le raccord entre le fond et la virole a plastifié. Les fonds sont torisphériques, avec un rayon de tore de 0,1 D. Cette note explique pourquoi, puis vérifie un fond elliptique 2:1 de **même épaisseur**, dans les mêmes conditions.

![Épreuve hydraulique, problème et solution](results/E03_epreuve.gif)

**Lecture de l'animation :** la pression monte de 0 à 14,3 bar puis redescend à 0 (calcul COMSOL élastoplastique). Couleur : contrainte de von Mises de 0 à 300 MPa ; la limite élastique de l'acier est 265 MPa. La déformée est amplifiée 40 fois pour être visible. Problème : dès 8,6 bar le tore (raccord courbé entre la calotte et la virole) passe au rouge, il plastifie ; à 0 bar, il reste des contraintes et un gonflement permanent de 0,7 mm. Solution : le fond elliptique reste bleu-vert jusqu'à 14,3 bar (181 MPa) et revient exactement à sa forme initiale.

## 2. Données d'entrée et hypothèses

| Donnée | Valeur |
|---|---|
| Virole | Ø intérieur $`D_i`$ = 1000 mm, épaisseur $`e`$ = 6 mm, 3000 mm entre lignes de tangence |
| Problème | Fond torisphérique : rayon de calotte $`R`$ = $`D_i`$ = 1000 mm, rayon de tore $`r`$ = 0,1 $`D_i`$ = 100 mm, $`e`$ = 6 mm |
| Solution | Fond elliptique 2:1 : demi-axes 500 et 250 mm, **même épaisseur** $`e`$ = 6 mm |
| Matériau | P265GH (EN 10028-2) : $`E`$ = 210 GPa, $`\nu`$ = 0,3, $`R_e`$ = 265 MPa, écrouissage linéaire $`E_t`$ = 700 MPa |
| Pressions | Service 10 bar ; épreuve hydraulique $`p_e`$ = 14,3 bar |
| Critère | Pas de déformation permanente à l'épreuve : von Mises < $`R_e`$ |

**Définitions :**

| Terme | Signification |
|---|---|
| Virole | Partie cylindrique du réservoir |
| Fond torisphérique | Fond formé d'une calotte sphérique (grand rayon) et d'un tore (petit rayon) qui la raccorde à la virole |
| Fond elliptique 2:1 | Fond en demi-ellipsoïde, deux fois plus large que profond : sa courbure varie sans à-coup |
| Plastification | L'acier dépasse sa limite élastique : en déchargeant, il ne revient pas à sa forme initiale |

## 3. Modèle éléments finis

Le réservoir et sa charge sont de révolution : on calcule une **coupe axisymétrique** (rayon, hauteur), d'une moitié de réservoir (symétrie au milieu de la virole). COMSOL reconstruit le réservoir en 3D pour l'affichage (jeu de données *Révolution 2D*).

![Maillages](results/E03_maillage.png)

**Lecture du maillage :** seule la paroi d'acier est maillée, avec des quadrangles de 1,5 mm : 4 éléments dans l'épaisseur, pour décrire la flexion de la paroi dans le tore. L'eau n'est pas maillée ; elle agit seulement par sa pression sur la paroi intérieure.

### 3.1 Physique du problème et conditions aux limites

Interface *Mécanique du solide* en 2D axisymétrique, matériau *Élastique linéaire* avec un sous-nœud *Plasticité*.

![Conditions aux limites](results/E03_conditions_limites.png)

| Étape | Faces sélectionnées | Nœud dans l'interface COMSOL | Réglages | Sens physique |
|---|---|---|---|---|
| ① | Paroi intérieure (virole et fond) | *Mécanique du solide > Chargement sur frontière* | Type *Pression suiveuse*, valeur `pe*lam` | Pression de l'eau, `lam` va de 0 à 1 puis de 1 à 0 |
| ② | Section de virole à mi-longueur | *Mécanique du solide > Appui plan* | Aucun | Plan de symétrie du réservoir |
| ③ | Paroi d'acier | *Matériau élastique linéaire > Plasticité* | Limite élastique `Re`, *Écrouissage isotrope linéaire*, module tangent `Et` | Comportement de l'acier au-delà de 265 MPa |
| ④ | *Étude 2* | *Stationnaire* (montée) puis *Stationnaire* (décharge) | Balayage auxiliaire `lam` = 0 à 1, puis 1 à 0, valeurs initiales = fin de la montée | L'acier garde la mémoire de sa plastification pendant la décharge |

Axe de révolution : pris en compte automatiquement par COMSOL en axisymétrique. **Modèle de la solution :** même fichier, seule la géométrie du fond change (*Ellipse* 500 × 250 mm au lieu des deux arcs de cercle).

## 4. Résultats

![Problème et solution, mêmes conditions](results/E03_probleme_solution.png)

**Lecture :** problème à gauche, solution à droite, coupe de la paroi à l'échelle réelle. ① À 14,3 bar, la virole porte 104 MPa partout. Dans le fond torisphérique, le passage brutal du grand rayon de la calotte (1000 mm) au petit rayon du tore (100 mm) fait **fléchir** la paroi : le tore atteint la limite élastique sur toute son épaisseur (le calcul élastique donne 462 MPa, 1,7 fois $`R_e`$). Le fond elliptique change de courbure progressivement : 181 MPa au plus. ② Après décharge, le tore du problème garde 0,29 % de déformation plastique ; la solution n'en a aucune.

![Gonflement du fond](results/E03_gonflement.png)

**Lecture :** le sommet du fond torisphérique se déplace en ligne droite jusqu'à 8,6 bar, puis plus vite : le tore plastifie. À la décharge, le fond ne revient pas : **0,7 mm de gonflement permanent**, mesurable au contrôle après épreuve. Le fond elliptique monte et redescend sur la même droite : il reste élastique. **Prédiction :** à chaque nouvelle épreuve décennale, le tore plastifie à nouveau ; ces cycles usent l'acier (fatigue oligocyclique) et la corrosion, qui amincit la paroi, aggrave le phénomène.

## 5. Justification analytique

**Virole (contraintes de membrane) :**

```math
\sigma_\theta = \frac{p\,D_m}{2\,e}
\qquad
\sigma_z = \frac{p\,D_m}{4\,e}
\qquad
\sigma_{VM} = \frac{\sqrt{3}}{2}\,\sigma_\theta
```

| Nom | Description | Valeur |
|---|---|---|
| $`p`$ | pression d'épreuve | 1,43 MPa |
| $`D_m`$ | diamètre moyen de la virole | 1006 mm |
| $`e`$ | épaisseur | 6 mm |

**Fond bombé (EN 13445-3, § 7.5.3) :** la contrainte équivalente dans le tore se calcule avec le facteur de forme $`\beta`$, tiré des formules de la norme en fonction de $`e/R`$ et $`r/D_i`$.

```math
\sigma_{tore} = \frac{\beta\,p\,(0{,}75\,R + 0{,}2\,D_i)}{e}
```

Pour le fond elliptique 2:1, la norme utilise le fond torisphérique équivalent : $`R`$ = 0,9 $`D_i`$ et $`r`$ = 0,17 $`D_i`$.

| Grandeur | Analytique | COMSOL | Écart |
|---|---|---|---|
| Virole : contrainte circonférentielle | 119,9 MPa | 118,5 à 119,9 MPa | 1 % |
| Virole : contrainte axiale | 59,9 MPa | 59,2 MPa | 1 % |
| Virole : von Mises | 103,8 MPa | 102,6 à 105,1 MPa | 1 % |
| Torisphérique : $`\beta`$ ; $`\sigma_{tore}`$ | 0,91 ; 206 MPa | 462 MPa au pic (élastique) | voir lecture |
| Elliptique : $`\beta`$ ; $`\sigma_{tore}`$ | 0,63 ; 131 MPa | 181 MPa au pic | voir lecture |

**Lecture :** la virole est retrouvée à 1 %. Pour les fonds, la formule de la norme donne une contrainte **moyenne** de dimensionnement, alors que COMSOL donne le **pic** en surface, flexion comprise : le rapport pic / formule vaut 2,2 pour le torisphérique et 1,4 pour l'elliptique. Les deux approches classent les fonds de la même façon : à épaisseur égale, le fond elliptique est 1,6 (norme) à 2,6 (COMSOL) fois moins chargé. La norme accepte le fond torisphérique de 6 mm (206 < 252 MPa à l'épreuve) mais sans marge pour la corrosion ; c'est la plastification locale du tore, invisible dans la formule, qui explique le gonflement constaté.

## 6. Vérification : problème / solution dans les mêmes conditions

Même virole, même épaisseur de 6 mm, même acier, même épreuve à 14,3 bar, mêmes conditions aux limites et même finesse de maillage.

| Grandeur | Problème : torisphérique | Solution : elliptique 2:1 | Gain |
|---|---|---|---|
| von Mises maxi, calcul élastique | 462 MPa (174 % de $`R_e`$) | **181 MPa (68 % de $`R_e`$)** | − 61 % |
| Début de plastification | 8,6 bar, sous la pression de service de 10 bar | **jamais** (marge 1,46 au-delà de 14,3 bar) | |
| Déformation plastique après épreuve | 0,29 % | **0** | |
| Gonflement permanent du fond | 0,7 mm | **0** | |
| Virole | 104 MPa | 104 MPa | inchangée |
| Profondeur extérieure du fond | 200 mm | 256 mm | + 56 mm de longueur hors tout par fond |

## 7. Préconisations

* Remplacer les fonds torisphériques à petit tore (r = 0,1 D) par des fonds elliptiques 2:1 (ou des fonds GRC à r ≥ 0,15 D), à même épaisseur de 6 mm.
* Vérifier l'encombrement : le réservoir s'allonge de 2 × 56 mm.
* Si les fonds actuels sont conservés : les déclasser (pression de service limitée) ou les épaissir, et contrôler leur forme après chaque épreuve.
* Ajouter une surépaisseur de corrosion de 1 mm dans tous les cas.

## 8. Conclusion

- Le gonflement vient du tore du fond torisphérique : le changement brusque de courbure fait fléchir la paroi, qui plastifie dès 8,6 bar et garde 0,7 mm de déformation après l'épreuve.
- À épaisseur, acier et pression égaux, le fond elliptique 2:1 réduit le pic de contrainte de 61 % et reste élastique jusqu'à 14,3 bar.
- La virole est vérifiée à 1 % par les formules de membrane ; l'écart entre la formule de la norme et le pic COMSOL est la flexion locale du tore.

**Limites :** soudures, tolérances de formage et amincissement au formage non modélisés ; poids propre et berceaux négligés (14,3 bar dominent ; ils agissent sur la virole, identique dans les deux cas).

## 9. Fichiers

| Fichier | Contenu |
|---|---|
| `E03_probleme.mph`, `E03_solution.mph` | Modèles COMSOL (sur le PC) |
| `scripts/E03_figures.py` | Figures, graphe et animation à partir des images et valeurs exportées de COMSOL |
| `results/E03_epreuve.csv` | Gonflement du sommet du fond et contrainte maxi, montée et décharge, problème et solution |
