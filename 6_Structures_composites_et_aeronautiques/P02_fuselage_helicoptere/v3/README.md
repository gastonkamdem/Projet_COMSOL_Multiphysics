# Note de calcul – Hélicoptère léger complet en vol : simulation dynamique et optimisation structurale

![Vol simulé : modèle initial à gauche, modèle optimisé à droite, même échelle](results/P02_vol_simulation.gif)

**Problème industriel.** En vol, tout l'hélicoptère est suspendu au moyeu de son rotor principal. Le poids, la ressource à 2,5 g et la vibration du rotor (4 fois par tour) traversent la même chaîne de pièces : mât, paliers, carter de boîte, bâti, barres de suspension, puis cadres et plancher. Le rotor anticouple ajoute sa poussée au bout de la poutre de queue.

L'étude cherche les pièces qui plastifient, qui cassent en fatigue ou qui rompent. Elle propose ensuite une structure modifiée, recalculée **dans les mêmes conditions** : mêmes charges, mêmes appuis, même vitesse de rotor, même vol.

> **Ce qui est calculé et ce qui est supposé.**
> - **Calculé par COMSOL** : toutes les contraintes, déplacements et courbes, en statique et en dynamique transitoire, pour les deux modèles.
> - **Hypothèses** : les charges aérodynamiques (coefficients de pression d'un corps profilé, sans calcul d'écoulement) et les admissibles des matériaux (tableau § 1.2).
> - **Améliorations vérifiées** : celles des tableaux § 3, toutes issues des deux calculs.
>
> Les couleurs ne sont jamais retouchées : bandes fixes en MPa, communes aux deux modèles.

---

## Partie 1 – Modèle initial

### 1.1 Géométrie
![Vue esthétique en vol](results/P02_vol_esthetique.gif)

L'appareil est un hélicoptère léger de 6 places, d'une masse maximale de 2 250 kg :
- un rotor principal à 4 pales, Ø 10,7 m, à 410 tr/min ;
- une cabine avec 2 sièges pilotes, 2 rangées de 2 sièges passagers et une allée centrale ;
- le moteur et la boîte de transmission principale sur le toit, sous le capotage ;
- une poutre de queue avec un arbre de transmission sur 4 paliers et un renvoi d'angle à 90°, pour entraîner un **rotor anticouple bipale sur la dérive** à 2 200 tr/min ;
- des patins.

**Rotor anticouple.** Le rotor tourne dans un seul sens, sur 360°. Une vérification géométrique sur un tour complet, qui tient compte de l'épaisseur des pales et de ±2° de battement, ne trouve **aucune collision** :
- jeu minimal de 166 mm avec la poutre ;
- 289 mm avec la dérive ;
- 780 mm avec le stabilisateur.

![Rotor anticouple](results/P02_rotor_anticouple_rotation.gif)

### 1.2 Matériaux et admissibles (hypothèses)
| Pièces | Matériau | Re (MPa) | Rm (MPa) | Limite de fatigue (MPa) |
|---|---|---|---|---|
| Mât, paliers, barres, arbres, goussets | Acier 4340 | 860 | 1 000 | 260 |
| Carter de boîte, bâti, sièges, patins, réservoir | Aluminium 2024 | 325 | 470 | 100 |
| Cadres, plateforme, poutre, dérive, capotage | Carbone (stratifié équivalent) | 400 | 600 | 160 |
| Peau, portes, encadrements | Carbone/époxy pli par pli [0/45/−45/90]s | Tsai-Hill : X 1 500, Y 50, S 70 MPa | | |
| Vitres | Acrylique étiré | 70 | 75 | 20 |

### 1.3 Conditions aux limites et chargement
| Condition | Où (sélection) | Valeur |
|---|---|---|
| Encastrement | Moyeu du rotor (appareil suspendu au rotor) | – |
| Inertie (accélération imposée) | Toute la structure | (−0,1 cos 4ψ ; 0,15 sin 4ψ ; −(2,5 + 0,3 sin 4ψ)) g |
| Masses rapportées | Sièges, réservoir, moteur, boîte, avionique, batterie, hydraulique | 6 × 85 kg, 400 kg, 150 kg, 330 kg, 40 kg, 30 kg, 15 kg |
| Pression de l'air | Peau, vitres, capotage, poutre | 250 km/h + vent latéral 15 m/s + souffle rotor |
| Poussée du rotor anticouple | Moyeu anticouple | 2,6 kN (±10 % à 4/tour) |
| Pales du rotor principal | Composant rotor séparé | Centrifuge + portance + inertie, non linéaire, 12 azimuts |

