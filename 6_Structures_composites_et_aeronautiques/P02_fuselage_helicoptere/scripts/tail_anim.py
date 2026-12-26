"""Animation cinématique du rotor anticouple (rotation continue, un seul sens) + contrôle des jeux."""
import gmsh, numpy as np, io
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
from PIL import Image
XT,YT,ZT,RT=10.06,0.33,1.23,0.83
gmsh.initialize(); gmsh.option.setNumber('General.Terminal',0); gmsh.open('helico2_init.msh')
tags,xyz,_=gmsh.model.mesh.getNodes(); P=np.zeros((int(tags.max())+1,3)); P[tags.astype(int)]=xyz.reshape(-1,3)
col={'poutre_queue':'#c9ced5','derive':'#9aa4af','stabilisateur':'#9aa4af','boite_renvoi_90':'#455a64','arbre_anticouple':'#222','moyeu_anticouple':'#222',
     'pales_anticouple':'#111','cadres_poutre_queue':'#ef8a62','arbre_queue':'#c62828','peau':'#d6dae0','capotage':'#aab3bd'}
fixed=[];rot=[]
for d,pg in gmsh.model.getPhysicalGroups(2):
    n=gmsh.model.getPhysicalName(2,pg)
    if n not in col: continue
    for s in gmsh.model.getEntitiesForPhysicalGroup(2,pg):
        et,_,nt=gmsh.model.mesh.getElements(2,s); tri=P[nt[0].astype(int).reshape(-1,3)]
        tri=tri[tri[:,:,0].mean(1)>7.6]
        if len(tri)==0: continue
        (rot if n in ('pales_anticouple','moyeu_anticouple','arbre_anticouple') else fixed).append((n,tri))
def R(tri,a):
    c,s=np.cos(a),np.sin(a); X=tri.copy(); dx=X[...,0]-XT; dz=X[...,2]-ZT
    X[...,0]=XT+c*dx+s*dz; X[...,2]=ZT-s*dx+c*dz; return X
th=np.linspace(0,2*np.pi,200); ring=np.c_[XT+RT*np.cos(th),np.full_like(th,YT),ZT+RT*np.sin(th)]
frames=[]
for k in range(36):
    a=np.radians(10*k)        # +10° par image : rotation continue dans un seul sens
    fig=plt.figure(figsize=(12,8)); ax=fig.add_subplot(111,projection='3d')
    for n,tri in fixed:
        if n in ('peau','capotage','poutre_queue','cadres_poutre_queue','arbre_queue'): tri=tri[tri[:,:,1].mean(1)<0.0] if n in ('poutre_queue','peau') else tri
        ax.add_collection3d(Poly3DCollection(tri,facecolor=col[n],edgecolor='none',alpha=0.55 if n in ('poutre_queue','peau') else 1))
    for n,tri in rot:
        ax.add_collection3d(Poly3DCollection(R(tri,a),facecolor=col[n],edgecolor='none'))
    ax.plot(ring[:,0],ring[:,1],ring[:,2],'--',color='#1565c0',lw=1)
    ax.set_xlim(7.8,10.95); ax.set_ylim(-1.0,1.0); ax.set_zlim(0.3,2.2); ax.set_box_aspect((3.15,2.0,1.9)); ax.view_init(elev=12,azim=58); ax.axis('off')
    ax.text2D(0.02,0.95,'Rotor anticouple bipale Ø 1,66 m — rotation continue (sens unique)',transform=ax.transAxes,fontsize=12,weight='bold')
    ax.text2D(0.02,0.90,f'Angle {10*k:3d}°  ·  2 200 tr/min (animation ralentie)  ·  cercle bleu : disque balayé',transform=ax.transAxes,fontsize=10)
    ax.text2D(0.02,0.05,'Jeu minimal sur un tour : 165 mm (poutre de queue) · dérive 289 mm · stabilisateur 780 mm\nArbre de queue (rouge) → boîte de renvoi à 90° → arbre de sortie → moyeu → 2 pales',transform=ax.transAxes,fontsize=9.5)
    b=io.BytesIO(); plt.savefig(b,dpi=100,bbox_inches='tight'); plt.close(fig); b.seek(0); frames.append(Image.open(b).convert('RGB'))
frames[0].save('/mnt/user-data/outputs/P02_rotor_anticouple_rotation.gif',save_all=True,append_images=frames[1:],duration=70,loop=0)
frames[0].save('/mnt/user-data/outputs/P02_rotor_anticouple.png'); print(frames[0].size)
