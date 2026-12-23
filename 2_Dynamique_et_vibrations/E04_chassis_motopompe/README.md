# E04 : une motopompe fait vibrer tout son châssis

> **Problème industriel.** Une motopompe (moteur 30 kW, 4 pôles, pompe centrifuge) est posée sur un châssis mécanosoudé de 1,6 m × 0,7 m. Depuis la pose d'un variateur de vitesse, le châssis « chante » et l'agent de maintenance mesure plus de 4,5 mm/s au nominal, et bien plus quand la consigne monte. Les roulements du moteur s'usent vite.
>
> **Réponse de la simulation.** Le premier mode propre du châssis (27,0 Hz) tombe **dans la plage de rotation** du variateur (21,7 à 27,5 Hz). À 1 620 tr/min, la tôle sous le moteur entre en **résonance** : 52 mm/s, zone D de l'ISO 10816-3 (dommages). Quatre traverses sous les pattes et un raidisseur central (même tôle, mêmes longerons, mêmes ancrages) repoussent le premier mode à **124 Hz** : la vibration tombe à **0,06 mm/s** sur toute la plage.

![Problème et solution](results/E04_probleme_solution.png)

![Animation](results/E04_vibration.gif)

*Un tour d'arbre à 27 Hz calculé par COMSOL, problème à gauche, solution à droite, même amplification de la déformée.*

---

## 1. Objet

Expliquer pourquoi le châssis vibre, chiffrer la vibration sur toute la plage de vitesse du variateur et dimensionner une modification du châssis qui le rend insensible au balourd du moteur.

## 2. Données et hypothèses

| Grandeur | Notation | Valeur |
|---|---|---|
| Châssis : longueur, largeur, hauteur | $L_x,\ L_y,\ H$ | 1600 ; 700 ; 160 mm |
| Tôle de dessus, âmes, semelles | $t_p,\ t_w,\ t_f$ | 10 ; 8 ; 10 mm |
| Acier S235 | $E,\ \nu,\ \rho$ | 210 GPa ; 0,3 ; 7850 kg/m³ |
| Masse du moteur, de la pompe pleine | $m_M,\ m_P$ | 210 kg ; 160 kg |
| Masse tournante (rotor + roue) | $m_r$ | 45 kg |
| Vitesse nominale, plage du variateur | $N$ | 1470 tr/min ; 1300 à 1650 tr/min |
| Qualité d'équilibrage (ISO 21940) | $G$ | G6.3 : $e\,\Omega$ = 6,3 mm/s |
| Amortissement structural (acier soudé) | $\eta$ | 0,02 |
| Ancrage | | 4 pattes de 120 mm scellées |

Hypothèses : moteur et pompe sont des masses réparties sur leur emprise (ils sont dessinés en gris sur les figures et suivent le déplacement moyen de cette emprise) ; le massif béton est infiniment rigide ; le balourd est une force tournante dans le plan perpendiculaire à l'arbre :

$$
F_u = m_r\, e\, \Omega^2, \qquad e = \frac{G}{\Omega_N}, \qquad \Omega = 2\pi f
$$

soit 43 N au nominal et 52 N à 27 Hz.

## 3. Modèle

### 3.1 Géométrie et maillage

Le châssis est modélisé en **coque** : tôle de dessus, âmes et semelles des deux longerons, traverses. Les traverses de la solution existent dans les deux modèles mais n'ont ni raideur ni masse quand `renf = 0` : **même géométrie, même maillage**, seul le paramètre change.

![Structure](results/E04_structure.png)

![Maillage](results/E04_maillage.png)

*12 106 triangles de coque, taille maxi 25 mm.*

### 3.2 Physique du problème et conditions aux limites

![Conditions aux limites](results/E04_conditions_limites.png)

| Nœud dans l'interface COMSOL | Sélection | Réglage |
|---|---|---|
| Composant 1 › **Coque (shell)** | toutes les frontières | Épaisseur : `dS` (variable : tôle, âmes, semelles, traverses selon `renf`) |
| Coque › Matériau élastique linéaire › **Amortissement** | toutes | Facteur de perte isotrope $\eta$ = 0,02 |
| Coque › **Masse ajoutée 1** | emprise du moteur | Masse totale `mM` = 210 kg |
| Coque › **Masse ajoutée 2** | emprise de la pompe | Masse totale `mP` = 160 kg |
| Coque › **Encastrement** | 4 pattes d'ancrage | Déplacements et rotations bloqués |
| Coque › **Chargement surfacique** (balourd) | emprise du moteur | Force par unité de surface : $(0,\ F_u,\ -i\,F_u)/(a_M b_M)$ : force tournante, $i$ donne le quart de tour de déphasage |
| Étude 1 › **Fréquence propre** + Balayage paramétrique | — | 8 modes ; `renf` = 0, 1 |
| Étude 2 › **Domaine fréquentiel** + Balayage paramétrique | — | 5 à 60 Hz par pas de 0,5 Hz ; `renf` = 0, 1 |

## 4. Résultats commentés

**Mode propre** : forme de vibration qu'une structure prend d'elle-même à une fréquence précise (sa fréquence propre). **Résonance** : quand la fréquence d'une force périodique (ici le balourd, une fois par tour) coïncide avec une fréquence propre, l'amplitude n'est plus limitée que par l'amortissement, soit environ $1/\eta$ = 50 fois la réponse statique.

![Modes](results/E04_modes.png)

| Mode | Problème (Hz) | Solution (Hz) |
|---|---|---|
| 1 | **27,0** (tôle sous le moteur) | 124 |
| 2 | 32,1 (tôle sous la pompe) | 133 |
| 3 | 59,2 | 162 |

