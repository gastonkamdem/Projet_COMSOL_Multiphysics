# Analyse et optimisation d’une chape métallique

## État de validation

Ce dossier contient la géométrie initiale reconstruite à partir du modèle tutoriel COMSOL et une variante renforcée. Les valeurs du tableau de comparaison ci-dessous proviennent d’une exécution stationnaire COMSOL antérieure qui a été confirmée et évaluée par les objets `MaxVolume` du modèle.

Lors de la reprise, COMSOL a lancé à nouveau l’étude optimisée avec 1 320 279 degrés de liberté. Le solveur PARDISO a progressé, puis le serveur MCP a répondu `Not_connected_to_a_server` avant que son message de fin puisse être récupéré. Le MPH a ensuite grandi à 86,9 Mo; son archive contient des blocs de maillage et de solution. Ces données ne peuvent pas être attribuées avec certitude au recalcul, donc le fichier n’est pas présenté comme une solution finale vérifiée.

Les réductions numériques indiquées sont des résultats observés lors de l’exécution précédente. Elles restent provisoires comme comparaison de conception tant que l’équivalence physique des sélections de frontière et la convergence de maillage ne sont pas validées. Aucun résultat de masse, de déformation équivalente, de contrainte principale ou de facteur de sécurité n’est inventé.

## 1. Problème industriel

Une chape métallique en U transmet un effort par deux oreilles percées et un pont arrière. Les changements de section et les alésages peuvent produire des pics de contrainte; la rigidité de la liaison et la masse de la pièce doivent aussi être évaluées avant de retenir un renfort.

## 2. Objectifs d’ingénierie

- Reproduire la géométrie de référence visible dans les captures fournies.
- Évaluer la réponse statique linéaire de la conception initiale.
- Localiser les concentrations de contrainte et les zones de déplacement élevé.
- Tester une modification locale de géométrie en conservant le matériau et les charges définis dans le modèle source.
- Comparer les deux cas avec des données réellement calculées et signaler les contrôles encore nécessaires.

## 3. Conception initiale

La chape provient du modèle tutoriel COMSOL `bracket_static.mph` et de la géométrie importée `bracket_geometry.mphbin`. Elle reprend la forme en U de la capture de référence : deux oreilles latérales percées, un pont arrière et des raccordements entre les parois.

![Cartographie initiale de von Mises issue du modèle COMSOL](Results/Initial/von_Mises.png)

Cette image est un export existant du modèle initial. Elle ne contient pas encore la barre d’échelle et le titre explicite demandés; elle ne constitue pas la figure finale de présentation.

## 4. Modélisation numérique

| Réglage | Modèle |
|---|---|
| Physique | Solid Mechanics |
| Loi de matériau | Linear Elastic Material |
| Type d’étude | Stationary |
| Matériau | Structural steel, bibliothèque COMSOL |
| Modèle initial | Géométrie importée dans `Bracket_Initial.mph` |
| Variante | Géométrie initiale plus deux renforts extérieurs |

Le calcul est statique et linéaire. Les effets de contact, de plasticité, de fatigue et de grandes déformations ne sont pas inclus.

## 5. Propriétés du matériau

Les deux modèles utilisent l’entrée **Structural steel** de la bibliothèque COMSOL et la même loi élastique linéaire. Les valeurs numériques exactes de (E), ν, ρ et de la limite d’élasticité n’ont pas été relues depuis les MPH dans la session courante. Elles doivent être extraites du modèle avant de publier une fiche matériau chiffrée ou un facteur de sécurité.

