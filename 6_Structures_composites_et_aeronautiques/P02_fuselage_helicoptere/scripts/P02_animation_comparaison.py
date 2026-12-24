"""P02 en vol, rotor réel (Ø10 m) : problème (gauche) / solution (droite), mêmes charges, même échelle."""
import sys, csv, numpy as np, matplotlib
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0,'/home/claude/p05h'); from sky import sky
SRC='/mnt/user-data/uploads/Projet_COMSOL_Multiphysic/P02_fuselage_helicoptere/'
R=list(csv.reader(open(SRC+'vol_azimut_P_S.csv',encoding='utf-8'),delimiter=';'))
D=np.array([[float(v) for v in r] for r in R[1:] if r]); psi=D[:,0]; col={h:i for i,h in enumerate(R[0])}
F=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',s)
FB=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',s)
CX0,CY0,CX1,CY1,SC=0,120,1680,1000,0.6
W,H=int((CX1-CX0)*SC),int((CY1-CY0)*SC); HB=250; GAP=10
big=sky(W*2,H,seed=5); cmap=matplotlib.colormaps['jet']
def comp(path,k):
    im=Image.open(path).convert('RGB').crop((CX0,CY0,CX1,CY1)).resize((W,H),Image.LANCZOS)
    a=np.array(im).astype(float); s=np.roll(big,int(k*W/24),axis=1)[:,:W]
    br=a.mean(2); sat=a.max(2)-a.min(2)
    m=((br>228)&(sat<30)).astype(np.uint8)*255
    m=np.array(Image.fromarray(m).filter(ImageFilter.GaussianBlur(1.0)))/255.
    return Image.fromarray((a*(1-m[:,:,None])+(0.85*s+0.15*a)*m[:,:,None]).clip(0,255).astype(np.uint8))
def label(d,xy,txt,tip,c='white'):
    x,y=xy; tx,ty=tip
    d.line([x,y+10,tx,ty],fill=c,width=2); d.ellipse([tx-5,ty-5,tx+5,ty+5],outline=c,width=3)
    bb=d.textbbox((x,y),txt,font=FB(15)); d.rectangle([bb[0]-4,bb[1]-3,bb[2]+4,bb[3]+3],fill=(20,30,60)); d.text((x,y),txt,font=FB(15),fill=c)
frames=[]
for k in range(24):
    i=k%12
    cv=Image.new('RGB',(2*W+GAP,H+HB+50),'white'); d=ImageDraw.Draw(cv)
    cv.paste(comp(SRC+f'rP_{i+1:02d}.png',k),(0,50)); cv.paste(comp(SRC+f'rS_{i+1:02d}.png',k),(W+GAP,50))
    d.rectangle([0,0,W,48],fill='#b3261e'); d.rectangle([W+GAP,0,2*W+GAP,48],fill='#1b7f3b')
    d.text((14,10),'PROBLÈME : dessin d’origine',font=FB(23),fill='white')
    d.text((W+GAP+14,10),'SOLUTION : renforts locaux (+90 kg)',font=FB(23),fill='white')
    d.text((14,56),f'250 km/h · vent latéral 15 m/s · 2,5 g · rotor Ø10 m à 410 tr/min · ψ = {psi[i]:.1f}°',font=F(15),fill='white')
    d.text((W+GAP+14,56),'mêmes charges, même rotor, même échelle de couleurs',font=F(15),fill='white')
    for ox,tag in ((0,'P'),(W+GAP,'S')):
        oy=50
        g=lambda n:D[i,col[f'{tag} {n}']]
        label(d,(ox+700,oy+70),f'Poutre de queue : {g("Poutre de queue"):.0f} MPa',(ox+654,oy+186))
        label(d,(ox+430,oy+300),f'Mât : {g("Mât"):.0f} MPa',(ox+490,oy+168))
        label(d,(ox+20,oy+250),f'Carter de boîte : {g("Carter de boîte"):.0f} MPa',(ox+505,oy+212))
        label(d,(ox+120,oy+420),f'Jambes de patins : {g("Jambes de patins"):.0f} MPa',(ox+590,oy+345))
        label(d,(ox+20,oy+110),f'Pales : {D[i,col["Pales"]]:.0f} MPa',(ox+250,oy+112))
        d.text((ox+700,oy+H-34),f'Bout de queue : {g("bout de queue (mm)"):.0f} mm',font=FB(16),fill='#123')
    # barre de couleur
    y=H+95; x0,x1=60,900; lo,hi=0,2.3
    bar=(cmap(np.linspace(0,1,x1-x0))[:,:3]*255).astype(np.uint8)[None].repeat(22,0)
    cv.paste(Image.fromarray(bar),(x0,y))
    d.text((x0,y-28),'Contrainte de von Mises (MPa, échelle logarithmique) — cellule et pales',font=FB(16),fill='#123')
    for v in (1,3,10,30,100,200):
        xx=x0+(x1-x0)*(np.log10(v)-lo)/(hi-lo); d.line([xx,y+22,xx,y+30],fill='#123',width=2); d.text((xx-10,y+32),f'{v:g}',font=F(15),fill='#123')
    d.text((x0,y+60),'Rouge → jaune : poutre de queue, mât, carter. Jambes de patins : 60 → 25 MPa.',font=F(14),fill='#444')
    d.text((x0,y+82),'Déformée de la cellule ×10 ; pales à l’échelle réelle (flèche en bout ≈ 9 cm).',font=F(14),fill='#444')
    # mini graphe
    gx0,gy0,gx1,gy1=W+GAP+80,H+85,2*W-20,H+HB+20
    d.rectangle([gx0,gy0,gx1,gy1],outline='#999'); vmax=300
    d.text((gx0-60,gy0-30),'Max pendant un passage de pale (MPa)',font=FB(16),fill='#123')
    for v in (0,100,200,300):
        yy=gy1-(gy1-gy0)*v/vmax; d.line([gx0,yy,gx1,yy],fill='#e5e5e5'); d.text((gx0-34,yy-8),str(v),font=F(13),fill='#555')
    for n,(name,c) in enumerate((('Poutre de queue','#c0392b'),('Carter de boîte','#7d3c98'))):
        for tag,dash in (('P',False),('S',True)):
            pts=[(gx0+(gx1-gx0)*psi[j]/82.5, gy1-(gy1-gy0)*D[j,col[f'{tag} {name}']]/vmax) for j in range(12)]
            if dash:
                for jj in range(0,11,2): d.line([pts[jj],pts[jj+1]],fill=c,width=3)
            else: d.line(pts,fill=c,width=3)
            px,py=pts[i]; d.ellipse([px-5,py-5,px+5,py+5],fill=c)
        d.text((gx0+10+200*n,gy0+6),'■ '+name,font=FB(14),fill=c)
    d.text((gx0+5,gy1+4),'trait plein : problème   pointillé : solution   (azimut 0 → 82,5°)',font=F(13),fill='#555')
    if k==3: cv.save('P02_vol_comparaison.png')
    frames.append(cv.quantize(colors=256,method=Image.Quantize.MEDIANCUT,dither=Image.Dither.FLOYDSTEINBERG))
frames[0].save('P02_vol_probleme_solution.gif',save_all=True,append_images=frames[1:],duration=120,loop=0)
print(cv.size)
