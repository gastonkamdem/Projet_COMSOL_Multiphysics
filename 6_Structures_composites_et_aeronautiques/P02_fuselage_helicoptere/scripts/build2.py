"""Hélicoptère léger de transport (6 places, type H125 / Bell 407) — géométrie de coques pour COMSOL.
Unités : m. x vers l'arrière, y à droite, z vers le haut. Plancher cabine z = 0,25.
Cabine dégagée : 2 sièges pilotes + 2 rangées de 2 sièges passagers, allée centrale libre.
Moteur et boîte de transmission sur le toit sous un capotage ; réservoir sous le plancher ;
avionique dans le nez ; batterie dans la soute arrière ; rotor anticouple sur la dérive."""
import gmsh, numpy as np, math, sys, json
OUT='/home/claude/helico2/'
gmsh.initialize(); gmsh.option.setNumber("General.Terminal",1)
gmsh.model.add("helico2"); occ=gmsh.model.occ
ZF=0.25                      # plancher
VAR=sys.argv[4] if len(sys.argv)>4 else 'init'   # 'init' : montage d'origine ; 'opt' : mât optimisé
XM=3.35                      # axe du mât rotor
# ---------- fuselage : stations (x, demi-largeur, z bas, z haut, exposant)
ST=[(0.00,0.10,0.50,0.64,2.2),(0.20,0.42,0.24,0.94,2.3),(0.55,0.68,0.08,1.24,2.5),(1.00,0.84,0.02,1.47,2.7),
    (1.55,0.92,0.00,1.58,3.0),(2.50,0.95,0.00,1.62,3.0),(3.50,0.95,0.00,1.64,3.0),(4.10,0.90,0.06,1.64,3.0),
    (4.70,0.66,0.34,1.62,2.8),(5.35,0.36,0.78,1.46,2.4),(6.00,0.20,0.98,1.36,2.0)]
def section(x,w,zb,zt,n,npts=24,open_bottom=False):
    zc=(zb+zt)/2; h=(zt-zb)/2; pts=[]
    for k in range(npts):
        t=2*math.pi*k/npts; c,s=math.cos(t),math.sin(t)
        pts.append(occ.addPoint(x,w*np.sign(c)*abs(c)**(2/n),zc+h*np.sign(s)*abs(s)**(2/n)))
    pts.append(pts[0]); return occ.addCurveLoop([occ.addBSpline(pts)])
wires=[section(*s) for s in ST]
vol=occ.addThruSections(wires,makeSolid=True,makeRuled=False)
wEnd=section(9.95,0.11,1.13,1.33,2.0)
boom=occ.addThruSections([wires[-1],wEnd],makeSolid=True,makeRuled=True)
fu,_=occ.fuse([e for e in vol if e[0]==3],[e for e in boom if e[0]==3]); occ.synchronize()
V=fu[0][1]
# ---------- capotage moteur + boîte (au-dessus du toit)
CW=[(2.30,0.34,1.30,1.80,2.4),(3.00,0.58,1.30,2.22,2.8),(4.00,0.62,1.30,2.26,2.8),(5.00,0.50,1.30,2.14,2.6),(5.80,0.24,1.25,1.62,2.2)]
cv=occ.addThruSections([section(*c) for c in CW],makeSolid=True,makeRuled=False)
VC=[e for e in cv if e[0]==3][0][1]
occ.synchronize()
def quad(P4):
    q=[occ.addPoint(*p) for p in P4]; ll=[occ.addLine(q[i],q[(i+1)%4]) for i in range(4)]
    return occ.addPlaneSurface([occ.addCurveLoop(ll)])
def rbox(x0,x1,y0,y1,z0,z1,r):
    b=occ.addBox(x0,y0,z0,x1-x0,y1-y0,z1-z0); occ.synchronize()
    fs=gmsh.model.getBoundary([(3,b)],combined=False,oriented=False)
    ed=list({abs(e[1]) for e in gmsh.model.getBoundary(fs,combined=False,oriented=False)})
    sel=[e for e in ed if (lambda bb:abs(bb[4]-bb[1])>1e-6 and abs(bb[3]-bb[0])<1e-6 and abs(bb[5]-bb[2])<1e-6)(gmsh.model.getBoundingBox(1,e))]
    out=occ.fillet([b],sel,[r],removeVolume=True); occ.synchronize(); return out[0][1]
