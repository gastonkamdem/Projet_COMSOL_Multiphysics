# E01 : une console murale qui plie sous le poids d'un tuyau

## Le contexte

![Schéma de l'application](results/schema_application.png)

Dans une chaufferie, une conduite d'eau DN200 longe un mur, posée sur des consoles en acier tous les 5 m. Quelques semaines après la mise en eau, l'équipe de maintenance constate que **l'aile des consoles s'est affaissée** et ne revient plus en place. Le tuyau descend, les brides et les soudures voisines travaillent.

On retrouve ce montage partout : chaufferies, stations de pompage, réseaux incendie, eau de refroidissement.

## La problématique

> **Pourquoi la console se déforme-t-elle définitivement, et comment la renforcer sans gêner le tuyau, l'étrier ni le serrage des chevilles ?**

## Pourquoi ce projet est intéressant

- C'est le **premier calcul qu'on demande à un jeune ingénieur en bureau d'études** : une pièce simple, une charge connue, un verdict conforme / non conforme.
- Il montre l'apport de la simulation face à la RDM : la formule de poutre donne l'ordre de grandeur, COMSOL voit en plus la **concentration de contrainte dans l'angle**.
- On compare deux solutions réalistes (épaissir ou ajouter de la matière au bon endroit) sur la tenue **et** sur la masse.

## Ce qui a été modifié

| Solution 1 : tôle plus épaisse | Solution 2 : congé plein côté charge |
|---|---|
| ![Solution 1](results/solution1_18mm.png) | ![Solution 2](results/solution2_conge_plein.png) |

Même tuyau, même mur, mêmes chevilles, même charge. Seule la forme de la console change.

## Le résultat

![Dessin initial](results/avant_12mm.png)

*Dessin initial : l'échelle s'arrête à la limite élastique ; toute la zone rouge foncé plastifie.*

| | Initial | Solution 1 | Solution 2 |
|---|---|---|---|
| Angle de la console | plastifie | conforme | conforme, meilleure marge |
| Masse | référence | la plus lourde | plus légère que la solution 1 |
| Verdict | **non conforme** | conforme | **retenue** |

**Pourquoi ?** Le tuyau est écarté du mur : son poids agit au bout d'un bras de levier et plie l'aile dans l'angle. Épaissir divise la contrainte de flexion ; le congé plein met la matière exactement là où le moment est maximal, et fait tourner l'effort progressivement vers la platine.

## 1. Le modèle en un coup d'œil

| Géométrie | Maillage |
|---|---|
| ![Géométrie 3D](results/model_3D.png) | ![Maillage](results/maillage.png) |

| Ce qu'on représente | Comment, dans COMSOL |
|---|---|
| La console (platine + aile) | un solide 3D dessiné et paramétré dans COMSOL |
| Les 4 chevilles dans le mur | **Contrainte fixe** sur les 4 trous de la platine |
| Le béton qui pousse mais ne retient pas | appui en compression seule au dos de la platine |
| Le poids du tuyau plein d'eau entre deux consoles | **Charge sur la frontière** répartie sur une bande sous le tuyau |
| L'acier | S235, élastique linéaire |

## 2. Refaire l'étude dans COMSOL, clic par clic

**Étape 1 : nouveau modèle**
Fichier › Nouveau › Assistant de modèle › **3D** › Mécanique des structures › **Mécanique du solide** › Étude **Stationnaire** › Terminer.

**Étape 2 : paramètres** (Définitions globales › Paramètres 1)
`ep` = 12 mm (épaisseur), `b` = 150 mm (largeur), `d` = 300 mm (distance mur / axe du tuyau), `rc` = 12 mm (congé), `F` = masse linéique du tuyau plein × espacement des consoles × g.

**Étape 3 : géométrie**
1. **Plan de travail** dans le plan vertical : dessiner le profil en L avec deux **Rectangles** (platine et aile, épaisseur `ep`), **Union**, puis **Congé** de rayon `rc` dans l'angle intérieur.
2. **Extrusion** de la largeur `b`.
3. **Cylindres** pour les 4 trous de chevilles et les 2 trous d'étrier, puis **Différence**.
4. Une **Partition de faces** sous le tuyau pour créer la bande de charge (largeur 40 mm). Construire tout.

**Étape 4 : matériau**
Matériaux › Ajouter › Structural steel ; régler E = 210 GPa, ν = 0,3.

**Étape 5 : physique** (Mécanique du solide)
1. **Contrainte fixe** : les 4 trous de la platine.
2. **Charge sur la frontière** : la bande sous le tuyau, type *Force totale*, direction −z, valeur `F`.
3. Les trous de l'étrier restent libres.

**Étape 6 : maillage**
Tétraèdres libres, taille *Plus fine* ; ajouter une **Taille** locale plus petite sur le congé et le bord des trous.

**Étape 7 : calcul et résultats**
1. Calculer.
2. Tracé **Surface** de `solid.mises`, échelle bornée à la limite élastique (235 MPa) : ce qui dépasse apparaît saturé.
3. **Évaluation ponctuelle** dans le congé et au bord du trou d'étrier pour relever les contraintes.
4. Solutions : modifier `ep` (solution 1) ou le profil du congé (solution 2), Construire tout, recalculer. Comparer avec la même échelle de couleurs.

## 3. Vérifier son résultat

- La **RDM** (poutre encastrée, moment = charge × bras de levier, contrainte = 6 × moment / (largeur × épaisseur²)) doit donner le même ordre de grandeur que COMSOL. Script : [verification/verification_analytique.py](verification/verification_analytique.py).
- COMSOL donne un peu plus que la RDM dans l'angle : c'est la concentration de contrainte du congé, que la formule de poutre ignore. Avec un congé plus doux, l'écart retombe à quelques pour cent.
- Raffiner le maillage dans le congé : la valeur relevée doit se stabiliser.

## 4. À retenir pour le bureau d'études

- **Solution retenue : congé plein côté charge**, plus légère que la tôle épaissie pour une meilleure marge. Alternative pour une petite série : tôle plus épaisse, fabrication classique.
- Le trou d'étrier devient le nouveau point critique : ébavurer et chanfreiner.
- Remonter les chevilles basses pour qu'elles restent accessibles.
- Galvaniser, et mettre une bande élastomère entre le tuyau et la console.
- Avant fabrication : vérifier aussi le séisme, la dilatation du tuyau et la tenue des chevilles dans le béton.

---

Le calcul est élastique : il prouve que l'angle plastifie, mais ne donne pas la contrainte réelle après écoulement (voir [E03](../E03_reservoir_fond) pour un calcul avec plasticité).
