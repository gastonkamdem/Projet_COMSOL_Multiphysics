# P03 : semelle de fer à repasser qui roussit le linge

## 1. Le problème
Un fer à repasser neuf **roussit le linge** par endroits, et sa **pointe reste trop froide** pour repasser les cols. La puissance de 2 000 W et la consigne du thermostat (200 °C, position coton) sont imposées par la certification : seule la semelle peut être modifiée.

> **Question technique** : pourquoi la semelle a-t-elle des points trop chauds et une pointe trop froide, comment se comporte-t-elle sur un vrai cycle d'utilisation, et comment uniformiser sa température ?

**Objectif** : toute la face de repassage entre 180 et 220 °C pendant le repassage. Au-delà de 230 °C, le coton roussit.

## 2. Données et hypothèses
| Nom | Description | Valeur |
|---|---|---|
| $P_0$ | Puissance nominale de la résistance (230 V) | 2 000 W |
| $T_{set}$ | Consigne du thermostat, lue par une pastille collée sur la semelle | 200 °C |
| $h_F$ | Échange face / linge humide pendant le repassage | 250 W/(m²·K) |
| $h_A$ | Convection naturelle dans l'air | 10 W/(m²·K) |
| $\varepsilon$ | Émissivité de l'aluminium oxydé | 0,3 |
| $T_\infty$ | Température ambiante | 20 °C |
| $k$, $c$ | Conductivité et capacité thermique de l'aluminium de fonderie | 150 W/(m·K), 900 J/(kg·K) |

Cycle d'utilisation simulé (30 min) :

| Phase | Temps | Ce qui se passe |
|---|---|---|
| 1. Préchauffe | 0 – 60 s | Fer posé sur son talon, dans l'air, 2 000 W jusqu'à la première coupure du thermostat |
| 2. Repassage | 60 – 660 s | Face sur le linge humide ; le thermostat coupe et remet le courant autour de 200 °C |
| 3. Refroidissement | 660 – 1 800 s | Fer débranché, posé dans l'air |

## 3. Modèle numérique et physique du problème
| Ce qui change entre le problème et la solution | Maillage et conditions aux limites |
|---|---|
| ![Ce qui change](results/P03_ce_qui_change.png) | ![Maillage](results/P03_maillage_conditions.png) |
| Tracé de la résistance, épaisseur de semelle, place du thermostat | Tétraèdres, environ 10 000 éléments |

| Où | Nœud COMSOL | Ce qu'il représente |
|---|---|---|
| Fil de la résistance | Courants électriques › **Terminal** (230 V) et **Masse** | Courant dans l'élément chauffant |
| Fil de la résistance | Transfert de chaleur › **Source de chaleur** = `fon*ec.Qh` | Chaleur Joule, coupée et remise par le thermostat |
| Face de repassage | **Flux de chaleur** convectif, h = `hF*irn+hA*(1-irn)` | Linge humide pendant le repassage, air sinon |
| Autres faces | **Flux de chaleur** convectif (h_A) + **Rayonnement de surface vers l'ambiant** | Pertes dans l'air |
| Pastille du thermostat | Variable `fth` = 1 sous 200 °C, 0 au-dessus | Le thermostat coupe le courant quand la pastille atteint la consigne |

Deux types de calcul se complètent :
- Le **régime établi** (stationnaire) cherche l'équilibre où la chaleur produite égale la chaleur évacuée. Il donne les températures de fonctionnement durable et le pire cas.
- Le **régime transitoire** (temporel) suit l'évolution seconde par seconde. Il montre l'inertie thermique : dépassement à la chauffe, oscillations du thermostat, chaleur résiduelle après débranchement.

## 4. Résultats du modèle initial
### 4.1 Régimes établis
![Régime établi en repassage](results/P03_regime_etabli_repassage.png)

En repassage, le thermostat lit le talon et laisse passer le courant 65 % du temps. **La moitié de la face dépasse 230 °C** (le linge roussit), pendant que **la pointe reste à 108 °C** : la résistance s'arrête trop loin d'elle.

![Régime établi, thermostat en panne](results/P03_regime_etabli_panne.png)

**Pire cas** : fer oublié branché avec un thermostat en panne. Sans coupure, 2 000 W s'accumulent jusqu'à ce que l'air et le rayonnement les évacuent. C'est l'**emballement thermique**. La semelle monterait au-delà de 1 000 °C, bien au-dessus de la fusion de l'aluminium (660 °C). Le calcul linéaire n'est plus valable à ces températures : il montre seulement que, **sans thermostat ni fusible thermique, la semelle fond et le fer peut prendre feu**.

