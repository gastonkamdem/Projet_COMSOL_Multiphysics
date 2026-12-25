// ===== Bibliothèque JShell P02 v3 (reconstruite à partir du modèle v2 enregistré) =====
// 1) lecture des groupes de faces (gmsh PID par composant)
String DIR = "C:\\Users\\admin\\Desktop\\Projet_COMSOL_Multiphysic\\P02_fuselage_helicoptere\\";
String D3 = DIR+"v3\\";
java.util.LinkedHashMap<String,int[]> readG(String path) throws Exception {
  String s = new String(java.nio.file.Files.readAllBytes(java.nio.file.Paths.get(path)),"UTF-8");
  java.util.LinkedHashMap<String,int[]> m = new java.util.LinkedHashMap<>();
  java.util.regex.Matcher mt = java.util.regex.Pattern.compile("\"([^\"]+)\"\\s*:\\s*\\[([^\\]]*)\\]").matcher(s);
  while(mt.find()){ String[] p = mt.group(2).trim().isEmpty()? new String[0] : mt.group(2).split(",");
    int[] a = new int[p.length]; for(int i=0;i<p.length;i++) a[i]=Integer.parseInt(p[i].trim()); m.put(mt.group(1),a); }
  return m;
}
// 2) correspondance PID -> numéros de frontières COMSOL (sélections "ID n Importer")
java.util.Map<Integer,int[]> pidMap(ModelNode C){
  java.util.Map<Integer,int[]> m = new java.util.HashMap<>();
  for(String s:C.selection().tags()){ String l=C.selection(s).label();
    if(l.startsWith("ID ") && l.endsWith(" Importer")){ try{ m.put(Integer.parseInt(l.substring(3,l.length()-9).trim()), C.selection(s).entities()); }catch(Exception e){} } }
  return m;
}
java.util.LinkedHashMap<String,int[]> GB = new java.util.LinkedHashMap<>();   // groupe -> frontières
int[] uni(String... gs){ java.util.TreeSet<Integer> t=new java.util.TreeSet<>(); for(String g:gs){ int[] e=GB.get(g); if(e!=null) for(int i:e) t.add(i);} return t.stream().mapToInt(Integer::intValue).toArray(); }
int[] allBut(String... ex){ java.util.Set<String> x=new java.util.HashSet<>(java.util.Arrays.asList(ex)); java.util.List<String> l=new java.util.ArrayList<>(); for(String g:GB.keySet()) if(!x.contains(g)) l.add(g); return uni(l.toArray(new String[0])); }
String[] LAY = {"peau","porte_av","porte_ar","encadrement_verriere","encadrement_portes"};
String[] CARGO = {"pales_anticouple"};
// NB : set("d",..) peut lever "bitIndex < 0" alors que la valeur est bien prise -> vérifier par getString
// 3) conversion d'un modèle v2 chargé vers la géométrie v3
void convert(Model M, String bdf, String gjson) throws Exception {
  for(String s:M.sol().tags()) try{ M.sol(s).clearSolutionData(); }catch(Exception e){}
  ModelNode C = M.component("comp_cellule");
  C.mesh("mesh_cellule").feature("imp").set("filename", bdf);
  C.mesh("mesh_cellule").run();
  java.util.Map<Integer,int[]> pm = pidMap(C);
  java.util.LinkedHashMap<String,int[]> G = readG(gjson); GB.clear();
  for(String g:G.keySet()){ java.util.TreeSet<Integer> t=new java.util.TreeSet<>(); for(int pid:G.get(g)){ int[] e=pm.get(pid); if(e==null) System.out.println("PID manquant "+pid+" ("+g+")"); else for(int i:e) t.add(i);} GB.put(g,t.stream().mapToInt(Integer::intValue).toArray()); }
  for(String g:GB.keySet()){ String tg="s_"+g; if(!java.util.Arrays.asList(C.selection().tags()).contains(tg)){ C.selection().create(tg,"Explicit"); C.selection(tg).geom("geom_cellule",2); C.selection(tg).label("Sel_"+g);} C.selection(tg).set(GB.get(g)); }
  com.comsol.model.physics.Physics P = C.physics("sh");
  // emm1 et init1 sont des noeuds par défaut (sélection automatique, non éditable)
  P.feature("inertie").selection().all();
  P.feature("multicouche_peau").selection().set(uni("peau","porte_av","porte_ar","encadrement_verriere"));
  P.feature("multicouche_encadrement").selection().set(uni("encadrement_portes"));
  P.feature("charge_occupants").selection().set(uni("sieges_pilotes","sieges_passagers"));
  P.feature("charge_carburant").selection().set(uni("reservoir"));
  P.feature("charge_moteur").selection().set(uni("moteur"));
  P.feature("charge_boite").selection().set(uni("boite_transmission"));
  P.feature("charge_avionique").selection().set(uni("baie_avionique"));
  P.feature("charge_batterie").selection().set(uni("baie_electrique"));
  P.feature("charge_hydraulique").selection().set(uni("equipements_hydrauliques"));
  P.feature("pression_aero").selection().set(uni("capotage","encadrement_portes","encadrement_verriere","peau","porte_ar","porte_av","poutre_queue","verriere","vitre_menton","vitre_porte_ar","vitre_porte_av"));
  P.feature("poussee_anticouple").selection().set(uni("moyeu_anticouple"));
  P.feature("fixation_moyeu").selection().set(uni("moyeu_rotor"));
  C.material("mat_composite").selection().set(uni("cadre","capotage","cloison_arriere","derive","pales_anticouple","plateforme_BTP","poutre_queue","raidisseurs","stabilisateur","cadres_poutre_queue","raidisseurs_ajoutes"));
  C.material("mat_acrylique").selection().set(uni("verriere","vitre_menton","vitre_porte_ar","vitre_porte_av"));
  C.material("mat_sandwich").selection().set(uni("plancher"));
  C.material("mat_acier").selection().set(uni("arbre_anticouple","arbre_moteur","barres_suspension","commandes_vol","mat_rotor","conge_mat","moyeu_anticouple","moyeu_rotor","palier_inferieur","palier_superieur","supports_moteur","arbre_queue","goussets"));
  C.material("mat_titane").selection().set(uni("cloison_pare_feu"));
  C.material("mat_alu").selection().set(uni("baie_avionique","baie_electrique","bati_transmission","boite_transmission","equipements_hydrauliques","moteur","patins","reservoir","sieges_passagers","sieges_pilotes","supports_sieges","tableau_bord","boite_renvoi_90"));
  C.material("lien_peau").selection().set(uni("peau","porte_av","porte_ar","encadrement_verriere"));
  C.material("lien_encadrement").selection().set(uni("encadrement_portes"));
  String[][] cp={{"int_sieges","sieges_pilotes","sieges_passagers"},{"int_reservoir","reservoir"},{"int_moteur","moteur"},{"int_boite","boite_transmission"},{"int_avionique","baie_avionique"},{"int_batterie","baie_electrique"},{"int_hydraulique","equipements_hydrauliques"},{"int_rotor_ac","moyeu_anticouple"}};
  for(String[] c:cp) C.cpl(c[0]).selection().set(uni(java.util.Arrays.copyOfRange(c,1,c.length)));
  // nouveaux paramètres et épaisseurs (groupes ajoutés en v3)
  M.param().set("tTq","2[mm]","Arbre de transmission arrière (tube Ø76)");
  M.param().set("tRv","8[mm]","Boîte de renvoi à 90° (carter)");
  M.param().set("tFb","3[mm]","Cadres de poutre de queue (paliers d'arbre)");
  M.param().set("tGs","6[mm]","Goussets de pied de barre");
  M.param().set("tRa","4[mm]","Raidisseur de jonction dérive/poutre");
  String[][] ep={{"arbre_queue","tTq"},{"boite_renvoi_90","tRv"},{"cadres_poutre_queue","tFb"},{"goussets","tGs"},{"raidisseurs_ajoutes","tRa"},{"conge_mat","tMs"}};
  for(String[] e:ep){ if(!GB.containsKey(e[0])) continue; String ft="ep_"+e[0]; if(!java.util.Arrays.asList(P.feature().tags()).contains(ft)){ P.create(ft,"ThicknessOffset",2); P.feature(ft).label("Epaisseur_"+e[0]); } P.feature(ft).set("d",e[1]); P.feature(ft).selection().named("s_"+e[0]); }
  // renforts locaux communs aux deux modèles : doubleurs au pied des barres (cadre 2,233 m et cloison 4,212 m)
  String dbl="4[mm]*max(0,1-min(sqrt((x-2.233[m])^2+(abs(y)-0.30[m])^2+(z-1.45[m])^2),sqrt((x-4.212[m])^2+(abs(y)-0.30[m])^2+(z-1.45[m])^2))/0.25[m])";
  P.feature("ep_cadre").set("d","tFr+"+dbl); P.feature("ep_cloison_arriere").set("d","tBh+"+dbl);
  P.feature("ep_raidisseurs").set("d","tRd+"+dbl); P.feature("ep_plateforme_BTP").set("d","tDk+"+dbl);
  P.feature("ep_poutre_queue").set("d","tBm+5[mm]*min(max((x-9.55[m])/0.35[m],0),1)");
  System.out.println("convert ok : "+GB.size()+" groupes, "+C.selection("s_peau").entities().length+" faces de peau");
}
// 4) contraintes maximales par pièce (dataset, expression)
java.util.Map<String,double[]> ALW = new java.util.HashMap<>();   // Re, limite d'endurance [MPa]
void initALW(){ String[] st={"mat_rotor","conge_mat","palier_superieur","palier_inferieur","barres_suspension","moyeu_rotor","arbre_moteur","supports_moteur","commandes_vol","arbre_anticouple","moyeu_anticouple","arbre_queue","goussets"};
  for(String g:st) ALW.put(g,new double[]{860,260});
  String[] al={"bati_transmission","boite_transmission","moteur","patins","reservoir","sieges_pilotes","sieges_passagers","supports_sieges","tableau_bord","baie_avionique","baie_electrique","equipements_hydrauliques","boite_renvoi_90"};
  for(String g:al) ALW.put(g,new double[]{325,100});
  String[] co={"cadre","capotage","cloison_arriere","derive","pales_anticouple","plateforme_BTP","poutre_queue","raidisseurs","stabilisateur","cadres_poutre_queue","raidisseurs_ajoutes","peau","porte_av","porte_ar","encadrement_verriere","encadrement_portes"};
  for(String g:co) ALW.put(g,new double[]{400,160});
  for(String g:new String[]{"verriere","vitre_menton","vitre_porte_av","vitre_porte_ar"}) ALW.put(g,new double[]{70,20});
  ALW.put("cloison_pare_feu",new double[]{880,400}); ALW.put("plancher",new double[]{60,25}); }
