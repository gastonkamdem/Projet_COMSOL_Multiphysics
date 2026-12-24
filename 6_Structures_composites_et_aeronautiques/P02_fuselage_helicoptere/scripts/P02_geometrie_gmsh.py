"""Cellule d'hélicoptère léger (type monomoteur 5-7 places), géométrie de coques pour COMSOL.
Unités : m. x vers l'arrière, y à droite, z vers le haut. Plancher cabine ~ z = 0.1"""
import gmsh, numpy as np, math, sys, json
gmsh.initialize(); gmsh.option.setNumber("General.Terminal",1)
gmsh.model.add("helico"); occ=gmsh.model.occ
# stations : x, demi-largeur, z bas, z haut, exposant (forme)
ST=[(0.00,0.10,0.48,0.62,2.2),(0.20,0.42,0.22,0.92,2.3),(0.55,0.68,0.07,1.22,2.5),(1.00,0.84,0.02,1.45,2.7),
    (1.55,0.92,0.00,1.56,3.0),(2.50,0.95,0.00,1.60,3.0),(3.30,0.93,0.04,1.62,3.0),(3.90,0.72,0.30,1.66,2.8),
    (4.55,0.40,0.72,1.46,2.4),(5.20,0.20,0.96,1.36,2.0)]
def section(x,w,zb,zt,n,npts=24):
    zc=(zb+zt)/2; h=(zt-zb)/2; pts=[]
    for k in range(npts):
        t=2*math.pi*k/npts
        c,s=math.cos(t),math.sin(t)
        y=w*np.sign(c)*abs(c)**(2/n); z=zc+h*np.sign(s)*abs(s)**(2/n)
        # bas plus plat, haut plus galbé
        pts.append(occ.addPoint(x,y,z))
    pts.append(pts[0])
    c=occ.addBSpline(pts); return occ.addCurveLoop([c])
wires=[section(*s) for s in ST]
vol=occ.addThruSections(wires,makeSolid=True,makeRuled=False)  # volume du fuselage
wEnd=section(8.10,0.11,1.11,1.33,2.0)
boom=occ.addThruSections([wires[-1],wEnd],makeSolid=True,makeRuled=True)
fu,_=occ.fuse([e for e in vol if e[0]==3],[e for e in boom if e[0]==3])
occ.synchronize()
V=fu[0][1]
# --- outils : vitrages et portes (solides arrondis)
def rbox(x0,x1,y0,y1,z0,z1,r):
    b=occ.addBox(x0,y0,z0,x1-x0,y1-y0,z1-z0)
    occ.synchronize()
    fs=gmsh.model.getBoundary([(3,b)],combined=False,oriented=False)
    ed=list({abs(e[1]) for e in gmsh.model.getBoundary(fs,combined=False,oriented=False)})
    # arrondir les 4 arêtes parallèles à y
    sel=[]
    for e in ed:
        bb=gmsh.model.getBoundingBox(1,e)
        if abs(bb[4]-bb[1])>1e-6 and abs(bb[3]-bb[0])<1e-6 and abs(bb[5]-bb[2])<1e-6: sel.append(e)
    out=occ.fillet([b],sel,[r],removeVolume=True); occ.synchronize()
    return out[0][1]
tools={}
for sg in (1,-1):
    ylo,yhi=(0.06,1.3) if sg>0 else (-1.3,-0.06)
    tools.setdefault('verriere',[]).append(rbox(-0.2,1.45,ylo,yhi,0.78,2.0,0.15))
    tools.setdefault('vitre_menton',[]).append(rbox(0.30,0.95,(0.18 if sg>0 else -1.3),(1.3 if sg>0 else -0.18),0.10,0.55,0.10))
    tools.setdefault('vitre_porte_av',[]).append(rbox(1.68,2.42,(0.3 if sg>0 else -1.5),(1.5 if sg>0 else -0.3),0.78,1.36,0.12))
    tools.setdefault('vitre_porte_ar',[]).append(rbox(2.70,3.32,(0.3 if sg>0 else -1.5),(1.5 if sg>0 else -0.3),0.78,1.32,0.12))
    tools.setdefault('porte_av',[]).append(rbox(1.58,2.52,(0.3 if sg>0 else -1.5),(1.5 if sg>0 else -0.3),0.12,1.46,0.10))
    tools.setdefault('porte_ar',[]).append(rbox(2.60,3.42,(0.3 if sg>0 else -1.5),(1.5 if sg>0 else -0.3),0.14,1.44,0.10))
# --- structures internes (plaques) obtenues par intersection avec le volume
def plate_x(x):  # cadre : anneau
    d=occ.addDisk(x,0,0.9,1.5,1.5,zAxis=[1,0,0],xAxis=[0,1,0])
    return d
