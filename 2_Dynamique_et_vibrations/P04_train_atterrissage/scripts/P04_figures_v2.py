import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, numpy as np, pandas as pd
from PIL import Image, ImageDraw, ImageFont, ImageOps
S='/mnt/user-data/uploads/Projet_COMSOL_Multiphysic/_maillages/'
OUT='/home/claude/projet_comsol_multiphysics/2_Dynamique_et_vibrations/P04_train_atterrissage/results/'
FB=lambda s: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',s)
FT=lambda s: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',s)
def crop(im,pad=20):
    bb=ImageOps.invert(im.convert('RGB')).getbbox(); return im.crop((max(bb[0]-pad,0),max(bb[1]-pad,0),bb[2]+pad,bb[3]+pad))
# 1) conditions aux limites
im=Image.open(S+'p04_bc.png').convert('RGB')
f,ax=plt.subplots(figsize=(12,11),dpi=100); ax.imshow(im); ax.axis('off')
ann=[((565,236),'Extrémités du tourillon :\nEncastrement (attache à la voilure)','#c0392b',(640,40)),
     ((708,152),'Attaches des deux contrefiches :\nEncastrement','#c0392b',(720,300)),
     ((470,968),'Empreinte des deux pneus (z < 25 mm) :\nChargement sur frontière F(t) vertical\n+ 25 % vers l\'arrière (mise en rotation)','#e67e22',(20,1010)),
     ((330,700),'Pneus : caoutchouc armé (E = 40 MPa)\nJantes : aluminium','#555',(10,560)),
     ((440,520),'Fût / tige : bagues collées ; l\'amortisseur\nest représenté par l\'effort F(t)\nissu du modèle de chute','#1f5fd0',(10,330)),
     ((430,400),'Toute la jambe : amortissement\nde Rayleigh (2 % entre 10 et 200 Hz)','#1e8449',(10,150))]
for xy,t,c,xt in ann:
    ax.plot(*xy,'o',ms=11,mfc=c,mec='k',zorder=5)
    ax.annotate(t,xy=xy,xytext=xt,fontsize=11.5,weight='bold',bbox=dict(boxstyle='round,pad=0.35',fc='white',ec=c,lw=2.2),arrowprops=dict(arrowstyle='-',color=c,lw=2),zorder=6)
for x0 in (330,515): ax.annotate('',xy=(x0,960),xytext=(x0,1080),arrowprops=dict(arrowstyle='-|>',color='#e67e22',lw=3.5,mutation_scale=25))
ax.set_ylim(1100,0)
plt.tight_layout(); plt.savefig(OUT+'P04_conditions_limites.png',bbox_inches='tight'); plt.close()
crop(Image.open(S+'p04_mesh.png').convert('RGB')).save(OUT+'P04_maillage.png')
# 2) historique
d=pd.read_csv('/mnt/user-data/uploads/Projet_COMSOL_Multiphysic/P04_train_atterrissage/P04v2_historique.csv',sep=';')
F0=pd.read_csv('/home/claude/projet_comsol_multiphysics/2_Dynamique_et_vibrations/P04_train_atterrissage/comsol/serie_0.csv'); F2=pd.read_csv('/home/claude/projet_comsol_multiphysics/2_Dynamique_et_vibrations/P04_train_atterrissage/comsol/serie_2.csv')
P,Sx=d[d.cas=='P'],d[d.cas=='S']
fig,axs=plt.subplots(1,2,figsize=(13,4.8),dpi=120)
a=axs[0]; a.plot(F0.t,F0.Ft/1e3,color='#c0392b',lw=2,label='Problème : orifice Ø 28 mm'); a.plot(F2.t,F2.Ft/1e3,color='#1e8449',lw=2,label='Solution : aiguille de dosage')
a.set_xlim(0,0.5); a.set_xlabel('Temps après le toucher (s)'); a.set_ylabel('Effort au sol F(t) (kN)'); a.set_title('Figure 6a – Effort au sol imposé (essai de chute, 3,05 m/s)',loc='left',fontsize=11)
a.annotate('talonnage : 105 kN (2,68 g)',xy=(0.227,105.3),xytext=(0.29,95),arrowprops=dict(arrowstyle='->'),fontsize=10); a.annotate('palier 60,5 kN (1,54 g)',xy=(0.125,60.5),xytext=(0.2,40),arrowprops=dict(arrowstyle='->'),fontsize=10); a.legend(frameon=False,fontsize=9.5)
b=axs[1]
for df,c,n in ((P,'#c0392b','Problème'),(Sx,'#1e8449','Solution')):
    b.plot(df.t,df.fut,color=c,lw=2,label=f'{n} : fût (palier haut)'); b.plot(df.t,df.tige,color=c,lw=1.5,ls='--',label=f'{n} : tige (pied, au-dessus de la fourche)')
