# E04 : une motopompe fait vibrer tout son châssis

> **Problème industriel.** Une motopompe (moteur 30 kW, 4 pôles, pompe centrifuge) est posée sur un châssis mécanosoudé de 1,6 m × 0,7 m. La vitesse de service, 1 620 tr/min, est imposée par le point de fonctionnement de la pompe : on ne peut pas la changer. En service, le châssis « chante », l'agent de maintenance mesure des vibrations très élevées et les roulements du moteur s'usent vite.
>
> **Réponse de la simulation.** Le premier mode propre du châssis (27,0 Hz) coïncide avec la vitesse de service (27 Hz) : la tôle sous le moteur est en **résonance**, 48 mm/s, zone D de l'ISO 10816-3 (dommages). La vitesse ne pouvant pas changer, c'est **la structure** qu'on modifie : quatre traverses sous les pattes et un raidisseur central (même tôle, mêmes longerons, mêmes ancrages, même machine, même vitesse) repoussent le premier mode à **124 Hz** et la vibration tombe à **0,05 mm/s**.

## La solution adoptée, avant les résultats

![Ce qui change](results/E04_ce_qui_change.png)

Seules les pièces vertes sont ajoutées : 4 traverses sous les pattes du moteur et de la pompe, et un raidisseur longitudinal central, en tôle de 10 mm sur 160 mm de haut, soudés aux longerons. Tout le reste est identique : tôle de dessus, longerons, semelles, ancrages, moteur, pompe, vitesse de service et balourd.

## Le résultat

![Problème et solution](results/E04_probleme_solution.png)

![Animation](results/E04_vibration.gif)

*Un tour d'arbre à la vitesse de service (27 Hz) calculé par COMSOL : même machine, même vitesse, même balourd ; seule la structure du châssis change. Problème à gauche, solution à droite, même amplification de la déformée.*

---

## Et si le châssis était une plaque pleine ? Influence de la structure et du matériau

Question naturelle : pourquoi ne pas poser la machine sur une **plaque pleine** (bloc extrudé de 1 600 × 700 × 160 mm) plutôt que sur un châssis creux ? Les trois structures ont été calculées dans COMSOL avec trois matériaux, toujours avec la même machine, la même vitesse de service, le même balourd et les mêmes 4 ancrages.

![Variantes](results/E04_variantes.png)

| Structure | Matériau | 1er mode (Hz) | Vibration à 1 620 tr/min (mm/s) | Masse (kg) |
|---|---|---|---|---|
| creux sans traverses | acier | **27,0** (= vitesse) | **48** (zone D) | 152 |
| creux en treillis | acier | 124 | 0,05 | 207 |
| plaque pleine | acier | 217 | 0,003 | 1 321 |
| creux sans traverses | fonte | 19,6 | 2,6 | 139 |
| creux en treillis | fonte | 91 | 0,11 | 190 |
| plaque pleine | fonte | 163 | 0,005 | 1 212 |
| creux sans traverses | aluminium | 16,0 | 1,9 | 52 |
| creux en treillis | aluminium | 75 | 0,18 | 71 |
| plaque pleine | aluminium | 181 | 0,008 | 454 |

Lecture technologique :

- **La plaque pleine marche, mais coûte cher en matière** : 1,3 t d'acier, plus de six fois la masse du châssis en treillis, pour un gain de vibration (0,05 → 0,003 mm/s) que personne ne mesurera : les deux sont en zone A.
- **Le treillis fait l'essentiel du travail** : ce qui compte n'est pas la quantité de matière mais **où** elle est. Les traverses mettent la matière sous les pattes, sur le chemin des efforts ; la tôle ne fléchit plus.
- **Le matériau change la fréquence propre**, car $f \propto \sqrt{E/\rho}$ pour la structure seule. En châssis creux, la fonte (19,6 Hz) et l'aluminium (16 Hz) semblent vibrer moins que l'acier à 27 Hz, mais seulement parce que leur résonance est **en dessous** de la vitesse de service : la machine la traverse à chaque démarrage et à chaque arrêt. Ce n'est pas une solution.
- **La fonte** amortit mieux que l'acier en réalité (graphite lamellaire), ce qui en fait le matériau classique des bâtis de machines-outils ; ce calcul garde le même amortissement pour tous les matériaux, toutes choses égales par ailleurs.
- **Choix industriel** : châssis mécanosoudé **acier en treillis** ; si l'on veut encore plus de rigidité, on remplit le châssis de mortier sans retrait (grout) après pose, ce qui donne la raideur d'une plaque pleine sans en payer la matière.

## 1. Objet

