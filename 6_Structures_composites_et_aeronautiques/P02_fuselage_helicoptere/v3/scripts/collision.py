"""Vérification géométrique : disque balayé par les pales du rotor anticouple sur un tour complet
contre tous les éléments fixes (dérive, poutre, boîte de renvoi, stabilisateur, etc.)."""
import gmsh, numpy as np, sys, json
MSH=sys.argv[1]
XT,YT,ZT,RT=10.06,0.33,1.23,0.83
e_pale=0.025      # épaisseur réelle de pale (profil) ; battement admis ±2° en bout
gmsh.initialize(); gmsh.option.setNumber('General.Terminal',0); gmsh.open(MSH)
tags,xyz,_=gmsh.model.mesh.getNodes(); P=np.zeros((int(tags.max())+1,3)); P[tags.astype(int)]=xyz.reshape(-1,3)
rot={'pales_anticouple','moyeu_anticouple','arbre_anticouple'}
res=[]
for d,pg in gmsh.model.getPhysicalGroups(2):
    n=gmsh.model.getPhysicalName(2,pg)
    if n in rot: continue
    nodes=set()
    for s in gmsh.model.getEntitiesForPhysicalGroup(2,pg):
        nt,_,_=gmsh.model.mesh.getNodes(2,s,includeBoundary=True); nodes.update(nt.astype(int))
    X=P[list(nodes)]
    r=np.hypot(X[:,0]-XT,X[:,2]-ZT); dy=np.abs(X[:,1]-YT)
    # demi-épaisseur du volume balayé : profil + battement de ±2° proportionnel au rayon
    half=e_pale/2+np.radians(2.0)*np.minimum(r,RT)
    # distance au volume balayé (anneau r<=RT, |y-YT|<=half)
    dr=np.maximum(r-RT,0); dyy=np.maximum(dy-half,0); dist=np.hypot(dr,dyy)
    i=np.argmin(dist); res.append((dist[i],n,X[i]))
res.sort()
out=[f"{n:28s} jeu minimal {d*1000:7.0f} mm  au point ({x[0]:.2f}, {x[1]:.2f}, {x[2]:.2f})" for d,n,x in res[:10]]
print('\n'.join(out))
print('COLLISION' if res[0][0]<=0 else f'AUCUNE COLLISION — jeu minimal {res[0][0]*1000:.0f} mm avec {res[0][1]}')
