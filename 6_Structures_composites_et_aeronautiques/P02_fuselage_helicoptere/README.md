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
- **Critère composite** : Tsai-Hill par pli (rupture si l'indice dépasse 1).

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

La traverse arrière des patins est fixée sur la peau, à 5 cm du cadre : elle poinçonne la peau mince de 8 plis et **les plis rompent autour de l'attache** (indice de Tsai-Hill ≫ 1).

### 4.2 Vol avancé, rotor tournant
L'animation montre la contrainte de la cellule et des pales pendant un passage de pale (déformée × 30), avec la contrainte maximale de chaque pièce.
- La contrainte n'est pas uniforme : elle se concentre à l'**attache de la poutre de queue**, au pied du **mât** et sur la **plateforme de la boîte**, là où les efforts du rotor et de la queue entrent dans la cabine.
- Elle **varie à chaque passage de pale** : de 41,7 à 52,6 MPa à la poutre de queue, de 38,4 à 47,2 MPa sur les cadres ([valeurs](comsol/vol_azimut.csv)).
- La queue est rigide : le bout de la poutre bouge de **17 à 23 mm** pour environ 4,5 m de poutre.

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

## 6. Vérification et choix de la solution
| Nom | Problème | Solution |
|---|---|---|
| Traverse arrière | sur la peau, 5 cm du cadre | **sur le cadre** |
| Encadrement de porte | 8 plis | **32 plis** |
| Indice de Tsai-Hill max (atterrissage) | **755** | **0,80** |
| Masse ajoutée | – | ≈ 16 kg |
| Verdict | **Non conforme** | **Conforme** |

## 7. Préconisations
**Solution retenue** : traverse arrière des patins fixée sur le cadre et encadrements de porte renforcés à 32 plis, sans changer les masses, la vitesse ni le rotor.

**En vol** : surveiller l'attache de la poutre de queue et le pied du mât (zones qui travaillent à chaque passage de pale) par inspection périodique ; les renforts de la plateforme de boîte (poutres de toit) et du carénage arrière sont indispensables pour garder la queue rigide.

## 8. Conclusion
- À l'atterrissage dur, une traverse attachée sur la peau seule casse le composite ; sur un cadre avec un encadrement renforcé, la cellule tient (indice 0,80).
- En vol avec le vent et le rotor tournant, la contrainte se concentre aux entrées d'efforts (poutre de queue, mât, plateforme) et varie d'environ 25 % à chaque passage de pale : c'est un chargement de fatigue à environ 27 Hz.
- Règle de conception : un effort concentré (traverse, mât, poutre de queue) s'accroche sur un cadre ou une poutre, jamais sur la peau seule.

## Annexe – Refaire l'étude dans COMSOL
1. Géométrie : coques de la cellule construites par sections ([P02_geometrie_gmsh.py](scripts/P02_geometrie_gmsh.py)), puis Maillage › **Importer** (fichier NASTRAN) ; une sélection par pièce ([groupes de faces](comsol/groupes_de_faces.txt)).
2. Paramètres › Charger depuis un fichier : [parametres.txt](comsol/parametres.txt).
3. Matériaux globaux : pli carbone **orthotrope**, puis un **Matériau multicouche** par stratifié ; dans le composant, **Lien vers un matériau multicouche** sur la peau, les portes et les encadrements.
4. Coque : **Matériau élastique linéaire, multicouche** sur la peau ; **Épaisseur et décalage** par pièce pour le reste.
5. Atterrissage : **Encastrement** sur les patins, **Gravité** et **Chargements surfaciques** avec `nC = nL`. Calculer.
6. Vol : désactiver l'encastrement des patins, **Encastrement** sur le moyeu, `nC = nF` ; ajouter le **Chargement surfacique** de l'air sur la peau extérieure, celui des pales et le **Chargement sur arête** du rotor anticouple.
7. Étude › **Balayage paramétrique** sur `psi` de 0 à 82,5° par pas de 7,5° (un passage de pale). Calculer.
8. Tracés : von Mises de la cellule, vitres en transparence (Surface + sous-nœud **Transparence**) ; pour les pales, sous-nœud **Déformation** qui les tourne de `psi` autour du mât ; exporter une image par azimut ([P02_animation_vol.py](scripts/P02_animation_vol.py) assemble l'animation).

Modèles `P02_probleme.mph`, `P02_solution.mph` et `P02_vol.mph` (sur le PC). Figures : [scripts](scripts).