### 1.4 Maillage et méthode
![Modèle maillé](results/P02_modele_maille.png)

- **Maillage** : coques (environ 100 000 triangles) en discrétisation quadratique, soit 1,21 million de degrés de liberté. Le maillage est raffiné à 18 mm sur le mât, les paliers et le moyeu.
- **Dynamique transitoire** : méthode α-généralisée, avec un pas de 3 ms sur 73 ms, soit deux passages de pale. Le calcul part de l'équilibre statique en vol, avec un amortissement de Rayleigh de 2 %.
- **Solveur** : PARDISO hors cœur, car la machine n'a que 8 Go de mémoire.

### 1.5 Résultats et zones critiques (calcul COMSOL)
![Structure interne en vol, peau transparente](results/P02_vol_structure.gif)

| Pièce | σ max en vol (MPa) | Re/σ | Fatigue (Goodman) | Verdict |
|---|---|---|---|---|
| Cadres (pieds des barres) | 387 | 1,03 | **0,93** | à la limite élastique, **rupture en fatigue** |
| Réservoir (coins posés sur la peau) | 262 | 1,24 | **0,82** | **rupture en fatigue** |
| Cloison arrière | 330 | 1,21 | 1,21 | marge insuffisante (< 1,5) |
| Plateforme de boîte | 299 | 1,34 | 1,27 | marge insuffisante |
| Mât rotor | **521** | 1,65 | 1,57 | zone rouge au raccord vif du moyeu |
| Sièges | 221 | 1,47 | 1,41 | marge insuffisante |
| Carter de boîte | 141 | 2,30 | 1,96 | il pivote sur son mât (28,5 mm) |

Le bout de la poutre de queue se déplace de 315 mm par rapport au moyeu.

**Facteur de Goodman** : n = 1 / (σa/σD + σm/Rm), avec σa l'amplitude et σm la contrainte moyenne mesurées sur le vol. Si n < 1, la pièce casse en fatigue.

### 1.6 Vérification analytique
| Variable | Description | Valeur |
|---|---|---|
| $n,\ M,\ g$ | facteur de charge, masse maximale, pesanteur | 2,5 ; 2 250 kg ; 9,81 m/s² |
| $D,\ t$ | diamètre et épaisseur du mât | 100 × 6 mm (initial), 150 × 8 mm (optimisé) |
| $\sigma_{VM}$ | contrainte maximale du mât (COMSOL) | 521 MPa (initial), 238 MPa (optimisé) |

$$T=n\,M\,g \qquad \sigma_{ax}=\frac{T}{\frac{\pi}{4}(D^2-d^2)} \qquad W=\frac{\pi}{32}\,\frac{D^4-d^4}{D} \qquad M_f\approx\sigma_{VM}\,W \qquad f_{4/tour}=4\,\frac{N}{60}$$

| Grandeur | Initial | Optimisé | Commentaire |
|---|---|---|---|
| Portance totale $T$ | 55,2 kN | 55,2 kN | identique : mêmes conditions de vol |
| Contrainte axiale du mât | 31 MPa | 16 MPa | 6 % de la contrainte maximale : le mât travaille surtout en **flexion** |
| Module de flexion $W$ | 39 300 mm³ | 120 300 mm³ | × 3,1 |
| Moment implicite $\sigma_{VM}\,W$ | 20,5 kN·m | 28,6 kN·m | le palier remonté et le congé reprennent plus de moment : la contrainte baisse de 54 %, et non de 67 % comme le rapport des modules |
| Fréquence d'excitation 4/tour | 27,3 Hz | 27,3 Hz | même excitation dans les deux calculs |

Ces ordres de grandeur sont cohérents avec le calcul COMSOL. Le bilan détaillé des efforts en vol est dans la [note précédente](../README.md) (§ 5).

---

## Partie 2 – Optimisation : solutions étudiées et choix

Chaque essai est calculé en statique (vol à 2,5 g) dans les mêmes conditions. Il est rejeté s'il **déplace** la contrainte vers une autre pièce.