b.axhline(860,color='k',ls=':',lw=1.5); b.text(0.33,875,'Re = 860 MPa (40NiCrMo7)',fontsize=10)
b.set_xlim(0,0.5); b.set_xlabel('Temps après le toucher (s)'); b.set_ylabel('von Mises max (MPa)'); b.set_title('Figure 6b – Contrainte dans la jambe (calcul COMSOL)',loc='left',fontsize=11); b.legend(frameon=False,fontsize=8.5,loc='upper right')
for x in axs: x.spines[['top','right']].set_visible(False)
plt.tight_layout(); plt.savefig(OUT+'P04_dynamique.png'); plt.close()
# 3) animations
BOX=(200,220,700,1000)
def frame(tag,j,w=None):
    im=Image.open(S+f'p04f_{tag}_{j:03d}.png').convert('RGB').crop(BOX); return im.resize((int(im.width*1.15),int(im.height*1.15)))
def legend(d,x,y,h):
    cm=matplotlib.colormaps['rainbow'] if False else matplotlib.colormaps['jet']
    for i in range(h):
        v=1-i/h; c=tuple(int(255*q) for q in cm(v)[:3]); d.line([(x,y+i),(x+24,y+i)],fill=c)
    for k,val in enumerate([0,215,430,645,860]): d.text((x+30,y+h-k*h/4-8),f'{val}',font=FT(14),fill='#111')
    d.text((x-10,y-30),'σ VM (MPa)',font=FB(14),fill='#111'); d.text((x-10,y+h+12),'échelle\nRainbow\nCOMSOL',font=FT(11),fill='#555')
tser={'P':(F0.t.values,F0.Ft.values/1e3),'S':(F2.t.values,F2.Ft.values/1e3)}
def inset(tag,t,col):
    fig,a=plt.subplots(figsize=(3.4,1.9),dpi=100); x,y=tser[tag]; a.plot(x,y,color=col,lw=2); a.axvline(t,color='k',lw=1); a.set_xlim(0,0.5); a.set_ylim(0,110); a.set_xlabel('t (s)',fontsize=8); a.set_ylabel('F (kN)',fontsize=8); a.tick_params(labelsize=7); a.spines[['top','right']].set_visible(False); plt.tight_layout(); fig.canvas.draw(); im=Image.fromarray(np.asarray(fig.canvas.buffer_rgba())[:,:,:3]); plt.close(); return im
H={'P':P.reset_index(drop=True),'S':Sx.reset_index(drop=True)}
COL={'P':(178,38,30),'S':(27,127,59)}
def panel(tag,j,head):
    im=frame(tag,j); c=Image.new('RGB',(700,1160),'white'); c.paste(im,(40,50)); d=ImageDraw.Draw(c)
    d.rectangle([0,0,700,44],fill=COL[tag]); d.text((12,9),head,font=FB(20),fill='white')
    t=j*0.005; r=H[tag].iloc[j]; c.paste(inset(tag,t,'#%02x%02x%02x'%COL[tag]),(355,950))
    d.text((14,975),f'Fût : {r.fut:.0f} MPa',font=FB(18),fill=COL[tag]); d.text((14,1003),f'Tige : {r.tige:.0f} MPa',font=FB(18),fill=COL[tag]); d.text((14,1035),'(max. de la pièce,\n calcul COMSOL)',font=FT(13),fill='#444')
    return c
heads={'P':'PROBLÈME : orifice Ø 28 mm','S':'SOLUTION : aiguille de dosage'}
fa,fb=[],[]
for j in range(0,101,4):
    t=j*0.005
    # problème seul
    c=Image.new('RGB',(860,1230),'white'); d=ImageDraw.Draw(c); d.rectangle([0,0,860,50],fill=(18,36,72)); d.text((14,12),f'Train principal – essai de chute, modèle initial  ·  t = {t:.3f} s'.replace('.',','),font=FB(19),fill='white')
    c.paste(panel('P',j,heads['P']),(0,60)); legend(d,760,300,400); fa.append(c.convert('P',palette=Image.ADAPTIVE,colors=255))
    c=Image.new('RGB',(1560,1230),'white'); d=ImageDraw.Draw(c); d.rectangle([0,0,1560,50],fill=(18,36,72)); d.text((14,12),f'Train principal – essai de chute, mêmes conditions (4 000 kg, 3,05 m/s), même échelle  ·  t = {t:.3f} s'.replace('.',','),font=FB(19),fill='white')
    c.paste(panel('P',j,heads['P']),(0,60)); c.paste(panel('S',j,heads['S']),(720,60)); legend(d,1460,300,400); fb.append(c.convert('P',palette=Image.ADAPTIVE,colors=255))
fa[0].save(OUT+'P04_chute_initial.gif',save_all=True,append_images=fa[1:],duration=180,loop=0)
fb[0].save(OUT+'P04_chute_comparaison.gif',save_all=True,append_images=fb[1:],duration=180,loop=0)
fb[11].convert('RGB').save('/tmp/p04cmp.png'); print('ok')