Expliquer pourquoi le châssis vibre à la vitesse de service, et dimensionner une modification **de la structure seule** (la machine et sa vitesse sont imposées par le constructeur) qui supprime la résonance.

## 2. Données et hypothèses

| Grandeur | Notation | Valeur |
|---|---|---|
| Châssis : longueur, largeur, hauteur | $L_x,\ L_y,\ H$ | 1600 ; 700 ; 160 mm |
| Tôle de dessus, âmes, semelles | $t_p,\ t_w,\ t_f$ | 10 ; 8 ; 10 mm |
| Acier S235 | $E,\ \nu,\ \rho$ | 210 GPa ; 0,3 ; 7850 kg/m³ |
| Masse du moteur, de la pompe pleine | $m_M,\ m_P$ | 210 kg ; 160 kg |
| Masse tournante (rotor + roue) | $m_r$ | 45 kg |
| Vitesse de service (imposée, non modifiable) | $N$ | 1620 tr/min, soit 27 Hz |
| Qualité d'équilibrage (ISO 21940) | $G$ | G6.3 : $e\,\Omega$ = 6,3 mm/s |
| Amortissement structural (acier soudé) | $\eta$ | 0,02 |
| Ancrage | | 4 pattes de 120 mm scellées |

Hypothèses : moteur et pompe sont des masses réparties sur leur emprise (ils sont dessinés en gris sur les figures et suivent le déplacement moyen de cette emprise) ; le massif béton est infiniment rigide ; le balourd est une force tournante dans le plan perpendiculaire à l'arbre :

$$
F_u = m_r\, e\, \Omega^2, \qquad e = \frac{G}{\Omega}, \qquad \Omega = 2\pi f
$$

soit 48 N à la vitesse de service.

## 3. Modèle

### 3.1 Géométrie et maillage

Le châssis est modélisé en **coque** : tôle de dessus, âmes et semelles des deux longerons, traverses. Le problème et la solution ne diffèrent que par les traverses ajoutées ; tout le reste (tôle, longerons, ancrages, masses, balourd) est identique.

![Structure](results/E04_structure.png)

![Maillage](results/E04_maillage.png)

*12 106 triangles de coque, taille maxi 25 mm.*

### 3.2 Physique du problème et conditions aux limites

![Conditions aux limites](results/E04_conditions_limites.png)

| Condition | Où | Pourquoi |
|---|---|---|
| ① Masse du moteur, 210 kg | emprise du moteur (magenta) | le moteur pèse sur la tôle |
| ② Masse de la pompe pleine, 160 kg | emprise de la pompe (jaune) | idem |
| ③ Encastrement | 4 pattes d'ancrage (rouge) | tiges de scellement dans le massif béton |
| ④ Balourd tournant | emprise du moteur | une force de 48 N qui tourne une fois par tour d'arbre |
| ⑤ Amortissement de l'acier soudé | tout le châssis | facteur de perte 0,02 |

### 3.3 Reproduire le modèle dans COMSOL, clic par clic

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


## 4. Résultats commentés

**Mode propre** : forme de vibration qu'une structure prend d'elle-même à une fréquence précise (sa fréquence propre). **Résonance** : quand la fréquence d'une force périodique (ici le balourd, une fois par tour) coïncide avec une fréquence propre, l'amplitude n'est plus limitée que par l'amortissement, soit environ $1/\eta$ = 50 fois la réponse statique.

![Modes](results/E04_modes.png)

| Mode | Problème (Hz) | Solution (Hz) |
|---|---|---|
| 1 | **27,0** (tôle sous le moteur) | 124 |
| 2 | 32,1 (tôle sous la pompe) | 133 |
| 3 | 59,2 | 162 |

- **Problème** : la tôle de dessus de 10 mm porte le moteur sur une portée libre de 700 mm entre longerons. Chargée de 210 kg, elle se comporte comme une **membrane de tambour** avec une masse au centre : mode 1 à 27,0 Hz, **exactement à la vitesse de service**. Le mode 2 (pompe) est à 32 Hz, juste au-dessus.
- **Solution** : les traverses sous les pattes ramènent les appuis du moteur et de la pompe directement aux longerons ; la tôle ne travaille plus en flexion. Le premier mode, un simple panneau local, monte à 124 Hz, loin de 1× (27 Hz) et de 2× la rotation (54 Hz).

![Réponse en fréquence](results/E04_reponse.png)

Lecture technologique de la courbe (l'axe horizontal balaie la fréquence d'excitation pour montrer où sont les pics ; la machine, elle, tourne toujours à 27 Hz) :