tools={}
for sg in (1,-1):
    Y=lambda a,b:(a,b) if sg>0 else (-b,-a)
    tools.setdefault('verriere',[]).append(rbox(-0.2,1.45,*Y(0.06,1.3),0.80,2.0,0.15))
    tools.setdefault('vitre_menton',[]).append(rbox(0.30,0.95,*Y(0.18,1.3),0.12,0.55,0.10))
    tools.setdefault('vitre_porte_av',[]).append(rbox(1.68,2.32,*Y(0.3,1.5),0.80,1.38,0.12))
    tools.setdefault('vitre_porte_ar',[]).append(rbox(2.72,3.82,*Y(0.3,1.5),0.82,1.36,0.12))
    tools.setdefault('porte_av',[]).append(rbox(1.60,2.42,*Y(0.3,1.5),0.27,1.48,0.10))
    tools.setdefault('porte_ar',[]).append(rbox(2.58,3.96,*Y(0.3,1.5),0.27,1.46,0.10))
# ---------- structure interne (plaques coupées par le volume du fuselage)
pl=[]
fl=occ.addRectangle(0.45,-1.2,ZF,3.60,2.4); pl.append(('plancher',fl))
for xf in ((1.55,2.45,3.35) if VAR=='init' else (1.55,2.45,3.35,5.85)): pl.append(('cadre@%g'%xf,occ.addDisk(xf,0,0.9,1.5,1.5,zAxis=[1,0,0],xAxis=[0,1,0])))
pl.append(('cloison_arriere',occ.addDisk(4.05,0,0.9,1.5,1.5,zAxis=[1,0,0],xAxis=[0,1,0])))
for sg in (1,-1):   # poutres de plancher (quilles) et poutres de toit (raidisseurs longitudinaux)
    pl.append(('raidisseurs',quad([(0.45,sg*0.45,-0.05),(4.05,sg*0.45,-0.05),(4.05,sg*0.45,ZF),(0.45,sg*0.45,ZF)])))
    pl.append(('raidisseurs',quad([(1.55,sg*0.30,1.30),(4.05,sg*0.30,1.30),(4.05,sg*0.30,1.75),(1.55,sg*0.30,1.75)])))
# pupitre central (console) et tableau de bord
pl.append(('tableau_bord',quad([(1.20,0,ZF),(1.65,0,ZF),(1.65,0,ZF+0.50),(1.20,0,ZF+0.50)])))
pl.append(('tableau_bord',quad([(1.20,-1.2,ZF+0.35),(1.20,1.2,ZF+0.35),(1.20,1.2,ZF+0.80),(1.20,-1.2,ZF+0.80)])))   # tableau de bord fixé aux flancs
occ.synchronize()
Vc=occ.copy([(3,V)]); inside=[]
for name,s in pl:
    out,_=occ.intersect([(2,s)],Vc,removeObject=True,removeTool=False); inside+=[(name,o[1]) for o in out]
occ.remove(Vc,recursive=True); occ.synchronize()
ring=[]
for name,s in inside:
    if name.startswith('cadre'):
        xc=float(name.split('@')[1]); bb=occ.getBoundingBox(2,s); zc=(bb[2]+bb[5])/2; sx=bb[4]-bb[1]; sz=bb[5]-bb[2]
        hole=occ.addDisk(xc,0,zc+0.05,sx/2-0.10,sz/2-0.13,zAxis=[1,0,0],xAxis=[0,1,0])
        out,_=occ.cut([(2,s)],[(2,hole)]); occ.synchronize(); ring+=[('cadre',o[1]) for o in out]
        print('cadre',xc,'bb',[round(v,3) for v in bb],'pieces',len(out))
    else: ring.append((name,s))
