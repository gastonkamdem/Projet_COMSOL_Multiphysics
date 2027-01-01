"""Crochet de levage CMU 10 t (conception propre), demi-modèle (z >= 0), construit avec gmsh (OpenCASCADE). Dimensions en mm.
Plan du crochet : XY (Y vertical). Fibre de référence : tige x = 0 (ligne de charge), col en S (2 arcs R95 à 60°), bec : arc R95
autour du centre C(0, 0) de 180° à 360° (bec horizontal, ouverture ≈ 96 mm). Section ronde Ø70 (problème) ou trapézoïdale 64/32 x 80, grand côté à l'intrados (solution).
Élément de charge : barre ronde Ø80 (anneau/maille d'élingue) posée au fond du bec Ø120, avec jeu ; œil (anneau Ø110/Ø54, épaisseur 60) en haut."""
import gmsh, sys, math
kind = sys.argv[1]; hmin = float(sys.argv[2]) if len(sys.argv) > 2 else 5.0
gmsh.initialize(); gmsh.option.setNumber('General.Terminal', 0); gmsh.model.add('crochet'); o = gmsh.model.occ
R = 95.0; r = 95.0; th = math.radians(60); Ys = 2*r*math.sin(th)          # descente du col en S
pts = [o.addPoint(0, 300, 0), o.addPoint(0, Ys, 0)]
c1 = o.addPoint(-r, Ys, 0); p1 = o.addPoint(-r + r*math.cos(th), Ys - r*math.sin(th), 0)
c2 = o.addPoint(-R - r, 0, 0) if False else o.addPoint(-2*r + r*math.cos(th)*0 - 0, 0, 0)
# arc 1 : centre (-r, Ys), de l'angle 0 à -60° ; arc 2 : centre (-2r+... ) recalculé pour arriver verticalement en (-R, 0)
cA = (-r, Ys); P1 = (cA[0] + r*math.cos(-th), cA[1] + r*math.sin(-th))
cB = (P1[0] - r*math.cos(-th) * -1 - 0, 0)   # placeholder
# second arc : centre sur la normale opposée, tel que le point final soit (-R, 0)
cB = (-R - r, 0.0)
l0 = o.addLine(pts[0], pts[1])
a1 = o.addCircleArc(pts[1], c1, p1)
p2 = o.addPoint(-R, 0, 0); cb = o.addPoint(0, 0, 0)        # le 2e arc du S est porté par le cercle du bec
a2 = o.addCircleArc(p1, cb, p2)
# bec : cercle centre (0,0), de 180° à 360° en passant par le bas ; bec horizontal pour une ouverture > Ø80 + jeu
TIP = 0.0
C = o.addPoint(0, 0, 0); pm = o.addPoint(0, -R, 0); pe = o.addPoint(R*math.cos(math.radians(TIP)), R*math.sin(math.radians(TIP)), 0)
a3 = o.addCircleArc(p2, C, pm); a4 = o.addCircleArc(pm, C, pe)
w = o.addWire([l0, a1, a2, a3, a4])
o.synchronize()
# profil au départ (y = 300, tangente -Y) : plan XZ ; intrados du bec = +X au départ
if kind == 'rond':
    d = o.addDisk(0, 300, 0, 35, 35); o.rotate([(2, d)], 0, 300, 0, 1, 0, 0, math.pi/2)
else:
    b1, b2, h = 64.0, 32.0, 80.0
    # intrados (grand côté) à x = +35, extrados (petit côté) à x = -45 ; largeur suivant z
    P = [o.addPoint(35, 300, -b1/2), o.addPoint(35, 300, b1/2), o.addPoint(-45, 300, b2/2), o.addPoint(-45, 300, -b2/2)]
    L = [o.addLine(P[i], P[(i+1) % 4]) for i in range(4)]; d = o.addPlaneSurface([o.addCurveLoop(L)])
