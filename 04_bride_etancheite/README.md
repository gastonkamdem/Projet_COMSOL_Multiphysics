# Note de calcul : bride qui fuit alors que les vis sont serrées (E02)

**Logiciel :** COMSOL Multiphysics 2027 (Mécanique du solide)
**Domaine :** assemblages boulonnés, étanchéité, tuyauterie

## 1. Objet

Sur une ligne d'eau DN100 PN16, une bride fuit pendant l'épreuve hydraulique à 24 bar, alors que les vis M16 ont été serrées au couple prescrit de 100 N·m. Cette note explique la fuite, calcule la pression à laquelle elle apparaît et vérifie une correction qui ne change ni la bride, ni le joint, ni les vis.

![Animation de la mise en pression](results/E02_mise_en_pression.gif)

**Lecture de l'animation :** mise en pression de 0 à 40 bar, joint vu de dessous. À gauche le cas A (filetage sec), à droite le cas B (filetage lubrifié), même couple de 100 N·m. Couleur : serrage du joint de 15 MPa (bleu clair) à 50 MPa (rouge) ; **noir : joint trop peu serré**, par où l'eau pénètre. La jauge compare le serrage moyen au seuil d'étanchéité. Dans le cas A, le noir envahit le bord intérieur et la jauge passe sous le seuil vers 18 bar : fuite. Dans le cas B, l'anneau reste jaune à rouge jusqu'à 40 bar : étanche.

## 2. Données d'entrée et hypothèses

| Élément | Donnée |
|---|---|
| Tube | DN100, Ø114,3 × 6 mm, acier P250GH, soudure d'angle de 6 mm |
| Bride | Plate EN 1092-1 type 01, PN16, Ø220 × 20 mm, 8 trous Ø18 sur Ø180, acier P250GH |
| Joint | Fibre comprimée EN 1514-1, Ø115 × Ø162 × 2 mm, $`E_g`$ = 400 MPa |
| Vis | 8 × M16 classe 8.8, $`A_s`$ = 157 mm², $`R_e`$ = 640 MPa |
| Serrage | 100 N·m ; cas A : filetage sec ($`K`$ = 0,29) ; cas B : filetage lubrifié ($`K`$ = 0,15) |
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

![Conditions aux limites](results/E02_conditions_limites.png)

| Couleur | Faces | Nœud dans l'interface COMSOL | Réglages | Sens physique |
|---|---|---|---|---|
| Bleu | 6 faces de coupe du secteur | *Mécanique du solide > Symétrie* | Aucun | Le secteur se comporte comme s'il était entouré des 15 autres |
| Vert | Plan médian du joint | *Mécanique du solide > Symétrie* (2e nœud) | Aucun | Remplace la bride opposée, identique |
| Rouge | Section médiane de la vis | *Mécanique du solide > Déplacement prescrit* | Direction z seule cochée : $`u_z`$ = `dB` | Serrage de l'écrou, puis écrou bloqué (même `dB` pendant la mise en pression) |
| Orange | Paroi du tube, alésage de bride, bord intérieur du joint | *Mécanique du solide > Charge sur la frontière* | Type *Pression*, valeur `p` | Pression de l'eau sur les faces mouillées |
| Violet | Extrémité du tube | *Mécanique du solide > Charge sur la frontière* (2e nœud) | Type *Force par unité de surface*, z = `p*ri^2/(ro^2-ri^2)` | Effet de fond |
| Jaune | Écrou / bride, joint / bride | *Mécanique du solide > Continuité* | Paires d'identité créées par *Finaliser > Constituer un assemblage* | Liaisons collées |
| Gris | Autres faces | *Libre* | Aucun | Surfaces extérieures, trou de vis avec jeu |

**Pourquoi un raccourcissement imposé plutôt qu'un effort ?** Une vis serrée est un ressort bloqué : son effort varie quand la bride se déforme. Imposer puis bloquer le raccourcissement reproduit ce comportement.

### 3.2 Reproduire le modèle dans l'interface COMSOL