inside=ring
# cloison pare-feu entre boîte et moteur (dans le capotage, au-dessus du toit)
fw=quad([(4.12,-0.8,1.2),(4.12,0.8,1.2),(4.12,0.8,2.4),(4.12,-0.8,2.4)])
Vcc=occ.copy([(3,VC)]); out,_=occ.intersect([(2,fw)],Vcc,removeObject=True,removeTool=True)
Vf=occ.copy([(3,V)]); out,_=occ.cut(out,Vf,removeObject=True,removeTool=True); occ.synchronize()
inside+=[('cloison_pare_feu',o[1]) for o in out if o[0]==2]
# ---------- sièges : assise, dossier, deux pieds (supports)
seats=[]
def seat(xp,yc,grp):
    a=occ.addRectangle(xp,yc-0.22,ZF+0.30,0.45,0.44); seats.append((grp,a))
    p=[occ.addPoint(xp+0.45,yc-0.22,ZF+0.30),occ.addPoint(xp+0.45,yc+0.22,ZF+0.30),occ.addPoint(xp+0.58,yc+0.22,ZF+0.95),occ.addPoint(xp+0.58,yc-0.22,ZF+0.95)]
    l=[occ.addLine(p[i],p[(i+1)%4]) for i in range(4)]; seats.append((grp,occ.addPlaneSurface([occ.addCurveLoop(l)])))
    for yl in (yc-0.20,yc+0.20):   # flasques latéraux (cadre de siège)
        q=[occ.addPoint(xp+0.06,yl,ZF),occ.addPoint(xp+0.39,yl,ZF),occ.addPoint(xp+0.39,yl,ZF+0.30),occ.addPoint(xp+0.06,yl,ZF+0.30)]
        ll=[occ.addLine(q[i],q[(i+1)%4]) for i in range(4)]; seats.append(('supports_sieges',occ.addPlaneSurface([occ.addCurveLoop(ll)])))
    for xl in (xp+0.06,xp+0.39):
        q=[occ.addPoint(xl,yc-0.20,ZF),occ.addPoint(xl,yc+0.20,ZF),occ.addPoint(xl,yc+0.20,ZF+0.30),occ.addPoint(xl,yc-0.20,ZF+0.30)]
        ll=[occ.addLine(q[i],q[(i+1)%4]) for i in range(4)]; seats.append(('supports_sieges',occ.addPlaneSurface([occ.addCurveLoop(ll)])))
for sg in (1,-1):
    seat(1.70,sg*0.45,'sieges_pilotes')
    seat(2.60,sg*0.50,'sieges_passagers'); seat(3.42,sg*0.50,'sieges_passagers')
# ---------- commandes de vol : manches cycliques, leviers de pas collectif, palonniers
cmd=[]
for sg in (1,-1):
    cmd.append(occ.addCylinder(1.62,sg*0.45,ZF,0,0,0.62,0.016))
    cmd.append(occ.addCylinder(2.05,sg*0.74,ZF,-0.30,0,0.22,0.016))
    q=[occ.addPoint(1.32,sg*0.30,ZF),occ.addPoint(1.32,sg*0.58,ZF),occ.addPoint(1.32,sg*0.58,ZF+0.22),occ.addPoint(1.32,sg*0.30,ZF+0.22)]
    ll=[occ.addLine(q[i],q[(i+1)%4]) for i in range(4)]; seats.append(('commandes_vol',occ.addPlaneSurface([occ.addCurveLoop(ll)])))
# ---------- équipements
ZB0,ZB1=1.70,2.05                                                  # carter de boîte : bas / haut
gb=occ.addBox(XM-0.35,-0.30,ZB0,0.70,0.60,ZB1-ZB0)                 # carter de boîte de transmission principale
eng=occ.addCylinder(4.20,0,1.86,0.75,0,0,0.20)                     # turbomoteur
shaft=occ.addCylinder(XM+0.35,0,1.80,4.20-(XM+0.35),0,0,0.04)      # arbre de transmission moteur -> boîte
mounts=[quad([(xm,-0.18,1.50),(xm,0.18,1.50),(xm,0.18,1.72),(xm,-0.18,1.72)]) for xm in (4.35,4.80)]
hyd=occ.addBox(XM-0.25,0.34,1.50,0.40,0.14,0.26)                    # groupe hydraulique
avi=occ.addBox(0.50,-0.32,ZF,0.45,0.64,0.32)                         # baie avionique (nez)
tank=occ.addBox(2.52,-0.38,-0.05,0.76,0.76,0.29) if VAR=='init' else occ.addBox(2.52,-0.40,0.07,0.76,0.80,0.18)   # opt : réservoir suspendu au plancher, décollé de la peau inférieure    # réservoir entre les cadres 2,45 et 3,35                    # réservoir sous le plancher
bat=occ.addBox(4.15,-0.28,0.00,0.35,0.56,0.40)                       # batterie / baie électrique (soute)
# bâti de transmission : 2 longrines verticales (sur les poutres de toit) + 4 barres de suspension vers les cadres
bati=[quad([(XM-0.35,sg*0.30,1.40),(XM+0.35,sg*0.30,1.40),(XM+0.35,sg*0.30,ZB0),(XM-0.35,sg*0.30,ZB0)]) for sg in (1,-1)]
bars=[]
for sg in (1,-1):
    for (xa,xb,zb) in ((XM-0.35,2.233,1.45),(XM+0.35,4.212,1.45)):   # pieds des barres sur le cadre 2,45 m et la cloison 4,05 m
        L=math.sqrt((xb-xa)**2+(zb-ZB1)**2); bars.append(occ.addCylinder(xa,sg*0.30,ZB1,xb-xa,0,zb-ZB1,0.022))