hook = [x for x in o.addPipe([(2, d)], w, 'DiscreteTrihedron') if x[0] == 3]
eye = o.addCylinder(0, 345, -30, 0, 0, 60, 55); hole = o.addCylinder(0, 345, -31, 0, 0, 62, 27)
ring, _ = o.cut([(3, eye)], [(3, hole)])
body, _ = o.fuse(hook, ring)
# bout du bec arrondi : sphère/calotte non modélisée (extrémité plane, sans charge)
# demi-modèle z >= 0
box = o.addBox(-400, -400, 0, 800, 900, 200)
half, _ = o.intersect(body, [(3, box)])
RP = 40.0                                                     # barre de charge Ø80 (jeu radial 20 mm dans le bec Ø120)
pin = o.addCylinder(0, -60 + RP, 0, 0, 0, 70, RP)            # posée au fond du bec (tangente en y = -60), demi-longueur 70
# ouverture du crochet : distance entre l'intrados de la pointe et le col en S (surface à 95 + 35 du centre de l'arc 1)
ouv = math.hypot(60*math.cos(math.radians(TIP)) + r, 60*math.sin(math.radians(TIP)) - Ys) - (r + 35)
print(f'ouverture {ouv:.1f} mm pour une barre Ø{2*RP:.0f} -> jeu {ouv - 2*RP:.1f} mm')
# découpe de l'œil en deux (pour n'encastrer que la moitié haute du trou)
cutp = o.addBox(-100, 345, -10, 200, 100, 100)
parts, _ = o.fragment(half, [(3, cutp)])
o.synchronize()
vols = gmsh.model.getEntities(3)
# suppression des morceaux de la boîte hors crochet
keep = []
for dim, t in vols:
    x0, y0, z0, x1, y1, z1 = gmsh.model.getBoundingBox(dim, t)
    if abs((x1-x0) - 200) < 1e-3 and abs((y1 - y0) - 100) < 1e-3: continue
    keep.append(t)
for dim, t in vols:
    if t not in keep and t != pin: o.remove([(3, t)], recursive=True)
o.synchronize()
vols = [t for d_, t in gmsh.model.getEntities(3)]
hook_v = [t for t in vols if t != pin]
# groupes
gmsh.model.addPhysicalGroup(3, hook_v, name='CROCHET'); gmsh.model.addPhysicalGroup(3, [pin], name='AXE')
def faces_of(vs): return list({t for v in vs for d_, t in gmsh.model.getBoundary([(3, v)], oriented=False)})
sym, trou_h, fond, axe_surf, axe_sym, axe_bout = [], [], [], [], [], []
for f in faces_of(hook_v):
    x0, y0, z0, x1, y1, z1 = gmsh.model.getBoundingBox(2, f)
    if z1 < 1e-3: sym.append(f)
    elif x0 > -28 and x1 < 28 and y0 > 344.9 and y1 < 373 and z0 < 1 and gmsh.model.getType(2, f) == 'Cylinder': trou_h.append(f)
    elif y0 < -50: fond.append(f)          # faces latérales du bec (partie basse du crochet)
for f in faces_of([pin]):
    x0, y0, z0, x1, y1, z1 = gmsh.model.getBoundingBox(2, f)
    if z1 < 1e-3: axe_sym.append(f)
    elif z0 > 69.9: axe_bout.append(f)
    else: axe_surf.append(f)
for n, L_ in (('SYM', sym), ('OEIL', trou_h), ('BEC', fond), ('AXE_S', axe_surf), ('AXE_SYM', axe_sym), ('AXE_BOUT', axe_bout)):
    gmsh.model.addPhysicalGroup(2, L_, name=n)
print('volumes', hook_v, pin, 'faces : sym', sym, 'oeil', trou_h, 'bec', fond, 'axe', axe_surf, axe_sym, axe_bout)
# maillage : fin au bec et sur l'axe
gmsh.option.setNumber('Mesh.MeshSizeMax', 12.0); gmsh.option.setNumber('Mesh.MeshSizeMin', hmin)
f1 = gmsh.model.mesh.field.add('Box'); gmsh.model.mesh.field.setNumber(f1, 'VIn', hmin); gmsh.model.mesh.field.setNumber(f1, 'VOut', 12.0)
for k, v in (('XMin', -140), ('XMax', 140), ('YMin', -170), ('YMax', 60), ('ZMin', -1), ('ZMax', 80), ('Thickness', 30)): gmsh.model.mesh.field.setNumber(f1, k, v)
gmsh.model.mesh.field.setAsBackgroundMesh(f1)
gmsh.option.setNumber('Mesh.ElementOrder', 2); gmsh.option.setNumber('Mesh.HighOrderOptimize', 0)
gmsh.model.mesh.generate(3)
gmsh.option.setNumber('Mesh.MedExportGroupsOfNodes', 1) if False else None
gmsh.write(f'crochet_{kind}.med'); gmsh.write(f'crochet_{kind}.msh')
nn = len(gmsh.model.mesh.getNodes()[0]); print('noeuds', nn)
gmsh.finalize()