### 4.2 Cycle d'utilisation (transitoire)
![Cycle du fer d'origine](results/P03_cycle_origine.gif)

*Face de repassage vue de dessous et températures au fil du temps, calculées par COMSOL. Les courbes prennent la couleur de l'échelle de la semelle, rappelée à droite du graphe (20 – 300 °C) : une courbe jaune correspond à une zone jaune de la face. Le nom de chaque courbe est écrit sur le graphe, relié à sa courbe par un trait fin. L'animation ralentit pendant le repassage et marque un arrêt sur le palier de température, à 360 s.*

- **Préchauffe** : la face monte à **309 °C** dès 40 s. Le thermostat, placé au talon, coupe trop tard : la chaleur déjà stockée dans la semelle continue de se propager. C'est le **dépassement** dû à l'inertie thermique.
- **Repassage** : le thermostat coupe et remet le courant, ce qui fait osciller la face entre 273 et 297 °C. La moitié de la face reste au-delà de 230 °C et la pointe plafonne à 108 °C : le transitoire rejoint exactement le régime établi.
- **Débranchement** : la pointe remonte jusqu'à 183 °C, parce que la chaleur stockée près de la résistance se redistribue dans la semelle. Le fer redescend sous 60 °C au bout de 12 min.

## 5. Vérification analytique
Variables : $A_f$ = 0,023 m² est l'aire de la face de repassage, $A_a$ = 0,030 m² celle des autres faces, $A = A_f + A_a$, $m$ la masse de la semelle et $\sigma$ la constante de Stefan-Boltzmann.

| Grandeur | Formule | Calcul à la main | COMSOL | Écart |
|---|---|---|---|---|
| Puissance moyenne en repassage (solution) | $P = h_F A_f (T_m - T_\infty) + h_A A_a (T_m - T_\infty) + \varepsilon\sigma A (T_m^4 - T_\infty^4)$ | 1 127 W | 1 143 W (établi), 1 112 W (transitoire) | 1 à 2 % |
| Température d'emballement (thermostat en panne) | $P_0 = \varepsilon\sigma A (T^4 - T_\infty^4) + h_A A (T - T_\infty)$ | 873 °C | 851 °C (face moyenne) | 3 % |
| Constante de temps du refroidissement, origine | $\tau = \dfrac{m\,c}{(h_A + 4\varepsilon\sigma T_m^3)\,A}$, m = 338 g | 429 s | 442 s | 3 % |
| Constante de temps du refroidissement, solution | même formule, m = 495 g | 620 s | 610 s | 2 % |

Le modèle conserve l'énergie en régime établi, retrouve la température d'équilibre du pire cas et reproduit l'inertie thermique du refroidissement.

Calculs reproductibles : [verification_cycle.py](verification/verification_cycle.py) (données COMSOL dans [results](results)).

## 6. Solutions comparées (mêmes conditions)
Chaque variante a été calculée dans COMSOL, à 2 000 W et avec le thermostat réglé à 200 °C.

| Variante | Face > 230 °C | Face entre 180 et 220 °C | Pointe (10 derniers mm) | Masse | Verdict |
|---|---|---|---|---|---|
| Dessin d'origine : semelle 4 mm, résistance courte, thermostat au talon | 51 % | 25 % | 108 °C | 338 g | **non conforme** |
| S1 : semelle 6 mm seule | 39 % | 32 % | 126 °C | 467 g | non conforme : lourde et roussit encore |
| S2 : nouvelle résistance + thermostat au centre, semelle 4 mm | 0 % | 60 % | 168 °C | 367 g | ne roussit plus, mais 40 % de la face hors plage |
| **S3 : les deux** | **0 %** | **79 %** | **176 °C** | **495 g** | **retenue** |

Le tracé de la résistance et la place du thermostat suppriment le roussissement (S2). La semelle plus épaisse étale ensuite la chaleur entre les branches et fait passer la face utile de 60 à 79 %.

## 7. Solution retenue, comparaison sur le cycle complet
La solution retenue est S3 (géométrie en section 3). Ses températures en régime établi sont à droite de la figure de la section 4.1 ; l'animation ci-dessous compare les deux semelles sur le cycle complet de 30 min, avec la même échelle de couleurs.

![Cycle, origine à gauche, solution à droite](results/P03_cycle_origine_solution.gif)

| Sur le cycle de 30 min (COMSOL) | Origine | Solution |
|---|---|---|
| Pic de la face pendant la préchauffe | 309 °C | 227 °C |
| Face au plus chaud pendant le repassage | 273 – 297 °C | 214 – 224 °C |
| Face moyenne pendant le repassage | 220 °C | 195 °C |
| Pointe pendant le repassage | 108 °C | 175 °C |
| Part de la face au-delà de 230 °C | 50 % | 0 % |
| Puissance moyenne consommée | 1 292 W | 1 112 W |
| Retour sous 60 °C après débranchement | 12 min | 15 min |

La semelle optimisée ne roussit plus à aucun moment du cycle, y compris pendant la préchauffe. Elle consomme 14 % de puissance en moins, car elle n'évacue plus de chaleur inutile par les zones surchauffées. Le prix à payer est une semelle plus lourde (+157 g) qui garde sa chaleur 3 min de plus après débranchement.

## 8. Préconisations
- **Semelle** : la résistance suit le contour jusqu'à la pointe, la semelle passe de 4 à 6 mm, le thermostat est déplacé au centre. Puissance et consigne inchangées.
- **Sécurité** : ajouter un **fusible thermique** en série avec la résistance, taré vers 260 °C. Le régime établi en panne de thermostat montre que la semelle fondrait sans lui.
- **Notice** : signaler que la pointe reste brûlante plusieurs minutes après débranchement (183 à 197 °C calculés).
- **Validation au banc** : caméra thermique, fer posé sur un linge humide, sur le même cycle de 30 min.

## 9. Conclusion
- **Cause** : le roussissement vient de la **conception**, et non de la puissance. La résistance s'arrête trop loin de la pointe et le thermostat lit la température du talon : il laisse la face monter à 309 °C en préchauffe et l'y maintenir autour de 285 °C pendant le repassage.
- **Solution** : avec la nouvelle semelle, **aucune zone ne dépasse 230 °C** sur tout le cycle, 79 % de la face reste dans la bonne plage et la pointe repasse à 175 °C.
- **Vérification** : le bilan d'énergie, la température d'emballement et la constante de temps du refroidissement sont retrouvés à la main à 3 % près.

## Annexe : refaire l'étude dans COMSOL, clic par clic
1. **Assistant de modèle** › 3D › **Chauffage par effet Joule** › Stationnaire ; unité de longueur mm.
2. **Définitions globales › Paramètres** et **Définitions › Variables** › *Charger depuis un fichier* : [parametres.txt](comsol/parametres.txt), [variables.txt](comsol/variables.txt).
3. **Géométrie** comme sur l'image : semelle extrudée (`tS`), bossage et fil de résistance extrudés dessus, pastille du thermostat.
4. **Matériaux** : aluminium sur tout, k = `kS` ; matériau conducteur « âme » sur le fil.
5. **Conditions aux limites** comme dans le tableau du § 3.
6. **Régime établi** : étude stationnaire, solveur en couplage fort ; calculer, lire la pastille, corriger `duty`, recalculer (3 fois suffisent). Pour la panne de thermostat : `duty` = 1 et `hFace` = `hA`.
7. **Cycle** :
   - dans *Multiphysique*, décocher **Chauffage électromagnétique** ;
   - mettre le *Terminal* à 230 V ;
   - ajouter dans *Transfert de chaleur* une **Source de chaleur** `fon*ec.Qh` sur le fil ;
   - régler la face sur `hF*irn+hA*(1-irn)`.
8. **Étude › Ajouter une étude › Temporel**, temps `range(0,10,1800)`. Dans *Solveur temporel*, mettre *Pas pris par le solveur* sur **Strict** et le pas maximal à **2 s**, sinon le solveur saute par-dessus les coupures du thermostat. Calculer.
9. **Résultats** :
   - *Groupe de graphiques 1D › Global* : `maxF(T)`, `Tpt`, `Tface`, `Ts` en °C ;
   - *Groupe 3D › Surface* : `T` en °C, plage 20 – 300 ;
   - *Exporter › Animation* pour la vidéo.
10. **Solution** : changer `tS`, `ye`, `xa`, `xt`, `x0`, `xs`, *Construire tout*, recalculer.