1. **Géométrie** (mm) : profil bride, tube et soudure dans un *Plan de travail*, *Révolution* de 22,5° ; même méthode pour le joint ; vis et écrou par deux *Cylindres* réunis, coupés par un *Bloc* (*Intersection*) ; *Finaliser* : *Constituer un assemblage*.
2. **Matériaux** : acier $`E`$ = 210 GPa, $`\nu`$ = 0,3 (bride, tube, vis) ; joint $`E_g`$ = 400 MPa, $`\nu`$ = 0,25.
3. **Conditions aux limites** : tableau ci-dessus.
4. **Maillage** : *Tétraèdres libres*, taille maximale 5 mm ; *Tailles* locales 1,2 mm (joint), 2 mm (vis), 1,5 mm (face d'appui du joint).
5. **Étude 1, serrage** : *Stationnaire*, *Balayage auxiliaire* `dB` = −0,01 mm. On lit l'effort $`F_1`$ dans la vis et on règle la précharge par proportionnalité : $`\delta_B = -0{,}01 \times F_{cible}/F_1`$, soit −0,1058 mm (A) et −0,2117 mm (B).
6. **Étude 2, mise en pression** : *Balayage auxiliaire* sur `dB` et `p` (*Combinaison spécifiée*) : chaque `dB` avec `p` = 0, 4, … , 40 bar.
7. **Résultats** (*Valeurs dérivées*) : effort dans une vis = *Intégration surfacique* de `2*solid.sz` sur la section médiane de la vis ; serrage moyen du joint = *Moyenne surfacique* de `-solid.sz` sur le plan médian du joint ; pression de fuite = pression où $`Q`$ = 15 MPa, par interpolation linéaire dans le tableau.

## 4. Résultats

### 4.1 Serrage du joint pendant la mise en pression

![Contrainte moyenne du joint en fonction de la pression](results/E02_serrage_vs_pression.png)

**Lecture :** le serrage du joint baisse de 0,1 MPa par bar, quelle que soit la précharge. Le cas A coupe le seuil à **18 bar** : 1 % de marge en service, **fuite à l'épreuve de 24 bar**, comme sur le chantier. Le cas B garde 28,7 MPa à 40 bar. Les vis ne gagnent que 0,3 % d'effort : changer de classe de vis ne servirait à rien, c'est la précharge qui manque.

**Prédiction :** avec 20 % de relaxation du joint (courant pour un joint fibre), le cas A fuirait dès la mise en service ; le cas B garderait 24 MPa à 16 bar.

### 4.2 Répartition du serrage sur la largeur du joint

![Profil de la contrainte du joint](results/E02_profil_joint.png)

**Lecture :** le joint est 4 fois plus serré au bord extérieur qu'au bord intérieur : c'est la rotation de bride (2 mrad dans le cas A). En service, cas A, plus de la moitié de la largeur est sous le seuil ; l'étanchéité ne tient plus que sur 12 mm. **Interprétation industrielle :** une bride plate de 20 mm est souple ; les brides à collerette (type 11), plus rigides, pivotent moins.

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
| $`T`$ | donnée | 100 N·m | Couple de serrage |
| $`d`$ | donnée | 16 mm | Diamètre nominal des vis |
| $`n`$ | donnée | 8 | Nombre de vis |
| $`F_p`$ | $`T/(K\,d)`$ | 21,6 kN (A) ; 41,7 kN (B) | Précharge par vis |
| $`A_g`$ | $`\pi\,(d_{g2}^2 - d_{g1}^2)/4`$ | 10 226 mm² | Surface du joint ($`d_{g1}`$ = 115, $`d_{g2}`$ = 162 mm) |
| $`H`$ | $`p\,\pi\,d_{g1}^2/4`$ | 16,6 kN à 16 bar | Effet de fond |
| $`\Phi`$ | $`\Delta F_{vis}/H`$, relevé COMSOL | 3,5 % | Part de l'effet de fond reprise par les vis |
| $`p_f`$ | formule ci-dessus | 18,2 bar (A) | Pression de fuite |
| $`\sigma_{vis}`$ | $`F_p/A_s`$ | 137 MPa (A) ; 264 MPa (B) | Contrainte nominale dans la vis |

| Grandeur | Analytique | COMSOL | Écart |
|---|---|---|---|
| Précharge, A / B | 21,6 / 41,7 kN | 21,4 / 41,5 kN | 0,9 % / 0,5 % |
| Serrage au montage, A / B | 16,8 / 32,5 MPa | 16,8 / 32,4 MPa | 0,1 % / 0,2 % |
| Serrage à 16 bar, A | 15,2 MPa | 15,2 MPa | 0,1 % |
| Pression de fuite, A | 18,2 bar | 18,1 bar | 0,6 % |

L'ordre de grandeur est validé. Le calcul à la main vérifie l'équilibre des efforts ; seul le modèle 3D donne la répartition du serrage sur la largeur du joint.

Calcul reproductible : [E02_verification_analytique.py](scripts/E02_verification_analytique.py)

## 6. Vérification de la tenue : avant / après

### 6.1 Comparaison dans les mêmes conditions

Seul le frottement du filetage change ; tout le reste est identique.

| Paramètre | Cas A (d'origine) | Cas B (solution) |
|---|---|---|
| Bride, joint, vis, maillage, conditions aux limites | identiques | identiques |
| Couple de serrage | 100 N·m | 100 N·m |
| **Filetage** | **sec, $`K`$ = 0,29** | **lubrifié, $`K`$ = 0,15** |
| Précharge par vis | 21,4 kN | 41,5 kN |
| Serrage du joint au montage | 16,8 MPa | 32,4 MPa |
| Serrage du joint à 16 bar | 15,2 MPa | 30,9 MPa |
| Pression de fuite | 18 bar | > 40 bar |
| Contrainte nominale dans les vis | 137 MPa (21 % de $`R_e`$) | 264 MPa (41 % de $`R_e`$) |
| **Verdict à l'épreuve (24 bar)** | **Fuite** | **Étanche** |

### 6.2 Coupe déformée simulée : problème et solution

![Coupe déformée, cas A et cas B](results/E02_coupe_A_B.png)

**Lecture des couleurs :** contrainte de von Mises dans l'acier, de 0 (bleu) à 400 MPa (rouge), même échelle pour les deux cas ; déformée amplifiée 80 fois. **La couleur ne montre pas l'étanchéité :** le cas B est plus rouge parce que ses vis sont serrées deux fois plus fort, ce qui est voulu ; c'est justement ce serrage qui comprime le joint à 30,9 MPa au lieu de 15,2 MPa. L'étanchéité se lit sur l'animation et sur les graphes du joint (partie 4).

| Zone | Cas A | Cas B | Signification |
|---|---|---|---|
| Bride | Bleu | Bleu à cyan | Peu sollicitée : elle ne casse pas, elle pivote |
| Bord intérieur du joint | Écarté | Écarté, mais joint serré à 30,9 MPa | Dans le cas B, la rotation existe toujours mais le joint garde le double du seuil |
| Vis | Jaune | Rouge | Précharge doublée : 264 MPa nominal, encore loin de $`R_e`$ = 640 MPa |
| Raccordement tube/bride | Cyan | Rouge | Flexion du tube due à la rotation de bride |

**Point de vigilance du cas B :** au pied de la soudure, le tube atteint localement 360 à 400 MPa en calcul élastique, au-dessus de $`R_e`$ ≈ 250 MPa ; à 6 mm du pied de soudure, il redescend à 230 MPa. C'est une contrainte de flexion **secondaire** (imposée par la rotation de la bride, elle disparaît dès que le métal s'adapte), sous la limite d'adaptation de l'EN 13445-3, $`2\,R_e`$ = 500 MPa. Une plastification locale au premier serrage est donc admise. Sur une ligne qui cycle souvent en pression, ce point est à suivre en fatigue.

## 7. Préconisations

**Solution retenue : lubrifier.** Le défaut n'est ni la bride, ni le joint, ni les vis, mais la précharge.
* Lubrifier filetages et faces d'appui des écrous (pâte au MoS₂ ou cuivrée) et garder 100 N·m.
* Serrer en croix en 3 passes (30 %, 70 %, 100 %), puis une passe circulaire finale (ASME PCC-1).
* Resserrer après 4 heures ou après la première montée en température, pour compenser la relaxation du joint.
* Ligne chaude ou très cyclée : bride à collerette (type 11) ou joint spiralé, qui pivotent ou relaxent moins.

## 8. Conclusion

- La bride fuit parce que 100 N·m sur un filetage sec ne donnent que **21 kN** par vis : le joint n'a que 1 % de marge en service et fuit dès **18 bar**.
- La rotation de bride aggrave la fuite : le bord intérieur du joint ne reçoit que le quart du serrage du bord extérieur.
- Dans les mêmes conditions, le **filetage lubrifié** double la précharge : joint à 30,9 MPa en service, **étanche au-delà de 40 bar**.

**Limites :** joint élastique linéaire et collé (valable tant qu'il reste comprimé, ce qui est le cas ici) ; $`Q_{S,min}`$ typique, à remplacer par la fiche EN 13555 du joint réel ; température et relaxation non modélisées.

## 9. Fichiers

| Fichier | Contenu |
|---|---|
| `scripts/E02_verification_analytique.py` | Précharge, serrage du joint et pression de fuite |
| `scripts/graphes_E02.py`, `scripts/figs_E02.py`, `scripts/anim_E02.py` | Graphiques, images légendées et animation |
| `results/E02_balayage.csv` | Précharge, pression, effort dans une vis, serrage moyen du joint pour les 22 calculs |
| `results/E02_profil_joint.csv` | Serrage du joint sur sa largeur |
