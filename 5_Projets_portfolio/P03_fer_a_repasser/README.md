# P03 : semelle de fer à repasser, effet Joule et thermostat

> **Problème.** Un fer de 2 000 W (230 V) a une semelle en aluminium de 4 mm, une résistance en U qui s'arrête à 100 mm de la pointe et un thermostat près du talon. Thermostat réglé sur coton (200 °C), la face de repassage va de **108 °C** à la pointe à **285 °C** au droit de la résistance. La moitié de la semelle dépasse 230 °C, seuil où le coton roussit, et la pointe ne repasse pas.
>
> **Solution.** Même résistance de 2 000 W sous 230 V, même consigne, même tissu. On modifie seulement la structure : résistance allongée vers la pointe, thermostat au centre de la semelle, semelle de **6 mm** (+157 g). La face va de **159 à 219 °C**. **79 %** de la surface est entre 180 et 220 °C (25 % avant) et aucune zone ne dépasse 230 °C.

## La solution adoptée, avant les résultats

![Ce qui change](results/P03_ce_qui_change.png)

## Le résultat

![Problème et solution](results/P03_probleme_solution.png)

![Chauffe animée](results/P03_chauffe.gif)

---

## 1. Objet

Calculer le champ de température de la semelle d'un fer à repasser chauffée par **effet Joule**, avec son thermostat, puis modifier la conception pour obtenir une semelle uniforme sans changer la puissance ni la tension.

## 2. Données et hypothèses

| Grandeur | Notation | Valeur | Statut |
|---|---|---|---|
| Puissance nominale, tension | $P_0$, $U$ | 2 000 W, 230 V | plaque signalétique, imposée |
| Résistance électrique de l'élément | $R_n = U^2/P_0$ | 26,45 Ω | déduite |
| Semelle (aluminium de fonderie) | $k,\ \rho,\ c_p$ | 150 W/(m·K) ; 2 700 kg/m³ ; 900 J/(kg·K) | ordre de grandeur |
| Semelle | | 250 × 120 mm, pointe arrondie | hypothèse |
| Âme chauffante (fil NiCr dans MgO) | | section 4 × 3 mm, $k$ = 10 W/(m·K) | équivalent homogène |
| Consigne du thermostat (coton) | $T_{set}$ | 200 °C | réglage utilisateur |
| Échange face / tissu humide | $h_F$ | 250 W/(m²·K) | hypothèse (repassage avec vapeur) |
| Air ambiant, rayonnement | $h_A,\ \varepsilon$ | 10 W/(m²·K) ; 0,3 | convection naturelle ; aluminium oxydé |
| Seuil de roussissement du coton | | 230 °C | ordre de grandeur |

Hypothèses : le thermostat bilame coupe et remet le courant ; en régime établi, on le remplace par son **taux de marche** $d$ (part du temps où la résistance est alimentée). La puissance moyenne vaut $d\,P_0$ ; on choisit $d$ pour que la pastille du thermostat soit à 200 °C. Toutes les surfaces sauf la face de repassage échangent avec l'air.

Tous les fichiers sont fournis : [parametres.txt](comsol/parametres.txt) et [variables.txt](comsol/variables.txt).

## 3. Modèle

### 3.1 Effet Joule

Le courant $I$ qui traverse un conducteur de résistance $R$ y dissipe la puissance $P = R\,I^2 = U^2/R$ sous forme de chaleur. COMSOL résout le potentiel électrique $V$ dans l'âme, en déduit la densité de courant $\mathbf{J} = -\sigma \nabla V$, puis la chaleur produite par unité de volume $Q = \mathbf{J}\cdot\mathbf{E} = |\mathbf{J}|^2/\sigma$, qui sert de source à l'équation de la chaleur. La conductivité de l'âme est réglée pour que la résistance totale vaille 26,45 Ω, quelle que soit sa longueur :

$$
\sigma = \frac{L_w}{R_n\,A_c}
$$

où $L_w$ est la longueur développée de l'élément (282 mm, puis 382 mm) et $A_c$ = 12 mm² sa section.

![Maillage et conditions aux limites](results/P03_maillage_conditions.png)

### 3.2 Physique du problème et conditions aux limites

| Condition | Où | Pourquoi |
|---|---|---|
| ① Terminal 230 V × $\sqrt{d}$ ; masse 0 V | les deux bornes de l'âme | tension efficace moyenne du cycle du thermostat |
| ② $T_s$ = 200 °C | pastille du thermostat (moyenne) | réglage « coton » |
| ③ Flux convectif $h_F$ = 250 W/m²K vers 20 °C | face de repassage | le tissu humide évacue la chaleur |
| ④ Flux convectif $h_A$ = 10 W/m²K + rayonnement ε = 0,3 | toutes les autres faces | air ambiant |
| Chauffe (étude 2) | face de repassage : $h_F$ = 10 W/m²K ; $d$ = 1 | fer posé sur son talon, pleine puissance |

