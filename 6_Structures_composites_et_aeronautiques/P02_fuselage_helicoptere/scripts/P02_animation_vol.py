"""Animation vol stationnaire avancé : cellule P02 + rotor tournant + historique des contraintes."""
import sys, numpy as np, csv
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0,'/home/claude/p05h'); from sky import sky
SRC='/mnt/user-data/uploads/Projet_COMSOL_Multiphysic/P02_fuselage_helicoptere/'
rows=list(csv.reader(open(SRC+'vol_azimut.csv',encoding='utf-8'),delimiter=';'))
hdr=rows[0]; D=np.array([[float(v) for v in r] for r in rows[1:] if r])
psi=D[:,0]
X0,Y0,X1,Y1=400,190,1300,880; W,H=X1-X0,Y1-Y0
F=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',s)
FB=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',s)
big=sky(W*2,H,seed=5)
PW=560; frames=[]
series=[(2,'Poutre de queue','#c0392b'),(4,'Cadres','#1f6fb4'),(5,'Pales','#e08a00'),(3,'Plateforme BTP','#2e8b57')]
for k in range(24):           # 2 passages de pale -> boucle continue
    i=k%12
    a=np.array(Image.open(SRC+f'anim_{i+1:02d}.png').convert('RGB'))[Y0:Y1,X0:X1].astype(float)
    off=int(k*W/24)  # le ciel défile vers l'arrière (vers la droite)
    s=np.roll(big,off,axis=1)[:, :W]
    br=a.mean(2); sat=a.max(2)-a.min(2)
    m=((br>228)&(sat<30)).astype(np.uint8)*255
    m=np.array(Image.fromarray(m).filter(ImageFilter.GaussianBlur(1.2)))/255.
    im=a*(1-m[:,:,None])+(0.85*s+0.15*a)*m[:,:,None]
    canvas=Image.new('RGB',(W+PW,H),'white'); canvas.paste(Image.fromarray(im.clip(0,255).astype(np.uint8)),(0,0))
    d=ImageDraw.Draw(canvas)
    d.text((16,12),'Vol avancé 250 km/h + vent latéral 15 m/s',font=FB(22),fill='white')
    d.text((16,42),f'azimut rotor ψ = {psi[i]:.1f}°   (déformée ×30)',font=F(19),fill='white')
    # barre de couleur
    cb=np.array([[int(255*t)] for t in np.linspace(1,0,200)],dtype=np.uint8)
    import matplotlib; cmap=matplotlib.colormaps['jet']
    bar=(cmap(np.linspace(1,0,200))[:,:3]*255).astype(np.uint8)[:,None,:].repeat(16,1)
    bx,by=W-70,H-250
    canvas.paste(Image.fromarray(bar),(bx,by)); d.text((bx-60,by-28),'σ VM cellule (MPa)',font=F(15),fill='#123')
    d.text((bx+22,by-8),'≥ 8',font=F(14),fill='#123'); d.text((bx+22,by+190),'0',font=F(14),fill='#123')
    # panneau historique
    x0,y0,x1,y1=W+70,70,W+PW-20,H-90
    d.text((W+20,14),'Contrainte max. pendant la rotation',font=FB(20),fill='black')
    d.rectangle([x0,y0,x1,y1],outline='#999')
    vmax=60
    d.text((x0+6,y0+4),'Pales : échelle propre 0–16 MPa',font=F(13),fill='#777')
    for v in range(0,61,10):
        yy=y1-(y1-y0)*v/vmax; d.line([x0,yy,x1,yy],fill='#e5e5e5'); d.text((x0-34,yy-9),str(v),font=F(14),fill='#555')
    for p in (0,30,60,82.5):
        xx=x0+(x1-x0)*p/82.5; d.text((xx-10,y1+6),f'{p:g}',font=F(14),fill='#555')
    d.text((x0+120,y1+28),'azimut ψ (°) — 1 passage de pale',font=F(15),fill='#333')
    d.text((W+8,y0-30),'MPa',font=F(14),fill='#555')
    for col,lab,c in series:
        pts=[(x0+(x1-x0)*psi[j]/82.5, y1-(y1-y0)*D[j,col]/vmax) for j in range(12)]
        d.line(pts,fill=c,width=3)
        px,py=pts[i]; d.ellipse([px-6,py-6,px+6,py+6],fill=c,outline='white')
        d.text((x1-170,pts[-1][1]+{'Cadres':4,'Pales':6}.get(lab,-24)),f'{lab}',font=F(15),fill=c)
    d.text((W+20,H-40),f'Bout de queue : {D[i,6]:.1f} mm',font=FB(17),fill='black')
    rgb=canvas.copy(); rgb.save('P02_vol_image.png') if k==3 else None; frames.append(canvas.quantize(colors=256,method=Image.Quantize.MEDIANCUT,dither=Image.Dither.FLOYDSTEINBERG))
frames[0].save('P02_vol_rotor.gif',save_all=True,append_images=frames[1:],duration=110,loop=0,optimize=False)
last=None
Image.open(SRC+'anim_04.png')

print('ok', canvas.size)
