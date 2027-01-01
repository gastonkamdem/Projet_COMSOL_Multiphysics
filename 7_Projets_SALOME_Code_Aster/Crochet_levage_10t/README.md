# Crochet de levage 10 t : pourquoi il s'ouvre à l'épreuve (Code_Aster)

![Montée en charge jusqu'à l'épreuve : problème à gauche, solution à droite](animations/crochet_probleme_solution.gif)

*Animation : contraintes de von Mises calculées par Code_Aster pendant la montée en charge jusqu'à l'épreuve (196 kN). La charge est transmise par une barre Ø80 en contact avec le bec. La déformée est amplifiée 20 fois. Vidéo : [crochet_probleme_solution.mp4](animations/crochet_probleme_solution.mp4).*

## 1. Le problème
Un crochet de grue de BTP, charge maximale d'utilisation (CMU) 10 t, doit passer une **épreuve à 2 × CMU (196 kN) sans déformation permanente**. Le crochet d'origine, à section ronde, garde une ouverture résiduelle après l'épreuve et le fond du bec est marqué par l'élingue.

> **Question technique** : où et pourquoi le crochet plastifie-t-il, et quelle forme de section tient l'épreuve, à masse égale ?

Le crochet est **de ma conception**. La charge est transmise par une barre ronde Ø80, qui représente une maille ou un anneau d'élingue. La barre se pose au fond du bec sans le traverser et passe dans l'ouverture du crochet avec 16 mm de jeu.

## 2. Données et hypothèses
| Grandeur | Valeur |
|---|---|
| Crochet | tige verticale, col en S, bec de rayon moyen 95 mm, intrados Ø120, ouverture 96 mm, œil Ø54 |
| Problème | section ronde Ø70 (aire 3 848 mm², 22,2 kg) |
| Solution | section trapézoïdale : 64 mm côté intérieur, 32 mm côté extérieur, hauteur 80 mm (aire 3 840 mm², 22,4 kg) |
| Barre de charge | Ø80, acier 42CrMo4, élastique |
| Acier du crochet | 34CrMo4 trempé-revenu : $E$ = 210 GPa, $\nu$ = 0,3, $R_e$ = 550 MPa, écrouissage linéaire 2 000 MPa |
| Charge | épreuve $F$ = 2 × CMU = 196,2 kN, puis déchargement |

## 3. Modèle Code_Aster
| Géométrie : problème et solution, avec la barre Ø80 | Maillage |
|---|---|
| ![](images/croc_geometrie.png) | ![](images/croc_maillage.png) |

![Conditions aux limites](images/croc_conditions_limites.png)

| Sélection sur le modèle | Condition | Commande Code_Aster |
|---|---|---|
| Demi-trou haut de l'œil (bleu) | encastrement (liaison au moufle) | `DDL_IMPO` DX = DY = DZ = 0 |
| Plan médian (vert) | symétrie : demi-modèle | `DDL_IMPO` DZ = 0 |
| Face d'extrémité de la barre (rouge) | descente imposée, puis retour à zéro | `DDL_IMPO` DY × `FONC_MULT` |
| Barre / fond du bec | contact sans frottement | `DEFI_CONTACT` formulation discrète |
| Variante « force » | la même charge répartie sur la zone d'appui, sans barre | `FORCE_FACE` |

Maillage : tétraèdres quadratiques (TETRA10), 5 mm dans le bec, 12 mm ailleurs (66 000 à 69 000 nœuds). Calcul : `STAT_NON_LINE`, plasticité `VMIS_ISOT_LINE`.

