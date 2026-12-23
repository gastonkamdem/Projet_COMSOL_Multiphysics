# E12 : une presse hydraulique dont l'huile chauffe et perd de la pression

## Le contexte

Sur une presse hydraulique, **l'huile dépasse 70 °C en quelques heures** et le vérin ne reçoit pas toute la pression de la pompe. On a ajouté un refroidisseur, sans régler le fond du problème. La ligne de pression est en tube de petit diamètre, avec des coudes percés à angle vif dans des blocs forés.

## La problématique

> **Où passe la pression perdue entre la pompe et le vérin, pourquoi l'huile chauffe-t-elle, et quelle ligne choisir pour que cela cesse, au même débit ?**

## Pourquoi ce projet est intéressant

- La perte de charge, c'est de l'**énergie payée puis transformée en chaleur** : sur une machine qui tourne toute l'année, la facture et la durée de vie de l'huile en dépendent.
- La CFD montre ce qu'aucun capteur ne voit **à l'intérieur du tube** : le décollement de l'huile dans un coude vif, le jet, la zone morte.
- On apprend les gestes de base d'une étude CFD : mailler le **fluide** (pas le tube), régler une entrée et une sortie, mesurer une perte de charge, puis passer en instationnaire pour un démarrage.
- La démarche sert pour tout circuit de fluide : hydraulique, eau glacée, vapeur, process.

Pour découvrir la CFD : [présentation de la catégorie](../README.md).

## Ce qui a été modifié

Un tube de **plus grand diamètre**, avec des **coudes cintrés** au lieu des coudes vifs. Même huile, même débit, même pompe.

## Le résultat

