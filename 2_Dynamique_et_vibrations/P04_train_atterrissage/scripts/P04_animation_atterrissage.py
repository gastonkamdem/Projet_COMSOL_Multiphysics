"""P04 : animation réaliste de l'atterrissage, problème (gauche) / solution (droite).
Images : rendus COMSOL (contrainte de von Mises calculée, état de la jambe à chaque instant),
déplacements de corps rigide tirés du modèle à 2 masses (x1 avion, x2 roue) : cinématique imposée.
Usage : python3 anim_atterrissage.py <dossier_images_COMSOL> <cmap.png> <historique.csv> <serie_0.csv> <serie_2.csv> <sortie.gif>"""
import sys, numpy as np, pandas as pd
from PIL import Image, ImageDraw, ImageFont, ImageFilter
FR, CM, HI, S0, S2, OUT = sys.argv[1:7]
CASES = sys.argv[7] if len(sys.argv) > 7 else 'PS'   # 'PS' : comparaison ; 'P' : modèle initial seul
W_AV = 4000*9.81                         # poids repris par la jambe (N)
T = [i*0.02 for i in range(-5, 0)] + [i*0.01 for i in range(46)]
F = lambda s, b=False: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf' % ('-Bold' if b else ''), s)
hist = pd.read_csv(HI, sep=';'); ser = {'P': pd.read_csv(S0), 'S': pd.read_csv(S2)}
def val(df, col, t):
    return float(np.interp(t, df['t'], df[col])) if t >= 0 else 0.0
# palette exacte COMSOL (RainbowLight) relevée sur un rendu de rampe linéaire 0 -> 1
cm = np.array(Image.open(CM).convert('RGB'))[200]
sm = cm.astype(int).sum(1); nz = np.where((sm < 735) & (sm > 60))[0]; cm = cm[nz[0]+3:nz[-1]-2]
w0, h0 = Image.open(f'{FR}/P00.png').size
PW, HEAD, FOOT = w0, 92, 280
W, H = len(CASES)*PW, HEAD+h0+FOOT
# ciel : dégradé + nuages
sky = np.zeros((h0, PW, 3), np.uint8); y = np.linspace(0, 1, h0)[:, None]
for c, (a, b) in enumerate([(52, 160), (110, 200), (190, 238)]): sky[..., c] = (a + (b-a)*y).astype(np.uint8)
sky = Image.fromarray(sky); cl = Image.new('L', (PW, h0), 0); d = ImageDraw.Draw(cl); rng = np.random.default_rng(3)
for _ in range(7):
    x, yy, r = rng.uniform(0, PW), rng.uniform(40, 260), rng.uniform(30, 60)
    for k in range(5): d.ellipse([x+k*r*0.5-r, yy-r*0.55+rng.uniform(-12, 12), x+k*r*0.5+r, yy+r*0.55], fill=170)
cl = cl.filter(ImageFilter.GaussianBlur(18)); sky = Image.composite(Image.new('RGB', sky.size, (250, 252, 255)), sky, cl)
# graphe de l'effort au sol (fond fixe)
gx0, gx1, gy0, gy1 = 90, W-330, HEAD+h0+46, H-78
tmax, fmax = 0.45, 110e3
X = lambda t: gx0 + (t+0.10)/(tmax+0.10)*(gx1-gx0); Y = lambda f: gy1 - f/fmax*(gy1-gy0)
base = Image.new('RGB', (W, H), 'white'); dB = ImageDraw.Draw(base)
dB.rectangle([0, 0, W, HEAD], fill=(250, 250, 250))
dB.text((20, 10), "PROBLÈME : orifice fixe Ø 28 mm", font=F(26, True), fill=(192, 57, 43))
if len(CASES) == 2: dB.text((PW+20, 10), "SOLUTION : aiguille de dosage", font=F(26, True), fill=(30, 132, 73))
dB.text((20, 52), "Même jambe, même avion (4 t par jambe), même vitesse verticale de 3,05 m/s" if len(CASES) == 2 else "Avion de 4 t par jambe, vitesse verticale 3,05 m/s (cas limite CS-25)", font=F(17), fill=(60, 60, 60))
dB.line([PW, 0, PW, HEAD+h0], fill='white', width=4)
for f in range(0, 120001, 20000):
    dB.line([gx0, Y(f), gx1, Y(f)], fill=(225, 225, 225)); dB.text((gx0-62, Y(f)-9), f"{f/1000:.0f}", font=F(14), fill=(90, 90, 90))
for t in np.arange(-0.1, 0.451, 0.05):
    dB.text((X(t)-14, gy1+6), f"{t*1000:.0f}", font=F(14), fill=(90, 90, 90))
