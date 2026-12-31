# E15 : rotor qui frôle sa vitesse critique

## 1. Le problème
Une petite turbomachine (compresseur, ventilateur, turbine) monte à 8 600 tr/min en passant par toutes les vitesses. Aucun rotor n'est parfaitement équilibré : un léger **balourd** fait décrire au disque une petite orbite. Or la roue tourne à 0,5 mm de son carter.

**Enjeu** : la vitesse critique est le premier risque des machines tournantes (énergie, aéronautique, pompes, turbocompresseurs ; recommandations API 684). Si elle est trop proche du service, la roue touche le carter à chaque démarrage.

> **Question technique** : le rotor peut-il démarrer et tourner sans que la roue touche le carter ?

**Objectif** : vitesse critique au moins 15 % au-dessus du service, et orbite inférieure au jeu de 0,5 mm sur toute la plage de vitesse.

## 2. Données et hypothèses
| Donnée | Valeur |
|---|---|
| Rotor | arbre acier Ø 20 mm, disque de 2,77 kg, 2 paliers UCP204 |
| Supports | suspendus : raideur 10⁷ N/m et amortissement 1 000 N·s/m par support |
| Balourd | excentricité 20 µm |
| Service | 8 600 tr/min (143 Hz) |
| Jeu roue / carter | 0,5 mm |
| Hypothèses | élastique linéaire, effet gyroscopique négligé |

## 3. Physique du problème : conditions aux limites
![Conditions aux limites](results/A_conditions_limites.png)

| Où (sélection) | Nœud COMSOL (Mécanique du solide) | Réglage |
|---|---|---|
| Disque | **Force volumique** | balourd tournant, case *Charge harmonique* cochée |
| Palier + platine (chaque côté) | **Matériau rigide** | rotations bloquées : le support ne fait que translater |
| Face inférieure de chaque platine | **Attache par ressort** | raideur k et amortissement c en y et z |
| Couche de billes des roulements | Matériau **orthotrope** | raide en radial, souple en cisaillement : guide sans encastrer |

| Maillage (tétraèdres, plus fins dans les roulements) |
|---|
| ![Maillage](results/A_maillage.png) |

## 4. Résultats du modèle initial (arbre Ø 20)
![Rotor Ø20 en service](results/A_rotor_Jeffcott.gif)

*Couleur : amplitude de vibration (calcul COMSOL, domaine fréquentiel). Encart : orbite du disque comparée au jeu.*

| Grandeur (COMSOL) | Valeur |
|---|---|
| Vitesse critique (1er mode de flexion, 159 Hz) | **9 540 tr/min : marge de 11 % < 15 %** |
| Orbite en service | 70 µm |
| Orbite au passage de la critique | **542 µm > jeu de 500 µm : contact** |

**Vitesse critique** : vitesse à laquelle le balourd tourne à la fréquence propre de flexion du rotor ; il y a **résonance** et l'orbite n'est plus limitée que par l'amortissement. Au démarrage, la machine traverse cette vitesse : la roue touche le carter (conséquences sur les aubes : [E15b](../E15b_contact_aube_carter)).

## 5. Vérification analytique (modèle à deux masses)
Disque $m_1$ sur l'arbre de raideur $k_a$, supports $m_2$ sur la suspension $2k$ amortie par $2c$ :

$$\begin{bmatrix} m_1 & 0 \\ 0 & m_2 \end{bmatrix}\ddot{\mathbf{x}}+\begin{bmatrix} 0 & 0 \\ 0 & 2c \end{bmatrix}\dot{\mathbf{x}}+\begin{bmatrix} k_a & -k_a \\ -k_a & k_a+2k \end{bmatrix}\mathbf{x}=\begin{bmatrix} m_d\,e\,\Omega^2 \\ 0 \end{bmatrix}e^{i\Omega t}$$

| Grandeur | Analytique Ø 20 | COMSOL Ø 20 | Analytique Ø 23 | COMSOL Ø 23 |
|---|---|---|---|---|
| Première fréquence | 159,0 Hz | 159 Hz | 184,1 Hz | 181 Hz |
| Orbite à la critique | 527 µm | 542 µm | 219 µm | 256 µm |

Écart inférieur à 3 % sur les fréquences. Script : [E15_modele_deux_masses.py](scripts/E15_modele_deux_masses.py).