La méthode de présentation est inspirée de la note de calcul [Clé mixte M8 en flexion](https://github.com/gastonkamdem/Projet_COMSOL_Multiphysics/tree/main/1_Statique_et_assemblages/cle_M8_flexion), qui relie le cas de charge, les conditions aux limites, le maillage, la carte de von Mises et le contrôle de tenue.

## 6. Conditions aux limites et chargement

Le modèle source fournit une contrainte fixe, deux chargements de frontière et les paramètres suivants :

| Paramètre | Valeur source |
|---|---:|
| Force (F_z) | −480 N |
| Moment (M_y) | 200 N·m |
| Appui | Fixed Constraint |
| Charges | Deux Boundary Load repris du modèle source |

Les mêmes caractéristiques de chargement et les mêmes nœuds de sélection ont été repris dans la variante. Comme la géométrie modifiée crée de nouvelles frontières, l’identité des faces réellement sélectionnées après reconstruction reste à vérifier. La stricte équivalence physique n’est donc pas encore certifiée.

## 7. Maillage et étude de convergence

Le modèle initial emploie le maillage du tutoriel, avec le paramètre de taille maximal `elSize = 6 mm`; son calcul stationnaire a résolu 224 037 degrés de liberté. Pour la variante, un maillage tétraédrique libre a été généré sur trois domaines. Le journal de la reprise indique 308 364 éléments de volume, une qualité minimale de 0,04366 et 1 320 279 degrés de liberté compilés.

Une vérification de convergence avec au moins trois tailles de maille n’a pas été achevée. Les valeurs maximales de contrainte peuvent dépendre de la finesse locale autour des alésages et des raccordements. Aucune conclusion de convergence n’est donc donnée.

## 8. Résultats de la conception initiale

Le solveur stationnaire initial a confirmé une solution. Les évaluations numériques disponibles sont :

| Grandeur | Résultat initial | Unité |
|---|---:|---|
| Contrainte maximale de von Mises | 429,325562 | MPa |
| Déplacement maximal | 0,314113542 | mm |
| Déformation équivalente maximale | À extraire | — |
| Contrainte principale maximale | À extraire | MPa |
| Masse | À extraire | kg |
| Facteur de sécurité | À extraire | — |

## 9. Faiblesses géométriques observées

La carte initiale disponible montre des pics locaux autour des alésages et au raccordement entre les oreilles et le pont arrière. Ce sont les zones à contrôler en priorité, en vérifiant que les pics persistent au raffinement du maillage et ne proviennent pas d’une singularité de condition aux limites.

Le déplacement maximal initial de 0,3141 mm constitue la référence de rigidité pour la comparaison. Les contraintes principales, la déformation et les zones de déplacement ne sont pas encore accompagnées de cartes annotées.

## 10. Modification géométrique étudiée

La variante testée ajoute deux blocs de renfort extérieurs aux oreilles. Chaque bloc a les dimensions géométriques **4 × 120 × 98 mm** dans le système de coordonnées du modèle. La modification vise à raidir les parois latérales et à redistribuer l’effort au voisinage des oreilles.

Il s’agit d’une variante candidate, pas d’un optimum démontré. Son intérêt doit être mis en balance avec l’augmentation de masse, la continuité des interfaces et la vérification des frontières chargées. Le choix de ces blocs ne doit pas être considéré comme définitivement justifié par les seuls maxima de contrainte et de déplacement.

## 11. Résultats de la variante renforcée

Lors de l’exécution antérieure confirmée, les évaluations COMSOL disponibles ont donné les valeurs ci-dessous. Le recalcul relancé pour enregistrer un MPH avec solution n’a pas pu être suivi jusqu’à son message de fin après la perte de connexion MCP.

| Grandeur | Variante renforcée | Unité |
|---|---:|---|
| Contrainte maximale de von Mises | 319,780052 | MPa |
| Déplacement maximal | 0,253459447 | mm |
| Déformation équivalente maximale | À extraire | — |
| Contrainte principale maximale | À extraire | MPa |
| Masse | À extraire | kg |
| Facteur de sécurité | À extraire | — |

## 12. Comparaison quantitative

Les évolutions sont calculées à partir des maxima COMSOL de l’exécution antérieure : ((Initial - Variante)/Initial × 100). Une valeur négative correspond à une baisse du maximum.

| Indicateur | Initial | Variante renforcée | Évolution |
|---|---:|---:|---:|
| Von Mises maximal | 429,325562 MPa | 319,780052 MPa | −25,5157 % |
| Déplacement maximal | 0,314113542 mm | 0,253459447 mm | −19,3096 % |
| Déformation équivalente maximale | À extraire | À extraire | Non calculée |
| Contrainte principale maximale | À extraire | À extraire | Non calculée |
| Masse | À extraire | À extraire | Non calculée |
| Facteur de sécurité | À extraire | À extraire | Non calculé |

![Comparaison des maxima mesurés dans les exécutions COMSOL précédentes](Results/Comparison/comparison_metrics.svg)

Les deux réductions sont des observations de calcul, mais ne suffisent pas à établir un gain de conception final sans masse, convergence et vérification des surfaces de charge.

## 13. Conclusions d’ingénierie

La variante renforcée a réduit les maxima de von Mises et de déplacement dans l’exécution antérieure mesurée. Le résultat suggère un gain local de rigidité, mais ne démontre ni l’allègement, ni le facteur de sécurité, ni la robustesse au maillage. Il faut confirmer les sélections physiques des deux cas, terminer le recalcul en cours, extraire les grandeurs manquantes et réaliser la convergence avant de qualifier le design d’optimisé.

La capture historique COMSOL fournie par l’utilisateur affiche environ 39,514 MPa et 50 427 degrés de liberté. Le modèle tutoriel v2027 reproduit ici utilise d’autres configurations de maillage ou de chargement et donne 429,326 MPa. La valeur de la capture historique n’a pas été mélangée aux tableaux de résultats de ce projet.

## 14. Compétences opérationnelles COMSOL

- Chargement et inspection d’un MPH et de sa géométrie importée.
- Construction et modification paramétrique d’une géométrie 3D par l’API Java COMSOL.
- Configuration de Solid Mechanics, Linear Elastic Material, conditions aux limites et charges.
- Génération du maillage tétraédrique et lecture de la qualité d’élément.
- Lancement d’une étude Stationary et lecture du journal du solveur.
- Évaluation numérique `MaxVolume` des maxima de von Mises et de déplacement.
- Préparation des cartographies avec titre, unité, barre d’échelle et palette lisibles : exports optimisés encore à produire après reconnexion.

## Fichiers

- `Models/Bracket_Initial.mph` — modèle initial conservé séparément.
- `Models/Bracket_Initial_Reconstructed.mph` — reconstruction de travail antérieure.
- `Models/Bracket_Optimise.mph` — géométrie renforcée et blocs de données de solution; la fin du recalcul n’a pas été confirmée dans le journal MCP.
- `Results/Initial/` — exports existants du modèle initial, sans légende finale.
- `Results/Optimized/` — réservé aux exports COMSOL de la variante.
- `Results/Comparison/` — CSV et graphique des deux maxima mesurés précédemment.
- `Images/` — exports destinés au README et au rapport; cartes finales à exporter.
- `Reports/linkedin_draft_fr.md` — brouillon de publication en français.
