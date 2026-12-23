# E04 : une motopompe fait vibrer tout son châssis

## Le contexte

Sur un site industriel, une motopompe neuve (moteur 30 kW + pompe centrifuge) posée sur un châssis mécanosoudé **fait vibrer toute l'installation** : le châssis « chante » et les roulements du moteur s'usent en quelques mois. La vitesse de rotation (1 620 tr/min) est imposée par le point de fonctionnement de la pompe : **on ne peut pas la changer**.

## La problématique

> **Pourquoi ce châssis vibre-t-il autant, et comment le corriger sans toucher à la machine ni à sa vitesse ?**

## Pourquoi ce projet est intéressant

- C'est le cas d'école de la **résonance** : une structure qui vibre à sa propre fréquence sous une petite force tournante (balourd).
- La démarche **modes propres → réponse en fréquence → modification de la structure** sert pour tous les bâtis de machines tournantes : pompes, ventilateurs, compresseurs, machines-outils.
- On montre aussi qu'**ajouter de la matière au bon endroit** vaut mieux que remplir le châssis.

## Ce qui a été modifié

![Ce qui change](results/E04_ce_qui_change.png)

Seules les pièces vertes sont ajoutées : 4 traverses sous les pattes et un raidisseur central. Tout le reste est identique.

## Le résultat

![Problème et solution](results/E04_probleme_solution.png)
![Animation](results/E04_vibration.gif)

| | Problème | Solution |
|---|---|---|
| 1er mode propre | à la vitesse de service : résonance | 4,6 fois au-dessus |
| Vibration (ISO 10816-3) | zone D : dommages | zone A : neuf |

![Modes propres](results/E04_modes.png)

![Réponse en fréquence](results/E04_reponse.png)

*Le pic du problème tombe exactement sur la vitesse de service ; celui de la solution est repoussé loin au-dessus.*

### Et si le châssis était une plaque pleine ?

![Variantes](results/E04_variantes.png)

La plaque pleine vibre encore moins, mais pèse six fois plus que le treillis pour un gain que personne ne mesurera. Ce qui compte n'est pas la quantité de matière mais **où** on la met. Changer de matériau ne résout rien : la résonance se déplace sous la vitesse de service, et la machine la traverse à chaque démarrage.

## 1. Le modèle en un coup d'œil

![Conditions aux limites](results/E04_conditions_limites.png)
![Structure](results/E04_structure.png)
![Maillage](results/E04_maillage.png)

| Condition | Où | Pourquoi |
|---|---|---|
| ① Masse du moteur, 210 kg | emprise du moteur (magenta) | le moteur pèse sur la tôle |
| ② Masse de la pompe pleine, 160 kg | emprise de la pompe (jaune) | idem |
| ③ Encastrement | 4 pattes d'ancrage (rouge) | tiges de scellement dans le massif béton |
| ④ Balourd tournant | emprise du moteur | une force de 48 N qui tourne une fois par tour d'arbre |
| ⑤ Amortissement de l'acier soudé | tout le châssis | facteur de perte 0,02 |

## 2. Refaire l'étude dans COMSOL, clic par clic

Le fichier à charger est [comsol/parametres.txt](comsol/parametres.txt). Les noms de menus sont ceux de COMSOL 6.x en français.

**Étape 1 : nouveau modèle**
Fichier › Nouveau › **Assistant de modèle** › **3D** › Mécanique des structures › **Coque (shell)** › Ajouter › Étude › **Fréquence propre** › Terminer.

**Étape 2 : paramètres**
Définitions globales › **Paramètres 1** › **Charger depuis un fichier** › `parametres.txt`.

**Étape 3 : géométrie** (ruban **Géométrie**, chaque tôle est un **Plan de travail** contenant un **Rectangle**)

| Tôle | Plan de travail | Rectangle |
|---|---|---|
| Tôle de dessus | xy, z = `H` | `Lx` × `Ly`, centré ; ajouter dans le même plan deux rectangles pour les emprises : moteur `aM` × `bM` centré en (`xM`, 0), pompe `aP` × `bP` centré en (`xP`, 0) |
| Âmes des longerons (× 2) | zx, y = ± `Ly/2` | `H` × `Lx` |
| Semelles (× 2) | xy, z = 0 | `Lx` × `bf` ; ajouter à chaque bout un rectangle `la` × `bf` : ce sont les pattes d'ancrage |
| Traverses d'extrémité (× 2) | yz, x = ± `Lx/2` | `Ly` × `H` |
| **Solution seulement** : traverses sous les pattes (× 4) | yz, x = `xM-aM/2`, `xM+aM/2`, `xP-aP/2`, `xP+aP/2` | `Ly` × `H` |
| **Solution seulement** : raidisseur central | zx, y = 0 | `H` × `Lx` |
| Assemblage | Booléens › **Union**, tout sélectionner, décocher **Conserver les frontières intérieures** › Construire tout | |

