// E15 - Etape A : Script 2/3 : selections, materiaux, physique, maillage, etudes
var m=com.comsol.model.util.ModelUtil.model("mA"); var c=m.component("comp1"); var S=c.selection();
// 1. Selections
var bx=S.create("s_box","Box"); bx.label("Au-dessus des suspensions"); bx.set("entitydim",3); bx.set("condition","inside");
bx.set("xmin","-100"); bx.set("xmax","500"); bx.set("ymin","-200"); bx.set("ymax","200"); bx.set("zmin","zp/1[mm]-0.1"); bx.set("zmax","100");
var dk=S.create("s_disque","Box"); dk.label("Disque"); dk.set("entitydim",3); dk.set("condition","inside");
dk.set("xmin","154"); dk.set("xmax","176"); dk.set("ymin","-76"); dk.set("ymax","76"); dk.set("zmin","-76"); dk.set("zmax","76");
var ph=S.create("s_phys","Union"); ph.label("Ensemble mobile (calcule)"); ph.set("entitydim",3); ph.set("input",new String[]{"s_box","s_disque"});
var vs=S.create("s_vis","Complement"); vs.label("Socle, ressorts, amortisseurs (representation)"); vs.set("entitydim",3); vs.set("input",new String[]{"s_phys"});
var b14=S.create("b14","Box"); b14.set("entitydim",3); b14.set("condition","inside"); b14.set("xmin","-1"); b14.set("xmax","331"); b14.set("ymin","-14.5"); b14.set("ymax","14.5"); b14.set("zmin","-14.5"); b14.set("zmax","14.5");
var b20=S.create("b20","Box"); b20.set("entitydim",3); b20.set("condition","inside"); b20.set("xmin","-1"); b20.set("xmax","331"); b20.set("ymin","-19.8"); b20.set("ymax","19.8"); b20.set("zmin","-19.8"); b20.set("zmax","19.8");
var bl=S.create("s_billes","Difference"); bl.label("Rangees de billes"); bl.set("entitydim",3); bl.set("add",new String[]{"b20"}); bl.set("subtract",new String[]{"b14"});
var rt=S.create("s_rotor","Union"); rt.label("Rotor (arbre + disque + bagues int.)"); rt.set("entitydim",3); rt.set("input",new String[]{"b14","s_disque"});
var sf=S.create("s_plaques","Box"); sf.label("Dessous des plaques support (suspension)"); sf.set("entitydim",2); sf.set("condition","inside");
sf.set("xmin","-25"); sf.set("xmax","355"); sf.set("ymin","-81"); sf.set("ymax","81"); sf.set("zmin","zp/1[mm]-0.05"); sf.set("zmax","zp/1[mm]+0.05");
// 2. Materiaux
var ac=c.material().create("acier","Common"); ac.label("Acier"); ac.propertyGroup("def").set("youngsmodulus","210[GPa]"); ac.propertyGroup("def").set("poissonsratio","0.3"); ac.propertyGroup("def").set("density","rhoS"); ac.selection().all();
var cs=c.coordSystem().create("sys2","Cylindrical"); cs.label("Repere cylindrique d'axe x"); cs.set("frametype","material"); cs.set("axis",new String[]{"1","0","0"}); cs.set("radialbasevector",new String[]{"0","0","1"});
var mb=c.material().create("billes","Common"); mb.label("Rangee de billes equivalente"); mb.selection().named("s_billes");
mb.propertyGroup("def").set("density","4000[kg/m^3]");
var og=mb.propertyGroup().create("Orthotropic","Orthotropic");
og.set("Evector",new String[]{"Eb","Eb/100","Eb/100"}); og.set("nuvector",new String[]{"0.01","0.01","0.01"}); og.set("Gvector",new String[]{"Eb/100","Eb/1000","Eb/1000"});
// 3. Physique
var sm=c.physics().create("solid","SolidMechanics","geom1"); sm.selection().named("s_phys");
var le=sm.create("lemB","LinearElasticModel",3); le.selection().named("s_billes"); le.label("Rangee de billes : raide en radial, souple en cisaillement");
le.set("SolidModel","Orthotropic"); le.set("coordinateSystem","sys2");
var k=sm.create("susp","SpringFoundation2",2); k.selection().named("s_plaques"); k.label("Suspension ressort + amortisseur (ks, cs par support)");
k.set("SpringType","kTot"); k.set("kTot",new String[]{"2*ks","0","0","0","2*ks","0","0","0","2*ks"});
k.set("ViscousType","DampTot"); k.set("DampTot",new String[]{"2*cs","0","0","0","2*cs","0","0","0","2*cs"});
var ub=sm.create("unb","BodyLoad",3); ub.selection().named("s_disque"); ub.label("Balourd tournant m e Omega^2");
ub.set("FperVol",new String[]{"0","rhoS*eu*(2*pi*freq)^2","-i*rhoS*eu*(2*pi*freq)^2"});
// 4. Maillage : fin sur l'ensemble mobile, grossier sur la representation
var ms=c.mesh().create("mesh1"); ms.feature("size").set("hauto",3);
var ft=ms.create("ftet1","FreeTet"); ft.selection().geom("geom1",3); ft.selection().all();
var sz=ft.create("szV","Size"); sz.selection().geom("geom1",3); sz.selection().named("s_vis"); sz.set("custom",true);
sz.set("hmaxactive",true); sz.set("hmax","20"); sz.set("hminactive",true); sz.set("hmin","6"); sz.set("hcurveactive",true); sz.set("hcurve","1.2"); sz.set("hnarrowactive",true); sz.set("hnarrow","0.2"); sz.set("hgradactive",true); sz.set("hgrad","2");
ms.run(); System.out.println("elements "+ms.getNumElem());
// 5. Etudes
var s1=m.study().create("std1"); s1.label("A - Frequences propres"); var e=s1.create("eig","Eigenfrequency"); e.set("neigs",9); e.set("shift","20");
var s2=m.study().create("std2"); s2.label("A - Reponse au balourd (frequentielle)");
s2.create("frq","Frequency").set("plist","range(100,5,115) range(118,2,124) range(125,1,130) range(133,3,145) range(148,1,152) range(153,1,160) range(165,10,195) NA/60");
System.out.println("phys "+java.util.Arrays.toString(ph.entities())+" vis "+java.util.Arrays.toString(vs.entities())+" billes "+java.util.Arrays.toString(bl.entities())+" susp "+java.util.Arrays.toString(k.selection().entities()));
m.save("C:\\Users\\admin\\Desktop\\Projet_COMSOL_Multiphysic\\E15_rotor_stator_turbo\\E15_A_Jeffcott_UCP204.mph");
