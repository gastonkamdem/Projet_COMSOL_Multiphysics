"""Vue esthétique en vol (modèle optimisé) + modèle maillé (image fixe initial / optimisé)."""
import numpy as np, cv2, math, os
import frames as F
from PIL import Image, ImageDraw, ImageFont
FB = lambda s: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', s)
FT = lambda s: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', s)
OUT = '/home/claude/helico2/anim2'
I = F.model('I', '/home/claude/helico2/helico2_init.msh', None); O = F.model('O', '/home/claude/helico2/helico2_opt.msh', None)
W, H = 1280, 720
fr = []
for k in range(36):   # un tour de rotor anticouple par 9 images, rotor principal 10° par image, nuages qui défilent
    t = k * 10 / 360 / (410 / 60)
    O['t'] = np.full(1, t); O['U'] = np.zeros((1, len(O['P']), 3)); O['S'] = np.zeros((1, len(O['P'])))
    cam = F.Cam(-128 + 0.6 * k, 16, (4.9, 0, 1.3), 13.5, W, H, 0.95)
    img = F.view(O, 0, 'esth', cam, W, H, k / 36 * 1.2)
    im = Image.fromarray(img[:, :, ::-1]); d = ImageDraw.Draw(im)
    d.text((20, 16), 'Hélicoptère léger 6 places — modèle optimisé en vol (250 km/h)', font=FB(22), fill='white')
    d.text((20, 46), 'rotor principal 4 pales Ø10,7 m · rotor anticouple bipale sur la dérive · patins', font=FT(16), fill='white')
    fr.append(im.convert('P', palette=Image.ADAPTIVE, colors=220))
fr[0].save(f'{OUT}/P02_vol_esthetique.gif', save_all=True, append_images=fr[1:], duration=90, loop=0)
# maillage
cam = F.Cam(-118, 22, (3.6, 0, 1.25), 8.5, 900, 600, 0.95); cv = Image.new('RGB', (1810, 660), 'white'); d = ImageDraw.Draw(cv)
for c, (M, lab) in enumerate(((I, 'MODÈLE INITIAL'), (O, 'MODÈLE OPTIMISÉ'))):
    M['t'] = np.zeros(1); M['U'] = np.zeros((1, len(M['P']), 3)); M['S'] = np.zeros((1, len(M['P'])))
    img = F.view(M, 0, 'mesh', cam, 900, 600, 0); cv.paste(Image.fromarray(img[:, :, ::-1]), (c * 910, 50))
    d.text((c * 910 + 10, 12), f'{lab} — coques triangulaires quadratiques, {len(M["T"])} éléments', font=FB(18), fill='#123')
cv.save(f'{OUT}/P02_modele_maille.png'); print('ok')