| Essai | Modification | Résultat COMSOL | Décision |
|---|---|---|---|
| S1 | Mât Ø150 × 8 mm, congé conique au moyeu, palier supérieur remonté + renforts d'épaisseur (barres 6 mm, doubleurs, goussets, carter) + congé dorsal de dérive | mât 520 → 228 MPa, mais barres 299 → 313 MPa, poutre 119 → 124 MPa, dérive 4 → 39 MPa | rejetée : contrainte déplacée |
| S2 | S1 + barres 8 mm, congé dorsal allégé, doubleur au pied de poutre | barres 272 MPa, poutre 96 MPa ; dérive encore 34 MPa et pare-feu 37 → 44 MPa | rejetée |
| S3 | S2 sans congé dorsal + pare-feu 1,5 mm + **réservoir suspendu au plancher** (décollé de la peau) + cadre de jonction cabine/poutre + plancher local +8 mm + sièges et patins allégés | **aucune pièce moins bonne qu'au départ en statique** (vitres ± 0,1 MPa) ; peau : Tsai-Hill 76 → 44 et 37 → 18 | **retenue** |

![Taux d'utilisation statique pièce par pièce](results/P02_statique_taux_utilisation.png)

Pourquoi S3 est retenue :
- elle traite la cause, et non le symptôme : section du mât, raccord progressif au moyeu, palier qui reprend le moment, pieds de barres élargis par les goussets, réservoir qui ne charge plus la peau ;
- dans les essais S1 et S2, la contrainte se reportait sur une autre pièce. S3 est la seule qui ne dégrade aucune pièce en statique.

---

## Partie 3 – Modèle optimisé : comparaison dans les mêmes conditions

La comparaison porte sur le calcul transitoire de 73 ms, avec les mêmes charges et la même échelle.

![Contraintes au cours du temps](results/P02_dynamique_courbes.png)

| Pièce | σ max initial | σ max optimisé | Re/σ initial → optimisé | Goodman initial → optimisé |
|---|---|---|---|---|
| Mât rotor | 521 | **238** | 1,65 → **3,61** | 1,57 → **2,73** |
| Cadres | 387 | **270** | 1,03 → **1,48** | 0,93 → **1,31** |
| Réservoir | 262 | **130** | 1,24 → **2,50** | 0,82 → **1,92** |
| Plateforme de boîte | 299 | **201** | 1,34 → **1,99** | 1,27 → **1,80** |
| Cloison arrière | 330 | **266** | 1,21 → **1,51** | 1,21 → **1,46** |
| Barres de suspension | 349 | **280** | 2,46 → **3,07** | 1,82 → **2,05** |
| Palier supérieur | 311 | **198** | 2,77 → **4,34** | 2,08 → **3,00** |
| Carter de boîte | 141 | **46** | 2,30 → **7,13** | 1,96 → **5,70** |
| Sièges | 221 | **163** | 1,47 → **2,00** | 1,41 → **1,85** |
| Patins | 203 | **190** | 1,60 → **1,71** | 1,39 → **1,36** |

| Grandeur (vol) | Initial | Optimisé |
|---|---|---|
| Déplacement du carter de boîte / moyeu | 28,5 mm | **4,3 mm** |
| Déplacement du plancher / moyeu | 91 mm | **15 mm** |
| Déplacement du bout de queue / moyeu | 315 mm | **77 mm** |
| Masse des pièces en épaisseur équivalente (hors peau composite) | 633 kg | 795 kg (**+162 kg**) |

**Points vérifiés qui restent à reprendre (honnêteté des résultats) :**
- **Légères hausses en dynamique.** Le modèle optimisé est plus raide : la vibration se répartit autrement, et quelques pièces peu chargées montent un peu :
  - capotage : 131 → 135 MPa (Re/σ 3,0) ;
  - baie avionique : 30 → 35 MPa ;
  - commandes de vol : 45 → 50 MPa ;
  - vitres de portes : +0,3 MPa.

  Toutes gardent un coefficient de sécurité ≥ 3. Il reste à les renforcer localement : capotage de 2,5 mm et fixation de la baie avionique.
- **Patins.** La tenue en fatigue est stable (Goodman 1,39 → 1,36). C'est le cas de l'atterrissage qui les dimensionne, et non le vol.
- **Peau composite.** L'indice de Tsai-Hill reste supérieur à 1 aux jonctions entre coques, dans les deux modèles :
  - jonction capotage/poutre : 76 → 44 ;
  - ventre : 37 → 18.

  Le calcul en coques surestime ces jonctions en T, mais il faut un doubleur de stratifié local et un calcul de détail avant de conclure.
- **Masse.** Les +162 kg viennent surtout du mât et de ses paliers, de la boîte et des patins. Une optimisation d'épaisseur ciblée sur les pièces peu chargées (Re/σ > 5) est la suite logique.
- **Fréquences propres.** Elles n'ont pas été recalculées sur cette version, car le serveur a manqué de mémoire. L'ancienne version donnait un premier mode passant de 1,8 à 3,3 Hz avec le mât renforcé ([montage_rotor](../montage_rotor/README.md)).

---

## Conclusion et préconisations
- **Problème** : en vol, la chaîne mât → paliers → bâti → cadres est sous-dimensionnée. Le mât travaille à 521 MPa en flexion. Deux pièces cassent en fatigue (cadres : Goodman 0,93 ; réservoir posé sur la peau : 0,82).
- **Solution retenue (S3)** : mât Ø150 × 8 mm avec congé conique, palier supérieur remonté, barres de 8 mm, goussets et doubleurs aux pieds de barres, réservoir suspendu au plancher, cadre de jonction cabine/poutre. Elle a été choisie parmi 3 solutions calculées, car c'est la seule qui ne déplace pas la contrainte en statique.
- **Gains vérifiés en dynamique** :
  - mât −54 % (Re/σ 1,65 → 3,61) ;
  - cadres −30 % (Goodman 0,93 → 1,31) ;
  - réservoir −50 % ;
  - déplacement de la boîte ÷ 6,6, bout de queue ÷ 4.
- **À reprendre avant fabrication** :
  - renforcer le capotage et la baie avionique, qui montent légèrement en dynamique ;
  - poser un doubleur de stratifié aux jonctions de peau (Tsai-Hill > 1) ;
  - alléger les pièces peu chargées pour réduire les +162 kg ;
  - recalculer les fréquences propres et le cas d'atterrissage dur sur ce modèle ;
  - réaliser un essai de fatigue du montage du mât.

## Annexe – Reproduire dans COMSOL (interface graphique)
1. **Importer la géométrie maillée.**
   - Accueil › *Composant 3D*, puis Maillage › *Importer*.
   - Choisir `helico2_init.bdf` (Nastran), cocher *Créer des sélections*, puis *Construire tout*.
   - Une sélection « ID n » est créée par pièce. Les regrouper avec Définitions › *Sélection explicite* (voir `donnees/groups_init.json`).
2. **Créer les matériaux.**
   - Matériaux › *Matériau vide* pour l'acier, l'aluminium, le carbone équivalent et l'acrylique.
   - Matériaux › *Matériau multicouche* pour le pli UD.
   - Peau : *Lien vers stratifié*, avec 8 plis [0/45/−45/90]s de 0,19 mm.
3. **Régler la physique.**
   - Physique › *Coque*, puis un nœud *Épaisseur et décalage* par pièce.
   - Peau : *Matériau élastique linéaire multicouche*.
   - *Amortissement* : Rayleigh, α = 2,09 s⁻¹ et β = 1,06·10⁻⁴ s.
4. **Appliquer les charges.**
   - *Charge de gravité* pour l'inertie, avec les expressions du § 1.3.
   - *Charge surfacique* de type « Force totale » pour chaque masse rapportée.
   - *Charge surfacique* de type pression pour l'air.
   - *Contrainte fixe* sur le moyeu.
5. **Lancer les études.**
   - Étude 1 *Stationnaire* (équilibre en vol).
   - Étude 2 *Temporelle* : 0 à 0,0732 s, pas de 0,0366/12 s, méthode α-généralisée, valeurs initiales prises dans l'étude 1. Solveur direct PARDISO, hors cœur coché.
6. **Exploiter les résultats.**
   - Groupe 3D › *Surface* `shell.mises` avec *Déformation* ×3.
   - Jeu de données *Matériau multicouche* pour la peau.
   - Évaluation dérivée *Maximum surfacique* par sélection, sur « toutes » les étapes de temps, pour obtenir les courbes.

Fichiers :
- `scripts/` : géométrie gmsh, vérification de collision, rendus et animations ;
- `donnees/` : historiques de contrainte, tableaux statique et dynamique, groupes de pièces.
