# E15 : un rotor qui frôle sa vitesse critique

## 1. Problématique industrielle
Une petite turbomachine monte jusqu'à 8 600 tr/min en passant par toutes les vitesses. Son rotor, jamais parfaitement équilibré, décrit une orbite, alors que la roue aubagée tourne à 0,5 mm de son carter.

> **Question technique** : le rotor peut-il démarrer et tourner sans que la roue touche le carter ? Et si elle touche, les aubes y résistent-elles ?

**Objectif** : une vitesse critique au moins 15 % au-dessus de la vitesse de service (marge usuelle des recommandations API 684), et une orbite inférieure au jeu sur toute la plage de vitesse.

## 2. Données d'entrée et hypothèses
| Donnée | Valeur |
|---|---|
| Rotor | arbre en acier Ø 20 mm (problème) ou Ø 23 mm (solution), disque de 2,77 kg, 2 roulements |
| Paliers | supports suspendus : raideur 10⁷ N/m et amortissement 1 000 N·s/m par support |
| Balourd | excentricité 20 µm |
| Service | 8 600 tr/min (143,3 Hz) |
| Jeu roue/carter | 0,5 mm radial |
| Roue | 6 aubes en Ti-6Al-4V (Re = 880 MPa) |
| Hypothèses | élastique linéaire ; effet gyroscopique non pris en compte ; contact sans frottement thermique |

## 3. Modèle numérique
| Rotor sur paliers suspendus (étude A) | Roue et carter (étude B) |
|---|---|
| ![Rotor](results/A_modele_3D.png) | ![Roue et carter](results/B_modele_3D.png) |

| Où | Condition COMSOL |
|---|---|
| Paliers + platines | Matériau rigide, translation seule |
| Dessous des platines | Attache par ressort, avec amortissement |
| Disque | Force volumique tournante (balourd) |
| Roue / carter (étude B) | Paire de contact, carter fixe, rotation imposée à l'alésage |

**Maillage** : tétraèdres en mécanique du solide. Dans l'étude B, en dynamique explicite, la taille de maille fixe le pas de temps stable.

## 4. Résultats du modèle initial (arbre Ø 20 mm)
| Grandeur (COMSOL) | Valeur |
|---|---|
| Première fréquence de flexion | **159 Hz, soit une vitesse critique de 9 540 tr/min** |
| Marge sur la vitesse de service | 11 % (< 15 %) |
| Orbite du disque en service | 70 µm |
| Orbite au passage de la critique | **542 µm > jeu de 500 µm : contact** |
| Aubes pendant le frottement (étude B) | pics de 930 à 1 190 MPa, au-delà de Re = 880 MPa : risque de plastification |

**Mécanisme** : au passage de la vitesse critique, le balourd excite le premier mode de flexion du rotor. L'orbite n'est plus limitée que par l'amortissement des paliers et dépasse le jeu. L'aube frotte, et le choc la plastifie.

![Contact aube / carter](results/B_rotor_stator.gif)

## 5. Vérification analytique (modèle à deux masses)
| Variable | Description | Valeur |
|---|---|---|
| $m_d,\ m_a$ | masses du disque et de l'arbre | 2,774 kg, 0,912 kg |
| $m_s$ | masse des deux supports suspendus | 5,577 kg |
| $k,\ c$ | raideur et amortissement d'un support | 10⁷ N/m, 1 000 N·s/m |
| $f_r$ | fréquence du rotor sur appuis bloqués (COMSOL) | 181,2 Hz (Ø 20) |
| $e$ | excentricité du balourd | 20 µm |

Deux masses : le disque ($m_1 = m_d + \tfrac{17}{35}m_a$), porté par l'arbre de raideur $k_a = m_1(2\pi f_r)^2$, et les supports ($m_2 = m_s + \tfrac{18}{35}m_a$), portés par la suspension $2k$ et amortis par $2c$. Pour l'arbre Ø 23, $k_a$ est multiplié par $(23/20)^4$ et la masse de l'arbre par $(23/20)^2$.

$$\begin{bmatrix} m_1 & 0 \\ 0 & m_2 \end{bmatrix}\ddot{\mathbf{x}}+\begin{bmatrix} 0 & 0 \\ 0 & 2c \end{bmatrix}\dot{\mathbf{x}}+\begin{bmatrix} k_a & -k_a \\ -k_a & k_a+2k \end{bmatrix}\mathbf{x}=\begin{bmatrix} m_d\,e\,\Omega^2 \\ 0 \end{bmatrix}e^{i\Omega t}$$

