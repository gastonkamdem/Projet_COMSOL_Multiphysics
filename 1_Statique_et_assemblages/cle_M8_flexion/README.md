# Clé M8 : un outil qui se tord quand l'opérateur force

Un fabricant veut une clé mixte M8 bon marché en acier courant. Sur le terrain, un mécanicien tire fort pour débloquer un écrou grippé : la clé ne doit ni se tordre ni casser.

> **La clé tient-elle l'effort d'un opérateur qui force, avec une marge de sécurité, et sinon que changer ?**

**Pourquoi c'est intéressant :** c'est la validation de pièce la plus courante en bureau d'études produit : une charge d'usage, une marge, un verdict.

## Le modèle

![Géométrie](results/model_3D.jpg)

## Les conditions aux limites

![Conditions aux limites](results/maillage.jpg)

| Où | Dans COMSOL |
|---|---|
| Faces de la fourche en contact avec l'écrou | Contrainte fixe |
| Face en bout de manche (la main) | Charge sur la frontière, force totale |

## Le résultat

![Acier courant](results/von_mises_acier.png)
![Acier 50CrV4](results/von_mises_CrV.png)

En acier courant, le raccordement manche / tête atteint la limite élastique : **non conforme**. En acier allié 50CrV4 trempé-revenu, même géométrie, le manche reste sous la moitié de sa limite : **conforme**.

## Refaire l'étude

1. Assistant de modèle › 3D › **Mécanique du solide** › Stationnaire.
2. Géométrie › Importer le fichier CAO de la clé, puis Construire tout.
3. Matériau : Structural steel (puis 50CrV4 pour la solution).
4. Conditions aux limites comme dans le tableau.
5. Maillage tétraédrique Fin, plus fin au raccordement manche / tête.
6. Calculer ; tracer la contrainte de von Mises, échelle bornée à la limite du matériau.
7. Vérifier avec la formule de poutre (script [verification_analytique.py](verification/verification_analytique.py)) : même ordre de grandeur.

## À retenir

- Changer de matériau garde la géométrie : c'est le choix des fabricants.
- Épaissir le manche marche aussi, mais alourdit la clé et gêne l'accès aux écrous.
- Augmenter le rayon de raccordement manche / tête dans tous les cas.