Pour passer du problème à la solution dans l'interface : clic droit sur les 5 plans de travail « solution » › **Activer** (ou **Désactiver** pour le problème), puis Construire tout. Tout le reste est identique.

**Étape 4 : matériau**
Ruban Matériaux › Ajouter un matériau › Fer et acier › acier S235 : Module d'Young 210 GPa, Poisson 0,3, Masse volumique 7850 kg/m³.

**Étape 5 : physique** (Composant 1 › Coque)

| Nœud | Comment le créer | Sélection | Réglage à taper |
|---|---|---|---|
| Épaisseur et décalage 1 | existe déjà | toutes | `tw` (8 mm) |
| Épaisseur et décalage 2 | clic droit sur Coque › Épaisseur et décalage | faces de la tôle de dessus | `tp` (10 mm) |
| Épaisseur et décalage 3 | idem | semelles et pattes | `tf` (10 mm) |
| Épaisseur et décalage 4 | idem | traverses de la solution | `tr` (10 mm) |
| Amortissement | clic droit sur Matériau élastique linéaire 1 › **Amortissement** | toutes | Type : **Facteur de perte isotrope**, η = `eta` |
| Masse ajoutée 1 | clic droit sur Coque › Masse et moment d'inertie › **Masse ajoutée** | emprise du moteur | Type : Masse totale, `mM` |
| Masse ajoutée 2 | idem | emprise de la pompe | Masse totale, `mP` |
| Encastrement | clic droit sur Coque › **Encastrement** | les 4 pattes d'ancrage | aucun réglage |
| Chargement surfacique : balourd | clic droit sur Coque › **Chargement surfacique** | emprise du moteur | Type : Force par unité de surface ; y : `mr*eU*(2*pi*freq)^2/(aM*bM)` ; z : `-i*mr*eU*(2*pi*freq)^2/(aM*bM)` |

Le `i` dans la composante z décale la force verticale d'un quart de tour par rapport à la force horizontale : c'est ce qui en fait une **force tournante**, comme un vrai balourd.

**Étape 6 : maillage**
Maillage 1 › Taille › Personnalisé : maximale **25 mm**, minimale **3 mm** › clic droit › **Triangulaire libre** › Construire tout.

**Étape 7 : études**
1. Étude 1 (Fréquence propre) : Nombre de fréquences propres **8**, Rechercher autour de **1 Hz** › Calculer.
2. Ruban Étude › Ajouter une étude › **Domaine fréquentiel** ; Fréquences : `range(5,0.5,60)` › Calculer.
3. Dans le nœud Chargement surfacique (balourd), vérifier qu'il est actif pour l'étude 2 (case cochée dans le tableau **Physique et variables** de l'étape d'étude).

**Étape 8 : résultats**
- Modes : Groupe de graphiques 3D › Surface `shell.disp`, sous-nœud **Déformation**.
- Vitesse vibratoire : Surface, expression `2*pi*freq*sqrt(abs(u)^2+abs(v)^2+abs(w)^2)/sqrt(2)`, unité mm/s, plage 0 à 50, table Rainbow.
- Courbe en fréquence : Résultats › Valeurs dérivées › **Maximum sur surface**, même expression, toutes les frontières › Évaluer › Tableau › Graphique.
- Animation : clic droit sur le groupe de graphiques › **Animation** › Type de balayage : **Phase dynamique**.

## 3. Vérifier son résultat

Comparer la vibration à la résonance avec celle d'un oscillateur à un degré de liberté amorti : le facteur d'amplification vaut $1/\eta$ à la résonance ($\eta$ = facteur de perte). La prévision donne 49 mm/s, COMSOL 48 mm/s.

## 4. À retenir pour le bureau d'études

1. **Règle de conception** : la vitesse de la machine est une donnée du constructeur : c'est la structure qui doit s'adapter. Placer le premier mode du châssis équipé à au moins **20 % au-dessus** de la vitesse de service, et hors de ± 10 % de 2× la rotation (défauts d'alignement). Ici : $f_1$ > 33 Hz ; la solution donne 124 Hz.
2. **Traverses sous chaque paire de pattes** (moteur et pompe), soudées aux deux longerons, plus un raidisseur longitudinal central : les efforts vont par le plus court chemin vers les ancrages.
3. **Contrôle sur site** : essai au marteau de choc sur le châssis équipé avant la mise en service, pour vérifier la fréquence propre ; puis mesure de vitesse vibratoire aux paliers selon l'ISO 10816-3.
4. **Équilibrage** : rester en G6.3 ou mieux (G2.5) ; un balourd plus faible réduit la force mais **ne supprime pas** la résonance, seule la raideur le fait.
5. **Scellement** : remplir le châssis de mortier sans retrait (grout) quand c'est possible : la tôle de dessus devient alors infiniment raide.

---

Modèle `E04_chassis.mph` (paramètre `renf` : 0 = problème, 1 = solution) ; figures : [scripts/E04_figures.py](scripts/E04_figures.py), [scripts/E04_variantes.py](scripts/E04_variantes.py).