- **Problème** : la tôle de dessus de 10 mm porte le moteur sur une portée libre de 700 mm entre longerons. Chargée de 210 kg, elle se comporte comme une **membrane de tambour** avec une masse au centre : mode 1 à 27,0 Hz, **dans** la plage du variateur. Le mode 2 (pompe) est à 32 Hz, juste au-dessus.
- **Solution** : les traverses sous les pattes ramènent les appuis du moteur et de la pompe directement aux longerons ; la tôle ne travaille plus en flexion. Le premier mode, un simple panneau local, monte à 124 Hz, au-dessus de 2× la rotation (55 Hz).

![Réponse en fréquence](results/E04_reponse.png)

Lecture technologique de la courbe :

- **Nominal 1470 tr/min** : 4,5 mm/s sur le problème, à la limite C/D de l'ISO 10816-3 (groupe 2, 15 à 300 kW, massif rigide : A < 1,4 ; B < 2,8 ; C < 4,5 mm/s) : la machine n'est pas acceptable en service continu.
- **1620 tr/min** : 52 mm/s, zone D. À cette amplitude, les roulements se dégradent en quelques semaines et les soudures du châssis fissurent en fatigue.
- **Solution** : moins de 0,1 mm/s sur toute la plage de 5 à 60 Hz. La courbe verte ne montre aucun pic : le châssis se comporte en corps rigide et le variateur peut balayer toute sa plage.

## 5. Justification analytique

Facteur d'amplification dynamique d'un oscillateur à un degré de liberté amorti par un facteur de perte $\eta$, à la pulsation relative $r = f / f_1$ :

$$
|H(r)| = \frac{1}{\sqrt{(1 - r^2)^2 + \eta^2}}
$$

Au nominal, $r$ = 24,5 / 27,0 = 0,907 et $|H|$ = 5,6 ; à la résonance, $|H| = 1/\eta$ = 50. Comme la force de balourd croît en $f^2$ et la vitesse en $f \times$ déplacement, le rapport attendu entre 27 Hz et 24,5 Hz vaut :

$$
\frac{v_{27}}{v_{24,5}} = \frac{50}{5{,}6} \times \left(\frac{27}{24{,}5}\right)^3 = 11{,}9
$$

COMSOL donne 4,5 mm/s à 24,5 Hz, donc la prévision est 4,5 × 11,9 = 54 mm/s ; le calcul donne **52 mm/s : écart 4 %**. Pour la solution, $r$ = 27/124 = 0,22 : $|H|$ = 1,05, la réponse est quasi statique, d'où l'absence de pic.

## 6. Vérification problème / solution, toutes choses égales par ailleurs

Même moteur, même pompe, même balourd G6.3, même tôle de 10 mm, mêmes longerons, mêmes 4 ancrages, même amortissement, même maillage : seules les traverses sont ajoutées.

| Critère | Problème | Solution |
|---|---|---|
| 1er mode | 27,0 Hz (dans la plage) | 124 Hz (> 2 × 27,5 Hz) |
| Vitesse au nominal 1470 tr/min | 4,5 mm/s (C/D) | 0,04 mm/s (A) |
| Vitesse maxi sur la plage du variateur | 52 mm/s (D) | 0,06 mm/s (A) |
| Masse du châssis | ≈ 150 kg | ≈ 205 kg (+ 55 kg de traverses) |

Aucune pièce n'est dégradée : moteur, pompe, tôle et longerons vibrent tous moins.

## 7. Préconisations

1. **Règle de conception** : placer le premier mode du châssis équipé à au moins **20 % au-dessus** de la vitesse maxi de rotation, et hors de ± 10 % de 2× la rotation (défauts d'alignement). Ici : $f_1$ > 33 Hz ; la solution donne 124 Hz.
2. **Traverses sous chaque paire de pattes** (moteur et pompe), soudées aux deux longerons, plus un raidisseur longitudinal central : les efforts vont par le plus court chemin vers les ancrages.
3. **Contrôle sur site** : essai au marteau de choc sur le châssis équipé avant la mise en service, pour vérifier la fréquence propre ; puis mesure de vitesse vibratoire aux paliers selon l'ISO 10816-3.
4. **Variateur** : tant que le châssis n'est pas modifié, programmer des « fréquences interdites » de 25 à 29 Hz dans le variateur.
5. **Équilibrage** : rester en G6.3 ou mieux (G2.5) ; un balourd plus faible réduit la force mais **ne supprime pas** la résonance, seule la raideur le fait.
6. **Scellement** : remplir le châssis de mortier sans retrait (grout) quand c'est possible : la tôle de dessus devient alors infiniment raide.

## 8. Conclusion

Le châssis ne vibrait pas parce que le moteur était mal équilibré, mais parce que **sa propre fréquence propre se trouvait dans la plage de rotation**. Le calcul modal le montre en 40 secondes, la réponse en fréquence le chiffre (52 mm/s en zone D) et le calcul à un degré de liberté le confirme à 4 %. Des traverses sous les pattes, pour 55 kg d'acier, repoussent le premier mode à 124 Hz et divisent la vibration par plus de 800.

---

**Fichiers.** Modèle COMSOL : `E04_chassis.mph` (paramètre `renf` : 0 = problème, 1 = solution ; composant 2 = moteur et pompe pour l'affichage). Données : [results/E04_modes.csv](results/E04_modes.csv), [results/E04_reponse.csv](results/E04_reponse.csv). Figures et animation : [scripts/E04_figures.py](scripts/E04_figures.py), à partir des images exportées de COMSOL.