gous=[]; fillet=[]
if VAR=='opt':
    # congé dorsal de dérive (raccordement progressif dérive / poutre de queue)
    fillet.append(quad([(8.80,0,1.26),(9.22,0,1.26),(9.22,0,1.28),(8.80,0,1.26)]) if False else None)
    fillet=[]
    q=[occ.addPoint(*p) for p in [(8.80,0,1.26),(9.22,0,1.28),(9.333,0,1.47)]]
    # (supprimé après calcul : ce congé attirait la charge dans la dérive, 4 -> 34 MPa, sans bénéfice)
    for sg in (1,-1):
        for (xf,xa) in ((2.45,2.75),(4.05,3.75)):
            gous.append(quad([(xf,sg*0.30,1.50),(xa,sg*0.30,1.50),(xa,sg*0.30,1.70),(xf,sg*0.30,1.78)]))   # gousset de pied de barre
# mât rotor, paliers et moyeu
if VAR=='init': RM,ZP,flare=0.050,2.12,False      # Ø100, palier supérieur bas, raccord vif au moyeu
else:           RM,ZP,flare=0.075,2.35,True       # Ø150, palier supérieur remonté, congé conique au moyeu
ZHB=2.85
LC=0.20                                           # hauteur du congé conique (raccordement progressif au moyeu)
mast=occ.addCylinder(XM,0,ZB0,0,0,(ZHB-LC if flare else ZHB)-ZB0,RM)
cone=occ.addCone(XM,0,ZHB-LC,0,0,LC,RM,0.15) if flare else None
hub=occ.addCylinder(XM,0,ZHB,0,0,0.08,0.26)
pb=occ.addRectangle(XM-0.35,-0.30,1.82,0.70,0.60); pbh=occ.addDisk(XM,0,1.82,RM,RM)
pb=occ.cut([(2,pb)],[(2,pbh)])[0][0][1]                             # palier inférieur (dans le carter)
coll=occ.addCylinder(XM,0,ZB1,0,0,ZP-ZB1,RM+0.045)                  # fût du palier supérieur
cap=occ.addDisk(XM,0,ZP,RM+0.045,RM+0.045); caph=occ.addDisk(XM,0,ZP,RM,RM)
cap=occ.cut([(2,cap)],[(2,caph)])[0][0][1]                          # palier supérieur (anneau)
# ---------- train d'atterrissage
skid=[]
for xc in (2.45,4.05):
    for sg in (1,-1):
        skid.append(occ.addCylinder(xc,sg*0.45,0.25,0,sg*0.65,-0.70,0.038))