- **Problème, à la vitesse de service** : 48 mm/s, zone D de l'ISO 10816-3 (groupe 2, 15 à 300 kW, massif rigide : A < 1,4 ; B < 2,8 ; C < 4,5 mm/s). À cette amplitude, les roulements se dégradent en quelques semaines et les soudures du châssis fissurent en fatigue.
- **Solution, à la même vitesse** : 0,05 mm/s, zone A. La courbe verte n'a aucun pic jusqu'à 60 Hz : le châssis se comporte en corps rigide.

## 5. Justification analytique

Facteur d'amplification dynamique d'un oscillateur à un degré de liberté amorti par un facteur de perte $\eta$, à la pulsation relative $r = f / f_1$ :

$$
|H(r)| = \frac{1}{\sqrt{(1 - r^2)^2 + \eta^2}}
$$

Pour vérifier le modèle, on compare deux points de la courbe calculée par COMSOL : 24,5 Hz et 27 Hz. À 24,5 Hz, $r$ = 24,5 / 27,0 = 0,907 et $|H|$ = 5,6 ; à 27 Hz (résonance), $|H| = 1/\eta$ = 50. Comme la force de balourd croît en $f^2$ et la vitesse en $f \times$ déplacement, le rapport attendu vaut :

$$
\frac{v_{27}}{v_{24,5}} = \frac{50}{5{,}6} \times \left(\frac{27}{24{,}5}\right)^3 = 11{,}9
$$

COMSOL donne 4,1 mm/s à 24,5 Hz, donc la prévision est 4,1 × 11,9 = 49 mm/s ; le calcul donne **48 mm/s : écart 4 %**. Pour la solution, $r$ = 27/124 = 0,22 : $|H|$ = 1,05, la réponse est quasi statique, d'où l'absence de pic.

## 6. Vérification problème / solution, toutes choses égales par ailleurs

Même moteur, même pompe, **même vitesse de service**, même balourd G6.3, même tôle de 10 mm, mêmes longerons, mêmes 4 ancrages, même amortissement : seules les traverses sont ajoutées.

| Critère | Problème | Solution |
|---|---|---|
| Vitesse de rotation | 1620 tr/min | 1620 tr/min |
| 1er mode | 27,0 Hz (= vitesse de service) | 124 Hz (> 4 × la vitesse de service) |
| Vibration à la vitesse de service | 48 mm/s (zone D) | 0,05 mm/s (zone A) |
| Masse du châssis | ≈ 150 kg | ≈ 205 kg (+ 55 kg de traverses) |

Aucune pièce n'est dégradée : moteur, pompe, tôle et longerons vibrent tous moins.

## 7. Préconisations

1. **Règle de conception** : la vitesse de la machine est une donnée du constructeur : c'est la structure qui doit s'adapter. Placer le premier mode du châssis équipé à au moins **20 % au-dessus** de la vitesse de service, et hors de ± 10 % de 2× la rotation (défauts d'alignement). Ici : $f_1$ > 33 Hz ; la solution donne 124 Hz.
2. **Traverses sous chaque paire de pattes** (moteur et pompe), soudées aux deux longerons, plus un raidisseur longitudinal central : les efforts vont par le plus court chemin vers les ancrages.
3. **Contrôle sur site** : essai au marteau de choc sur le châssis équipé avant la mise en service, pour vérifier la fréquence propre ; puis mesure de vitesse vibratoire aux paliers selon l'ISO 10816-3.
4. **Équilibrage** : rester en G6.3 ou mieux (G2.5) ; un balourd plus faible réduit la force mais **ne supprime pas** la résonance, seule la raideur le fait.
5. **Scellement** : remplir le châssis de mortier sans retrait (grout) quand c'est possible : la tôle de dessus devient alors infiniment raide.

## 8. Conclusion

Le châssis ne vibrait pas parce que le moteur était mal équilibré, mais parce que **sa propre fréquence propre tombait sur la vitesse de service**. Le calcul modal le montre en 40 secondes, la réponse en fréquence le chiffre (48 mm/s en zone D) et le calcul à un degré de liberté le confirme à 4 %. Des traverses sous les pattes, pour 55 kg d'acier, repoussent le premier mode à 124 Hz et divisent la vibration par plus de 800, sans toucher ni à la machine ni à sa vitesse.

---

**Fichiers.** Modèle COMSOL : `E04_chassis.mph` (paramètre `renf` : 0 = problème, 1 = solution ; composant 2 = moteur et pompe pour l'affichage). Données : [results/E04_modes.csv](results/E04_modes.csv), [results/E04_reponse.csv](results/E04_reponse.csv). Figures et animation : [scripts/E04_figures.py](scripts/E04_figures.py), à partir des images exportées de COMSOL.
