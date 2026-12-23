# Note de calcul : bride qui fuit alors que les vis sont serrées (E02)

**Logiciel :** COMSOL Multiphysics 2027 (Mécanique du solide)
**Domaine :** assemblages boulonnés, étanchéité, tuyauterie

## 1. Objet

Sur une ligne d'eau DN100 PN16, une bride fuit pendant l'épreuve hydraulique à 24 bar, alors que les vis M16 ont été serrées au couple prescrit de 100 N·m. Cette note explique la fuite, calcule la pression à laquelle elle apparaît, puis optimise le même modèle pour que le joint, la bride, le tube et les vis soient tous meilleurs.

![Assemblage réel, problème et solution](results/E02_piece_reelle.png)

**Lecture :** l'assemblage tel qu'il est monté sur la ligne, en vue éclatée (la bride du haut est soulevée pour montrer le joint posé sur la bride du bas). Problème : bride plate soudée en bout de tube, joint large qui couvre toute la face jusqu'au tube. Solution : bride à collerette (le tube s'élargit progressivement jusqu'à la bride), joint étroit placé contre les vis. Les vis, les écrous et le couple de serrage sont les mêmes.

![Animation de la mise en pression](results/E02_mise_en_pression.gif)

**Lecture de l'animation :** mise en pression de 0 à 40 bar, joint vu de dessous, mêmes vis, mêmes écrous, même couple de 100 N·m à sec, donc même précharge de 21,4 kN par vis. À gauche le problème, à droite la solution optimisée. Couleur « feu tricolore » : **rouge = joint trop peu serré (sous 15 MPa), l'eau passe** ; jaune = limite ; **vert = joint bien serré**. La jauge compare le serrage moyen au seuil d'étanchéité. Problème : le rouge envahit le bord intérieur, la jauge passe sous le seuil vers 18 bar : fuite. Solution : anneau entièrement vert, le joint reste deux fois au-dessus du seuil jusqu'à 40 bar.

## 2. Données d'entrée et hypothèses

| Élément | Donnée |
|---|---|
| Tube | DN100, Ø114,3 × 6 mm, acier P250GH, soudure d'angle de 6 mm |
| Bride | Plate EN 1092-1 type 01, PN16, Ø220 × 20 mm, 8 trous Ø18 sur Ø180, acier P250GH |
| Joint | Fibre comprimée EN 1514-1, Ø115 × Ø162 × 2 mm, $`E_g`$ = 400 MPa |
| Vis | 8 × M16 classe 8.8, $`A_s`$ = 157 mm², $`R_e`$ = 640 MPa ; dans le modèle, tige de Ø14,1 mm (même section résistante $`A_s`$) et écrou Ø24 (cote sur plats) |
| Solution étudiée | Bride à collerette EN 1092-1 type 11 (même Ø220 × 20 mm, même perçage, collerette Ø131 sur 20 mm, congé R8) ; joint fibre étroit Ø140 × Ø162, déplacé vers les vis ; **mêmes vis M16 8.8 et mêmes écrous, de même longueur, même couple 100 N·m à sec** : même précharge 21,4 kN |
| Serrage | 100 N·m sur filetage sec ($`K`$ = 0,29) : précharge 21,4 kN par vis |
| Pressions | Service 16 bar, épreuve 24 bar, calcul de 0 à 40 bar |
| Comportement | Élastique linéaire, petites déformations, statique |
| Critère | Serrage moyen du joint $`Q \geq Q_{S,min}`$ = 15 MPa (valeur typique EN 13555) |

**Phénomènes en jeu :**

| Phénomène | Définition |
|---|---|
| Précharge | Effort de traction créé dans la vis par le serrage ; c'est lui, et non le couple, qui comprime le joint |
| Coefficient de couple $`K`$ | Résume le frottement dans le filetage : à couple égal, un filetage sec donne deux fois moins de précharge qu'un filetage lubrifié |
| Effet de fond | La pression pousse sur la section du tube et écarte les brides : elle retire de la compression au joint |
| Rotation de bride | Les vis tirent à l'extérieur du joint, la pression pousse à l'intérieur : la bride pivote, le bord intérieur du joint se décomprime |
| Seuil d'étanchéité $`Q_{S,min}`$ | Compression minimale pour que le joint fibre ferme ses pores et reste étanche |

## 3. Modèle éléments finis