pl=[]
# plancher
fl=occ.addRectangle(0.45,-1.2,0,3.10,2.4); occ.translate([(2,fl)],0,0,0.12); pl.append(('plancher',fl))
# toit-plateforme de transmission
# cadres
for xf in (1.55,2.55,3.45):
    pl.append(('cadre',plate_x(xf)))
occ.synchronize()
# découpe des plaques par le volume du fuselage (copie)
Vc=occ.copy([(3,V)])
inside=[]
for name,s in pl:
    out,_=occ.intersect([(2,s)],Vc,removeObject=True,removeTool=False)
    inside+= [(name,o[1]) for o in out]
occ.remove(Vc,recursive=True)
occ.synchronize()
# cadres : garder un anneau (retirer le centre)
ring=[]
for name,s in inside:
    if name=='cadre':
        bb=gmsh.model.getBoundingBox(2,s); xc=bb[0]; yc=0; zc=(bb[2]+bb[5])/2
        sx=(bb[4]-bb[1]); sz=(bb[5]-bb[2])
        hole=occ.addDisk(xc,0,zc+0.05,sx/2-0.09,sz/2-0.12,zAxis=[1,0,0],xAxis=[0,1,0])
        out,_=occ.cut([(2,s)],[(2,hole)]); ring+=[(name,o[1]) for o in out]
    else: ring.append((name,s))
inside=ring
# boîte de transmission + mât (surfaces de solides)
gb=occ.addBox(2.42,-0.30,1.50,0.66,0.60,0.45)
# pales (racines) du rotor principal
blades=[]
for a in (0,90,180,270):
    bl=occ.addRectangle(0.20,-0.09,0,1.6,0.18); occ.rotate([(2,bl)],0,0,0,0,0,1,math.radians(a+20)); occ.translate([(2,bl)],2.75,0,2.54); blades.append((2,bl))
# patins : traverses + patins
skid=[]
XR=float(sys.argv[3]) if len(sys.argv)>3 else 3.40
for xc in (1.55,XR):
    for sg in (1,-1):
        p0=(xc,sg*0.45,0.25); p1=(xc,sg*1.05,-0.45)
        skid.append((3,occ.addCylinder(p0[0],p0[1],p0[2],0,p1[1]-p0[1],p1[2]-p0[2],0.035)))
for sg in (1,-1):
    skid.append((3,occ.addCylinder(0.55,sg*1.05,-0.45,3.7,0,0,0.04)))
# dérive et stabilisateur
fin=occ.addPolygon if False else None
pts=[occ.addPoint(*p) for p in [(7.55,0,1.15),(8.15,0,1.15),(8.35,0,1.95),(8.05,0,1.95)]]
ln=[occ.addLine(pts[i],pts[(i+1)%4]) for i in range(4)]; finS=occ.addPlaneSurface([occ.addCurveLoop(ln)])
pts=[occ.addPoint(*p) for p in [(6.45,-0.75,1.18),(6.85,-0.75,1.18),(6.85,0.75,1.18),(6.45,0.75,1.18)]]
ln=[occ.addLine(pts[i],pts[(i+1)%4]) for i in range(4)]; stab=occ.addPlaneSurface([occ.addCurveLoop(ln)])
mast=occ.addCylinder(2.75,0,1.95,0,0,0.55,0.07)
hub=occ.addCylinder(2.75,0,2.50,0,0,0.08,0.24)
# dérive
fin=occ.addRectangle(0,0,0,0.65,0.85); occ.rotate([(2,fin)],0,0,0,1,0,0,math.pi/2); occ.translate([(2,fin)],7.55,0,1.15)
occ.synchronize()
# peau = bord du volume
skin=[(2,e[1]) for e in gmsh.model.getBoundary([(3,V)],oriented=False)]
Vref=occ.copy([(3,V)]); occ.remove([(3,V)]); occ.synchronize()
groups={}
def inter(objs,tl):
    out,_=occ.intersect(occ.copy(objs),occ.copy(tl),removeObject=True,removeTool=True); return out
def cutf(objs,tl):
    out,_=occ.cut(objs,occ.copy(tl),removeObject=True,removeTool=True); return out
win_tools={k:[(3,t) for t in tools[k]] for k in ['verriere','vitre_menton','vitre_porte_av','vitre_porte_ar']}
roof=[(3,occ.addBox(1.80,-1.3,1.50,1.9,2.6,0.6))]
encP=[(3,rbox(1.48,3.52,0.25,1.6,0.04,1.50,0.10)),(3,rbox(1.48,3.52,-1.6,-0.25,0.04,1.50,0.10))]
encV=[(3,occ.addBox(-0.3,-1.4,0.68,1.86,2.8,1.4))]
door_tools={'porte_av':[(3,t) for t in tools['porte_av']],'porte_ar':[(3,t) for t in tools['porte_ar']]}
patches={}
for k,tl in win_tools.items(): patches[k]=inter(skin,tl)
for k,tl in door_tools.items():
    p=inter(skin,tl)
    for kw in ['vitre_porte_av','vitre_porte_ar']: p=cutf(p,win_tools[kw])
    patches[k]=p
