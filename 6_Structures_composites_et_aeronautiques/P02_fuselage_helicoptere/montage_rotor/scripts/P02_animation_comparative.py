"""Animation comparative synchronisée : modèle initial / modèle optimisé du montage du mât rotor."""
import csv, numpy as np, matplotlib
from PIL import Image, ImageDraw, ImageFont
SRC='/mnt/user-data/uploads/Projet_COMSOL_Multiphysic/P02_fuselage_helicoptere/v2/'
R=list(csv.reader(open(SRC+'dynamique_I_O.csv',encoding='utf-8'),delimiter=';'))
H=R[0]; D=np.array([[float(x) if x!='NaN' else np.nan for x in r] for r in R[1:] if r]); C={k:i for i,k in enumerate(H)}
t=D[:,0]
F=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',s)
FB=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',s)
cmap=matplotlib.colormaps['jet']
GW,GH=820,482; MW,MH=400,444; W=2*GW+20; HT=W and 70
def glob(tag,k):
    im=Image.open(SRC+f'fr_{tag}_{k:02d}.png').convert('RGB').crop((0,60,1600,1000)); return im.resize((GW,GH),Image.LANCZOS)
def mat(tag,k):
    return Image.open(SRC+f'mat_{tag}_{k:02d}.png').convert('RGB').resize((MW,MH),Image.LANCZOS)
def tag_label(d,xy,txt,tip,col=(25,35,70)):
    x,y=xy; tx,ty=tip; d.line([x,y+9,tx,ty],fill=col,width=2); d.ellipse([tx-4,ty-4,tx+4,ty+4],outline=col,width=2)
    bb=d.textbbox((x,y),txt,font=FB(14)); d.rectangle([bb[0]-4,bb[1]-3,bb[2]+4,bb[3]+3],fill='white',outline=col); d.text((x,y),txt,font=FB(14),fill=col)
