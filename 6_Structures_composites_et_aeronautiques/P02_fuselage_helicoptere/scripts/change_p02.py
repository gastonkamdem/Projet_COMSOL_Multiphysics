import sys; sys.argv=['x','/tmp/fr_cl']
import numpy as np
import frames as F
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
I=F.model('I','/home/claude/helico2/helico2_init.msh','/home/claude/helico2/dyn_I.npz')
O=F.model('O','/home/claude/helico2/helico2_opt.msh','/home/claude/helico2/dyn_O.npz')
W,H=1000,760
cam=F.Cam(-118,20,(3.6,0,1.55),7.2,W,H,0.95)
BGR=lambda c:(c[2],c[1],c[0])
CH=['mat_rotor','palier_superieur','barres_suspension','reservoir']
def rend(M,col):
    img=np.full((H,W,3),255,np.uint8); T=M['T']; G=M['G']
    cols=np.tile(BGR((200,200,198)),(len(T),1)).astype(float); al=np.ones(len(T))
    skin=np.isin(G,['peau','porte_av','porte_ar','encadrement_portes','encadrement_verriere','capotage','verriere','vitre_menton','vitre_porte_av','vitre_porte_ar'])
    cols[skin]=BGR((170,195,225)); al[skin]=0.15
    m=np.isin(G,CH); cols[m]=BGR(col)
    F.draw(img,cam,M['P'],T,cols,al); return img[:,:,::-1]
a=rend(I,(200,40,30)); b=rend(O,(30,150,60))
f,ax=plt.subplots(1,2,figsize=(20,7.8),dpi=100)
for x,im,t,c in ((ax[0],a,'PROBLÈME : modèle initial','#b2261e'),(ax[1],b,'SOLUTION S3 : modèle optimisé','#1b7f3b')):
    x.imshow(im); x.axis('off'); x.set_title(t,fontsize=17,weight='bold',color=c,loc='left')
def c2(M,g):
    n=np.unique(M['T'][M['G']==g]); xy,_=cam.proj(M['P'][n].mean(0)[None]); return xy[0]
L=[('Mât Ø100×6 à raccord vif','Mât Ø150×8 à congé conique','mat_rotor'),('Palier supérieur bas','Palier supérieur remonté','palier_superieur'),('Barres 6 mm','Barres 8 mm + goussets','barres_suspension'),('Réservoir posé sur la peau','Réservoir suspendu au plancher','reservoir')]
for i,(p,s,gg) in enumerate(L):
    for x,txt,c,M in ((ax[0],p,'#b2261e',I),(ax[1],s,'#1b7f3b',O)):
        xy=c2(M,gg); x.plot(*xy,'o',ms=9,mfc=c,mec='k')
        x.annotate(txt,xy=xy,xytext=(20 if i%2==0 else 640, 40+190*i),fontsize=12.5,weight='bold',bbox=dict(boxstyle='round',fc='white',ec=c,lw=2),arrowprops=dict(arrowstyle='-',color=c,lw=1.8))
plt.tight_layout(); plt.savefig('/tmp/P02_ce_qui_change.png',bbox_inches='tight'); print('ok')