for sg in (1,-1): skid.append(occ.addCylinder(1.10,sg*1.10,-0.45,4.30,0,0,0.04))
# ---------- empennage et rotor anticouple (architecture type Bell 206)
# dérive supérieure et dérive ventrale dans le plan y = 0, en bout de poutre
pts=[occ.addPoint(*p) for p in [(9.22,0,1.28),(9.78,0,1.28),(9.98,0,2.02),(9.66,0,2.02)]]
finS=occ.addPlaneSurface([occ.addCurveLoop([occ.addLine(pts[i],pts[(i+1)%4]) for i in range(4)])])
pts=[occ.addPoint(*p) for p in [(9.40,0,1.18),(9.80,0,1.18),(9.90,0,0.72),(9.62,0,0.72)]]
finV=occ.addPlaneSurface([occ.addCurveLoop([occ.addLine(pts[i],pts[(i+1)%4]) for i in range(4)])])
# stabilisateur horizontal : nettement en avant du disque du rotor anticouple
pts=[occ.addPoint(*p) for p in [(8.05,-0.85,1.21),(8.45,-0.85,1.21),(8.45,0.85,1.21),(8.05,0.85,1.21)]]
stab=occ.addPlaneSurface([occ.addCurveLoop([occ.addLine(pts[i],pts[(i+1)%4]) for i in range(4)])])
# transmission arrière : arbre moteur -> arbre de queue (dans la poutre) -> boîte de renvoi d'angle à 90°
XT,YT,ZT,RT=10.06,0.33,1.23,0.83          # centre du rotor anticouple, plan des pales, rayon (Ø 1,66 m)
tsh1=occ.addCylinder(4.95,0,1.86,0.97*(6.10-4.95),0,0.97*(1.17-1.86),0.028)   # arbre incliné moteur -> accouplement flexible (jeu, pas de flexion transmise)
tsh2=occ.addCylinder(6.10,0,1.17,10.00-6.10,0,ZT-1.17,0.028)         # arbre de queue dans la poutre
hangers=[]
for xh in (6.80,7.60,8.65,9.88):                                     # cadres de poutre / paliers d'arbre
    dsk=occ.addDisk(xh,0,1.20,0.4,0.4,zAxis=[1,0,0],xAxis=[0,1,0]); Vh=occ.copy([(3,V)])
    o,_=occ.intersect([(2,dsk)],Vh,removeObject=True,removeTool=True); hangers+=[e[1] for e in o if e[0]==2]
gb90=occ.addBox(9.95,-0.14,ZT-0.13,0.20,0.28,0.26)                  # boîte de renvoi d'angle à 90° (bridée sur la fin de poutre)
trs=occ.addCylinder(XT,0.14,ZT,0,YT-0.03-0.14,0,0.032)              # arbre de sortie (axe transversal)
trh=occ.addCylinder(XT,YT-0.03,ZT,0,0.06,0,0.075)                   # moyeu du rotor anticouple
trb=[]
for ang in (0,180):                                                  # deux pales opposées
    q=[occ.addPoint(XT+0.02,YT,ZT-0.07),occ.addPoint(XT+RT,YT,ZT-0.07),occ.addPoint(XT+RT,YT,ZT+0.07),occ.addPoint(XT+0.02,YT,ZT+0.07)]
    ll=[occ.addLine(q[i],q[(i+1)%4]) for i in range(4)]; b=occ.addPlaneSurface([occ.addCurveLoop(ll)])
    occ.rotate([(2,b)],XT,YT,ZT,0,1,0,math.radians(ang)); trb.append(b)
occ.synchronize()
# ---------- peau, découpes, capotage
skin=[(2,e[1]) for e in gmsh.model.getBoundary([(3,V)],oriented=False)]
cowl=[(2,e[1]) for e in gmsh.model.getBoundary([(3,VC)],oriented=False)]
Vref=occ.copy([(3,V)])
def inter(objs,tl): return occ.intersect(occ.copy(objs),occ.copy(tl),removeObject=True,removeTool=True)[0]
def cutf(objs,tl): return occ.cut(objs,occ.copy(tl),removeObject=True,removeTool=True)[0]
cowl=cutf(cowl,[(3,V)])                                  # partie du capotage hors du fuselage
cowl=cutf(cowl,[(3,occ.addCylinder(XM,0,1.9,0,0,0.6,0.14))])  # passage du mât
win={k:[(3,t) for t in tools[k]] for k in ['verriere','vitre_menton','vitre_porte_av','vitre_porte_ar']}
doors={'porte_av':[(3,t) for t in tools['porte_av']],'porte_ar':[(3,t) for t in tools['porte_ar']]}
encP=[(3,rbox(1.50,4.04,0.25,1.6,0.16,1.56,0.10)),(3,rbox(1.50,4.04,-1.6,-0.25,0.16,1.56,0.10))]
encV=[(3,occ.addBox(-0.3,-1.4,0.70,1.86,2.8,1.4))]
P={}
for k,tl in win.items(): P[k]=inter(skin,tl)
for k,tl in doors.items():
    p=inter(skin,tl)
    for kw in ['vitre_porte_av','vitre_porte_ar']: p=cutf(p,win[kw])
    P[k]=p
