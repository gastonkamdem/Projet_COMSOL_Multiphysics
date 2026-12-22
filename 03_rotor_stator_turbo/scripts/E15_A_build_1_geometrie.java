// E15 - Etape A : rotor de Jeffcott 3D sur paliers UCP204 suspendus
// Script 1/3 : parametres + geometrie (a executer dans le Java Shell COMSOL)
var m=com.comsol.model.util.ModelUtil.create("mA"); m.label("E15_A_Jeffcott_UCP204.mph");
var P=m.param();
String[][] pp={
 {"Ls","330[mm]","longueur de l'arbre"},{"da","20[mm]","diametre de l'arbre"},
 {"xb1","15[mm]","position palier 1"},{"xb2","315[mm]","position palier 2"},{"xw","Ls/2","position du disque"},
 {"Dd","150[mm]","diametre du disque"},{"hd","20[mm]","epaisseur du disque"},
 {"Hc","33.3[mm]","UCP204 : hauteur d'axe H"},{"Lc","127[mm]","UCP204 : longueur L"},{"Jc","95[mm]","UCP204 : entraxe de fixation J"},
 {"Ac","38[mm]","UCP204 : largeur de semelle A"},{"H1c","14[mm]","UCP204 : epaisseur de semelle H1"},{"H2c","65[mm]","UCP204 : hauteur totale H2"},
 {"Nc","13[mm]","UCP204 : largeur de lumiere N"},{"N1c","19[mm]","UCP204 : longueur de lumiere N1"},
 {"Bi","31[mm]","UC204 : largeur bague interieure B"},{"Sc","12.7[mm]","UC204 : position rangee de billes S"},{"Bo","17[mm]","UC204 : largeur bague exterieure"},
 {"Rbi","14[mm]","rayon ext. bague interieure"},{"Rbo","19.5[mm]","rayon int. bague exterieure"},{"Rbe","23.5[mm]","rayon ext. roulement (D 47)"},{"Wb","6[mm]","largeur rangee de billes"},
 {"tp","20[mm]","epaisseur plaque support"},{"zp","-Hc-tp","plan des suspensions (dessous plaques)"},{"zs","-195[mm]","dessus du socle"},
 {"ks","1e7[N/m]","raideur de suspension d'un support"},{"cs","1000[N*s/m]","amortissement de suspension d'un support"},
 {"Eb","20[GPa]","module radial equivalent de la rangee de billes"},{"rhoS","7850[kg/m^3]","masse volumique acier"},
 {"eu","20[um]","excentricite de balourd"},{"NA","8600","vitesse de service [tr/min]"},{"jeu","0.5[mm]","jeu radial roue/carter"}};
