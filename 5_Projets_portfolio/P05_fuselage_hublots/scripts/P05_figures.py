"""Figures P05 v2 à partir des images exportées de COMSOL."""
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, numpy as np
from matplotlib.image import imread
from matplotlib.colors import Normalize
from matplotlib import cm
src='/mnt/user-data/uploads/Projet_COMSOL_Multiphysic/P05_fuselage_hublots/results/'
out='/home/claude/p05v2/out/'
plt.rcParams.update({'font.size':12,'font.family':'DejaVu Sans'})
RED='#c0392b'; GRN='#1e8449'

# 1. modèle + conditions aux limites
im=imread(src+'v2_geom.png')
fig,ax=plt.subplots(figsize=(12,7.5)); ax.imshow(im); ax.axis('off')
def lab(txt,xy,xyt,c='#1f3a93'):
    ax.annotate(txt,xy=xy,xytext=xyt,fontsize=12,color=c,fontweight='bold',
        arrowprops=dict(arrowstyle='-|>',color=c,lw=2),bbox=dict(boxstyle='round',fc='white',ec=c))
lab('① Pression cabine\n(Charge sur la frontière, intérieur)',(560,560),(380,820))
lab('② Pression aérodynamique\n(Charge sur la frontière, extérieur)',(1290,420),(1180,120))
lab('③ Poussée des vitres sur\nle cadre de hublot',(1060,700),(1150,880),c=RED)
lab('④ Flexion + effort tranchant du vol\n(Charges sur les arêtes d\'extrémité)',(1348,600),(20,60))
lab('⑤ Cadres et lisses\n(épaisseurs de coque)',(470,330),(560,40),c='#555555')
ax.text(1590,990,'⑥ Froid de croisière : Dilatation thermique sur toute la structure\n⑦ 3 points bloqués pour supprimer les mouvements d\'ensemble',
        ha='right',va='bottom',fontsize=11,color='#333')
plt.tight_layout(); plt.savefig(out+'P05_modele_conditions.png',dpi=110); plt.close()

# 2. problème / solution
fig=plt.figure(figsize=(15,10.5))
gs=fig.add_gridspec(2,3,width_ratios=[1,1,0.04],hspace=0.12,wspace=0.03)
for j,(cas,t,c) in enumerate([('P','PROBLÈME : coins de hublot serrés',RED),('S','SOLUTION : coins arrondis ',GRN)]):
    for i,v in enumerate(['vIso','vW']):
        a=fig.add_subplot(gs[i,j]); img=imread(src+f'v2_V_{v}_{cas}.png')
        if v=='vW': h,w=img.shape[:2]; img=img[int(h*.05):int(h*.95),int(w*.12):int(w*.88)]
        a.imshow(img); a.axis('off')
        if i==0: a.set_title(t,color=c,fontsize=16,fontweight='bold')
fig.text(0.30,0.065,'coin du hublot : au-delà de la limite\n→ fissure de fatigue en quelques années',color=RED,ha='center',fontsize=13,fontweight='bold')
fig.text(0.71,0.065,'contrainte étalée sur l\'arrondi\n→ sous la limite, durée de vie largement assurée',color=GRN,ha='center',fontsize=13,fontweight='bold')
cax=fig.add_subplot(gs[:,2]); cb=fig.colorbar(cm.ScalarMappable(Normalize(0,400),'jet'),cax=cax)
cb.set_label('Contrainte de von Mises (MPa)'); cax.axhline(345,color='k',lw=2); cax.text(-0.3,345,'limite\nélastique',va='center',ha='right',fontsize=9,transform=cax.get_yaxis_transform())
fig.text(0.5,0.0,'Même tronçon, mêmes charges de vol (pression, aérodynamique, flexion, froid). En gris : zones d\'introduction des efforts, non exploitées.',ha='center',fontsize=11,color='#444')
plt.savefig(out+'P05_probleme_solution.png',dpi=100,bbox_inches='tight'); plt.close()

# 3. durée de vie
fig,ax=plt.subplots(figsize=(9,4.2))
vals=[1.52e4,5.4e5]; names=['Problème\n(coin du hublot)','Solution\n(zone la plus faible)']
ax.barh(names,vals,color=[RED,GRN],height=0.5); ax.set_xscale('log'); ax.axvline(6e4,color='k',ls='--',lw=2)
ax.text(6.5e4,0.5,'objectif :\n60 000 vols',fontsize=11,va='center')
for k,vv in enumerate(vals): ax.text(vv*1.15,k,f'{vv:,.0f} vols'.replace(',',' '),va='center',fontsize=12,fontweight='bold')
ax.set_xlim(1e3,5e6); ax.set_xlabel('Nombre de vols avant fissure (facteur de dispersion 3 inclus)')
for s in ['top','right']: ax.spines[s].set_visible(False)
ax.set_title('Durée de vie en fatigue de la peau',fontsize=14,fontweight='bold',pad=12)
plt.tight_layout(); plt.savefig(out+'P05_duree_de_vie.png',dpi=110); plt.close()

# 4. ce qui change
fig,axs=plt.subplots(1,2,figsize=(10,4.5))
for a,cas,t,c in [(axs[0],'P','Avant : coins serrés',RED),(axs[1],'S','Après : coins arrondis',GRN)]:
    img=imread(src+f'v2_V_vW_{cas}.png'); h,w=img.shape[:2]; a.imshow(img[int(h*.05):int(h*.95),int(w*.2):int(w*.8)]); a.axis('off'); a.set_title(t,color=c,fontsize=14,fontweight='bold')
plt.tight_layout(); plt.savefig(out+'P05_ce_qui_change.png',dpi=100); plt.close()
print('ok')
