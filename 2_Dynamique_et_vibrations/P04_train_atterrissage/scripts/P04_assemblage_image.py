"""Assemblage d'une image : en-tête, deux scènes (initiale à gauche, optimisée à droite), graphiques en bas."""
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from P04_scene_piste import ground
from P04_graphiques import Graph, CI, CO
F = lambda s, b=False: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf' % ('-Bold' if b else ''), s)
V_DECOR = 70000.0          # vitesse horizontale du décor (mm/s) : hypothèse visuelle, non calculée
def scene_panel(view, frame_png, t, x2):
    h_wheel = max(-3050*t, 0.0)                       # hauteur des roues pendant l'approche (mm)
    g = ground(view, 900, 900, V_DECOR*t, h_wheel)
    tr = Image.open(frame_png).convert('RGBA'); g.paste(tr, (0, 0), tr); return g
def colorbar(cm, w=24, h=260):
    idx = np.linspace(len(cm)-1, 0, h).astype(int); return Image.fromarray(np.repeat(cm[idx][:, None], w, 1).astype(np.uint8))
def frame(view, fP, fS, t, graph, cm, x2P=0, x2S=0, cases='PS'):
    W = 1800; HEAD = 70; G = graph.frame(t, cases); H = HEAD + 900 + 58 + G.height
    im = Image.new('RGB', (W, H), 'white'); d = ImageDraw.Draw(im)
    if cases == 'PS':
        for k, (fp, col, ttl) in enumerate(((fP, CI, 'CONCEPTION INITIALE · orifice fixe Ø 28 mm'), (fS, CO, 'CONCEPTION OPTIMISÉE · aiguille de dosage'))):
            im.paste(scene_panel(view, fp, t, 0), (900*k, HEAD))
            d.rectangle([900*k, 0, 900*k+899, HEAD-1], fill=col); d.text((900*k+22, 18), ttl, font=F(26, True), fill='white')
        d.line([900, HEAD, 900, HEAD+900], fill='white', width=4)
    else:   # modèle initial seul : vue isométrique (fP) à gauche, vue latérale (fS) à droite
        for k, (fp, vw, ttl) in enumerate(((fP, 'I', 'CONCEPTION INITIALE · vue isométrique'), (fS, 'L', 'CONCEPTION INITIALE · vue latérale'))):
            im.paste(scene_panel(vw, fp, t, 0), (900*k, HEAD))
            d.rectangle([900*k, 0, 900*k+899, HEAD-1], fill=CI); d.text((900*k+22, 18), ttl, font=F(26, True), fill='white')
        d.line([900, HEAD, 900, HEAD+900], fill='white', width=4)
    # barre de couleurs horizontale sous les scènes (palette COMSOL exacte)
    BAR = 58; bw = 900; bx, by = (W-bw)//2, HEAD+900+10
    idx = np.linspace(0, len(cm)-1, bw).astype(int); im.paste(Image.fromarray(np.repeat(cm[idx][None], 18, 0).astype(np.uint8)), (bx, by))
    d.text((bx-18, by+9), 'von Mises (MPa) :', font=F(17, True), fill='black', anchor='rm')
    for v in range(0, 601, 100):
        xv = bx+v/600*(bw-1); d.line([xv, by+18, xv, by+25], fill='black', width=2); d.text((xv, by+27), ('≥ 600' if v == 600 else str(v)), font=F(15), fill='black', anchor='ma')
    ph = 'approche' if t < 0 else 'contact' if t < 0.01 else 'compression' if t < 0.25 else 'détente'
    d.rounded_rectangle([W//2-200, HEAD+900-62, W//2+200, HEAD+900-14], 10, fill=(20, 20, 20))
    d.text((W//2, HEAD+900-38), f't = {t*1000:+4.0f} ms  ·  {ph}', font=F(22, True), fill='white', anchor='mm')
    im.paste(G, (0, HEAD+900+58))
    return im