dB.text((gx0, gy0-30), "Effort au sol F(t) (kN)" if len(CASES) == 1 else "Effort au sol F(t) (kN), modèle de l'amortisseur à 2 masses", font=F(16, True), fill=(40, 40, 40))
dB.text((gx1-150, gy1+22), "temps (ms)", font=F(14), fill=(90, 90, 90))
dB.line([X(-0.1), Y(W_AV*2.68), gx1, Y(W_AV*2.68)], fill=(192, 57, 43), width=1)
for cs, col in [c for c in (('P', (192, 57, 43)), ('S', (30, 132, 73))) if c[0] in CASES]:
    df = ser[cs][ser[cs].t <= tmax]
    pts = [(X(-0.1), Y(0)), (X(0), Y(0))] + [(X(a), Y(b)) for a, b in zip(df.t, df.Ft)]
    dB.line(pts, fill=col, width=4)
# barre de couleurs (palette COMSOL exacte)
bx, by, bw, bh = W-280, gy0-10, 26, gy1-gy0+10
nb = 16   # légende en bandes : couleurs COMSOL exactes, en nombre limité pour le GIF
idx = (np.floor(np.linspace(0, nb-1e-9, bh))+0.5)/nb*(len(cm)-1)
bar = np.repeat(cm[idx.astype(int)][::-1][:, None], bw, 1)
base.paste(Image.fromarray(bar.astype(np.uint8)), (bx, by))
dB.text((bx-6, by-34), "von Mises (MPa)", font=F(15, True), fill=(40, 40, 40))
for v in (0, 100, 200, 300, 400):
    yv = by+bh - v/400*bh; dB.line([bx+bw, yv, bx+bw+6, yv], fill='black'); dB.text((bx+bw+10, yv-9), ("≥ 400" if v == 400 else str(v)), font=F(14), fill='black')
dB.text((bx+bw+70, by+40), "calcul\nCOMSOL\n(transitoire)", font=F(13), fill=(90, 90, 90))
frames, durs = [], []
for i, t in enumerate(T):
    im = base.copy(); d = ImageDraw.Draw(im)
    for k, cs in enumerate(CASES):
        g = Image.open(f'{FR}/{cs}{i:02d}.png').convert('RGBA')
        pan = sky.copy(); pan.paste(g, (0, 0), g); im.paste(pan, (k*PW, HEAD))
        Ft = val(ser[cs], 'Ft', t); s = val(ser[cs], 's', t)
        h = hist[hist.cas == cs]; sf = val(h, 'fut', t); smax = h[h.t <= max(t, 0)+1e-9].fut.max() if t >= 0 else 0.0
        col = (192, 57, 43) if cs == 'P' else (30, 132, 73)
        txt = (f"F = {Ft/1000:5.1f} kN  ({Ft/W_AV:4.2f} g)\ncourse = {max(s,0):3.0f} mm / 350" + ("  BUTÉE" if s >= 349.5 else "") +
               f"\nfût : {sf:4.0f} MPa (max atteint {smax:4.0f})\nRe de l'acier = 860 MPa")
        d.rounded_rectangle([k*PW+14, HEAD+14, k*PW+452, HEAD+134], 8, fill=(255, 255, 255), outline=col, width=2)
        d.multiline_text((k*PW+24, HEAD+20), txt, font=F(18), fill=(20, 20, 20), spacing=5)
    phase = "approche à 3,05 m/s" if t < 0 else ("toucher des roues" if t < 0.015 else "compression de l'amortisseur" if t < 0.225 else "détente")
    d.rounded_rectangle([W//2-190, HEAD+h0-60, W//2+190, HEAD+h0-16], 8, fill=(30, 30, 30))
    d.text((W//2-178, HEAD+h0-52), f"t = {t*1000:+4.0f} ms   {phase}", font=F(19, True), fill='white')
    d.line([X(t), gy0, X(t), gy1], fill=(30, 30, 30), width=2)
    for cs, col in [c for c in (('P', (192, 57, 43)), ('S', (30, 132, 73))) if c[0] in CASES]:
        f = val(ser[cs], 'Ft', t); d.ellipse([X(t)-6, Y(f)-6, X(t)+6, Y(f)+6], fill=col)
    d.text((20, H-30), "Ralenti ×12. Contraintes : calcul COMSOL transitoire ; mouvements d'ensemble : modèle à 2 masses." if len(CASES) == 1 else "Animation au ralenti (×12). Contraintes : calcul COMSOL transitoire ; mouvements d'ensemble (enfoncement, écrasement des pneus) : sortie du modèle à 2 masses.",
           font=F(13), fill=(90, 90, 90))
    frames.append(im.resize((W*3//4, H*3//4), Image.LANCZOS))
    durs.append(240 if t < 0 else 120)
durs[-1] = 2500
# palette commune (mosaïque de plusieurs images) pour garder les couleurs COMSOL fidèles
mos = Image.new('RGB', (frames[0].width, frames[0].height*4))
for k, j in enumerate((0, 15, 28, 40)): mos.paste(frames[j], (0, k*frames[0].height))
pal = mos.quantize(colors=255, method=Image.Quantize.FASTOCTREE)
frames = [f.quantize(palette=pal, dither=Image.Dither.NONE) for f in frames]
frames[0].save(OUT, save_all=True, append_images=frames[1:], duration=durs, loop=0, optimize=False)
print('ok', len(frames))
