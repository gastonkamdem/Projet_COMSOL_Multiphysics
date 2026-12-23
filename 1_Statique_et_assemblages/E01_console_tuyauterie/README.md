# Note de calcul – Console murale de tuyauterie DN200 (statique)

## 1. Objet
Vérifier la tenue d'une console en acier qui porte une tuyauterie d'eau le long d'un mur,
identifier la cause de sa déformation et proposer deux solutions de renforcement.

### Application industrielle
![Schéma de l'application](results/schema_application.png)

On trouve ce montage partout où une conduite longe un mur : **chaufferies, stations de pompage,
réseaux incendie, circuits d'eau de refroidissement**. Le tuyau est écarté du mur pour laisser la place
au calorifuge, au soudage et à l'entretien. Cet écart crée le bras de levier qui fait travailler la console.

### Problème mécanique
| Question | Réponse |
|---|---|
| Que se passe-t-il ? | L'aile de la console fléchit et garde une déformation permanente |
| Pourquoi ? | Le poids du tuyau agit à 300 mm du mur : il crée un moment de flexion repris par l'angle |
| Où ? | Dans le congé, entre l'aile horizontale et la platine |
| Quel risque ? | Tuyau qui s'affaisse, brides et soudures sollicitées, fuite, arrêt de l'installation |

## 2. Données d'entrée et hypothèses
- **Tuyauterie** : acier DN200 (diamètre extérieur 219,1 mm), pleine d'eau, 75 kg/m, une console tous les 5 m
  (l'usage courant limite cet écart à 5,8 m pour ce diamètre).
- **Chargement** : poids du tuyau, appliqué sur une bande de 40 mm sous le tuyau.
- **Conditions aux limites** :

| Zone | Condition | Signification physique |
|---|---|---|
| 4 trous de la platine | Encastrement | Chevilles M12 serrées |
| Dos de la platine | Appui en compression seule | Le béton pousse, mais ne retient pas |
| 2 trous de l'étrier | Libres | L'étrier ne travaille pas sous le poids seul |

- **Matériau** : acier S235, E = 210 GPa, ν = 0,30, Re = 235 MPa.
- **Comportement** : élastique linéaire, petites déformations, chargement statique.
- **Critères de dimensionnement** :
  - dans l'angle : von Mises ≤ Re / CS, avec un coefficient de sécurité cible **CS = 1,5**, soit 157 MPa ;
  - au bord des trous (pic très localisé) : von Mises ≤ Re, soit 235 MPa.

## 3. Modèle éléments finis
| Géométrie 3D (solution 2) | Maillage |
|---|---|
| ![Géométrie 3D](results/model_3D.png) | ![Maillage](results/maillage.png) |
| Pièce dessinée et paramétrée sous COMSOL | Tétraèdres libres, 258 783 DDL, raffinés dans le congé et autour des trous |

## 4. Résultats du dessin initial
![Contrainte de von Mises, dessin initial](results/avant_12mm.png)

Console en tôle de 12 mm, congé de 12 mm. L'échelle s'arrête à la limite élastique :
**toute la zone rouge foncé plastifie**. La contrainte atteint **σ_Sim = 332 MPa** dans l'angle, pour 235 MPa admissibles
avant plastification. L'aile descend de 8 mm sous le tuyau.

## 5. Justification analytique (RDM)
Modèle : poutre de section rectangulaire en flexion simple, encastrée au droit de la platine.

| Nom | Expression | Valeur | Description |
|---|---|---|---|
| ml | donnée | 75 kg/m | Masse linéique du tuyau plein d'eau |
| es | donnée | 5 m | Espacement entre deux consoles |
| g | donnée | 9,81 m/s² | Pesanteur |
| F | ml × es × g | 3 677 N | Charge reprise par une console |
| d | donnée | 300 mm | Distance entre le mur et l'axe du tuyau |
| ep | donnée | 12 mm | Épaisseur de l'aile |
| b | donnée | 150 mm | Largeur de la console |
| Length | d − ep | 288 mm | Bras de levier jusqu'à la section étudiée |
| Mf | F × Length | 1 059 N·m | Moment fléchissant |
| c | ep / 2 | 6 mm | Distance fibre neutre – fibre extrême |
| I | b × ep³ / 12 | 2,16 × 10⁻⁸ m⁴ | Moment quadratique |
| σ_RDM | Mf × c / I | 294 MPa | Contrainte normale maximale |
| σ_Sim | relevé COMSOL | 332 MPa | Contrainte de von Mises dans le congé |
| ε | \|σ_Sim − σ_RDM\| / σ_RDM | 12,7 % | Écart simulation / théorie |

La théorie dépasse déjà la limite élastique. COMSOL donne une valeur plus élevée, car il voit la
**concentration de contrainte dans le congé**, que la RDM ignore.
Avec un congé plus doux, l'écart tombe à 3,3 % (solution 1) et 3,9 % (solution 2) : le modèle est validé.

Calcul reproductible : [verification_analytique.py](verification/verification_analytique.py)

## 6. Solutions étudiées
Contrainte fonctionnelle : **le renfort ne doit gêner ni le tuyau, ni l'étrier, ni le serrage des chevilles.**

| Solution 1 – Épaissir la tôle | Solution 2 – Congé plein côté charge |
|---|---|
| ![Solution 1](results/solution1_18mm.png) | ![Solution 2](results/solution2_conge_plein.png) |
| Tôle de 18 mm, congé de 24 mm | Tôle de 14 mm, congé de 130 mm sous la charge et 60 mm sur la platine |

| Nom | Expression | Initial | Solution 1 | Solution 2 |
|---|---|---|---|---|
| σ_angle | relevé COMSOL | 332 MPa | 132 MPa | **122 MPa** |
| CS | Re / σ_angle | 0,71 | 1,78 | **1,93** |
| σ_trou | relevé COMSOL, bord du trou d'étrier | 252 MPa | 120 MPa | 193 MPa |
| F_adm | effort respectant les deux critères | **1 737 N** | **4 355 N** | **4 480 N** |
| Flèche | relevé COMSOL, sous le tuyau | 8,0 mm | 2,2 mm | 2,1 mm |
| Masse | volume × 7 850 kg/m³ | 10,5 kg | 15,7 kg | **14,1 kg** |
| Verdict | F_adm ≥ 3 677 N | **Non conforme** | **Conforme** | **Conforme** |

**Pourquoi ça marche ?**
- **Solution 1** : la contrainte de flexion varie en σ = 6·Mf / (b·ep²). Passer de 12 à 18 mm la divise par plus de 2.
- **Solution 2** : la matière est ajoutée là où le moment est le plus fort, et l'effort tourne progressivement
  vers la platine. L'angle n'est plus le point faible. Le trou d'étrier le devient : c'est lui qui impose 14 mm,
  car en 12 mm il atteindrait 247 MPa.

## 7. Préconisations
**Solution retenue – congé plein côté charge (solution 2)** : la charge est supportée avec 1,6 kg d'acier en moins
par console que la solution 1. Sur 100 m de réseau, soit 20 consoles, le gain est d'environ 32 kg.

**Alternative – tôle de 18 mm (solution 1)** : à choisir pour une petite série, car elle ne demande qu'une tôle plus épaisse
et un pliage ou une soudure classiques.

**Mise en œuvre**
- **Fabrication du congé plein** : pièce forgée, moulée ou mécano-soudée puis meulée, sans arête vive.
- **Platine** : chevilles basses remontées de 60 à 110 mm pour rester accessibles.
- **Trou d'étrier** : ébavurer et chanfreiner, c'est le nouveau point critique.
- **Corrosion** : galvanisation à chaud, et bande élastomère entre le tuyau et la console.
- **Maintenance** : contrôler la flèche de l'aile et le serrage des chevilles lors des visites.

## 8. Conclusion
- La console de 12 mm **plastifie dès 2 605 N**, alors que le tuyau plein d'eau en pèse 3 677 : elle se déforme en service normal.
- Les **deux solutions sont conformes** : la contrainte dans l'angle est divisée par 2,5 (tôle épaissie) et par 2,7 (congé plein).
- Le **congé plein** offre le meilleur compromis entre tenue et masse, sans gêner la fonction de la console.

### Limites de l'étude
- Le calcul est élastique : 332 MPa prouve la plastification, mais n'est pas la contrainte réelle après écoulement.
- Étude de convergence du maillage à réaliser pour confirmer les valeurs au bord des trous.
- Séisme, dilatation du tuyau et tenue des chevilles dans le béton à vérifier avant toute fabrication.