![Vitesse de l'huile, problème et solution](results/E12_vitesse_probleme_solution.png)

*Coupe du tube, même échelle. À gauche : l'huile décolle dans le coude vif (zone bleue morte) et se plaque en jet contre la paroi extérieure. À droite : elle suit le coude sans décoller.*

| | Ligne d'origine | Ligne redimensionnée |
|---|---|---|
| Vitesse de l'huile | au-delà de la règle de l'art | dans la plage recommandée |
| Pression perdue dans la ligne | plusieurs bars | environ dix fois moins |
| Chaleur produite | l'huile dépasse 70 °C en moins de 3 h | échauffement négligeable |

![Pression le long du tronçon](results/E12_pression_ligne.png)

![Bilan de la ligne complète](results/E12_bilan_ligne.png)

**Au démarrage de la pompe**, l'huile au repos doit être accélérée : la pompe fournit un pic de pression, beaucoup plus fort quand la vitesse visée est grande.

![Démarrage de la pompe](results/E12_demarrage.gif)

*Calcul instationnaire du démarrage, au ralenti. Points noirs : particules d'huile transportées par l'écoulement calculé. En bas : pression d'entrée au cours du temps.*

## 1. Le modèle en un coup d'œil

![Conditions aux limites](results/E12_conditions_limites.png)

![Maillages](results/E12_maillages.png)

| Ce qu'on représente | Comment, dans COMSOL |
|---|---|
| L'huile dans un tronçon droit + coude + droit | le **volume de fluide** est maillé ; le tube d'acier ne l'est pas |
| La moitié du tube | **Symétrie** sur le plan de coupe |
| L'huile qui arrive d'une ligne établie | **Entrée** en écoulement pleinement développé, au débit de la pompe |
| La suite du circuit | **Sortie** à pression nulle (référence) |
| Le frottement sur la paroi | **Paroi** sans glissement (par défaut) |
| L'écoulement turbulent | interface **Écoulement turbulent, k-ε** |
| Le démarrage | même modèle, vitesse d'entrée en rampe douce et étude **Dépendant du temps** |

## 2. Refaire l'étude dans COMSOL, clic par clic

**Étape 1 : nouveau modèle**
Assistant de modèle › **3D** › Écoulement fluide › Écoulement monophasique › **Écoulement turbulent, k-ε** › Étude **Stationnaire** › Terminer.

**Étape 2 : paramètres**
`D` (diamètre intérieur), `Rc` (rayon du coude ; un coude vif se dessine avec deux cylindres qui se croisent), `Q` = 100 L/min, `U0` = `Q/(pi*D^2/4)`.

**Étape 3 : géométrie**
1. **Cylindre** de diamètre `D` et de longueur 0,30 m (amont).
2. Coude cintré : **Plan de travail** perpendiculaire, **Cercle** de diamètre `D`, puis **Révolution** de 90° autour d'un axe à `Rc`. Coude vif : deux cylindres qui se rejoignent à angle droit.
3. **Cylindre** aval de 0,50 m.
4. **Bloc** + **Intersection** pour ne garder que la moitié du tube. **Union** › Construire tout.

**Étape 4 : matériau**
Ajouter un matériau « huile » avec seulement la masse volumique et la viscosité dynamique de l'huile ISO VG 46 à sa température de service.

**Étape 5 : physique** (Écoulement turbulent)
1. **Entrée** : face d'entrée, *Écoulement pleinement développé*, vitesse moyenne `U0`.
2. **Sortie** : face de sortie, pression 0, cocher *Supprimer le refoulement*.
3. **Symétrie** : le plan de coupe.
4. La paroi reste en **Paroi** par défaut (fonctions de paroi).

**Étape 6 : maillage**
Maillage *Contrôlé par la physique*, taille *Fine* : COMSOL ajoute automatiquement des **couches limites** de prismes le long de la paroi. Resserrer avec une **Taille** locale dans le coude.

**Étape 7 : calcul et résultats**
1. Calculer.
2. **Surface** de la vitesse sur le plan de symétrie, même échelle pour les deux modèles.
3. **Plans de coupe** à quelques distances avant et après le coude ; **Moyenne surfacique** de `p` sur chacun. La pente avant et après donne le frottement ; l'écart entre les deux droites prolongées au coude donne la perte du coude.
4. Puissance perdue = perte de pression × débit. Extrapoler à la ligne réelle (longueur totale + nombre de coudes).

**Étape 8 : démarrage (optionnel)**
1. Paramètre `tr` = 0,05 s. Dans l'**Entrée**, vitesse moyenne `U0*flc2hs(t/tr-0.5,0.5)` : la vitesse passe de 0 à `U0` sans à-coup.
2. Ajouter une étude **Dépendant du temps**, de 0 à 0,3 s par pas de 5 ms ; utiliser un maillage plus grossier pour garder un temps de calcul de quelques minutes.
3. Résultats › **Suivi de particules** (Tracé de particules) lâchées à l'entrée, puis Export › Animation.

## 3. Vérifier son résultat

- **Tube droit** : la perte de pression par mètre doit retrouver la formule de Darcy-Weisbach avec le coefficient de Blasius (tube lisse turbulent) à environ 5 %. Script : [scripts/E12_analyse.py](scripts/E12_analyse.py).
- **Coude vif** : le coefficient de perte calculé doit tomber dans la fourchette des tables de pertes de charge.
- **Démarrage** : le pic de pression doit correspondre à la pression nécessaire pour accélérer la colonne d'huile (masse volumique × longueur × accélération), plus le frottement.
- Si la perte ne converge pas, vérifier que les tronçons droits sont assez longs pour que l'écoulement soit établi avant et après le coude.

## 4. À retenir pour le bureau d'études

- Dimensionner les lignes sur la **vitesse** : environ 0,5 à 1,5 m/s à l'aspiration, 2 à 4 m/s au retour, 3 à 5 m/s en pression.
- Remplacer les coudes vifs par des **coudes cintrés** (rayon au moins deux diamètres) ; dans les blocs forés, chanfreiner ou arrondir les intersections de perçages.
- Ne redimensionner le refroidisseur qu'**après** avoir réduit les pertes : il n'aura plus que la chaleur des organes à évacuer.
- Une ligne trop rapide fait aussi monter les pics de pression au démarrage : raccords, flexibles et limiteur vieillissent plus vite.
- Limites : viscosité constante, paroi lisse, huile incompressible (un coup de bélier demande un modèle compressible).

---

Modèles `E12_probleme.mph` et `E12_solution.mph` (sur le PC). Démarrage : [results/E12_demarrage.csv](results/E12_demarrage.csv). Figures et animation : dossier [scripts](scripts).
