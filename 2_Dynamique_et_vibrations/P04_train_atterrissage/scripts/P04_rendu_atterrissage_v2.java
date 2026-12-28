// P04 v2 : images COMSOL de l'animation d'atterrissage (Java Shell, modèle P04v2_train_complet.mph chargé dans G).
// Aucun calcul relancé : on relit les solutions temporelles dset2 (orifice fixe) et dset3 (aiguille de dosage).
// Groupes de domaines (jeux de données Solution avec sélection) :
//   FUT {9-13}, UR {1,6,7,8,14,22-26,36-38,43,45,46}  -> suivent l'avion (x1)
//   TIG {16-21}, LR {15,27-35,39-42}, RIM {4,5}        -> suivent la roue (x2)
//   TYR {2,3} pneus : -(h + min(x2, Z))  -> écrasement sur la piste ;  A44, A47, AP : compas (interpolation x1/x2)
// Couleurs : solid.mises, RainbowLight, 0 à 300 MPa (pièces acier) ; jantes et pneus : texture d'affichage (GrayScale) :
//   pneu noir à 4 rainures circonférentielles, jante gris aluminium à 5 ajours, moyeu ; rotation d'affichage theta = V t / R, V = 70 m/s (décor).
// Vues : "wI" isométrique (caméra (3900,-1800,1550) mm -> (0,0,1000), angle 30°) ; "wL" latérale ((150,-5800,950) -> (0,0,1000), 24°, roues transparentes 0,65).
// Export PNG 900 x 900 à fond transparent ; la piste et le ciel sont ajoutés ensuite par P04_scene_piste.py (même caméra).
interface Fr2 { String run(String vw, String cs, double t, String file); }
String RR = "sqrt(X^2+(Z-380[mm])^2)", PH = "atan2(Z-380[mm],X)";
Fr2 fr2 = (vw, cs, t, file) -> {
  double h = 0, x1 = 0, x2 = 0; int lvl = 1;
  if (t < 0) { h = 3050 * t; } else { int k = (int) Math.round(t / 0.005); lvl = k + 1; x1 = tab.get("x1" + cs)[k]; x2 = tab.get("x2" + cs)[k]; }
  double m = (x1 + x2) / 2, th = (t > 0 ? 70.0 * t / 0.38 : 0.0);
  java.util.Map<String, String> gz = new java.util.HashMap<>();
  gz.put("U", "w-(" + (h + x1) + ")*1[mm]"); gz.put("L", "w-(" + (h + x2) + ")*1[mm]"); gz.put("T", "-(" + h + "+min(" + x2 + ",Z/1[mm]))*1[mm]");
  gz.put("a44", "w-(" + (h + x2) + "+(" + (m - x2) + ")*(Z/1[mm]-413)/275)*1[mm]"); gz.put("a47", "w-(" + (h + m) + "+(" + (x1 - m) + ")*(Z/1[mm]-712)/254)*1[mm]"); gz.put("AP", "w-(" + (h + m) + ")*1[mm]");
  String TH = "(" + th + ")";
  String tyre = "if(" + RR + ">365[mm],0.10-0.085*((abs(abs(Y)-190[mm])<7[mm])+(abs(abs(Y)-230[mm])<7[mm])+(abs(abs(Y)-270[mm])<7[mm])+(abs(abs(Y)-310[mm])<7[mm])),0.07+0.09*(abs(" + RR + "-300[mm])<4[mm])+0.12*(abs(" + RR + "-335[mm])<12[mm])*(cos(8*(" + PH + "-" + TH + "))>0.93))";
  String rim = "if(" + RR + "<60[mm],0.42,if((" + RR + ">95[mm])*(" + RR + "<150[mm])*(cos(5*(" + PH + "-" + TH + "))>0.55),0.13,if((abs(" + RR + "-78[mm])<7[mm])*(cos(10*(" + PH + "-" + TH + "))>0.92),0.30,if(abs(" + RR + "-190[mm])<5[mm],0.55,0.80))))";
  G.result("vv").set("view", "w" + vw); G.result("vv").set("data", cs.equals("P") ? "dset2" : "dset3");
  for (int i = 0; i < GN2.length; i++) { String f = GN2[i]; G.result("vv").feature(f).set("data", "e" + cs + f); G.result("vv").feature(f).set("looplevel", "" + lvl);
    G.result("vv").feature(f).feature("d").set("expr", new String[]{GK[i].equals("T") ? "0" : "u", GK[i].equals("T") ? "0" : "v", gz.get(GK[i])});
    if (f.equals("TYR")) G.result("vv").feature(f).set("expr", tyre); if (f.equals("RIM")) G.result("vv").feature(f).set("expr", rim);
    if (f.equals("TYR") || f.equals("RIM")) G.result("vv").feature(f).feature("tr").active(vw.equals("L")); }
  G.result("vv").run(); G.result().export("xv").set("pngfilename", file); G.result().export("xv").run(); return file; };
// Instants : -100 à -20 ms (pas 20 ms, approche à 3,05 m/s), puis 0 à 450 ms (pas 10 ms).
