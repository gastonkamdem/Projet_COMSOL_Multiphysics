"""E15, étape A : rotor de Jeffcott 3D sur paliers UCP204 suspendus.

Construction complète du modèle COMSOL depuis Python avec la bibliothèque MPh
(pip install mph), qui pilote COMSOL Multiphysics par son API.
Étapes : 1. paramètres, 2. géométrie, 3. sélections, 4. matériaux,
5. physique, 6. maillage, 7. études, 8. calcul et sauvegarde.

Usage : python E15_A_modele_rotor.py [dossier_de_sortie]
"""
import sys
import mph

SORTIE = sys.argv[1] if len(sys.argv) > 1 else "."

# ---------------------------------------------------------------------------
# 0. Session COMSOL
# ---------------------------------------------------------------------------
client = mph.start()                       # lance un serveur COMSOL local
model = client.create("E15_A_Jeffcott_UCP204")
jm = model.java                            # accès complet à l'API COMSOL

# ---------------------------------------------------------------------------
# 1. Paramètres du problème (cotes UCP204 et UC204 du catalogue)
# ---------------------------------------------------------------------------
PARAMETRES = [
    ("Ls", "330[mm]", "longueur de l'arbre"), ("da", "20[mm]", "diamètre de l'arbre"),
    ("xb1", "15[mm]", "position palier 1"), ("xb2", "315[mm]", "position palier 2"),
    ("xw", "Ls/2", "position du disque"),
    ("Dd", "150[mm]", "diamètre du disque"), ("hd", "20[mm]", "épaisseur du disque"),
    ("Hc", "33.3[mm]", "UCP204 : hauteur d'axe H"), ("Lc", "127[mm]", "UCP204 : longueur L"),
    ("Jc", "95[mm]", "UCP204 : entraxe de fixation J"), ("Ac", "38[mm]", "UCP204 : largeur de semelle A"),
    ("H1c", "14[mm]", "UCP204 : épaisseur de semelle H1"), ("H2c", "65[mm]", "UCP204 : hauteur totale H2"),
    ("Nc", "13[mm]", "UCP204 : largeur de lumière N"), ("N1c", "19[mm]", "UCP204 : longueur de lumière N1"),
    ("Bi", "31[mm]", "UC204 : largeur de la bague intérieure B"), ("Sc", "12.7[mm]", "UC204 : position de la rangée de billes S"),
    ("Bo", "17[mm]", "UC204 : largeur de la bague extérieure"),
    ("Rbi", "14[mm]", "rayon extérieur de la bague intérieure"), ("Rbo", "19.5[mm]", "rayon intérieur de la bague extérieure"),
    ("Rbe", "23.5[mm]", "rayon extérieur du roulement (D 47)"), ("Wb", "6[mm]", "largeur de la rangée de billes"),
    ("tp", "20[mm]", "épaisseur de la platine support"), ("zp", "-Hc-tp", "plan des suspensions"),
    ("zs", "-195[mm]", "dessus du socle"),
    ("ks", "1e7[N/m]", "raideur de suspension d'un support"), ("cs", "1000[N*s/m]", "amortissement d'un support"),
    ("Eb", "20[GPa]", "module radial équivalent de la rangée de billes"), ("rhoS", "7850[kg/m^3]", "masse volumique de l'acier"),
    ("eu", "20[um]", "excentricité de balourd"), ("NA", "8600", "vitesse de service (tr/min)"),
    ("jeu", "0.5[mm]", "jeu radial roue/carter"),
]
for nom, valeur, description in PARAMETRES:
    jm.param().set(nom, valeur, description)

comp = jm.component().create("comp1", True)
comp.label("Rotor de Jeffcott 3D sur paliers UCP204 suspendus")
g = comp.geom().create("geom1", 3)
g.lengthUnit("mm")


def cylindre(tag, r, h, pos=("0", "0", "0"), axe="x", label=None):
    f = g.create(tag, "Cylinder")
    f.set("r", r); f.set("h", h); f.set("axistype", axe); f.set("pos", list(pos))
    if label:
        f.label(label)
    return f


def bloc(tag, taille, pos, label=None):
    f = g.create(tag, "Block")
    f.set("size", list(taille)); f.set("pos", list(pos))
    if label:
        f.label(label)
    return f


# ---------------------------------------------------------------------------
# 2. Géométrie
# ---------------------------------------------------------------------------
# 2.1 Arbre et disque
cylindre("arbre", "da/2", "Ls", label="Arbre")
cylindre("disque", "Dd/2", "hd", ("xw-hd/2", "0", "0"), label="Disque")
mobiles, representation = ["arbre", "disque"], []

