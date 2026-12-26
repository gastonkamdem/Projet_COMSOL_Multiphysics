import sys; sys.argv=['x','/tmp/fr_cl']
import numpy as np, math
import frames as F
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
M=F.model('I','/home/claude/helico2/helico2_init.msh','/home/claude/helico2/dyn_I.npz')
W,H=1500,950
cam=F.Cam(-118,22,(4.6,0,1.35),12.5,W,H,0.95)
img=np.full((H,W,3),255,np.uint8)
P=M['P'].copy(); T=M['T']; G=M['G']
BGR=lambda rgb:(rgb[2],rgb[1],rgb[0])
cols=np.tile(BGR((205,205,200)),(len(T),1)).astype(float); al=np.ones(len(T))
skin=np.isin(G,['peau','porte_av','porte_ar','encadrement_portes','encadrement_verriere','capotage','verriere','vitre_menton','vitre_porte_av','vitre_porte_ar'])
cols[skin]=BGR((120,170,230)); al[skin]=0.22
grp={'fix':(['moyeu_rotor'],(200,30,30)),'mass':(['sieges_pilotes','sieges_passagers','reservoir','moteur','boite_transmission','baie_avionique','baie_electrique','equipements_hydrauliques'],(240,140,20)),
     'tail':(['moyeu_anticouple','pales_anticouple'],(30,150,60)),'mat':(['mat_rotor','palier_superieur','palier_inferieur','barres_suspension'],(90,90,100))}
for k,(gs,c) in grp.items(): m=np.isin(G,gs); cols[m]=BGR(c); al[m]=1.0
BP,BT=F.rotor_blades(0.0,P)
PP=np.vstack([P,BP]); TT=np.vstack([T,BT+len(P)]); CC=np.vstack([cols,np.tile(BGR((150,150,160)),(len(BT),1))]); AA=np.concatenate([al,np.full(len(BT),0.6)])
F.draw(img,cam,PP,TT,CC,AA)
img=img[:,:,::-1]
def c2(gs):
    m=np.isin(G,gs); n=np.unique(T[m]); xy,_=cam.proj(P[n].mean(0)[None]); return xy[0]
it=[(c2(['moyeu_rotor']),'Moyeu du rotor : Contrainte fixe\n(l\'appareil est suspendu au rotor)','#c81e1e',(980,60)),
    (np.array([690,470])*1.0,'Toute la structure : Charge de gravité\n(inertie 2,5 g ± vibration 4/tour)','#555',(60,60)),
    (c2(['reservoir']),'Sièges, réservoir, moteur, boîte… :\nCharge surfacique « Force totale » (masses)','#f08c14',(40,820)),
    (np.array([255,650])*1.0,'Peau, vitres, capotage :\nCharge surfacique (pression de l\'air, 250 km/h)','#3c78c8',(20,420)),
    (c2(['moyeu_anticouple']),'Moyeu anticouple :\npoussée 2,6 kN (±10 % à 4/tour)','#1e963c',(1050,700)),
    (np.array([330,365])*1.0,'Pales du rotor principal : composant séparé\n(centrifuge + portance + inertie, non linéaire)','#666677',(960,230))]
f,ax=plt.subplots(figsize=(15,9.5),dpi=100); ax.imshow(img); ax.axis('off')
for n,(xy,t,c,xt) in enumerate(it,1):
    ax.plot(*xy,'o',ms=12,mfc=c,mec='k',mew=1.3,zorder=5)
    ax.annotate(f'{n}  {t}',xy=xy,xytext=xt,fontsize=12.5,weight='bold',bbox=dict(boxstyle='round,pad=0.35',fc='white',ec=c,lw=2.4),arrowprops=dict(arrowstyle='-',color=c,lw=2),zorder=6)
plt.tight_layout(); plt.savefig('/tmp/P02_conditions_limites.png',bbox_inches='tight')
print('ok')
