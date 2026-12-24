# Note de calcul – Cellule composite d'hélicoptère léger (atterrissage dur et vol avec rotor tournant)

## 1. Objet
Justifier la cellule d'un hélicoptère léger de 5 à 7 places dans ses deux cas dimensionnants :
- **l'atterrissage dur**, où toute la masse descend dans les patins ;
- **le vol avancé**, avec le vent, l'air sur la coque et le rotor qui tourne : l'appareil est suspendu à son moyeu et les efforts varient à chaque passage de pale.

La note localise les zones où le composite casse, valide une modification de la structure et montre comment la contrainte varie pendant un tour de rotor.

![Vol avancé, rotor tournant](results/P02_vol_rotor.gif)

## 2. Données d'entrée et hypothèses
- **Masses** : appareil 1 950 kg, dont équipage, passagers et carburant 800 kg, moteur 200 kg, boîte de transmission, mât et rotor 450 kg.
- **Atterrissage dur** : facteur de charge 3,5 g, patins au sol.
- **Vol** : 250 km/h, rafale latérale de 15 m/s, souffle du rotor sur le toit et la poutre, ressource à 2,5 g.
- **Rotor** : 4 pales ; à chaque passage de pale, vibration de ±0,3 g vertical, ±0,15 g latéral et ±0,1 g longitudinal ; portance des pales variable selon l'azimut ; poussée du rotor anticouple 2,2 kN.
- **Matériaux** : peau, portes et encadrements en stratifié carbone/époxy pli par pli (pli de 0,19 mm) ; vitres en acrylique ; cadres, plancher et poutre en épaisseurs équivalentes.
- **Comportement** : élastique linéaire, coques. La rotation du rotor est calculée **position par position** (12 azimuts sur un passage de pale), en quasi-statique : l'inertie est prise par les facteurs de charge.
- **Critère d'admissibilité** : coefficient de sécurité **1,5** sur les charges (charge extrême = 1,5 × charge limite). Le **taux de travail** doit rester **≤ 1** :
  - métal et stratifiés équivalents : 1,5 × σ_VM / σ_adm ;
  - plis du composite : 1,5 × √(indice de Tsai-Hill).

| Matériau | Pièces | σ_adm |
|---|---|---|
| Aluminium 2024 | patins, carter de boîte | 290 MPa (limite élastique) |
| Acier 4340 | mât, moyeu | 860 MPa |
| Carbone, stratifié équivalent | cadres, poutre, plateforme, dérive, pales | 450 MPa |
| Plancher sandwich | plancher | 40 MPa |
| Acrylique étiré | vitres | 25 MPa (craquelure) |
| Pli carbone/époxy | peau, portes, encadrements | Tsai-Hill : X_t 1 500, Y_t 50, Y_c 250, S 70 MPa |

## 3. Modèle éléments finis
![Cellule complète et conditions aux limites](results/P02_modele_conditions.png)
![Cabine vue de côté, vitres transparentes](results/P02_cabine.png)

| Où | Atterrissage | Vol |
|---|---|---|
| ① Tubes des patins | **Encastrement** | libres |
| ② Moyeu du rotor | libre | **Encastrement** : l'appareil est suspendu à son rotor |
| ③ Boîte de transmission, plateforme, plancher | **Chargement surfacique** : masses × facteur de charge | idem, + vibration du rotor |
| ④ Peau extérieure | – | **Chargement surfacique** : pression de l'air (vitesse, vent latéral, souffle du rotor) |
| ⑤ Pales | – | **Chargement surfacique** : portance selon l'azimut |
| ⑥ Bout de la poutre | – | **Chargement sur arête** : poussée du rotor anticouple |
| Toute la structure | **Gravité** × 3,5 g | **Gravité** × 2,5 g ± vibration |
| Peau, portes, encadrements | **Matériau élastique linéaire, multicouche** ([stratifiés](comsol/stratifies.txt)) | idem |

Maillage : triangles importés (NASTRAN), plus fins autour des portes et des attaches.

## 4. Résultats
### 4.1 Atterrissage dur
![Problème et solution](results/P02_probleme_solution.png)

La traverse arrière des patins est fixée sur la peau, à 5 cm du cadre : elle poinçonne la peau mince de 8 plis et **les plis rompent autour de l'attache** (taux de travail 41).
Une première correction (traverse sur le cadre, encadrement à 32 plis) évite la rupture mais **n'est pas admissible** avec le coefficient 1,5 : un pli travaille en traction transverse à 45 MPa pour 50 MPa de résistance (taux 1,35).