for i, (X, x_bi) in enumerate((("xb1", "xb1-Sc"), ("xb2", "xb2+Sc-Bi")), start=1):
    s = str(i)
    # 2.2 Roulement UC204 : bague intérieure, rangée de billes, bague extérieure
    cylindre("bi" + s, "Rbi", "Bi", (x_bi, "0", "0"), label="Bague intérieure " + s)
    cylindre("bl" + s, "Rbo", "Wb", (X + "-Wb/2", "0", "0"), label="Rangée de billes " + s)
    cylindre("be" + s, "Rbe", "Bo", (X + "-Bo/2", "0", "0"))
    cylindre("beh" + s, "Rbo", "Bo", (X + "-Bo/2", "0", "0"))
    d = g.create("ber" + s, "Difference")
    d.selection("input").set(["be" + s]); d.selection("input2").set(["beh" + s]); d.label("Bague extérieure " + s)
    # 2.3 Palier à semelle UCP204 : corps, semelle, lumières de fixation
    bloc("lgB" + s, ("36[mm]", "2*(H2c-Hc)", "Hc-H1c"), (X + "-18[mm]", "-(H2c-Hc)", "-(Hc-H1c)"))
    cylindre("lgC" + s, "H2c-Hc", "36[mm]", (X + "-18[mm]", "0", "0"))
    bloc("lgS" + s, ("Ac", "Lc", "H1c"), (X + "-Ac/2", "-Lc/2", "-Hc"))
    u = g.create("lgU" + s, "Union")
    u.selection("input").set(["lgB" + s, "lgC" + s, "lgS" + s]); u.set("intbnd", False)
    cylindre("al" + s, "Rbe", "Bo", (X + "-Bo/2", "0", "0"))
    cylindre("pa" + s, "16[mm]", "60[mm]", (X + "-30[mm]", "0", "0"))        # dégagement autour de la bague intérieure
    bloc("sla" + s, ("Nc", "N1c", "H1c+2[mm]"), (X + "-Nc/2", "Jc/2-N1c/2", "-Hc-1[mm]"))
    bloc("slb" + s, ("Nc", "N1c", "H1c+2[mm]"), (X + "-Nc/2", "-Jc/2-N1c/2", "-Hc-1[mm]"))
    d = g.create("lg" + s, "Difference")
    d.selection("input").set(["lgU" + s]); d.selection("input2").set(["al" + s, "pa" + s, "sla" + s, "slb" + s])
    d.label("Palier à semelle UCP204 " + s)
    # 2.4 Platine support
    bloc("sp" + s, ("70[mm]", "160[mm]", "tp"), (X + "-35[mm]", "-80[mm]", "zp"), "Support de palier " + s)
    # 2.5 Ressorts et amortisseur (représentation visuelle)
    for j, y in enumerate(("-50", "50")):
        h = g.create("res" + s + str(j), "Helix")
        h.set("turns", 9); h.set("rmaj", 16); h.set("rmin", 3.5)
        h.set("axialpitch", "(zp/1[mm]-3.6+191.4)/9"); h.set("pos", [X + "/1[mm]", y, "-191.4"])
        h.set("endcaps", "perpaxis"); h.label("Ressort " + s + "ab"[j])
        representation.append("res" + s + str(j))
    cylindre("amC" + s, "12", "70", (X + "/1[mm]", "0", "-195"), axe="z", label="Amortisseur " + s + " : corps")
    cylindre("amT" + s, "5", "zp/1[mm]+130", (X + "/1[mm]", "0", "-130"), axe="z", label="Amortisseur " + s + " : tige")
    representation += ["amC" + s, "amT" + s]
    mobiles += ["bi" + s, "bl" + s, "ber" + s, "lg" + s, "sp" + s]

bloc("socle", ("450", "240", "20"), ("-60", "-120", "zs/1[mm]-20"), "Socle")
representation.append("socle")
u = g.create("uphys", "Union"); u.selection("input").set(mobiles); u.set("intbnd", True)
u.label("Ensemble mobile : rotor, roulements, paliers, supports")
u = g.create("uvis", "Union"); u.selection("input").set(representation); u.set("intbnd", True)
u.label("Socle, ressorts, amortisseurs")
g.feature("fin").set("action", "assembly"); g.feature("fin").set("createpairs", False)
g.run()
print("domaines :", g.getNDomains())

# ---------------------------------------------------------------------------
# 3. Sélections
# ---------------------------------------------------------------------------
S = comp.selection()


def boite(tag, dim, lim, label=None):
    b = S.create(tag, "Box"); b.set("entitydim", dim); b.set("condition", "inside")
    for k, v in zip(("xmin", "xmax", "ymin", "ymax", "zmin", "zmax"), lim):
        b.set(k, v)
    if label:
        b.label(label)
    return b