| Modèle 3D | Maillage |
|---|---|
| ![Modèle 3D](results/E02_modele_3D.png) | ![Maillage](results/E02_maillage.png) |
| Assemblage reconstitué par symétrie (vue en coupe) | 25 888 tétraèdres, 124 578 degrés de liberté |

![Secteur calculé dans l'assemblage](results/E02_secteur_dans_assemblage.png)

**Lecture :** le modèle 3D et le maillage sont le même modèle. Seul un secteur de 22,5° (une demi-vis, une bride) est calculé, en cyan ; COMSOL reconstitue l'assemblage complet par rotation (16 secteurs) et par miroir (deuxième bride). Le calcul est 32 fois plus léger, sans perte de précision. Les mailles sont fines là où se joue la fuite : 1,2 mm dans le joint, 2 mm dans la vis, 5 mm dans la bride et le tube.

### 3.1 Physique du problème et conditions aux limites

Interface *Mécanique du solide*, étude *Stationnaire*. Deux actions pilotent le problème : la précharge des vis, puis la pression de l'eau.

![Conditions aux limites dans l'interface COMSOL](results/E02_CL_interface.png)

| Étape | Faces sélectionnées | Nœud dans l'interface COMSOL | Réglages | Sens physique |
|---|---|---|---|---|
| ① | 6 faces de coupe du secteur | *Mécanique du solide > Symétrie* | Aucun | Le secteur se comporte comme s'il était entouré des 15 autres |
| ② | Plan médian du joint | *Mécanique du solide > Symétrie* | Aucun | Remplace la bride opposée, identique |
| ③ | Section médiane de la vis | *Mécanique du solide > Déplacement prescrit* | Direction z seule : $`u_z`$ = `dB` | Serrage de l'écrou, puis écrou bloqué |
| ④ | Paroi du tube, alésage de bride, bord intérieur du joint | *Mécanique du solide > Charge sur la frontière* | Type *Pression*, valeur `p` | Pression de l'eau |
| ⑤ | Extrémité du tube | *Mécanique du solide > Charge sur la frontière* | *Force par unité de surface*, z = `p*ri^2/(ro^2-ri^2)` | Effet de fond |
| ⑥ | Écrou / bride, joint / bride | *Mécanique du solide > Continuité* | Paires créées par *Constituer un assemblage* | Liaisons collées |
| | Autres faces | *Libre* | Aucun | Surfaces extérieures, trou de vis avec jeu |

**Comment on applique la précharge :** un premier calcul avec `dB` = −0,01 mm donne l'effort dans la vis ; l'assemblage étant élastique, une règle de trois donne le raccourcissement qui produit la précharge voulue, 21,4 kN : −0,106 mm pour le problème, −0,123 mm pour la solution (joint plus étroit, donc plus souple). On garde ensuite `dB` fixe et on balaye `p` de 0 à 40 bar.

**Modèle optimisé :** même fichier, trois modifications seulement : profil de la bride dans le *Plan de travail 1* (collerette Ø131 sur 20 mm, congé de 8 mm par *Congé*) ; paramètres `rg1` = 70 mm et `rg2` = 81 mm (joint Ø140 × Ø162) ; `dB` recalé. Vis, écrous, conditions aux limites, maillage et étude sont identiques.

## 4. Résultats

### 4.1 Serrage du joint pendant la mise en pression

![Serrage moyen du joint en fonction de la pression](results/E02_serrage_vs_pression.png)

**Lecture :** à précharge égale, le joint de la solution est **deux fois plus serré** (32,8 MPa contre 16,8 MPa au montage), car l'effort des vis se répartit sur une surface deux fois plus petite. Le problème coupe le seuil à **18 bar** : fuite à l'épreuve de 24 bar, comme sur le chantier. La solution garde 27,3 MPa à 40 bar. **Prédiction :** avec 20 % de relaxation du joint (courant pour un joint fibre), le problème fuirait dès la mise en service ; la solution garderait encore 24 MPa à 16 bar.

### 4.2 Répartition du serrage sur la largeur du joint

![Profil du serrage du joint](results/E02_profil_joint.png)

**Lecture :** dans le problème, le joint est 4 fois plus serré au bord extérieur qu'au bord intérieur : la bride plate pivote (rotation de bride) et plus de la moitié de la largeur passe sous le seuil. Dans la solution, la collerette rigidifie la bride et le joint étroit est porté près des vis : le bras de levier vis / joint passe de 23 à 10 mm, la bride pivote beaucoup moins et le serrage est presque uniforme (25 à 33 MPa à 16 bar), partout au-dessus du seuil.

## 5. Justification analytique

```math
F_p = \frac{T}{K\,d}
\qquad
Q = \frac{n\,F_p - (1-\Phi)\,H}{A_g}
\qquad
H = p\,\frac{\pi\,d_{g1}^2}{4}
\qquad
p_f = \frac{n\,F_p - Q_{S,min}\,A_g}{(1-\Phi)\,\pi\,d_{g1}^2/4}
```

| Nom | Expression | Valeur | Description |
|---|---|---|---|
| $`T`$, $`K`$ | données | 100 N·m, 0,29 (les deux cas) | Couple et coefficient de couple |
| $`d`$, $`n`$ | données | 16 mm ; 8 | Diamètre et nombre de vis |
| $`F_p`$ | $`T/(K\,d)`$ | 21,6 kN (les deux cas) | Précharge par vis |
| $`A_g`$ | $`\pi\,(d_{g2}^2 - d_{g1}^2)/4`$ | 10 226 mm² (Ø115 × Ø162) ; 5 218 mm² (Ø140 × Ø162) | Surface du joint |
| $`H`$ | $`p\,\pi\,d_{g1}^2/4`$ | 16,6 kN ; 24,6 kN à 16 bar | Effet de fond |
| $`\Phi`$ | $`\Delta F_{vis}/H`$, relevé COMSOL | 3,5 % ; 53 % | Part de l'effet de fond reprise par les vis (joint étroit plus souple) |
| $`p_f`$ | formule ci-dessus | 18,2 bar ; 129 bar | Pression de fuite |

| Grandeur | Analytique | COMSOL | Écart |
|---|---|---|---|
| Serrage au montage, problème / solution | 16,8 / 32,9 MPa | 16,8 / 32,8 MPa | 0,1 % / 0,2 % |
| Serrage à 16 bar, problème / solution | 15,2 / 30,7 MPa | 15,2 / 30,7 MPa | 0,1 % / 0,1 % |
| Pression de fuite, problème | 18,2 bar | 18,1 bar | 0,6 % |

L'ordre de grandeur est validé. Le calcul à la main vérifie l'équilibre des efforts ; seul le modèle 3D donne la rotation de bride, la flexion des vis et la répartition du serrage sur la largeur du joint.

Calcul reproductible : [E02_verification_analytique.py](scripts/E02_verification_analytique.py)

## 6. Vérification de la tenue : problème / solution

### 6.1 Comparaison dans les mêmes conditions

Même tube, même diamètre et même épaisseur de bride, même perçage, **mêmes vis M16 classe 8.8**, **même précharge de 21,4 kN**, mêmes conditions aux limites et même maillage. Les grandeurs sont relevées à 16 bar.

| Grandeur | Problème | Solution optimisée | Effet |
|---|---|---|---|
| Bride | Plate, type 01 | **À collerette, type 11** | Bride plus rigide |
| Joint | Ø115 × Ø162 | **Ø140 × Ø162**, près des vis | Surface divisée par 2, bras de levier 23 → 10 mm |
| Vis, serrage | M16 8.8 ; 100 N·m à sec | **mêmes M16 8.8 et écrous ; 100 N·m à sec** | Rien ne change |
| Serrage du joint au montage / à 16 bar | 16,8 / 15,2 MPa | **32,8 / 30,7 MPa** | × 2 |
| Pression de fuite | 18 bar | **> 40 bar** (129 bar en analytique) | Épreuve à 24 bar validée |
| Tube au raccordement | 216 MPa (86 % de $`R_e`$) | **118 MPa** tube et collerette (47 %) | − 45 % |
| Vis, fibre la plus tendue | 287 MPa : 45 % de $`R_e`$ | **257 MPa : 40 % de $`R_e`$** | − 10 % : la vis fléchit moins |
| **Verdict à l'épreuve (24 bar)** | **Fuite** | **Étanche** | |

### 6.2 Problème et solution simulés

![Problème et solution, mêmes conditions](results/E02_probleme_solution.png)

**Lecture :** à gauche le problème, à droite la solution, à 16 bar.
* **① Étanchéité :** couleur = serrage du joint, **rouge = sous 15 MPa (fuite), vert = bien serré**. Problème : anneau rouge foncé côté intérieur, l'eau entre. Solution : anneau entièrement vert.
* **② Résistance :** couleur = contrainte de von Mises divisée par la limite élastique de chaque pièce ($`R_e`$ = 250 MPa pour la bride et le tube, 640 MPa pour la vis 8.8) : **rouge = proche de la plastification**, bleu = peu chargé. Problème : raccordement tube/bride rouge-orangé (86 %). Solution : bleu-vert (47 %). La géométrie est montrée **à l'échelle réelle** : les déplacements sont de quelques centièmes de millimètre et la bride ne pivote que de 2 millièmes de radian, invisibles à l'œil. Ce petit pivotement suffit pourtant à décomprimer le bord intérieur du joint : c'est lui qui fait fuir la bride plate. La collerette rigidifie la bride : le raccordement tube/bride passe de 216 à 118 MPa.
* **Vis et écrous :** identiques dans les deux coupes (même M16, même longueur, même écrou). Seuls la bride et la position du joint changent. Le joint étant plus près des vis, la bride pivote moins et la vis fléchit moins : 257 MPa au lieu de 287 MPa. **La tache orange sous l'écrou** est l'appui de l'écrou sur le bord du trou de passage : 205 MPa dans le problème, 210 MPa dans la solution, donc identique, puisque vis, écrou et précharge sont les mêmes. C'est un pic très local : l'arête de l'écrou est vive et collée dans le modèle ; une vraie bride a un trou chanfreiné et, si besoin, une rondelle trempée qui répartit cet appui. Ce n'est pas un défaut créé par la solution.

## 7. Préconisations

**Solution retenue, pour le remplacement des brides de la ligne :**
* Bride à collerette EN 1092-1 type 11 DN100 PN16 (même encombrement, même perçage, soudure bout à bout).
* Joint fibre à portée réduite Ø140 × Ø162 × 2 mm, placé contre le cercle de perçage.
* Vis M16 8.8 et écrous inchangés.
* Mêmes vis, écrous et couple (100 N·m à sec), serrage en croix en 3 passes (30 %, 70 %, 100 %) puis une passe circulaire (ASME PCC-1).
* Option de montage : filetage lubrifié (pâte MoS₂) à 52 N·m pour la même précharge avec une dispersion réduite (± 15 à 20 % au lieu de ± 25 à 30 %).
* Resserrer après 4 heures ou après la première montée en température (relaxation du joint).

**En dépannage immédiat**, sans changer les brides : lubrifier et garder 100 N·m double la précharge et supprime la fuite, mais charge davantage le raccordement du tube et la vis (rotation de la bride plate) ; c'est une mesure provisoire.

## 8. Conclusion

- La bride fuit parce que 100 N·m sur filetage sec ne donnent que **21 kN** par vis et que la bride plate pivote : le bord intérieur du joint se décomprime, fuite dès **18 bar**.
- Le **modèle optimisé**, à précharge égale, avec les mêmes vis et écrous, serre le joint deux fois plus (30,7 MPa en service), reste **étanche au-delà de 40 bar**, réduit de 45 % la contrainte du tube et de 10 % celle des vis.
- Toutes les pièces sont améliorées sans augmenter l'effort de serrage.

**Limites :** joint élastique linéaire et collé (valable tant qu'il reste comprimé, ce qui est le cas ici) ; $`Q_{S,min}`$ typique, à remplacer par la fiche EN 13555 du joint réel ; température et relaxation non modélisées.

## 9. Fichiers

| Fichier | Contenu |
|---|---|
| `E02_bride_fuite.mph`, `E02_bride_optimisee.mph` | Modèles COMSOL du problème et de la solution (sur le PC) |
| `scripts/E02_verification_analytique.py` | Précharge, serrage du joint et pression de fuite |
| `scripts/graphes_E02.py`, `scripts/figs_E02.py`, `scripts/anim_E02.py`, `scripts/fig_probleme_solution.py` | Graphiques, images légendées, animation et figure problème / solution |
| `scripts/rendu_piece_reelle.py`, `scripts/fig_piece_reelle.py` | Rendu 3D réaliste de l'assemblage réel (PyVista), vue éclatée annotée |
| `results/E02_balayage.csv`, `results/E02_opt_balayage.csv` | Effort dans une vis et serrage moyen du joint en fonction de la pression, problème et solution |
| `results/E02_profil_joint.csv`, `results/E02_opt_profil_joint.csv` | Serrage du joint sur sa largeur, problème et solution |
