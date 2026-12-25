# Note de calcul – Montage du rotor principal et optimisation du mât (simulation dynamique en vol)

![Comparaison synchronisée : modèle initial à gauche, modèle optimisé à droite](results/P02_montage_mat_animation.gif)

## 1. Objet
Un hélicoptère léger de transport à 6 places est suspendu en vol à son rotor : toute la masse de l'appareil passe par le moyeu, le mât, les paliers, le carter de boîte de transmission et le bâti, avant d'entrer dans les cadres du fuselage.
La note vérifie cette chaîne d'efforts pendant le vol. Elle repère la zone rouge du mât et valide une nouvelle géométrie du mât, calculée dans les mêmes conditions de vol que la configuration initiale.

## 2. Données d'entrée et hypothèses
- **Appareil** : masse maximale au décollage 2 250 kg, rotor principal à 4 pales de Ø 10,7 m tournant à 410 tr/min, rotor anticouple à 2 200 tr/min.
- **Aménagement** :
  - cabine dégagée avec 2 sièges pilotes, 2 rangées de 2 sièges passagers et une allée centrale libre ;
  - moteur et boîte de transmission sur le toit, sous le capotage ;
  - réservoir sous le plancher, avionique dans le nez, batterie dans la soute arrière.
- **Vol** :
  - 250 km/h avec un vent latéral de 15 m/s, ressource à 2,5 g ;
  - 4 fois par tour de rotor (27 Hz), la vibration du rotor ajoute ±0,3 g vertical, ±0,15 g latéral et ±0,1 g longitudinal.
- **Air** : pression sur la coque, déduite de la vitesse et du vent, plus le souffle du rotor. L'écoulement n'est pas simulé : les coefficients de pression sont représentatifs d'un corps profilé.
- **Pales** : portance, force centrifuge, raidissement centrifuge et précône d'équilibre de 2,7°.
- **Matériaux** :
  - peau en composite carbone stratifié pli par pli ;
  - mât, paliers et barres de suspension en acier 4340 : limite élastique Re = 860 MPa, rupture Rm = 1 000 MPa ;
  - carter et bâti en aluminium 2024.
- **Calcul** : dynamique transitoire (méthode généralisée α, amortissement de Rayleigh de 2 %) sur 0,073 s, soit deux passages de pale. Le départ se fait depuis l'équilibre en vol.

## 3. Modèle éléments finis
![Vues extérieure, intérieure et coupe longitudinale](results/P02_vues_helicoptere.png)

**Chemin des efforts** : pales → moyeu → **mât** → **paliers supérieur et inférieur** → **carter de boîte** → **bâti** (deux longrines sur les poutres de toit) + **4 barres de suspension** → cadre à 2,45 m et cloison à 4,05 m → fuselage.

![Montage initial et montage optimisé](results/P02_montage_geometrie.png)

| Où | Dans COMSOL |
|---|---|
| Moyeu du rotor | **Encastrement** : l'appareil est suspendu à son rotor |
| Toute la structure | **Gravité** avec un vecteur variable : facteurs de charge du vol et vibration du rotor |
| Sièges, réservoir, moteur, boîte, équipements | **Chargement surfacique** : masse de l'élément × accélération |
| Coque extérieure | **Chargement surfacique** : pression de l'air |
| Moyeu du rotor anticouple | **Chargement surfacique** : poussée variable |
| Pales (composant séparé) | portance + **force centrifuge**, emplanture encastrée, calcul non linéaire |

Maillage : coques triangulaires quadratiques, environ 940 000 degrés de liberté, maillage fin (18 mm) sur le mât, le congé et les paliers.

## 4. Résultats
- **Modèle initial** : le mât de Ø 100 × 6 mm est **rouge sur toute sa hauteur libre**, entre le palier supérieur et le moyeu. Il plie sous le poids de l'appareil balancé par le vent, la traînée et la poussée du rotor anticouple. Le maximum atteint 496 MPa, et la cellule se balance sur son mât : 283 mm en bout de queue.
- **Modèle optimisé** : le mât passe orange-jaune (192 MPa au maximum). Le balancement tombe à 76 mm en bout de queue, et le carter bouge 6 fois moins.