boite("s_box", 3, ("-100", "500", "-200", "200", "zp/1[mm]-0.1", "100"), "Au-dessus des suspensions")
boite("s_disque", 3, ("154", "176", "-76", "76", "-76", "76"), "Disque")
sel = S.create("s_phys", "Union"); sel.label("Ensemble mobile (calculé)"); sel.set("entitydim", 3); sel.set("input", ["s_box", "s_disque"])
sel = S.create("s_vis", "Complement"); sel.label("Représentation (non calculée)"); sel.set("entitydim", 3); sel.set("input", ["s_phys"])
boite("b14", 3, ("-1", "331", "-14.5", "14.5", "-14.5", "14.5"))
boite("b20", 3, ("-1", "331", "-19.8", "19.8", "-19.8", "19.8"))
sel = S.create("s_billes", "Difference"); sel.label("Rangées de billes"); sel.set("entitydim", 3)
sel.set("add", ["b20"]); sel.set("subtract", ["b14"])
sel = S.create("s_rotor", "Union"); sel.label("Rotor"); sel.set("entitydim", 3); sel.set("input", ["b14", "s_disque"])
boite("s_plaques", 2, ("-25", "355", "-81", "81", "zp/1[mm]-0.05", "zp/1[mm]+0.05"), "Dessous des platines (suspension)")

# ---------------------------------------------------------------------------
# 4. Matériaux
# ---------------------------------------------------------------------------
acier = comp.material().create("acier", "Common"); acier.label("Acier")
acier.propertyGroup("def").set("youngsmodulus", "210[GPa]")
acier.propertyGroup("def").set("poissonsratio", "0.3")
acier.propertyGroup("def").set("density", "rhoS")
acier.selection().all()
cs = comp.coordSystem().create("sys2", "Cylindrical"); cs.label("Repère cylindrique d'axe x")
cs.set("frametype", "material"); cs.set("axis", ["1", "0", "0"]); cs.set("radialbasevector", ["0", "0", "1"])
billes = comp.material().create("billes", "Common"); billes.label("Rangée de billes équivalente")
billes.selection().named("s_billes"); billes.propertyGroup("def").set("density", "4000[kg/m^3]")
ortho = billes.propertyGroup().create("Orthotropic", "Orthotropic")
ortho.set("Evector", ["Eb", "Eb/100", "Eb/100"])      # raide en radial, souple ailleurs : guide sans encastrer
ortho.set("nuvector", ["0.01", "0.01", "0.01"])
ortho.set("Gvector", ["Eb/100", "Eb/1000", "Eb/1000"])

# ---------------------------------------------------------------------------
# 5. Physique : mécanique du solide en domaine fréquentiel
# ---------------------------------------------------------------------------
sm = comp.physics().create("solid", "SolidMechanics", "geom1"); sm.selection().named("s_phys")
le = sm.create("lemB", "LinearElasticModel", 3); le.selection().named("s_billes")
le.label("Rangée de billes : raide en radial, souple en cisaillement")
le.set("SolidModel", "Orthotropic"); le.set("coordinateSystem", "sys2")
k = sm.create("susp", "SpringFoundation2", 2); k.selection().named("s_plaques")
k.label("Suspension : ressorts et amortisseur de chaque support")
k.set("SpringType", "kTot"); k.set("kTot", ["2*ks", "0", "0", "0", "2*ks", "0", "0", "0", "2*ks"])
k.set("ViscousType", "DampTot"); k.set("DampTot", ["2*cs", "0", "0", "0", "2*cs", "0", "0", "0", "2*cs"])
ub = sm.create("unb", "BodyLoad", 3); ub.selection().named("s_disque"); ub.label("Balourd tournant m e Ω²")
ub.set("FperVol", ["0", "rhoS*eu*(2*pi*freq)^2", "-i*rhoS*eu*(2*pi*freq)^2"])

# ---------------------------------------------------------------------------
# 6. Maillage : fin sur l'ensemble mobile, grossier sur la représentation
# ---------------------------------------------------------------------------
ms = comp.mesh().create("mesh1"); ms.feature("size").set("hauto", 3)
ft = ms.create("ftet1", "FreeTet"); ft.selection().geom("geom1", 3); ft.selection().all()
sz = ft.create("szV", "Size"); sz.selection().geom("geom1", 3); sz.selection().named("s_vis"); sz.set("custom", True)
for prop, val in (("hmax", "20"), ("hmin", "6"), ("hcurve", "1.2"), ("hnarrow", "0.2"), ("hgrad", "2")):
    sz.set(prop + "active", True); sz.set(prop, val)
ms.run()
print("éléments :", ms.getNumElem())

# ---------------------------------------------------------------------------
# 7. Études : fréquences propres, puis réponse au balourd
# ---------------------------------------------------------------------------
s1 = jm.study().create("std1"); s1.label("A : fréquences propres")
e = s1.create("eig", "Eigenfrequency"); e.set("neigs", 9); e.set("shift", "20")
s2 = jm.study().create("std2"); s2.label("A : réponse au balourd (domaine fréquentiel)")
s2.create("frq", "Frequency").set("plist", "range(100,5,115) range(118,2,124) range(125,1,130) "
                                           "range(133,3,145) range(148,1,152) range(153,1,160) range(165,10,195) NA/60")

# ---------------------------------------------------------------------------
# 8. Calcul et sauvegarde
# ---------------------------------------------------------------------------
model.solve("A : fréquences propres")
print("fréquences propres (Hz) :", model.evaluate("freq", dataset=None))
model.save(f"{SORTIE}/E15_A_Jeffcott_UCP204.mph")
