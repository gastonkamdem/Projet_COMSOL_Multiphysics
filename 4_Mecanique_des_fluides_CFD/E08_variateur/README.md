# E08 : variateur qui se met en défaut quand il fait chaud

## 1. Le problème
Un variateur de vitesse de 80 W de pertes est refroidi par un radiateur à ailettes et un petit ventilateur (15 m³/h). En été, dans une armoire à 40 °C, il se met en **défaut de surchauffe**. Le ventilateur tourne pourtant, et le radiateur est propre.

La cause suspectée est le **capot** du conduit d'air : il laisse 25 mm libres entre le bout des ailettes et la paroi. L'air prend le chemin le plus facile, ce couloir vide, au lieu de passer entre les ailettes.

> **Question technique** : quelle part de l'air du ventilateur lèche vraiment les ailettes, et de combien baisse la température de l'IGBT si l'on ferme ce passage, avec le même ventilateur et la même puissance ?

## 2. Données et hypothèses
| Nom | Description | Valeur |
|---|---|---|
| $P$ | Pertes du module IGBT | 80 W |
| $T_a$ | Air entrant (armoire en été) | 40 °C |
| $Q_v$ | Débit du ventilateur (identique dans les deux cas) | 15 m³/h |
| Radiateur | Semelle 120 × 180 × 8 mm, 8 ailettes de 3 × 40 × 180 mm | aluminium, $k$ = 200 W/(m·K) |
| Module IGBT | Bloc 60 × 60 × 3 mm contre la semelle | cuivre, $k$ = 400 W/(m·K) |
| Conduit | 130 mm de large, 260 mm de haut, capot à `gap` du bout des ailettes | problème : 25 mm ; solution : 1 mm |
| Air | $\rho$ = 1,13 kg/m³, $\mu$ = 1,9·10⁻⁵ Pa·s, $k$ = 0,027 W/(m·K), $c_p$ = 1 006 J/(kg·K) | propriétés constantes à 40 °C |
| Écoulement | Laminaire ($Re \approx 600$ entre ailettes), stationnaire | — |

## 3. Modèle éléments finis
![Conditions aux limites](results/E08_conditions_limites.png)

| Où | Nœud COMSOL | Ce qu'il représente |
|---|---|---|
| Face du bas (bleu) | **Écoulement laminaire › Entrée**, vitesse `Uin` ; **Transfert de chaleur › Température** `Ta` | Air soufflé par le ventilateur à 40 °C |
| Face du haut (rouge) | **Sortie**, pression 0 ; **Flux sortant convectif** | L'air chaud quitte le conduit |
| Module IGBT (magenta) | **Source de chaleur**, puissance totale `Pigbt` | Les 80 W de pertes électriques |
| Parois du conduit et capot | Paroi sans glissement, isolation thermique | Tôle du capot, toute la chaleur part dans l'air |
| Radiateur | **Solide** couplé à l'air par **Écoulement non isotherme** | La chaleur traverse l'aluminium puis passe à l'air |

![Maillage](results/E08_maillage.png)

Maillage tétraédrique de 228 000 éléments pour le problème (250 000 pour la solution), tracé ici sur les faces du radiateur. La méthode de résolution est décrite dans l'annexe : l'écoulement est calculé d'abord, puis la chaleur.

## 4. Résultats du problème, puis comparaison avec la solution
La solution ne change qu'une pièce : le capot, rapproché à **1 mm** du bout des ailettes. Le ventilateur, le débit, le radiateur et la puissance restent les mêmes.

![Problème et solution en 3D](results/E08_probleme_solution_3D.png)

*Radiateur coloré par sa température (70 – 120 °C, barre de gauche de chaque vue) ; lignes de courant de l'air colorées par leur vitesse (0 – 1,2 m/s, barre de droite). Calcul COMSOL.*

![Coupe horizontale, problème et solution](animations/E08_coupe_probleme_solution.gif)