P['plateforme_BTP']=inter(skin,[(3,VC)])
p=inter(skin,encP)
for t in list(doors.values())+list(win.values()): p=cutf(p,t)
P['encadrement_portes']=cutf(p,[(3,VC)])
p=inter(skin,encV)
for t in list(win.values())+list(doors.values())+[encP,[(3,VC)]]: p=cutf(p,t)
P['encadrement_verriere']=p
allt=[t for v in win.values() for t in v]+[t for v in doors.values() for t in v]+encP+encV
rest=cutf(skin,allt+[(3,VC)]); P['peau']=rest
occ.remove(allt+[(3,VC)],recursive=True); occ.remove([(3,V)],recursive=False); occ.synchronize()
# ---------- fragment conforme
tags=[]; names=[]
def add(n,e): tags.append(e); names.append(n)
for k,v in P.items():
    for e in v: add(k,e)
for e in cowl: add('capotage',e)
for k,s in inside: add(k,(2,s))
for k,s in seats: add(k,(2,s))
for c in cmd: add('commandes_vol',(3,c))
for k,e in [('boite_transmission',(3,gb)),('moteur',(3,eng)),('arbre_moteur',(3,shaft)),('equipements_hydrauliques',(3,hyd)),
            ('baie_avionique',(3,avi)),('reservoir',(3,tank)),('baie_electrique',(3,bat)),('mat_rotor',(3,mast)),('moyeu_rotor',(3,hub)),('palier_superieur',(3,coll)),('palier_superieur',(2,cap)),('palier_inferieur',(2,pb)),
            ('derive',(2,finS)),('derive',(2,finV)),('stabilisateur',(2,stab)),('arbre_anticouple',(3,trs)),('moyeu_anticouple',(3,trh)),
            ('arbre_queue',(3,tsh1)),('arbre_queue',(3,tsh2)),('boite_renvoi_90',(3,gb90))]: add(k,e)
for h in hangers: add('cadres_poutre_queue',(2,h))
for m in mounts: add('supports_moteur',(2,m))
for b in bati: add('bati_transmission',(2,b))
for b in bars: add('barres_suspension',(3,b))
for g in gous: add('goussets',(2,g))
for f_ in fillet: add('raidisseurs_ajoutes',(2,f_))
if cone: add('conge_mat',(3,cone))
for b in trb: add('pales_anticouple',(2,b))
for c in skid: add('patins',(3,c))
out,omap=occ.fragment(tags,[]); occ.synchronize()
G={}
for n,m in zip(names,omap):
    for d,t in m:
        if d==2: G.setdefault(n,set()).add(t)
        if d==3:
            for b in gmsh.model.getBoundary([(3,t)],oriented=False): G.setdefault(n,set()).add(abs(b[1]))
occ.remove([e for e in gmsh.model.getEntities(3) if e!=Vref[0]],recursive=False); occ.synchronize()
prec=['pales_anticouple','moyeu_anticouple','arbre_anticouple','boite_renvoi_90','arbre_queue','cadres_poutre_queue','patins','derive','stabilisateur','moyeu_rotor','conge_mat','mat_rotor','palier_superieur','palier_inferieur','barres_suspension','goussets','raidisseurs_ajoutes','bati_transmission','arbre_moteur',
      'supports_moteur','moteur','boite_transmission','equipements_hydrauliques','cloison_pare_feu','commandes_vol','supports_sieges','sieges_pilotes',
      'sieges_passagers','tableau_bord','baie_avionique','reservoir','baie_electrique','cadre','cloison_arriere','raidisseurs','plancher',
      'capotage','plateforme_BTP','verriere','vitre_menton','vitre_porte_av','vitre_porte_ar','porte_av','porte_ar','encadrement_portes','encadrement_verriere','peau']
if VAR=='opt': prec.remove('plancher'); prec.insert(prec.index('reservoir'),'plancher')   # le plancher garde sa face au-dessus du réservoir suspendu
seen=set(); G2={}
for k in prec:
    for t in sorted(G.get(k,[])):
        if t in seen: continue
        seen.add(t); G2.setdefault(k,set()).add(t)
