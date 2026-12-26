"""Figures P05 : panneau de hublots vu de l'intérieur (rendus COMSOL + ciel)."""
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, numpy as np
from matplotlib.colors import Normalize
from matplotlib import cm
from PIL import Image
from sky import compose
src='/mnt/user-data/uploads/Projet_COMSOL_Multiphysic/P05_fuselage_hublots/'; out='/home/claude/p05h/out/'
RED='#c0392b'; GRN='#1e8449'; BLU='#1f3a93'
for f in ['W_P','W_S','geo_in']: compose(src+f+'.png','/tmp/'+f+'_sky.png')
# 1. modèle et conditions aux limites
im=np.array(Image.open('/tmp/geo_in_sky.png')); fig,ax=plt.subplots(figsize=(13,7.4)); ax.imshow(im); ax.axis('off')
def lab(t,xy,xyt,c=BLU):
    ax.annotate(t,xy=xy,xytext=xyt,fontsize=12,color=c,fontweight='bold',arrowprops=dict(arrowstyle='-|>',color=c,lw=2),bbox=dict(boxstyle='round',fc='white',ec=c))
lab('Vitre acrylique sur son joint\n(pression cabine : Chargement surfacique)',(900,500),(560,790),c='#2471a3')
lab('Cadre de hublot\n(surépaisseur de la peau)',(1290,560),(1330,790))
lab('Cadres',(640,150),(700,30),c='#a04000')
lab('Lisses',(400,275),(260,120),c=BLU)
ax.text(1795,8,'Peau : pression cabine (Chargement surfacique)\nBouts du tronçon : flexion + effort tranchant du vol (Chargement sur arête)\nPlan vertical du fuselage : Symétrie',ha='right',va='top',fontsize=11,bbox=dict(boxstyle='round',fc='white',ec='#555'))
plt.tight_layout(); plt.savefig(out+'P05_modele_conditions.png',dpi=95); plt.close()
# 2. problème / solution
fig=plt.figure(figsize=(16,5.6)); gs=fig.add_gridspec(1,3,width_ratios=[1,1,0.03],wspace=0.03)
for j,(c,t,col) in enumerate([('P','PROBLÈME : coins serrés, cadre de hublot à bord franc',RED),('S','SOLUTION : coins arrondis, bord du cadre effilé',GRN)]):
    a=fig.add_subplot(gs[0,j]); a.imshow(Image.open(f'/tmp/W_{c}_sky.png')); a.axis('off'); a.set_title(t,color=col,fontsize=14,fontweight='bold')
cax=fig.add_subplot(gs[0,2]); cb=fig.colorbar(cm.ScalarMappable(Normalize(0,250),'jet'),cax=cax); cb.set_label('Contrainte de von Mises (MPa)')
plt.savefig(out+'P05_probleme_solution.png',dpi=95,bbox_inches='tight'); plt.close()
# 3. durée de vie
fig,ax=plt.subplots(figsize=(9,4)); vals=[8509,11742,15103,180240]; names=['Problème','S1 coins R80','S2 cadre effilé','S3 solution']
ax.barh(names,vals,color=[RED,'#d68910','#d68910',GRN],height=0.5); ax.set_xscale('log'); ax.axvline(6e4,color='k',ls='--',lw=2); ax.text(6.6e4,0.5,'objectif :\n60 000 vols',va='center',fontsize=11)
for k,v in enumerate(vals): ax.text(v*1.15,k,f'{v:,} vols'.replace(',',' '),va='center',fontsize=12,fontweight='bold')
ax.set_xlim(1e3,3e6); ax.set_xlabel('Vols avant fissure au premier rang de rivets (dispersion ×3 incluse)')
for s in ['top','right']: ax.spines[s].set_visible(False)
ax.set_title('Durée de vie en fatigue autour du hublot',fontweight='bold',pad=10); plt.tight_layout(); plt.savefig(out+'P05_duree_de_vie.png',dpi=110); plt.close()
print('ok')