initALW();
double maxOn(Model M, String ds, String expr, int[] ents, String extra){
  String t="mx_tmp"; try{ M.result().numerical().remove(t);}catch(Exception e){}
  M.result().numerical().create(t,"MaxSurface"); M.result().numerical(t).set("data",ds);
  M.result().numerical(t).selection().set(ents); M.result().numerical(t).set("expr",new String[]{expr}); M.result().numerical(t).set("unit",new String[]{"MPa"});
  if(extra!=null) M.result().numerical(t).set("innerinput",extra);
  double[][] r=M.result().numerical(t).getReal(); double mx=-1e30; for(double[] a:r) for(double v:a) mx=Math.max(mx,v); return mx; }
String report(Model M, String ds){ StringBuilder sb=new StringBuilder();
  for(String g:GB.keySet()){ if(java.util.Arrays.asList(LAY).contains(g)) continue; double s=maxOn(M,ds,"shell.mises",GB.get(g),null); double[] a=ALW.getOrDefault(g,new double[]{400,160}); sb.append(String.format("%-26s %8.1f  Re/s=%6.2f%n",g,s,a[0]/s)); }
  return sb.toString(); }

// ===== Version opérationnelle (25/12) =====
// Après une coupure : lancer "COMSOL Multiphysics Server v2027" puis "Client v2027" (OK), puis :
// import com.comsol.model.*; import com.comsol.model.util.*;  + parties 1), loadGB, ALW/report, trySel/trySet/convert3
// Solveur : PARDISO hors-coeur (sol1/sol2 dDef linsolver=pardiso) -> 2,5 Go au lieu d'un plantage MUMPS (1,21 M DDL)
void loadGB(Model M) throws Exception { ModelNode C=M.component("comp_cellule"); GB.clear(); for(String s:C.selection().tags()) if(s.startsWith("s_")) GB.put(s.substring(2), C.selection(s).entities()); }
// Paramètres du modèle optimisé (optSet) :
// tMs 8, tPal 14, tBar 6, tDk 6, tFr 4, tBh 3, tSkd 4, tSeat 6, tSup 6, tPnl 4, tFb 5, tRv 12, tRa 12
// doubleurs pieds de barres 8 mm rayon 0,30 m ; boîte +15 mm z>1,95 ; patins +2 mm ; réservoir 3,5 mm ; poutre +6 mm ellipse (9,3 ; 1,33)