G=G2; com=lambda t:occ.getCenterOfMass(2,t)
rm=[]
# faces des boîtes situées sous le toit / sous le plancher / hors du fuselage : supprimées
for t in list(G.get('equipements_hydrauliques',[])):
    if com(t)[2]<1.56: rm.append(t)
for t in list(G.get('baie_avionique',[])):
    if com(t)[2]<ZF+0.005: rm.append(t)
for k in ('reservoir','baie_electrique'):
    for t in list(G.get(k,[])):
        if not gmsh.model.isInside(3,Vref[0][1],list(com(t))): rm.append(t)
for t in list(G.get('supports_moteur',[])):
    if gmsh.model.isInside(3,Vref[0][1],list(com(t))): rm.append(t)
for k in ('patins','derive','stabilisateur','arbre_anticouple'):
    for t in list(G.get(k,[])):
        if gmsh.model.isInside(3,Vref[0][1],list(com(t))): rm.append(t)
for t in list(G.get('cadres_poutre_queue',[])):
    if not gmsh.model.isInside(3,Vref[0][1],list(com(t))): rm.append(t)
for k in ('bati_transmission','barres_suspension','goussets','raidisseurs_ajoutes'):
    for t in list(G.get(k,[])):
        if gmsh.model.isInside(3,Vref[0][1],list(com(t))): rm.append(t)
# extrémités planes inutiles des cylindres (bouchons) du fût de palier et des barres
for t in list(G.get('palier_superieur',[])):
    c=com(t)
    if abs(c[2]-ZB1)<1e-3: rm.append(t)
for t in list(G.get('arbre_moteur',[])):
    c=com(t)
    if c[0]<XM+0.35 or c[0]>4.20: rm.append(t)
for k in G: G[k]-=set(rm)
occ.remove([(2,t) for t in set(rm)],recursive=True); occ.synchronize()
occ.remove(Vref,recursive=True); occ.synchronize()
alive={t for d,t in gmsh.model.getEntities(2)}
G={k:{t for t in v if t in alive} for k,v in G.items()}
pq={t for t in G['peau'] if com(t)[0]>5.9}; G['peau']-=pq; G['poutre_queue']=pq
G={k:sorted(v) for k,v in G.items() if v}
print({k:len(v) for k,v in G.items()})
json.dump(G,open(OUT+'groups_%s.json'%VAR,'w'))
for i,(k,v) in enumerate(G.items()):
    pg=gmsh.model.addPhysicalGroup(2,v,tag=i+1); gmsh.model.setPhysicalName(2,pg,k)
json.dump({k:i+1 for i,k in enumerate(G)},open(OUT+'pid.json','w'))
H=float(sys.argv[1]) if len(sys.argv)>1 else 0.07
gmsh.option.setNumber('Mesh.MeshSizeMax',H); gmsh.option.setNumber('Mesh.MeshSizeMin',H/5)
gmsh.option.setNumber('Mesh.MeshSizeFromCurvature',12); gmsh.option.setNumber('Mesh.Algorithm',int(sys.argv[2]) if len(sys.argv)>2 else 6)
if len(sys.argv)>3 and sys.argv[3]=='nomesh':
    gmsh.write(OUT+'helico2.brep'); gmsh.finalize(); sys.exit()
fine=[t for k in ('mat_rotor','conge_mat','palier_superieur','palier_inferieur','moyeu_rotor') for t in G.get(k,[])]
pts=gmsh.model.getBoundary([(2,t) for t in fine],combined=False,oriented=False,recursive=True)
gmsh.model.mesh.setSize([p for p in pts if p[0]==0],0.018)      # maillage fin du mât, du congé et des paliers
fbar=[t for k in ('barres_suspension','bati_transmission','boite_transmission') for t in G.get(k,[])]
pts=gmsh.model.getBoundary([(2,t) for t in fbar],combined=False,oriented=False,recursive=True)
gmsh.model.mesh.setSize([p for p in pts if p[0]==0],0.035)
gmsh.option.setNumber('Mesh.MeshSizeExtendFromBoundary',1)
gmsh.model.mesh.generate(2); gmsh.option.setNumber('Mesh.SaveAll',0)
gmsh.write(OUT+'helico2_%s.bdf'%VAR); gmsh.write(OUT+'helico2_%s.msh'%VAR)
print('noeuds',len(gmsh.model.mesh.getNodes()[0]))
gmsh.finalize()