### 4.2 Vol avancé, rotor tournant
L'animation montre la contrainte de la cellule et des pales pendant un passage de pale (déformée × 30), avec la contrainte maximale de chaque pièce.
- La contrainte n'est pas uniforme : elle se concentre à l'**attache de la poutre de queue**, au pied du **mât** et sur la **plateforme de la boîte**, là où les efforts du rotor et de la queue entrent dans la cabine.
- Elle **varie à chaque passage de pale** : de 41,7 à 52,6 MPa à la poutre de queue, de 38,4 à 47,2 MPa sur les cadres ([valeurs](comsol/vol_azimut.csv)).
- La queue est rigide : le bout de la poutre bouge de **17 à 23 mm** pour environ 4,5 m de poutre.
- **Tout est admissible en vol** : le taux de travail le plus élevé est de 0,55 (plis de la peau) ; le rouge de l'animation montre la répartition (échelle coupée à 8 MPa), pas une rupture.

| Pièce | σ_VM max en vol | Taux de travail |
|---|---|---|
| Mât (acier), pied | 179 MPa | 0,31 |
| Patins (aluminium) | 59 MPa | 0,30 |
| Carter de boîte (aluminium) | 45 MPa | 0,23 |
| Poutre de queue (carbone) | 53 MPa | 0,18 |
| Cadres (carbone) | 47 MPa | 0,16 |
| Plis de la peau | Tsai-Hill 0,135 | 0,55 |
| Vitres | 0,7 MPa | 0,04 |

## 5. Justification analytique
### 5.1 Bilan des efforts en vol (ψ = 0°)
Chaque effort appliqué dans COMSOL est intégré et comparé au calcul à la main.

| Nom | Expression | Main | COMSOL | Écart |
|---|---|---|---|---|
| F_P | n_F · g · m_P | 19,61 kN | 19,61 kN | 0 % |
| F_E | n_F · g · m_E | 4,90 kN | 4,90 kN | 0 % |
| F_BTP | n_F · g · m_BTP | 11,03 kN | 11,03 kN | 0 % |
| F_pales | f_R · n_F · g · M | 1,913 kN | 1,912 kN | 0,05 % |

avec n_F = 2,5 le facteur de charge, g = 9,81 m/s², M = 1 950 kg la masse de l'appareil et f_R = 0,04 la part de portance portée par la racine des pales modélisée.

### 5.2 Effort par attache de patin à l'atterrissage

| Nom | Expression | Valeur | Description |
|---|---|---|---|
| n_L | donnée | 3,5 | Facteur de charge à l'atterrissage dur |
| M | donnée | 1 950 kg | Masse de l'appareil |
| F_att | n_L · g · M / 4 | **16,7 kN** | Effort vertical par attache de traverse |

16,7 kN concentrés sur la peau de 1,5 mm : c'est ce qui explique la rupture des plis quand la traverse n'est pas sur un cadre.

### 5.3 Fréquence des cycles en vol
Avec 4 pales et un rotor à environ 400 tr/min, la cellule reçoit **4 × 400 / 60 ≈ 27 cycles par seconde**, soit près de 100 000 cycles par heure de vol. Les ±5 MPa de variation à l'attache de la poutre comptent donc en fatigue, même s'ils sont faibles devant la résistance du stratifié.

## 6. Vérification et choix de la solution (atterrissage dur)
Trois encadrements de porte ont été simulés, la traverse étant déjà replacée sur le cadre, toutes choses égales par ailleurs (mêmes masses, même 3,5 g, mêmes patins).

| Nom | Problème | Variante 1 | Variante 2 | **Solution** |
|---|---|---|---|---|
| Traverse arrière | sur la peau | sur le cadre | sur le cadre | **sur le cadre** |
| Encadrement de porte | 8 plis | 32 plis | 40 plis | **48 plis** (9 mm) |
| Indice de Tsai-Hill max | 755 | 0,80 | 0,51 | **0,33** |
| **Taux de travail des plis** | **41** | **1,35** | **1,07** | **0,86** |
| Patins (aluminium) : σ_VM / taux | 167 MPa / 0,86 | 173 MPa / 0,89 | – | **130 MPa / 0,67** |
| Cadres (carbone) : σ_VM / taux | 185 MPa / 0,62 | 141 MPa / 0,47 | – | **116 MPa / 0,39** |
| Masse ajoutée | – | ≈ 16 kg | ≈ 21 kg | **≈ 27 kg** |
| Verdict | **Rupture** | **Non admissible** | **Non admissible** | **Admissible** |