patches['plateforme_BTP']=inter(skin,roof)
p=inter(skin,encP)
for t in list(door_tools.values()): p=cutf(p,t)
for t in list(win_tools.values()): p=cutf(p,t)
p=cutf(p,roof); patches['encadrement_portes']=p
p=inter(skin,encV)
for t in list(win_tools.values())+list(door_tools.values())+[encP,roof]: p=cutf(p,t)
patches['encadrement_verriere']=p
allt=[t for v in win_tools.values() for t in v]+[t for v in door_tools.values() for t in v]+roof+encP+encV+encP+encV
rest=cutf(skin,allt)
patches['peau']=rest
occ.remove(allt,recursive=True); occ.synchronize()
# fragment conforme de tout
tags=[]; names=[]
for k,v in patches.items():
    for e in v: tags.append(e); names.append(k)
for k,sid in inside: tags.append((2,sid)); names.append(k)
for k,e in [('boite_transmission',(3,gb)),('mat_rotor',(3,mast)),('moyeu_rotor',(3,hub)),('derive',(2,finS)),('stabilisateur',(2,stab))]+[('pales',b) for b in blades]+[('patins',c) for c in skid]:
    tags.append(e); names.append(k)
out,omap=occ.fragment(tags,[])
occ.synchronize()
for n,m in zip(names,omap):
    for d,t in m:
        if d==2: groups.setdefault(n,set()).add(t)
        if d==3:
            for b in gmsh.model.getBoundary([(3,t)],oriented=False): groups.setdefault(n,set()).add(abs(b[1]))
occ.remove([e for e in gmsh.model.getEntities(3) if e!=Vref[0]],recursive=False); occ.synchronize()
prec=['pales','patins','derive','stabilisateur','moyeu_rotor','mat_rotor','boite_transmission','cadre','plancher','plateforme_BTP','verriere','vitre_menton','vitre_porte_av','vitre_porte_ar','porte_av','porte_ar','encadrement_portes','encadrement_verriere','peau']
seen=set(); G2={}
for k in prec:
    for t in sorted(groups.get(k,[])):
        if t in seen: continue
        seen.add(t); G2.setdefault(k,set()).add(t)
groups=G2
# faces de la boîte de transmission situées dans la cabine : supprimées
rm=[t for t in groups['boite_transmission'] if occ.getCenterOfMass(2,t)[2]<1.58]
groups['boite_transmission']-=set(rm)
for k in ('patins','derive','stabilisateur'):
    ins=[t for t in groups.get(k,set()) if gmsh.model.isInside(3,Vref[0][1],list(occ.getCenterOfMass(2,t)))]
    groups[k]-=set(ins); rm+=ins
occ.remove([(2,t) for t in rm],recursive=True); occ.synchronize()
occ.remove(Vref,recursive=True); occ.synchronize()
alive={t for d,t in gmsh.model.getEntities(2)}
groups={k:{t for t in v if t in alive} for k,v in groups.items()}
# queue
pq=set()
for t in list(groups['peau']):
    c=occ.getCenterOfMass(2,t)
    if c[0]>4.4: pq.add(t)
groups['peau']-=pq; groups['poutre_queue']=pq
groups={k:sorted(v) for k,v in groups.items()}
print({k:len(v) for k,v in groups.items()})
json.dump(groups,open('/home/claude/helico/groups_%s.json'%(sys.argv[4] if len(sys.argv)>4 else 'X'),'w'))
gmsh.write('/home/claude/helico/helico.brep')
# maillage
PID={}
for i,(k,v) in enumerate(groups.items()):
    pg=gmsh.model.addPhysicalGroup(2,v,tag=i+1); gmsh.model.setPhysicalName(2,pg,k); PID[k]=i+1
json.dump(PID,open('/home/claude/helico/pid.json','w'))
H=float(sys.argv[1]) if len(sys.argv)>1 else 0.05
gmsh.option.setNumber('Mesh.MeshSizeMax',H); gmsh.option.setNumber('Mesh.MeshSizeMin',H/4)
gmsh.option.setNumber('Mesh.MeshSizeFromCurvature',12)
gmsh.option.setNumber('Mesh.Algorithm',int(sys.argv[2]) if len(sys.argv)>2 else 1)
gmsh.model.mesh.generate(2)
gmsh.option.setNumber('Mesh.SaveAll',0)
gmsh.write('/home/claude/helico/helico_%s.bdf'%(sys.argv[4] if len(sys.argv)>4 else 'X')); gmsh.write('/home/claude/helico/helico.msh')
print('noeuds',len(gmsh.model.mesh.getNodes()[0]))
gmsh.finalize()
