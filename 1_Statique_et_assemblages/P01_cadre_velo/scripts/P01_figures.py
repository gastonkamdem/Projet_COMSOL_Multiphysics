"""Figures P01 v2 (cadre de vélo) à partir des images exportées de COMSOL."""
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.image import imread
from matplotlib.colors import Normalize
from matplotlib import cm
src='/mnt/user-data/uploads/Projet_COMSOL_Multiphysic/P01_cadre_velo/results/'; out='/home/claude/p01v2/out/'
RED='#c0392b'; GRN='#1e8449'; BLU='#1f3a93'
# 1. conditions aux limites
im=imread(src+'G_iso_P.png'); fig,ax=plt.subplots(figsize=(12,7.6)); ax.imshow(im); ax.axis('off')
def lab(t,xy,xyt,c=BLU):
    ax.annotate(t,xy=xy,xytext=xyt,fontsize=12,color=c,fontweight='bold',arrowprops=dict(arrowstyle='-|>',color=c,lw=2),bbox=dict(boxstyle='round',fc='white',ec=c))
lab('① Selle : poids du cycliste\nporté par la tige de selle\n(Connecteur rigide + Force appliquée)',(615,118),(40,20),c=RED)
lab('② Guidon : appui des mains\n(Connecteur rigide + Force appliquée)',(1325,195),(1050,20))
lab('③ Pédale + tension de chaîne\n(Connecteur rigide + 2 forces)',(800,890),(950,800))
lab('④ Axe de roue arrière : pivot\n(Connecteur rigide, rotation libre)',(240,705),(10,850),c='#555')
lab('⑤ Fourche : roue avant qui roule\n(Connecteur rigide, déplacement vertical bloqué)',(1385,410),(1000,540),c='#555')
plt.tight_layout(); plt.savefig(out+'P01_conditions_limites.png',dpi=100); plt.close()
# 2. problème / solution
fig=plt.figure(figsize=(15,10)); gs=fig.add_gridspec(2,3,width_ratios=[1,1,0.035],hspace=0.06,wspace=0.02)
for j,(c,t,col) in enumerate([('P','PROBLÈME : haubans soudés tangents au tube de selle',RED),('S','SOLUTION : haubans recentrés + manchon',GRN)]):
    for i,v in enumerate(['vIso','vNoe']):
        a=fig.add_subplot(gs[i,j]); a.imshow(imread(src+f'v2_{v}_{c}.png')); a.axis('off')
        if i==0: a.set_title(t,color=col,fontsize=15,fontweight='bold')
fig.text(0.29,0.04,'nœud de selle au-delà de la limite de l\'aluminium\n→ fissure en service',color=RED,ha='center',fontsize=13,fontweight='bold')
fig.text(0.70,0.04,'effort réparti sur le manchon\n→ sous la limite',color=GRN,ha='center',fontsize=13,fontweight='bold')
cax=fig.add_subplot(gs[:,2]); cb=fig.colorbar(cm.ScalarMappable(Normalize(0,120),'jet'),cax=cax); cb.set_label('Contrainte de von Mises (MPa) — rouge : zone la plus chargée')
plt.savefig(out+'P01_probleme_solution.png',dpi=95,bbox_inches='tight'); plt.close()
# 3. ce qui change
fig,axs=plt.subplots(1,2,figsize=(12,5))
for a,c,t,col in [(axs[0],'P','Avant : haubans tangents au tube de selle',RED),(axs[1],'S','Après : haubans recentrés + manchon soudé',GRN)]:
    a.imshow(imread(src+f'G_noeud_{c}.png')); a.axis('off'); a.set_title(t,color=col,fontsize=13,fontweight='bold')
plt.tight_layout(); plt.savefig(out+'P01_ce_qui_change.png',dpi=95); plt.close()
# 4. comparaison des solutions
V=[('Cadre d\'origine',None,0,'non conforme'),('Tube de selle\népaissi',None,119,'non conforme'),('Haubans\nplus gros',None,52,'non conforme'),
   ('Haubans\nrecentrés',None,-2,'non conforme'),('Haubans recentrés\n+ manchon',158,45,'conforme')]
fig,axs=plt.subplots(1,2,figsize=(13,4.6))
names=[v[0] for v in V]
ax=axs[0]; vals=[v[1] if v[1] else 300 for v in V]; cols=[GRN if v[1] else RED for v in V]
ax.bar(names,vals,color=cols); ax.axhline(276,color='k',ls='--'); ax.text(4.45,262,'limite élastique',fontsize=10,ha='right')
for k,v in enumerate(V): ax.text(k,vals[k]+8,'au-delà' if v[1] is None else f'{v[1]} MPa',ha='center',fontsize=10,fontweight='bold')
ax.set_ylim(0,340); ax.set_ylabel('Contrainte maxi au nœud de selle (MPa)'); ax.set_title('Tenue',fontweight='bold')
ax.tick_params(axis='x',labelsize=9)
ax=axs[1]; ax.bar(names,[v[2] for v in V],color=cols); ax.axhline(0,color='k',lw=0.8)
for k,v in enumerate(V): ax.text(k,max(v[2],0)+4,f'{v[2]:+d} g',ha='center',fontsize=10,fontweight='bold')
ax.set_ylabel('Masse ajoutée au cadre (g)'); ax.set_title('Coût en masse',fontweight='bold'); ax.tick_params(axis='x',labelsize=9)
for a in axs:
    for s in ['top','right']: a.spines[s].set_visible(False)
plt.tight_layout(); plt.savefig(out+'P01_solutions_comparees.png',dpi=100); plt.close()
print('ok')