## 4. Diagnostic : le crochet d'origine
![Crochet rond à l'épreuve : modèle avec contact à gauche, avec force répartie à droite](images/croc_rond_contact_vs_force.png)

*Même crochet rond, même effort : à gauche la barre Ø80 en contact (192 kN), à droite la force répartie équivalente (196 kN).*

- **Section critique** : le flanc intérieur du bec, côté tige, à la hauteur du centre du bec. La charge y crée une flexion de bras de levier 95 mm, qui tend fortement l'intrados.
- **Première plastification à 130 kN**, soit 1,33 × CMU seulement. À l'épreuve, l'intrados dépasse $R_e$ (590 MPa) et plastifie (déformation plastique 0,17 %). Après déchargement, il reste une **ouverture permanente** du crochet : l'épreuve est ratée.
- **Contact** : la barre ronde touche la section ronde sur une très petite surface. Le fond du bec s'écrase localement (déformation plastique 4,5 %) : c'est le marquage observé. Le modèle « force répartie » ne le voit pas, mais il donne la même contrainte dans la section critique (590 MPa contre 588 MPa avec contact) : pour vérifier la section critique, la force suffit ; pour vérifier l'appui, le contact est indispensable.

## 5. Vérification à la main (poutre courbe de Winkler-Bach)
Variables : $F$ l'effort, $A$ l'aire de la section, $R$ le rayon de son centre de gravité, $r_n = A / \int \mathrm{d}A/r$ le rayon de l'axe neutre, $e = R - r_n$, $M = F\,R$ le moment, $r_i$ = 60 mm le rayon de l'intrados.

$$\sigma_{intrados} = \frac{F}{A} + \frac{M\,(r_n - r_i)}{A\,e\,r_i}$$

| À 196 kN, en élasticité | Problème (rond) | Solution (trapèze) |
|---|---|---|
| $R$ / $r_n$ / $e$ | 95,0 / 91,7 / 3,34 mm | 95,6 / 90,2 / 5,33 mm |
| Winkler-Bach | 816 MPa | 512 MPa |
| Code_Aster (pente élastique extrapolée) | 831 MPa (+1,8 %) | 555 MPa (+8 %) |

L'écart est plus grand pour le trapèze : sa large face intérieure se déforme dans sa largeur, ce qui concentre la contrainte au milieu de la face ; la théorie des poutres courbes ne le voit pas. Script : [winkler.py](scripts/winkler.py).

## 6. Solution : section trapézoïdale, même masse
La cause est le déséquilibre de la section ronde : dans une poutre courbe, l'axe neutre se décale vers l'intérieur, et l'intrados, peu large, concentre la traction. La solution garde la même quantité d'acier mais la place **côté intérieur** : section trapézoïdale de 64 mm de large à l'intrados et 32 mm à l'extrados, sur 80 mm de hauteur. C'est la forme des crochets forgés normalisés.

Même barre, même ouverture, même charge, même acier : seule la section change (voir la géométrie au §3).

## 7. Comparaison problème / solution
| Von Mises à l'épreuve (barre en contact) | Zone d'appui : déformation plastique |
|---|---|
| ![](images/croc_contact_vm_196kN.png) | ![](images/croc_contact_plastique.png) |

| Von Mises à l'épreuve (force répartie) | Déformation plastique restant après l'épreuve |
|---|---|
| ![](images/croc_force_vm_196kN.png) | ![](images/croc_force_p_residuelle.png) |

| Grandeur (Code_Aster) | Problème (rond) | Solution (trapèze) |
|---|---|---|
| Masse | 22,2 kg | 22,4 kg (+0,9 %) |
| Première plastification de la section critique | 130 kN (1,33 × CMU) | **194 kN (1,98 × CMU)** |
| Contrainte de la section critique à l'épreuve | 590 MPa, plastifiée (0,17 %) | 555 MPa en surface, **aucune plastification** |
| Ouverture du crochet à l'épreuve | +1,71 mm | +1,13 mm (−34 %) |
| Ouverture permanente après l'épreuve | +0,04 mm | 0 |
| Marquage du fond du bec (contact) | 4,5 % de déformation plastique | 0,35 %, sur l'arête de la face seulement |

![Contrainte dans la section critique](images/croc_courbe_contrainte.png)

![Ouverture du crochet](images/croc_courbe_ouverture.png)

*Courbes tracées en Python à partir des résultats Code_Aster. Le modèle avec contact a été poussé un peu au-delà de 196 kN (222 kN pour le rond, 272 kN pour le trapèze) ; les valeurs du tableau sont lues au pas le plus proche de 196 kN (192 kN pour le rond).*

## 8. Conclusion
- **Cause** : la section ronde place trop peu d'acier à l'intrados. Le crochet plastifie dès 1,33 × CMU et sort de l'épreuve ouvert et marqué.
- **Solution** : une section trapézoïdale, large côté intérieur, pour la même masse. La première plastification passe à 1,98 × CMU : l'épreuve est tenue, et l'ouverture sous charge baisse d'un tiers.
- **Préconisations** : arrondir les arêtes de la face intérieure (rayon 5 mm environ) pour supprimer le petit marquage sur l'arête ; ce congé n'a pas été calculé. La marge à l'épreuve est faible (194 kN pour 196 kN) : c'est le principe même de l'épreuve, qui doit rester juste sous la limite élastique.
- **Limites** : pas de frottement, pas de fatigue, un seul cas de charge (barre au fond du bec).

## Annexe : refaire l'étude dans SALOME-MECA
1. Copier les dossiers [code_aster](code_aster) et [code_aster_solution](code_aster_solution). Dans chaque `.export`, adapter le chemin `C:\Users\admin\...`.
2. Ouvrir *SALOME-MECA 2025 Shell*, aller dans le dossier, puis lancer par exemple :
   `C:\SALOME-MECA\2025\W64\CODE_ASTER_17.4\bin\run_aster.bat crochet_rond_contact.export`
   (compter une heure pour le contact, dix minutes pour la force répartie).
3. Dans SALOME-MECA, module **ParaVis** : *File › Open* le fichier `.rmed` ; filtre **Warp By Vector** sur `DEPL` (facteur 20) ; colorer par `SIEQ_NOEU` composante `VMIS` ; le bouton *Next Frame* fait défiler les pas de charge. `VARI_NOEU` composante `V1` donne la déformation plastique.
4. Le fichier `.resu` donne, à chaque pas, l'effort (réaction à l'œil, à multiplier par 2 pour le modèle complet), la contrainte maximale et la déformation plastique maximale.

La géométrie et le maillage sont générés par [geo_crochet.py](scripts/geo_crochet.py) (gmsh) puis [msh2mail.py](scripts/msh2mail.py). Les fichiers de commandes viennent de [gen_comm_croc.py](scripts/gen_comm_croc.py). Le post-traitement et les images viennent de [post_croc.py](scripts/post_croc.py), [render_croc.py](scripts/render_croc.py) et [anim_croc.py](scripts/anim_croc.py) (ParaView).

*Calculs réalisés avec Code_Aster 18.1 (Linux). Les fichiers `.export` sont écrits pour la version 17.4 de SALOME-MECA 2025 sous Windows ; les calculs restent à relancer sur cette version pour comparaison.*
