# P01 : cadre de vélo en aluminium qui fissure au nœud de selle

## Le contexte

Un fabricant de vélos de ville reçoit des cadres en garantie : **tous fissurent au même endroit**, là où les haubans arrière rejoignent le tube de selle. Le bureau d'études doit expliquer la casse et corriger le cadre **sans l'alourdir ni changer les tubes**, déjà achetés en série.

## La problématique

> **Pourquoi un cadre bien dimensionné casse-t-il quand même, et quelle modification minimale le rend sûr ?**

## Pourquoi ce projet est intéressant

- Il montre qu'une pièce casse souvent à cause d'un **détail de raccord** (ici une soudure presque tangente), pas d'une section trop faible.
- La démarche (calcul du cadre complet, repérage de la zone critique, correction locale, contre-calcul) est celle de tout bureau d'études en structure soudée : châssis, potences, garde-corps, cadres de machines.

## Ce qui a été modifié

![Ce qui change](results/P01_ce_qui_change.png)

Seul le nœud de selle change : les haubans sont recentrés et un manchon de renfort de 60 g est ajouté.

## Le résultat

![Problème et solution](results/P01_probleme_solution.png)

| | Problème | Solution |
|---|---|---|
| Nœud de selle | dépasse la limite de l'aluminium (sécurité 0,39) | sous la limite (sécurité 1,21) |

## 1. Le modèle en un coup d'œil

![Conditions aux limites](results/P01_conditions_limites.png)

| Ce qu'on représente | Comment, dans COMSOL |
|---|---|
| Le cadre soudé | tubes creux en volume 3D, réunis par Union / Différence |
| L'axe de la roue arrière | Encastrement des pattes arrière |
| La roue avant | Déplacement imposé (vertical et latéral) en bas du tube de direction |
| Le cycliste | Charges sur la selle, le guidon et le pédalier |

![Déformée et maillage](results/P01_deformee_maillage.png)

Paramètres à charger : [parametres.txt](comsol/parametres.txt).

## 2. Refaire l'étude dans COMSOL, clic par clic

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


## 3. Vérifier son résultat

Contrôler que la somme des réactions aux appuis égale la somme des efforts appliqués (Valeurs dérivées › Intégration sur surface de `solid.RFz`). La réaction à l'avant calculée à la main par l'équilibre des moments donne 1 269 N ; COMSOL 1 221 N : l'écart de 4 % vient de l'encastrement arrière.

## 4. À retenir pour le bureau d'études

1. Jamais de raccord **tangent** : les haubans doivent pénétrer le tube de selle d'au moins un tiers de leur diamètre.
2. Un **renfort local** (manchon, gousset) au nœud le plus chargé coûte quelques dizaines de grammes.
3. La soudure fait perdre au 6061-T6 plus de la moitié de sa résistance : prévoir un traitement thermique après soudage ou en tenir compte.
4. Valider par l'**essai de fatigue** normalisé ISO 4210-6, puis contrôle par ressuage du nœud de selle.

---

Modèles `P01_probleme.mph` et `P01_solution.mph` (non versionnés) ; figures : [scripts/P01_figures.py](scripts/P01_figures.py).