for (String[] r: pp) P.set(r[0],r[1],r[2]);
var c=m.component().create("comp1",true); c.label("Rotor de Jeffcott 3D sur paliers UCP204 suspendus");
var g=c.geom().create("geom1",3); g.lengthUnit("mm");
// 1. Arbre + disque
g.create("arbre","Cylinder").set("r","da/2").set("h","Ls").set("axistype","x").label("Arbre");
g.create("disque","Cylinder").set("r","Dd/2").set("h","hd").set("axistype","x").set("pos",new String[]{"xw-hd/2","0","0"}).label("Disque");
String[] XB={"xb1","xb2"}; String[] BI={"xb1-Sc","xb2+Sc-Bi"};
java.util.List<String> mob=new java.util.ArrayList<>(java.util.List.of("arbre","disque"));
java.util.List<String> vis=new java.util.ArrayList<>();
for (int i=0;i<2;i++){ String s=""+(i+1), X=XB[i];
 // 2. Roulement UC204 : bague interieure, rangee de billes, bague exterieure
 g.create("bi"+s,"Cylinder").set("r","Rbi").set("h","Bi").set("axistype","x").set("pos",new String[]{BI[i],"0","0"}).label("Bague interieure "+s);
 g.create("bl"+s,"Cylinder").set("r","Rbo").set("h","Wb").set("axistype","x").set("pos",new String[]{X+"-Wb/2","0","0"}).label("Rangee de billes "+s);
 g.create("be"+s,"Cylinder").set("r","Rbe").set("h","Bo").set("axistype","x").set("pos",new String[]{X+"-Bo/2","0","0"});
 g.create("beh"+s,"Cylinder").set("r","Rbo").set("h","Bo").set("axistype","x").set("pos",new String[]{X+"-Bo/2","0","0"});
 var dr=g.create("ber"+s,"Difference"); dr.selection("input").set("be"+s); dr.selection("input2").set("beh"+s); dr.label("Bague exterieure "+s);
 // 3. Palier a semelle UCP204
 g.create("lgB"+s,"Block").set("size",new String[]{"36[mm]","2*(H2c-Hc)","Hc-H1c"}).set("pos",new String[]{X+"-18[mm]","-(H2c-Hc)","-(Hc-H1c)"});
 g.create("lgC"+s,"Cylinder").set("r","H2c-Hc").set("h","36[mm]").set("axistype","x").set("pos",new String[]{X+"-18[mm]","0","0"});
 g.create("lgS"+s,"Block").set("size",new String[]{"Ac","Lc","H1c"}).set("pos",new String[]{X+"-Ac/2","-Lc/2","-Hc"});
 var u=g.create("lgU"+s,"Union"); u.selection("input").set("lgB"+s,"lgC"+s,"lgS"+s); u.set("intbnd",false);
 g.create("al"+s,"Cylinder").set("r","Rbe").set("h","Bo").set("axistype","x").set("pos",new String[]{X+"-Bo/2","0","0"});
 g.create("pa"+s,"Cylinder").set("r","16[mm]").set("h","60[mm]").set("axistype","x").set("pos",new String[]{X+"-30[mm]","0","0"});
 g.create("sla"+s,"Block").set("size",new String[]{"Nc","N1c","H1c+2[mm]"}).set("pos",new String[]{X+"-Nc/2","Jc/2-N1c/2","-Hc-1[mm]"});
 g.create("slb"+s,"Block").set("size",new String[]{"Nc","N1c","H1c+2[mm]"}).set("pos",new String[]{X+"-Nc/2","-Jc/2-N1c/2","-Hc-1[mm]"});
 var d=g.create("lg"+s,"Difference"); d.selection("input").set("lgU"+s); d.selection("input2").set("al"+s,"pa"+s,"sla"+s,"slb"+s); d.label("Palier a semelle UCP204 "+s);
 // 4. Support de palier (plaque rigide)
 g.create("sp"+s,"Block").set("size",new String[]{"70[mm]","160[mm]","tp"}).set("pos",new String[]{X+"-35[mm]","-80[mm]","zp"}).label("Support de palier "+s);
 // 5. Ressorts + amortisseur (representation)
 for (int j=0;j<2;j++){ var h=g.create("res"+s+j,"Helix"); h.set("turns",9); h.set("rmaj",16); h.set("rmin",3.5);
   h.set("axialpitch","(zp/1[mm]-3.6+191.4)/9"); h.set("pos",new String[]{X+"/1[mm]",(j==0?"-50":"50"),"-191.4"}); h.set("endcaps","perpaxis"); h.label("Ressort "+s+(j==0?"a":"b")); vis.add("res"+s+j); }
 g.create("amC"+s,"Cylinder").set("r","12").set("h","70").set("pos",new String[]{X+"/1[mm]","0","-195"}).label("Amortisseur "+s+" - corps");
 g.create("amT"+s,"Cylinder").set("r","5").set("h","zp/1[mm]+130").set("pos",new String[]{X+"/1[mm]","0","-130"}).label("Amortisseur "+s+" - tige");
 vis.add("amC"+s); vis.add("amT"+s);
 mob.addAll(java.util.List.of("bi"+s,"bl"+s,"ber"+s,"lg"+s,"sp"+s));
}
g.create("socle","Block").set("size",new String[]{"450","240","20"}).set("pos",new String[]{"-60","-120","zs/1[mm]-20"}).label("Socle"); vis.add("socle");
var um=g.create("uphys","Union"); um.selection("input").set(mob.toArray(new String[0])); um.set("intbnd",true); um.label("Ensemble mobile : rotor + roulements + paliers + supports");
var uv=g.create("uvis","Union"); uv.selection("input").set(vis.toArray(new String[0])); uv.set("intbnd",true); uv.label("Socle + ressorts + amortisseurs");
g.feature("fin").set("action","assembly"); g.feature("fin").set("createpairs",false);
g.run(); System.out.println("domaines "+g.getNDomains());