## 6. Solutions comparées (calculs COMSOL, mêmes conditions)
| Solution | Orbite à la critique | Vitesse critique (marge) | Verdict |
|---|---|---|---|
| Origine Ø 20, balourd 20 µm | 542 µm : **contact** | 9 540 tr/min (11 %) | non conforme |
| S1 : équilibrage fin G6.3 (7 µm) | 190 µm | 9 540 tr/min (11 %) | marge insuffisante |
| S2 : supports amortis (c × 4) | 160 µm | 9 780 tr/min (14 %) | marge insuffisante |
| **S3 : arbre Ø 23 mm** | **256 µm** | **10 860 tr/min (26 %)** | **retenue** |

Seule la raideur de l'arbre (∝ D⁴) éloigne la vitesse critique du service.

## 7. Solution retenue : arbre Ø 23
**Ce qui change** : seul le diamètre de l'arbre (20 → 23 mm). Même disque, mêmes paliers, même suspension, même balourd, même vitesse.

![Ø20 et Ø23](results/A_comparaison_D20_D23.png)

| Problème : arbre Ø 20 | Solution : arbre Ø 23 |
|---|---|
| ![Ø20](results/A_rotor_Jeffcott.gif) | ![Ø23](results/A_rotor_Jeffcott_D23.gif) |

![Réponse au balourd](results/A_comparaison_reponse.png)

*Zone orange : ± 15 % autour du service ; aucune vitesse critique ne doit s'y trouver.*

| Grandeur (COMSOL) | Ø 20 | Ø 23 |
|---|---|---|
| Vitesse critique | 9 540 tr/min | **10 860 tr/min** |
| Orbite en service | 70 µm | **25 µm** |
| Orbite maximale | 542 µm (contact) | **256 µm (49 % du jeu)** |

## 8. Conclusion
- **Cause** : l'arbre est trop souple. Sa vitesse critique n'est qu'à 11 % de la vitesse de service, et au démarrage l'orbite du disque dépasse le jeu avec le carter.
- **Solution** : un arbre de Ø 23 mm. La vitesse critique s'éloigne à 26 % du service et la roue ne touche plus le carter.
- **Recommandations** :
  - équilibrer le rotor au grade G6.3 ;
  - traverser rapidement la plage de 8 600 à 11 000 tr/min au démarrage ;
  - vérifier la durée de vie des roulements ;
  - tracer le diagramme de Campbell (effet gyroscopique) dans une prochaine étape.

## Annexe : refaire l'étude dans COMSOL, clic par clic
1. **Assistant de modèle** › 3D › Mécanique des structures › **Mécanique du solide** › étude **Fréquences propres** › Terminer.
2. **Paramètres** : diamètre `d`, raideur `k`, amortissement `c`, excentricité `e`, vitesse `N`, `Om = 2*pi*N/60`.
3. **Géométrie** : Cylindres pour l'arbre (Ø `d`) et le disque ; pour chaque palier, Cylindres (bague intérieure, couche de billes, bague extérieure), Bloc + Cylindre + **Différence** pour la semelle, Bloc pour la platine ; **Former l'union** › Construire tout.
4. **Matériaux** : acier partout ; couche de billes : matériau **orthotrope** dans un **Système de coordonnées cylindriques** (Définitions), 1 000 fois plus souple en cisaillement.
5. **Physique** (clic droit sur Mécanique du solide) :
   - **Matériau rigide** › sélectionner palier + platine › Translation seule (rotations bloquées) ; idem de l'autre côté ;
   - Frontières › **Attache par ressort** › face inférieure des platines › raideur `k` en y et z, très grande en x › Amortissement `c` ;
   - Domaines › **Force volumique** › disque › y : `rho*e*Om^2`, z : `-i*rho*e*Om^2` › cocher **Charge harmonique**.
6. **Maillage** : Tétraédrique libre, taille *Plus fine* sur les roulements.
7. **Études** : Fréquences propres (10 modes autour de 20 Hz ; vitesse critique = 60 × 1ʳᵉ fréquence de flexion), puis **Ajouter une étude › Domaine fréquentiel** de 100 à 215 Hz (remplacer `Om` par `2*pi*freq`).
8. **Résultats** : Surface du déplacement total (échelle 0-80 µm, déformée amplifiée) ; **Graphique ponctuel** de l'amplitude du disque en fonction de la fréquence, avec une ligne au jeu de 500 µm.
9. **Solution** : `d = 23[mm]` › Construire tout › Calculer, puis superposer les deux courbes.

Script de construction (MPh) : [E15_A_modele_rotor.py](scripts/E15_A_modele_rotor.py).
