# E37 : une pompe trop faible pour une pâte

## 1. Le problème
Une usine transfère une pâte (mortier, pâte alimentaire ou boue minérale) sur **50 m** de tuyau horizontal, avec une pompe volumétrique limitée à **10 bar**. La ligne a été dimensionnée comme pour de l'eau : un tuyau **DN50**, soit environ 0,85 m/s à 6 m³/h. La pompe se met en sécurité haute pression et le débit plafonne à environ 2 m³/h au lieu de 6 m³/h.

**Pourquoi** : la pâte est un **fluide à seuil**. Au repos, elle tient comme un solide ; elle ne coule que si on la cisaille au-delà d'une contrainte seuil $\tau_y$. Dans un tuyau, elle avance en **bouchon** au centre et tout le cisaillement se concentre près de la paroi. La perte de charge ne se calcule donc pas avec les formules de l'eau.

> **Question technique** : quelle pression faut-il pour pousser 6 m³/h dans le DN50, et quel diamètre permet de rester sous les 10 bar de la pompe, avec la même pâte et le même débit ?

## 2. Données et hypothèses
| Nom | Description | Valeur |
|---|---|---|
| $Q$ | Débit nominal | 6 m³/h |
| $L$ | Longueur de la ligne | 50 m (horizontale) |
| $p_{max}$ | Pression maximale de la pompe (hypothèse d'étude) | 10 bar |
| $\tau_y$ | Seuil d'écoulement | 80 Pa |
| $K$ | Consistance | 20 Pa·s⁰·⁵ |
| $n$ | Indice d'écoulement (< 1 : rhéofluidifiant) | 0,5 |
| $\rho$ | Masse volumique | 1 400 kg/m³ |
| Loi de comportement | Herschel-Bulkley : $\tau = \tau_y + K\,\dot\gamma^{\,n}$ | — |

Écoulement laminaire (nombre de Reynolds < 10), établi et stationnaire. La pression est calculée sur 2 m puis ramenée à 50 m (écoulement établi : la perte de charge est proportionnelle à la longueur).

## 3. Modèle éléments finis
| Où | Nœud COMSOL | Ce qu'il représente |
|---|---|---|
| Rectangle r × z = R × 2 000 mm | Géométrie **2D axisymétrique** | Un tronçon de tuyau |
| Tout le domaine | **Propriétés du fluide**, viscosité *Définie par l'utilisateur* | Loi de Herschel-Bulkley régularisée (Papanastasiou) |
| Bas (z = 0) | **Entrée**, vitesse moyenne $Q/(\pi D^2/4)$ | Pâte poussée par la pompe |
| Haut (z = 2 000 mm) | **Sortie**, pression 0 | Suite de la ligne |
| Paroi r = R | Paroi, non-glissement | Tuyau |
| Étude | **Balayage paramétrique** du débit, de 0,75 à 6 m³/h | Courbe de la ligne |

![Maillage](results/E37_maillage.png)

## 4. Résultats du problème, puis comparaison avec la solution
La solution ne change que le diamètre du tuyau : **DN80** au lieu de DN50. La pâte, la pompe, le débit et la longueur restent les mêmes.

![Pression en fonction du débit](results/E37_pression_debit.png)

![Vitesse et viscosité dans le tuyau](results/E37_vitesse_viscosite_3D.png)

![Balayage du débit](animations/E37_debit_probleme_solution.gif)

*Chaque image de l'animation est un calcul COMSOL à un débit donné. Rien n'est interpolé.*

![Profils de vitesse](results/E37_profils_vitesse.png)

**Lecture** :
- **Problème (DN50)** : même au plus petit débit, il faut déjà 7,5 bar ; c'est le prix du seuil, qu'il faut vaincre avant que la pâte ne bouge. À 6 m³/h, il faudrait **14,3 bar**. La pompe plafonne donc vers **2,1 m³/h**, là où la courbe bleue coupe la ligne des 10 bar.
- **Solution (DN80)** : la contrainte à la paroi ($\tau_w = \Delta p\,R / 2L$) baisse, parce que la surface cisaillée augmente plus vite que le débit à passer. Il suffit de **5,6 bar** à 6 m³/h.
- **Viscosité** : au centre (jaune, environ 1 000 Pa·s), la pâte n'est presque pas cisaillée et avance d'un bloc. Près de la paroi, elle descend à quelques Pa·s. C'est la zone où se jouent la perte de charge et l'usure du tuyau.

| Grandeur à 6 m³/h (calcul COMSOL) | Problème (DN50) | Solution (DN80) |
|---|---|---|
| Vitesse moyenne | 0,85 m/s | 0,33 m/s |
| Perte de charge sur 50 m | **14,3 bar** > 10 bar | **5,6 bar** < 10 bar |
| Débit maximal avec la pompe de 10 bar | ≈ 2,1 m³/h | > 6 m³/h |
| Marge de pression au débit nominal | −4,3 bar | +4,4 bar |

## 5. Vérification analytique
Variables : $R$ est le rayon du tuyau ; $\tau_w$ la contrainte de cisaillement à la paroi ; $\dot\gamma(\tau) = \left((\tau - \tau_y)/K\right)^{1/n}$ le taux de cisaillement pour une contrainte $\tau > \tau_y$ ; $r_p$ le rayon du bouchon.

Pour un fluide de Herschel-Bulkley dans un tube, le débit s'écrit exactement :

$$Q = \frac{\pi R^3}{\tau_w^3}\int_{\tau_y}^{\tau_w} \tau^2\,\dot\gamma(\tau)\,d\tau, \qquad \Delta p = \frac{2\,\tau_w\,L}{R}, \qquad r_p = \frac{\tau_y}{\tau_w}\,R$$

On cherche la valeur de $\tau_w$ qui donne $Q$ = 6 m³/h :

| Grandeur | DN50 : analytique / COMSOL | DN80 : analytique / COMSOL |
|---|---|---|
| Contrainte à la paroi $\tau_w$ | 359 Pa | 226 Pa |
| Rayon du bouchon $r_p$ | 5,6 mm | 14,1 mm |
| Perte de charge sur 50 m | 14,37 / 14,26 bar | 5,66 / 5,58 bar |

Le calcul exact et COMSOL diffèrent de moins de 1,5 %. L'écart vient de la régularisation de Papanastasiou, qui rend la pâte très légèrement fluide sous le seuil.

Calcul reproductible : [verification_analytique.py](verification/verification_analytique.py)

## 6. Préconisations
- **Dimensionner une ligne de pâte sur sa rhéologie, pas avec les règles de l'eau** : mesurer $\tau_y$, $K$ et $n$ au rhéomètre, puis calculer la perte de charge comme ci-dessus.
- **DN80** pour cette ligne : 5,6 bar au débit nominal, soit 44 % de marge sous la limite de la pompe. La marge absorbe les variations de la pâte (le seuil augmente quand elle sèche ou refroidit) et le redémarrage après un arrêt.
- **Prévoir les pertes singulières** (coudes, vannes), non modélisées ici, et une soupape de sécurité sur la pompe.
- **Suite de l'étude** : simuler un redémarrage après arrêt (pâte restée au repos) et l'effet d'un coude.

## 7. Conclusion
- **Cause** : dans le DN50, la pâte à seuil demande 14,3 bar pour passer 6 m³/h, au-delà des 10 bar de la pompe, qui plafonne vers 2 m³/h.
- **Solution** : tuyau DN80, avec 5,6 bar au débit nominal, la même pompe et la même pâte.
- **Vérification** : la solution exacte de Herschel-Bulkley retrouve les pertes de charge de COMSOL à 1,5 % près.

## Annexe : refaire l'étude dans COMSOL, clic par clic
1. **Assistant de modèle** › **2D axisymétrique** › Écoulement de fluide › Écoulement monophasique › **Écoulement laminaire** › *Stationnaire*. Unité de longueur : mm.
2. **Définitions globales › Paramètres** › *Charger depuis un fichier* : [parametres.txt](comsol/parametres.txt).
3. **Géométrie › Rectangle** : largeur `D/2`, hauteur 2 000 mm, coin en (0, 0). Cliquer sur **Construire tout**.
4. **Écoulement laminaire › Propriétés du fluide** :
   - masse volumique *Définie par l'utilisateur* : `rhop` ;
   - viscosité dynamique *Définie par l'utilisateur* : `tauy*(1-exp(-mr*spf.sr))/max(spf.sr,1e-6[1/s])+K*max(spf.sr,1e-2[1/s])^(nn-1)`.
5. Clic droit sur **Écoulement laminaire** :
   - **Entrée** sur le bord du bas, *Vitesse normale* = `fq*Q/(pi*D^2/4)` ;
   - **Sortie** sur le bord du haut, pression 0.
6. **Définitions › Couplages de composante › Moyenne** sur le bord d'entrée (nommée `aI`).
7. **Maillage › Cartographié** :
   - *Distribution* sur le bord d'entrée : 40 éléments, rapport 8, resserrés vers la paroi ;
   - *Distribution* sur la paroi : 200 éléments.
8. **Étude › Stationnaire** › *Extension de l'étude* › cocher *Balayage auxiliaire*, paramètre `fq` = `0.125 0.25 0.375 0.5 0.625 0.75 0.875 1`. Cliquer sur **Calculer** (moins d'une minute).
9. **Résultats** :
   - *Groupe de graphiques 1D › Global* : `25*aI(p)/1[bar]` en fonction de `fq*6` ;
   - *Révolution 2D* (270°) › *Surface* de `spf.U` et de `log10(spf.mu/1[Pa*s])` ;
   - *Ligne de coupe 2D* à z = 1 000 mm › *Graphique linéaire* de `spf.U`.
10. **Solution** : mettre `D` = 80 mm et recalculer.

Modèles COMSOL : conservés sur le poste de travail. Toutes les images sont des exports COMSOL ; seuls les titres et les étiquettes ont été ajoutés.
