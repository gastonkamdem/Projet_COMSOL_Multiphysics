// P04 : rendu COMSOL des images de l'animation d'atterrissage (Java Shell COMSOL, modèle P04v2_train_complet.mph chargé dans G).
// Contrainte : solid.mises de l'étude temporelle (dset2 = orifice fixe, dset3 = aiguille de dosage), au même instant t.
// Mouvement d'ensemble (cinématique, pas un calcul EF) : x1(t) avion et x2(t) roue, issus du modèle à 2 masses (comsol/serie_0.csv, serie_2.csv).
//   pièces liées à l'avion (fût, collier, tourillon, contrefiches)          : w - (h + x1)
//   pièces liées à la roue (tige, bagues de tige, essieu, jantes)           : w - (h + x2)
//   pneus (domaines 2, 3)                                                   : -(h + min(x2, Z))  -> écrasement sur la piste
//   bras du compas : interpolation linéaire en Z entre x1 (articulation fût) et x2 (articulation tige)
//   approche (t < 0) : h = v0 * t, v0 = 3,05 m/s, structure non chargée
// Une Surface par groupe de domaines (jeux de données Solution avec sélection), une Déformation à l'échelle 1.
interface Fr { String run(String cs, double t, String file); }
Fr fr = (cs, t, file) -> {
  String pg = "pa" + cs; double h = 0, x1 = 0, x2 = 0; int lvl = 1;
  if (t < 0) { h = 3050 * t; } else { int k = (int) Math.round(t / 0.005); lvl = k + 1; x1 = tab.get("x1" + cs)[k]; x2 = tab.get("x2" + cs)[k]; }
  double m = (x1 + x2) / 2;
  String[] gz = {"w-(" + (h + x1) + ")*1[mm]", "w-(" + (h + x2) + ")*1[mm]", "-(" + h + "+min(" + x2 + ",Z/1[mm]))*1[mm]",
    "w-(" + (h + x2) + "+(" + (m - x2) + ")*(Z/1[mm]-413)/275)*1[mm]", "w-(" + (h + m) + "+(" + (x1 - m) + ")*(Z/1[mm]-712)/254)*1[mm]", "w-(" + (h + m) + ")*1[mm]"};
  for (int i = 0; i < gN.length; i++) { G.result(pg).feature("s" + gN[i]).set("looplevel", "" + lvl); G.result(pg).feature("s" + gN[i]).feature("d").set("expr", new String[]{"u", "v", gz[i]}); }
  G.result(pg).run(); G.result().export("ia" + cs).set("pngfilename", file); G.result().export("ia" + cs).run(); return file; };
// Groupes de domaines : U = {1,6-14,22-26,36-38,43,45,46} (avion) ; L = {4,5,15-21,27-35,39-42} (roue) ; T = {2,3} (pneus) ; 44, 47 (bras du compas) ; 48-51 (articulation).
// Instants : -100 à -20 ms (pas 20 ms), puis 0 à 450 ms (pas 10 ms). Couleurs : RainbowLight, 0 à 400 MPa, identiques pour les deux cas.