frames=[]
for k in range(13):
    i=2*k; ti=t[i]
    cv=Image.new('RGB',(W,90+GH+MH+40),'white'); d=ImageDraw.Draw(cv)
    d.rectangle([0,0,W,40],fill=(20,40,80)); d.text((14,8),'Simulation dynamique transitoire COMSOL — montage du rotor principal : configuration initiale / configuration optimisée',font=FB(19),fill='white')
    d.text((14,48),f'Temps t = {ti:.4f} s'.replace('.',',')+f'   ·   rotor principal 410 tr/min (azimut {np.degrees(410*2*np.pi/60*ti):.0f}°)   ·   rotor anticouple 2 200 tr/min   ·   250 km/h, vent latéral 15 m/s, facteur de charge 2,5   ·   déformée ×10',font=F(15),fill=(20,20,20))
    for c,(tag,head,col) in enumerate((('I','MODÈLE INITIAL — mât Ø100 × 6 mm, raccord vif au moyeu','#b3261e'),('O','MODÈLE OPTIMISÉ — mât Ø150 × 8 mm, congé conique, palier supérieur remonté','#1b7f3b'))):
        x0=c*(GW+20); y0=76
        d.rectangle([x0,y0,x0+GW,y0+28],fill=col); d.text((x0+10,y0+5),head,font=FB(15),fill='white')
        cv.paste(glob(tag,k),(x0,y0+30))
        cv.paste(mat(tag,k),(x0,y0+30+GH))
        sm=D[i,C[f'{tag} mat_total']]; sb=D[i,C[f'{tag} barres_suspension']]; sg=D[i,C[f'{tag} boite_transmission']]; sp=D[i,C[f'{tag} palier_superieur']]
        ym=y0+30+GH; s=MW/900
        tag_label(d,(x0+190,ym+70),f'Mât rotor : {sm:.0f} MPa',(x0+int(460*s),ym+int(330*s)))
        tag_label(d,(x0+12,ym+20),'Moyeu rotor',(x0+int(380*s),ym+int(160*s)))
        tag_label(d,(x0+190,ym+150),f'Palier supérieur : {sp:.0f} MPa',(x0+int(455*s),ym+int((440 if tag=="I" else 420)*s)))
        tag_label(d,(x0+12,ym+250),f'Barres de suspension : {sb:.0f} MPa',(x0+int(250*s),ym+int(600*s)))
        tag_label(d,(x0+190,ym+215),f'Carter de boîte : {sg:.0f} MPa',(x0+int(470*s),ym+int(560*s)))
        tag_label(d,(x0+12,ym+330),'Plateforme et cadres',(x0+int(330*s),ym+int(760*s)))
        if tag=='O': tag_label(d,(x0+12,ym+100),'Congé conique',(x0+int(450*s),ym+int(230*s)))
        # bilan colonne
        bx=x0+MW+60; by=ym+8
        d.text((bx,by),'Mât rotor (acier 4340)',font=FB(15),fill=col)
        mx=np.nanmax(D[:,C[f'{tag} mat_total']]); mn=np.nanmin(D[:,C[f'{tag} mat_total']])
        lines=[f'σ max sur le vol : {mx:.0f} MPa',f'Coefficient de sécurité Re/σ : {860/mx:.2f}',f'Déplacement carter de boîte : {np.nanmax(D[:,C[tag+" depl_boite_mm"]]):.1f} mm',
               f'Déplacement bout de queue : {np.nanmax(D[:,C[tag+" bout_queue_mm"]]):.0f} mm',f'1er mode global : {"1,81" if tag=="I" else "3,30"} Hz',f'Masse mât + congé + palier : {"23,0" if tag=="I" else "61,9"} kg']
        for j,l in enumerate(lines): d.text((bx,by+26+22*j),l.replace('.',','),font=F(14),fill=(30,30,30))
        # courbe
        gx0,gy0,gx1,gy1=bx+10,by+178,x0+GW-10,by+MH-80
        d.rectangle([gx0,gy0,gx1,gy1],outline='#aaa'); vmax=550
        for v in (0,100,200,300,400,500):
            yy=gy1-(gy1-gy0)*v/vmax; d.line([gx0,yy,gx1,yy],fill='#e6e6e6'); d.text((gx0-30,yy-8),str(v),font=F(11),fill='#555')
        for tg,cc in (('I','#c0392b'),('O','#1b7f3b')):
            pts=[(gx0+(gx1-gx0)*t[j]/t[-1],gy1-(gy1-gy0)*D[j,C[tg+' mat_total']]/vmax) for j in range(len(t))]
            d.line(pts,fill=cc,width=3 if tg==tag else 1)
        px,py=(gx0+(gx1-gx0)*ti/t[-1],gy1-(gy1-gy0)*sm/vmax); d.ellipse([px-5,py-5,px+5,py+5],fill=col)
        d.text((gx0,gy0-18),'σ max du mât (MPa) en fonction du temps',font=F(12),fill='#333')
        d.text((gx0,gy1+3),'0 s',font=F(11),fill='#555'); d.text((gx1-45,gy1+3),f'{t[-1]:.3f} s'.replace('.',','),font=F(11),fill='#555')
    # barre de couleur commune
    y=90+GH+MH+8; x0,x1=60,W-360; lo,hi=0,2.7
    bar=(cmap(np.linspace(0,1,x1-x0))[:,:3]*255).astype(np.uint8)[None].repeat(16,0); cv.paste(Image.fromarray(bar),(x0,y))
    for v in (1,3,10,30,100,300,500):
        xx=x0+(x1-x0)*(np.log10(v)-lo)/(hi-lo); d.text((xx-8,y+17),str(v),font=F(12),fill='#222')
    d.text((x1+12,y-2),'Contrainte de von Mises σVM (MPa, échelle log.)\nidentique pour les deux modèles',font=F(12),fill='#222')
    if k==6: cv.save('P02_montage_mat_comparaison.png')
    frames.append(cv.quantize(colors=256,method=Image.Quantize.MEDIANCUT,dither=Image.Dither.FLOYDSTEINBERG))
frames[0].save('P02_montage_mat_animation.gif',save_all=True,append_images=frames[1:],duration=180,loop=0)
print(cv.size)