Les fréquences propres viennent de $\det(\mathbf{K}-\omega^2\mathbf{M})=0$, et l'orbite de $\mathbf{X}=(\mathbf{K}+i\Omega\mathbf{C}-\Omega^2\mathbf{M})^{-1}\mathbf{F}$.

| Grandeur | Analytique (Ø 20) | COMSOL (Ø 20) | Analytique (Ø 23) | COMSOL (Ø 23) |
|---|---|---|---|---|
| Première fréquence | 159,0 Hz | 159 Hz | 184,1 Hz | 181 Hz |
| Orbite en service | 67 µm | 70 µm | 20 µm | 25 µm |
| Orbite à la critique | 527 µm | 542 µm | 219 µm | 256 µm |

L'effort de balourd vaut 45 N en service. Les deux approches concordent à 3 % près sur les fréquences. Script : [E15_modele_deux_masses.py](scripts/E15_modele_deux_masses.py).

## 6. Solutions comparées (calculs COMSOL, arbre Ø 20 sauf mention)
| Solution | Orbite à la critique | Orbite en service | Vitesse critique (marge) | Verdict |
|---|---|---|---|---|
| Origine : balourd 20 µm (G18), c = 1 000 N·s/m | 542 µm : **contact** | 70 µm | 9 540 tr/min (11 %) | non conforme |
| S1 : équilibrage fin, 7 µm (G6.3) | 190 µm | 25 µm | 9 540 tr/min (11 %) | plus de contact, mais marge < 15 % et dépend de la tenue de l'équilibrage dans le temps |
| S2 : paliers amortis, c = 4 000 N·s/m | 160 µm | 57 µm | 9 780 tr/min (14 %) | plus de contact, marge encore < 15 % |
| **S3 : arbre Ø 23 mm** | **256 µm** | **25 µm** | **10 860 tr/min (26 %)** | **retenue : seule solution qui respecte la marge** |

Les trois solutions suppriment le contact, mais seule l'augmentation de raideur (S3) éloigne la vitesse critique du service. S1 et S2 restent utiles en complément : avec S3 + S1, l'orbite à la critique descendrait à environ 90 µm. Cette valeur est une estimation : le modèle est linéaire, donc l'orbite est proportionnelle au balourd ; elle n'a pas été calculée.

## 7. Modèle optimisé et validation
![Ø20 et Ø23](results/A_comparaison_D20_D23.png)
![Réponses](results/A_comparaison_reponse.png)

| Grandeur (COMSOL) | Ø 20 mm | Ø 23 mm |
|---|---|---|
| Vitesse critique | 9 540 tr/min | **10 860 tr/min** |
| Marge sur le service | 11 % | **26 %** (28 % selon le modèle à deux masses) |
| Orbite en service | 70 µm | **25 µm** |
| Orbite maximale | 542 µm (contact) | **256 µm (pas de contact, 49 % du jeu)** |

## 8. Conclusion et préconisations
- **Cause** : avec l'arbre Ø 20, la vitesse critique n'est qu'à 11 % du service. Au passage de la critique, l'orbite dépasse le jeu, l'aube frotte et plastifie (jusqu'à 1 190 MPa).
- **Solution** : arbre Ø 23 mm. La critique passe à 10 860 tr/min et l'orbite reste sous la moitié du jeu.
- **Recommandations** :
  - équilibrer au grade G6.3 (calcul : orbite à la critique ÷ 2,9) ;
  - traverser rapidement la plage 8 600-11 000 tr/min au démarrage ;
  - vérifier les roulements à la nouvelle vitesse critique ;
  - prévoir un revêtement abradable en sécurité ;
  - l'étude ne prend pas en compte l'effet gyroscopique (diagramme de Campbell) : c'est la prochaine vérification.

## Annexe : refaire l'étude dans COMSOL
1. Assistant de modèle › 3D › **Mécanique du solide** › Fréquence propre.
2. Géométrie : arbre, disque, roulements, paliers catalogue, platines.
3. Conditions aux limites comme dans le tableau du § 3.
4. Étude Fréquence propre : vitesse critique = 60 × première fréquence de flexion.
5. Étude **Domaine fréquentiel** : amplitude du disque en fonction de la vitesse.
6. Étude B : interface **Dynamique explicite**, paire de contact, rotation imposée, étude temporelle courte.