*Coupe horizontale qui monte du bas au haut du conduit. L'air est coloré par sa vitesse ; le radiateur par sa température. Les valeurs sont calculées par COMSOL ; seul le déplacement de la coupe est une animation (effet cinématique). L'animation ralentit sur la hauteur des ailettes et marque une pause au milieu.*

**Lecture** :
- **Problème** : dans la coupe de gauche, l'air le plus rapide (zone claire, environ 0,8 m/s) file dans le couloir vide entre le bout des ailettes et le capot. Entre les ailettes, il ralentit (environ 0,6 m/s et moins près des parois). COMSOL donne **48 % du débit entre les ailettes**. Le radiateur reste autour de 110 – 118 °C.
- **Solution** : le couloir a disparu, **96 % du débit** passe entre les ailettes, à environ 1 m/s. Le radiateur descend à 90 – 100 °C.

| Grandeur (calcul COMSOL) | Problème (capot à 25 mm) | Solution (capot à 1 mm) |
|---|---|---|
| Part du débit entre les ailettes | 48 % | **96 %** |
| Température maximale de l'IGBT | 118,6 °C | **99,6 °C** (−19 °C) |
| Résistance thermique $R_{th} = (T_{max}-T_a)/P$ | 0,98 K/W | **0,75 K/W** (−24 %) |
| Température moyenne de l'air en sortie | 60,9 °C | 60,9 °C |

L'air sort à la même température dans les deux cas : le ventilateur évacue toujours les mêmes 80 W. Ce qui change, c'est l'écart entre l'IGBT et l'air : l'air qui contournait les ailettes ne servait à rien.

## 5. Vérification analytique
Variables : $\dot m = \rho Q$ est le débit massique d'air ; $D_h = 2sL/(s+L)$ est le diamètre hydraulique d'un canal entre deux ailettes, avec $s$ = 13,5 mm l'écart entre ailettes et $L$ = 40 mm leur profondeur.

| Grandeur | Formule | Analytique | COMSOL |
|---|---|---|---|
| Échauffement de l'air | $\Delta T = \dfrac{P}{\rho\, Q\, c_p}$ | 17,3 K (sortie à 57,3 °C) | 20,9 K (sortie à 60,9 °C) |
| Nombre de Reynolds entre ailettes | $Re = \dfrac{\rho\, U D_h}{\mu}$ | ≈ 600 : laminaire | modèle laminaire |
| Longueur d'établissement | $L_e = 0{,}05\, Re\, D_h$ | ≈ 600 mm > 180 mm d'ailette | profil encore en développement |
| Part du débit entre les ailettes (problème) | au prorata des sections / Poiseuille établi | entre 23 % et 57 % | 48 % |

- **Bilan d'énergie** : COMSOL trouve un air de sortie 3,6 K plus chaud que le bilan. Cet écart vient du maillage grossier du volume d'air (228 000 éléments). Il est le même dans les deux modèles et ne change pas la comparaison.
- **Partage du débit** : l'écoulement n'a pas le temps de s'établir sur 180 mm. La part réelle se situe donc entre le partage au prorata des sections (57 %) et l'écoulement établi (23 %) : les 48 % de COMSOL sont cohérents.

Calcul reproductible : [verification_analytique.py](verification/verification_analytique.py)

## 6. Préconisations
- **Fabrication** : refermer le capot sur le bout des ailettes (jeu de 1 à 2 mm), ou ajouter une tôle-déflecteur qui bouche le couloir. C'est une pièce de tôlerie, sans changer le ventilateur ni le radiateur.
- **Contrôle** : vérifier sur site qu'aucun câble ou joint ne remet un passage libre le long des ailettes. Quelques millimètres suffisent à détourner une grande partie de l'air.
- **Suite de l'étude** : utiliser la courbe débit-pression réelle du ventilateur, car un conduit plus fermé freine un peu plus l'air ; affiner le maillage de l'air pour réduire l'écart du bilan d'énergie ; ajouter la convection naturelle de l'armoire autour du variateur.