![Image de l'animation](results/P02_montage_mat_comparaison.png)

## 5. Justification analytique
La contrainte de flexion du mât vaut σ = M / W. Pour un tube mince, W = π r² e, avec r le rayon et e l'épaisseur de paroi.

| Nom | Expression | Initial | Optimisé |
|---|---|---|---|
| r | donnée | 50 mm | 75 mm |
| e | donnée | 6 mm | 8 mm |
| W | π r² e | 47,1 cm³ | 141,4 cm³ |
| Rapport W_opt / W_init | | | **3,0** |
| σ attendue à moment égal | σ_init × W_init / W_opt | 496 MPa | **165 MPa** |
| σ calculée par COMSOL | relevé, maximum sur le vol | 496 MPa | **192 MPa** |

L'écart entre la valeur attendue (165 MPa) et la valeur calculée (192 MPa) vient du raccord du congé. Le gain mesuré correspond bien à celui que donne la section seule.

## 6. Vérification et choix
| Critère (mêmes conditions de vol) | Modèle initial | Modèle optimisé | Évolution |
|---|---|---|---|
| Contrainte maximale de von Mises du mât | 496 MPa | **192 MPa** | **−61 %** |
| Coefficient de sécurité statique Re / σ | 1,73 | **4,47** | +158 % |
| Coefficient de fatigue (Goodman, endurance corrigée 260 MPa) | 1,61 | **3,53** | +119 % |
| Contrainte du palier supérieur | 291 MPa | 226 MPa | −22 % |
| Contrainte du carter de boîte | 132 MPa | 101 MPa | −24 % |
| Contrainte des barres de suspension | 284 MPa | 258 MPa | −9 % |
| Déplacement du carter de boîte | 27,0 mm | 4,4 mm | −84 % |
| Déplacement maximal (bout de queue) | 283 mm | 76 mm | −73 % |
| 1er mode global (balancement de la cellule sur le mât) | 1,81 Hz | **3,30 Hz** | +82 % |
| Masse mât + congé + palier supérieur | 23,0 kg | 61,9 kg | +38,9 kg |
| Masse totale ajoutée (avec barres et patins renforcés) | | | ≈ +50 kg |

**Limites, à dire franchement** :
- Le mât plus raide transmet un peu plus de vibrations à la cellule. Le pic dynamique augmente sur certaines pièces :
  - cadres : +12 % (250 → 280 MPa) ;
  - longerons de toit : +10 % ;
  - bâti : +8 % ;
  - patins : +7 % ;
  - accélération du plancher : de 4,1 à 5,9 g en pointe.
- Ce n'est pas acceptable en l'état. La prochaine itération est de renforcer localement les cadres sous les pieds des barres et d'ajouter des amortisseurs sur les barres de suspension. C'est la solution réelle des hélicoptères modernes.

## 7. Préconisations
**Solution retenue pour le mât** :
- Ø 150 mm, paroi 8 mm ;
- congé conique de 200 mm de haut entre le mât et le moyeu ;
- palier supérieur remonté de 230 mm, ce qui réduit la portée libre en flexion ;
- même acier 4340.

**À faire ensuite** :
- renforcer les cadres aux pieds des barres de suspension ;
- installer des barres de suspension amortisseuses pour filtrer les 27 Hz ;
- alléger le mât (acier à plus haute résistance ou paroi variable) pour récupérer une partie des 39 kg.

## 8. Conclusion
- Dans le montage initial, le mât est la pièce critique : 496 MPa, coefficient de sécurité de 1,7. La cellule se balance de près de 30 cm en bout de queue.
- Le mât optimisé divise la contrainte par 2,6 et porte le coefficient de sécurité à 4,5. Il double la fréquence du premier mode global.
- Ce gain coûte environ 50 kg et transmet un peu plus de vibrations à la cellule, ce qui reste à corriger par la suspension de la boîte.

## Annexe – Refaire l'étude dans COMSOL
1. **Géométrie** : créer les coques avec le script [P02_geometrie_helicoptere_gmsh.py](scripts/P02_geometrie_helicoptere_gmsh.py) (`init` ou `opt`), puis faire Maillage › **Importer** › fichier NASTRAN. Une sélection est créée par pièce ([groupes de faces](comsol)).
2. **Définitions globales** › Paramètres : vitesse, vent, masses, épaisseurs, `Om` (410 tr/min), `beta` (précône).
3. **Matériaux** :
   - Composite_Carbone_Equivalent, Acier_4340_Mat_Paliers_Arbres, Aluminium_2024_Bati_Carters_Sieges ;
   - Pli_Unidirectionnel_Carbone_Epoxy, puis **Matériau multicouche** Stratifie_Peau, et **Lien vers un matériau multicouche** sur la peau.
4. **Coque** : un nœud **Épaisseur et décalage** par pièce ; **Matériau élastique linéaire, multicouche** sur la peau ; sous-nœud **Amortissement** de Rayleigh.
5. **Chargements** :
   - **Gravité** avec un vecteur variable ;
   - **Chargement surfacique** par équipement, par l'air et par le rotor anticouple ;
   - **Encastrement** du moyeu.
6. **Pales** : un second composant ; **Plan de travail** › Rectangle, **Rotation** (précône), **Rotation** (azimut), **Déplacement** ; chargements de portance et de force centrifuge ; étude **Stationnaire** non linéaire.
7. **Études** :
   - **Stationnaire** (état d'équilibre initial) ;
   - **Temporelle** de 0 à 0,0732 s par pas de 0,00305 s, en partant de la solution stationnaire ;
   - **Fréquences propres**.
8. **Résultats** :
   - Surface `log10(shell.mises/1[MPa])`, plage 0 à 2,7 (1 à 500 MPa), identique pour les deux modèles ;
   - **Déformation** ×10, vitres en **Transparence**, pales tournées de l'azimut de chaque instant ;
   - **Exporter** › Image pour chaque instant, puis assembler avec [P02_animation_comparative.py](scripts/P02_animation_comparative.py).

Modèles `Helicoptere_Modele_Initial.mph` et `Helicoptere_Modele_Optimise.mph` (sur le PC). Historique des contraintes : [dynamique_I_O.csv](comsol/dynamique_I_O.csv).