La solution à 48 plis est la **plus légère des variantes admissibles** ; elle baisse aussi la contrainte des patins et des cadres : aucune pièce n'est moins bonne que dans le problème.

![Problème et solution](results/P02_probleme_solution.png)

## 7. Préconisations
**Solution retenue** : traverse arrière des patins fixée sur le cadre et encadrements de porte en **48 plis** [0/45/−45/90] (9 mm), sans changer les masses, la vitesse, le rotor ni les patins.

**En vol** : surveiller l'attache de la poutre de queue et le pied du mât (zones qui travaillent à chaque passage de pale) par inspection périodique ; les renforts de la plateforme de boîte (poutres de toit) et du carénage arrière sont indispensables pour garder la queue rigide.

**Pour alléger** : les plis supplémentaires ne servent qu'autour de l'attache ; un renfort local (doubleur de 16 plis sur 30 cm autour de la traverse) ferait gagner une partie des 11 kg ajoutés entre 32 et 48 plis. C'est l'étape suivante.

## 8. Conclusion
- À l'atterrissage dur, une traverse attachée sur la peau seule casse le composite (taux de travail 41).
- Sur le cadre avec un encadrement de 48 plis, toute la cellule est **admissible avec le coefficient 1,5** : taux de travail maximal 0,86 dans les plis, 0,67 dans les patins.
- En vol avec le vent et le rotor tournant, la cellule est admissible partout (taux ≤ 0,55) ; la contrainte varie d'environ 25 % à chaque passage de pale, soit un chargement de fatigue à environ 27 Hz.
- Règle de conception : un effort concentré (traverse, mât, poutre de queue) s'accroche sur un cadre ou une poutre, jamais sur la peau seule.

## Annexe – Refaire l'étude dans COMSOL
1. Géométrie : coques de la cellule construites par sections ([P02_geometrie_gmsh.py](scripts/P02_geometrie_gmsh.py)), puis Maillage › **Importer** (fichier NASTRAN) ; une sélection par pièce ([groupes de faces](comsol/groupes_de_faces.txt)).
2. Paramètres › Charger depuis un fichier : [parametres.txt](comsol/parametres.txt).
3. Matériaux globaux : pli carbone **orthotrope**, puis un **Matériau multicouche** par stratifié ; dans le composant, **Lien vers un matériau multicouche** sur la peau, les portes et les encadrements.
4. Coque : **Matériau élastique linéaire, multicouche** sur la peau ; **Épaisseur et décalage** par pièce pour le reste.
5. Atterrissage : **Encastrement** sur les patins, **Gravité** et **Chargements surfaciques** avec `nC = nL`. Calculer.
6. Vol : désactiver l'encastrement des patins, **Encastrement** sur le moyeu, `nC = nF` ; ajouter le **Chargement surfacique** de l'air sur la peau extérieure, celui des pales et le **Chargement sur arête** du rotor anticouple.
7. Étude › **Balayage paramétrique** sur `psi` de 0 à 82,5° par pas de 7,5° (un passage de pale). Calculer.
8. Taux de travail : Composant › Définitions › **Variables** `sAdm` (une par matériau, sélection = pièces du matériau), puis tracer `1.5*shell.mises/sAdm` et, sur le jeu de données **Matériau multicouche**, `1.5*sqrt(indice de Tsai-Hill)` ; échelle 0 à 1.
9. Solution : traverse sur le cadre, **Matériau multicouche** de l'encadrement porté à 48 plis, recalculer.
10. Tracés : von Mises de la cellule, vitres en transparence (Surface + sous-nœud **Transparence**) ; pour les pales, sous-nœud **Déformation** qui les tourne de `psi` autour du mât ; exporter une image par azimut ([P02_animation_vol.py](scripts/P02_animation_vol.py) assemble l'animation).

Modèles `P02_probleme.mph`, `P02_solution_48plis.mph` et `P02_vol.mph` (sur le PC). Figures : [scripts](scripts).