### 3.3 Reproduire le modèle dans COMSOL, clic par clic

1. **Nouveau modèle** : Assistant de modèle › 3D › Chaleur › Interactions électromagnétiques › **Chauffage par effet Joule** › Stationnaire › Terminer. Géométrie 1 › Unité : **mm**.
2. **Paramètres** › **Charger depuis un fichier** › `parametres.txt`. Définitions › **Variables** › Charger depuis un fichier › `variables.txt` (après l'étape 4).
3. **Géométrie** :
   - Semelle : **Plan de travail** xy › **Polygone** (0 ; −60), (150 ; −60), (250 ; 0), (150 ; 60), (0 ; 60) › **Congé** 15 mm aux 4 coins arrière et latéraux, 8 mm à la pointe ; **Extrusion** `tS`.
   - Bossage : **Plan de travail** xy en z = `tS` › Rectangles « branches » de (`x0` ; `-ye-hwB`) de taille `xa-x0` × `2*hwB` (et symétrique) › Rectangles « brins convergents » centrés en (`(xa+xt)/2` ; ∓`ye/2`), taille `Lc` × `2*hwB`, rotation ±`phi` › Cercles de rayon `hwB` aux 3 sommets › **Union** sans frontières intérieures ; **Extrusion** `hB`.
   - Âme : même construction avec `hwC`, plan de travail en z = `tS+2[mm]`, extrusion `hC`. Cochez « Sélection résultante ».
   - Thermostat : **Cylindre** r = 6 mm, h = 3 mm, position (`xs` ; 0 ; `tS`), sélection résultante.
   - Construire tout (Constituer une union).
4. **Définitions** :
   - **Moyenne** `aveTh` sur la pastille du thermostat ; **Intégration** `intCore` sur l'âme.
   - **Boîtes** : face z = 0 ; borne 1 (x = `x0`, y < 0) ; borne 2 (x = `x0`, y > 0).
5. **Matériaux** : vierge « Aluminium » sur tout (k = `kS`, ρ, Cp, σ = 2e7 S/m, εr = 1) ; vierge « Âme » sur l'âme (k = 10, ρ = 5 000, Cp = 600, **σ = `Lw/(Rn*Ac)`**, εr = 1).
6. **Physique** :

   | Nœud | Sélection | Réglage |
   |---|---|---|
   | Courants électriques | âme seule | — |
   | › **Terminal** | borne 1 | Type : Tension ; `230[V]*sqrt(duty)` |
   | › **Masse** | borne 2 | — |
   | Transfert de chaleur dans les solides › Valeurs initiales | tout | `Tamb` |
   | › **Flux de chaleur** | face z = 0 | Flux convectif, h = `hFace`, T ext = `Tamb` |
   | › **Flux de chaleur** | autres faces | Flux convectif, h = `hA`, T ext = `Tamb` |
   | › **Rayonnement de surface vers l'ambiant** | toutes les faces extérieures | ε = `epsS` |
   | Multiphysique › Chauffage électromagnétique | âme | (créé par l'assistant) |

7. **Maillage** : Physique, taille **Fin** (10 100 tétraèdres).
8. **Étude 1** (Stationnaire) : Solveur › Solveur stationnaire 1 › clic droit › **Couplage fort** (désactiver Ségrégé). Calculer, lire `Ts` (Résultats › Évaluation globale), corriger `duty` ← `duty × 180/(Ts − 20)`, recalculer ; 3 calculs suffisent (`duty` = 0,651 pour le problème).
9. **Étude 2** (Temporel, `range(0,2,240)` s) : avant de calculer, `duty` = 1 et `hFace` = 10 ; remettre ensuite les valeurs.
10. **Résultats** : Surface `T` (°C, 100 à 300 °C, RainbowLight) sur la face z = 0, vue de dessous ; Évaluation globale `Ts`, `ec.V0_1*ec.I0_1`.
11. **Solution** : `tS` = 6 mm, `ye` = 40, `xa` = 130, `xt` = 195, `x0` = 15, `xs` = 140 mm › Construire tout › étapes 8 et 9 (`duty` = 0,566).

## 4. Résultats commentés

**Ailette** : une plaque chauffée par un bord et refroidie par ses faces transmet de moins en moins de chaleur en s'éloignant de la source. Sa température décroît sur une longueur caractéristique d'autant plus grande que la plaque est épaisse et conductrice.

| Grandeur (régime de repassage, thermostat à 200 °C) | Problème | Solution |
|---|---|---|
| Face : maxi | **285 °C** | **219 °C** |
| Face : mini | 108 °C (pointe) | 159 °C (talon) |
| Face : moyenne | 221 °C | 195 °C |
| Surface entre 180 et 220 °C | 25 % | **79 %** |
| Surface au-dessus de 230 °C (roussissement) | **51 %** | **0 %** |
| Taux de marche du thermostat | 0,651 | 0,566 |
| Puissance moyenne consommée | 1 312 W | 1 143 W |
| Chauffe : 1re coupure du thermostat | 36 s | 42 s |
| Chauffe : face maxi à la coupure | 323 °C | 229 °C |
| Masse semelle + élément | 338 g | 495 g |

![Chauffe](results/P03_chauffe.png)

![Bilan](results/P03_bilan.png)

- **Problème** : toute la chaleur sort par une bande de 12 mm au droit de la résistance, et 4 mm d'aluminium ne l'étalent pas assez. Le thermostat, placé au talon, loin de la résistance, la laisse chauffer jusqu'à ce que le talon atteigne 200 °C. La face dépasse alors 280 °C sous la résistance.
- **Solution** : la résistance couvre la pointe ; la semelle de 6 mm étale la chaleur sur une plus grande distance ; le thermostat, au centre, mesure une température proche de la moyenne de la face. Le fer consomme 13 % de moins, car il ne surchauffe plus de zones inutiles.
- **Compromis** : la semelle plus épaisse ajoute 157 g et retarde la première coupure de 6 s. Mais, à cette coupure, la face n'a plus de point chaud (229 °C contre 323 °C).

## 5. Justification analytique

**Bilan d'énergie** (régime établi) : la puissance électrique sort par le tissu, par l'air et par rayonnement.

$$
P = \underbrace{\int_{face} h_F (T - T_{amb})\,dA}_{\text{tissu}} + \underbrace{\int_{autres} h_A (T - T_{amb})\,dA}_{\text{air}} + \underbrace{\int \varepsilon\,\sigma_{SB} (T^4 - T_{amb}^4)\,dA}_{\text{rayonnement}}
$$

avec $\sigma_{SB}$ la constante de Stefan-Boltzmann. Problème : 1 193 + 65 + 54 = **1 312 W** pour 1 312 W électriques. Solution : 1 040 + 61 + 42 = **1 143 W** pour 1 143 W. Le bilan est fermé à moins de 1 W.

**Température moyenne de la face** (loi de Newton) : $\bar T = T_{amb} + \dfrac{Q_{tissu}}{h_F\,A}$ = 20 + 1 193 / (250 × 0,02376) = **220,8 °C** ; COMSOL : 220,9 °C.

**Longueur d'ailette** : on définit $m = \sqrt{h_F / (k\,t_S)}$ (m⁻¹). Une plaque de longueur $L$ au-delà de la résistance garde à son extrémité la fraction $\theta_L/\theta_0 = 1/\cosh(mL)$ de l'excès de température de la zone chauffée.

| | $t_S$ | $m$ | $L$ (résistance → pointe) | $1/\cosh(mL)$ | COMSOL $\dfrac{T_{pointe}-T_{amb}}{T_{max}-T_{amb}}$ |
|---|---|---|---|---|---|
| Problème | 4 mm | 20,4 m⁻¹ | 98 mm | 0,27 | 0,33 |
| Solution | 6 mm | 16,7 m⁻¹ | 53 mm | 0,70 | 0,77 |

Le modèle 1D sous-estime un peu (la pointe se rétrécit et reçoit de la chaleur des deux côtés), mais il donne la tendance : on gagne à la fois en rapprochant la résistance de la pointe (L) et en épaississant la semelle (m).

## 6. Vérification problème / solution, toutes choses égales par ailleurs

Même puissance nominale (2 000 W sous 230 V : résistance de 26,45 Ω dans les deux cas), même consigne (200 °C), même tissu ($h_F$), même air, même alliage, même contour de semelle, même maillage. Changent seulement : l'épaisseur de la semelle (4 → 6 mm), le tracé de la résistance (pointe à 152 → 197 mm) et la place du thermostat (30 → 140 mm).

## 7. Préconisations

1. **Faire suivre le contour de la semelle à la résistance**, à 15-20 mm du bord, jusque dans la pointe : c'est elle qui repasse les cols et les plis.
2. **Épaisseur de semelle ≥ 6 mm** en aluminium (ou insert diffuseur en cuivre) pour étaler la chaleur entre les branches.
3. **Thermostat au centre de la semelle**, entre les branches : il doit lire la température de la face, pas celle du talon ni celle de la résistance.
4. Vérifier au banc par **thermographie infrarouge** de la face, fer posé sur un tissu humide.

## 8. Conclusion

Avec la même résistance de 2 000 W et le même réglage, la conception d'origine brûle la moitié du tissu (285 °C) et ne repasse pas avec la pointe (108 °C). En allongeant la résistance vers la pointe, en plaçant le thermostat au centre et en passant la semelle à 6 mm, la face reste entre 159 et 219 °C, sans aucune zone de roussissement, pour 157 g de plus. Le modèle est vérifié par le bilan d'énergie (écart < 0,1 %) et par l'analyse en ailette.

---

Fichiers : modèles `P03_probleme.mph` et `P03_solution.mph` (non versionnés) ; figures produites par [scripts/P03_figures.py](scripts/P03_figures.py) à partir des images exportées de COMSOL.