## 7. Conclusion
- **Cause** : avec un capot à 25 mm, plus de la moitié de l'air du ventilateur contourne les ailettes. L'IGBT monte à 118,6 °C dans une armoire à 40 °C, ce qui explique le défaut en été.
- **Solution** : un capot à 1 mm des ailettes fait passer 96 % de l'air entre elles. L'IGBT gagne 19 °C (99,6 °C) avec le même ventilateur et la même puissance.
- **Vérification** : le régime laminaire, la part du débit et l'échauffement de l'air sont cohérents avec les calculs à la main, à 3,6 K près pour l'air de sortie à cause du maillage.

## Annexe : refaire l'étude dans COMSOL, clic par clic
1. **Assistant de modèle** › 3D › Transfert de chaleur › Flux conjugué › **Écoulement laminaire** (crée *Transfert de chaleur*, *Écoulement laminaire* et le couplage *Écoulement non isotherme*) › Stationnaire. Unité de longueur : mm.
2. **Définitions globales › Paramètres** › *Charger depuis un fichier* : [parametres.txt](comsol/parametres.txt).
3. **Géométrie** (des **Blocs**, avec *Résultant de la sélection* coché pour chacun) :
   - conduit : 130 × (48 + `gap`) × 260 mm ;
   - semelle : position (5, 0, 40), taille 120 × 8 × 180 ;
   - IGBT : position (35, 0, 100), taille 60 × 3 × 60 ;
   - 8 ailettes : position (5,75 + 16,5·i, 8, 40), taille 3 × 40 × 180, pour i = 0 à 7.
4. **Définitions › Sélections** :
   - *Union* « radiateur » : semelle + ailettes ;
   - *Différence* « air » : conduit moins radiateur ;
   - *Boîte* « entrée » (faces à z = 0) et « sortie » (faces à z = 260).
5. **Matériaux** › *Matériau vierge* :
   - Air sur « air », avec les valeurs du tableau de la section 2 ;
   - Aluminium sur « radiateur » ;
   - Cuivre sur l'IGBT.
6. **Écoulement laminaire** (sélection « air ») :
   - **Entrée** sur « entrée », vitesse normale `Uin` ;
   - **Sortie** sur « sortie », pression 0.
7. **Transfert de chaleur** :
   - **Fluide** sur « air » ;
   - **Température** `Ta` sur « entrée » ;
   - **Flux sortant convectif** sur « sortie » ;
   - **Source de chaleur** sur l'IGBT, type *Puissance totale*, `Pigbt`.
8. **Maillage** : *Contrôlé par la physique*, taille *Plus grossier* (environ 230 000 éléments).
9. **Étude** : l'air ayant des propriétés constantes, l'écoulement ne dépend pas de la température. On résout donc en deux temps, ce qui est beaucoup plus rapide :
   - étape 1 **Stationnaire**, avec *Transfert de chaleur* décoché dans *Physique et variables* : écoulement seul ;
   - clic droit › ajouter une étape 2 **Stationnaire**, avec *Écoulement laminaire* décoché : chaleur seule, avec la vitesse de l'étape 1.
   - **Calculer** (environ 4 min par modèle).
10. **Résultats** :
    - *Maximum volumique* de `T` sur l'IGBT ;
    - *Intégration surfacique* de `w` sur la sortie pour le débit, et de `w*T` pour la température moyenne de l'air ;
    - part du débit entre les ailettes : *Évaluation globale* de `intD(w*(y<48[mm])*(z>40[mm])*(z<220[mm]))/0.18[m]/Qv`, avec `intD` une intégration sur « air » ;
    - tracés : *Surface* de `T` sur les faces du radiateur, *Lignes de courant* colorées par `spf.U`, *Coupe* horizontale de `spf.U`.
11. **Solution** : mettre `gap` = 1 mm, *Construire tout*, recalculer.

Modèles COMSOL (80 et 93 Mo) : conservés sur le poste de travail, trop lourds pour ce dépôt. Toutes les images et l'animation sont des exports COMSOL ; seuls les titres et les étiquettes ont été ajoutés.
