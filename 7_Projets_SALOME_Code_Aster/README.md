# Projets SALOME-MECA (Code_Aster)

Ce dossier regroupe les études calculées avec **Code_Aster**, le solveur éléments finis libre d'EDF, distribué dans **SALOME-MECA 2025**. Elles suivent la même démarche que les études COMSOL du dépôt : le problème, les données, le modèle et ses conditions aux limites, le diagnostic, la vérification à la main, la solution recalculée dans les mêmes conditions, puis la conclusion.

| Étude | Problème traité | Résultat |
|---|---|---|
| [Pylône 500 kV](Pylone_500kV) | Quel vent fait tomber un pylône de ligne très haute tension ? | Ruine à 221 km/h par flambement du montant au pied ; pied élargi de 12 à 16 m : ruine repoussée à 260 km/h |

## Organisation de chaque étude
| Dossier | Contenu |
|---|---|
| `README.md` | la note de calcul |
| `code_aster/` | fichiers de commandes (`.comm`), maillage (`.mail`) et fichiers de lancement (`.export`) du modèle d'origine |
| `code_aster_solution/` | les mêmes fichiers pour la solution |
| `resultats/` | fichiers de résultats Code_Aster (`.resu`) |
| `scripts/`, `scripts_solution/` | génération de la géométrie, vérifications Eurocode, post-traitement et rendu ParaView |
| `images/`, `animations/` | figures et animations, toutes issues des résultats Code_Aster |

## Lancer un calcul
Ouvrir *SALOME-MECA 2025 Shell*, se placer dans le dossier `code_aster`, adapter les chemins du fichier `.export`, puis lancer :

```
C:\SALOME-MECA\2025\W64\CODE_ASTER_17.4\bin\run_aster.bat ruine.export
```

Le pylône a été calculé avec Code_Aster 18.1 (Linux). Les fichiers `.export` sont écrits pour la version 17.4 de SALOME-MECA 2025 sous Windows ; ce calcul reste à relancer sur cette version pour comparaison.
