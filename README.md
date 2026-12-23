# Projet COMSOL Multiphysics

Je regroupe ici mes simulations par éléments finis réalisées sous COMSOL Multiphysics.
Chaque étude part d'un problème concret et suit la même démarche :

1. Construire ou importer le modèle 3D, puis le simplifier.
2. Définir les paramètres du problème (efforts, dimensions, bras de levier).
3. Affecter le matériau et définir la physique (conditions aux limites, chargements).
4. Mailler la géométrie (tétraèdres ou hexaèdres) et contrôler la qualité du maillage.
5. Lancer une analyse stationnaire ou dynamique selon les conditions d'utilisation.
6. Exploiter les champs de contraintes et de déformations (cartes de couleur, animations).
7. Confronter les résultats à un calcul analytique (RDM, théorie des vibrations).
8. Conclure par une décision mécanique et technologique, avec les précautions
   à prendre sur la validité de la prédiction.

## Projets

- [01 – Clé mixte M8 en flexion](01_statique_cle_M8) : statique linéaire, vérification RDM (écart 2 %).
- [02 – Console de tuyauterie DN200](02_console_tuyauterie) : flexion d'un support mural, plastification du dessin initial,
  deux solutions comparées (tôle épaissie, congé plein).
- [03 – Interaction rotor/stator d'un turbocompresseur](03_rotor_stator_turbo) : rotor de Jeffcott 3D sur paliers UCP204 suspendus (critique 9 530 tr/min, écart analytique 0,1 %), frottement aube/carter en dynamique explicite.
- [04 – Bride DN100 PN16 qui fuit (E02)](04_bride_etancheite) : assemblage boulonné 3D, précharge des vis, rotation de bride et serrage du joint,
  fuite à 18 bar expliquée ; solution optimisée (collerette, joint étroit, douilles d'allongement) étanche au-delà de 40 bar à précharge égale.
- [05 – Dent d'engrenage qui casse au pied (E16)](05_dent_engrenage) : paire pignon/roue complète avec contact, partage de charge calculé,
  contrainte au pied pendant l'engrènement, denture optimisée (sécurité en fatigue de 1,18 à 1,66).
