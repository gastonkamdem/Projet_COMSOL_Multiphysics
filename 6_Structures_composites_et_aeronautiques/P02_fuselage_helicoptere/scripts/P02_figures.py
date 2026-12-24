"""Figures P02 (cellule d'hélicoptère) à partir des rendus COMSOL."""
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.image import imread
from matplotlib.colors import Normalize
from matplotlib import cm
src='/mnt/user-data/uploads/Projet_COMSOL_Multiphysic/P02_fuselage_helicoptere/'; out='/home/claude/p02h/out/'
RED='#c0392b'; GRN='#1e8449'; BLU='#1f3a93'
im=imread(src+'geo_S.png'); fig,ax=plt.subplots(figsize=(13,8)); ax.imshow(im[60:1080,80:1750]); ax.axis('off')
o=(80,60)
def lab(t,xy,xyt,c=BLU):
    ax.annotate(t,xy=(xy[0]-o[0],xy[1]-o[1]),xytext=(xyt[0]-o[0],xyt[1]-o[1]),fontsize=12,color=c,fontweight='bold',arrowprops=dict(arrowstyle='-|>',color=c,lw=2),bbox=dict(boxstyle='round',fc='white',ec=c))
lab('① Patins au sol\n(Encastrement)',(735,620),(950,960),c='#555')
lab('② Boîte de transmission, mât, rotor\n(Chargement surfacique × 3,5 g)',(700,330),(820,140))
lab('③ Passagers, sièges, carburant\nsur le plancher (Chargement surfacique)',(560,640),(90,880))
lab('④ Poids de toute la structure\n(Gravité × 3,5 g)',(1150,390),(1180,520))
lab('Vitres acryliques\n(transparentes)',(330,560),(90,250),c='#2471a3')
lab('Coque composite 8 plis\n[0/45/-45/90]s',(600,500),(250,1030),c='#2471a3')
plt.tight_layout(); plt.savefig(out+'P02_modele_conditions.png',dpi=95); plt.close()
fig=plt.figure(figsize=(15,10)); gs=fig.add_gridspec(2,3,width_ratios=[1,1,0.035],height_ratios=[1,1.05],hspace=0.1,wspace=0.03)
for j,(c,t,col,lb) in enumerate([('P48','PROBLÈME : traverse fixée sur la peau (8 plis)',RED,'taux 41 : rupture'),('S48','SOLUTION : traverse sur le cadre + encadrement 48 plis',GRN,'taux 0,86 : admissible')]):
    a=fig.add_subplot(gs[0,j]); a.imshow(imread(src+f'Z_{c}.png')[150:1050,250:1650]); a.axis('off'); a.set_title(t,color=col,fontsize=13,fontweight='bold')
    a.annotate('Traverse arrière\ndes patins',xy=(650 if c=='P48' else 870,600),xytext=(60,780),fontsize=11,color='#333',fontweight='bold',arrowprops=dict(arrowstyle='-|>',color='#333',lw=1.8),bbox=dict(boxstyle='round',fc='white',ec='#333'))
    a.annotate(lb,xy=(790 if c=='P48' else 780,450),xytext=(900,120),fontsize=12,color=col,fontweight='bold',arrowprops=dict(arrowstyle='-|>',color=col,lw=2),bbox=dict(boxstyle='round',fc='white',ec=col))
    if c=='S48': a.annotate('Encadrement de porte\n48 plis',xy=(560,330),xytext=(80,90),fontsize=11,color=BLU,fontweight='bold',arrowprops=dict(arrowstyle='-|>',color=BLU,lw=1.8),bbox=dict(boxstyle='round',fc='white',ec=BLU))
a=fig.add_subplot(gs[1,0:2]); g=imread(src+'G_S48.png'); a.imshow(g[60:1080,:]); a.axis('off'); a.set_title("Solution : toute la cellule à l'atterrissage dur (3,5 g) reste sous la limite admissible",fontsize=12)
cax=fig.add_subplot(gs[0,2]); cb=fig.colorbar(cm.ScalarMappable(Normalize(0,1),'jet'),cax=cax); cb.set_label('Taux de travail avec coefficient 1,5\n(plis : Tsai-Hill ; métal : von Mises / limite)  —  1 = limite admissible')
plt.savefig(out+'P02_probleme_solution.png',dpi=90,bbox_inches='tight'); plt.close()
g=imread(src+'geo_C.png'); fig,ax=plt.subplots(figsize=(13,6)); ax.imshow(g); ax.axis('off'); plt.tight_layout(); plt.savefig(out+'P02_cabine.png',dpi=90); plt.close()
print('ok')
