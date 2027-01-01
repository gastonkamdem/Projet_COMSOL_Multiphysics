# 4. Mécanique des fluides numérique (CFD)

## Ce qu'est la CFD

**CFD** : *Computational Fluid Dynamics*, en français **mécanique des fluides numérique (MFN)**. C'est la résolution sur ordinateur des équations qui gouvernent un fluide en mouvement (liquide ou gaz) :

```math
\rho\left(\frac{\partial \mathbf{u}}{\partial t} + (\mathbf{u}\cdot\nabla)\,\mathbf{u}\right) = -\nabla p + \nabla\cdot\left[\mu\left(\nabla\mathbf{u} + \nabla\mathbf{u}^{T}\right)\right] + \mathbf{f}
\qquad
\nabla\cdot\mathbf{u} = 0
```

| Symbole | Description | Unité |
|---|---|---|
| $`\mathbf{u}`$ | vitesse du fluide en chaque point | m/s |
| $`p`$ | pression | Pa |
| $`\rho`$, $`\mu`$ | masse volumique, viscosité dynamique | kg/m³, Pa·s |
| $`\mathbf{f}`$ | forces de volume (pesanteur, poussée thermique) | N/m³ |

La première équation (Navier-Stokes) est le principe fondamental de la dynamique appliqué à une particule de fluide ; la seconde exprime la conservation de la masse d'un liquide incompressible. Le volume de fluide est maillé comme une pièce en calcul de structure, et le logiciel calcule en chaque nœud la **vitesse**, la **pression** et, si besoin, la **température**.

**Stationnaire ou instationnaire.** Une étude *stationnaire* donne l'écoulement établi : en chaque point, vitesse et pression ne varient plus dans le temps (débit constant). Le résultat est une carte figée, comme une carte de contraintes en statique, même si le fluide bouge. Le mouvement se voit en post-traitement, en lâchant des particules dans ce champ de vitesse (*Tracé de particules*). Une étude *temporelle* suit l'évolution dans le temps (démarrage d'une pompe, coup de bélier, tourbillons qui fluctuent) ; elle coûte 50 à 100 fois plus de calcul.

**Turbulence.** Au-delà d'un nombre de Reynolds $`Re = \rho\,U\,D/\mu`$ d'environ 2 300 dans un tube, l'écoulement devient turbulent : des tourbillons de toutes tailles dissipent l'énergie. On ne les calcule pas un par un ; un modèle de turbulence (k-ε, k-ω, SST) représente leur effet moyen.

## Pourquoi c'est utile en industrie

* **Voir l'invisible** : décollements, recirculations, jets, zones mortes, points chauds, qu'aucun capteur ne montre à l'intérieur d'une conduite ou d'une machine.
* **Chiffrer avant de fabriquer** : perte de charge, puissance de pompage, échauffement, efforts du fluide sur les parois, sans prototype ni banc d'essai.
* **Comparer des solutions dans les mêmes conditions** : diamètre, rayon de coude, forme d'une entrée, position d'une ailette, en changeant un seul paramètre à la fois.
* **Relier fluide et structure** : les pressions et températures calculées deviennent les chargements d'un calcul de résistance ou de fatigue.

| Secteur | Exemples d'applications |
|---|---|
| Hydraulique, oléohydraulique | pertes de charge, échauffement de l'huile, cavitation des pompes |
| Énergie (nucléaire, thermique, hydraulique) | mélange eau chaude / eau froide et fatigue thermique, refroidissement, turbines |
| Procédés (agroalimentaire, chimie, pharmacie) | pompage de pâtes et fluides non newtoniens, mélangeurs, temps de séjour |
| Électronique, électrotechnique | refroidissement d'armoires, de variateurs, de cartes |
| Bâtiment, ventilation (CVC) | débit et bruit des gaines, confort thermique |
| Automobile, aéronautique | aérodynamique, refroidissement des freins et des moteurs |

**Validation.** Un calcul CFD n'est crédible que vérifié : ici, chaque étude compare le résultat à une corrélation reconnue (Blasius, Darcy-Weisbach, coefficients de perte singulière, nombres de Nusselt).

## Projets de la campagne CFD

| Étude | Problème industriel | Phénomène | État |
|---|---|---|---|
| [E12 : circuit hydraulique](E12_circuit_hydraulique) | Un circuit hydraulique chauffe et perd de la pression | Écoulement turbulent, décollement dans un coude vif, pertes de charge | fait |
| [P06 : yacht de 25 m](P06_yacht_25m) | Le pied des montants du hard-top fissure en navigation | CFD de carène, similitude de Froude, mouvements du bateau, contraintes dans la structure en houle | fait |
| [E08 : variateur](E08_variateur) | Un variateur se met en défaut dès qu'il fait chaud | Convection forcée : l'air du ventilateur contourne les ailettes | fait |
| [E38 : té de mélange](E38_te_melange) | Une tuyauterie fissure là où l'eau chaude rencontre l'eau froide | Mélange turbulent (k-ε), eau froide plaquée contre la paroi, fatigue thermique | fait |
| [E23 : pompe](E23_pompe) | Une pompe fait un bruit de graviers | Cavitation : NPSH disponible trop faible à l'aspiration (k-ε, pression absolue) | fait |
| [E37 : pompage de pâte](E37_pompage_pate) | Une pompe trop faible pour une pâte | Fluide à seuil (Herschel-Bulkley) : perte de charge et diamètre de ligne | fait |
