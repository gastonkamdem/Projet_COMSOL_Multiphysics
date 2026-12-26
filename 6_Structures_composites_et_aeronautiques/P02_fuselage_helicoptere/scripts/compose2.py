"""Animations finales (modèle initial à gauche, optimisé à droite, mêmes charges, même échelle de couleurs)."""
import numpy as np, cv2, math, os, csv, sys
import frames as F
from PIL import Image, ImageDraw, ImageFont
FT = lambda s: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', s)
FB = lambda s: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', s)
OUT = '/home/claude/helico2/anim2'; os.makedirs(OUT, exist_ok=True)
SRC = '/mnt/user-data/uploads/Projet_COMSOL_Multiphysic/P02_fuselage_helicoptere/v3/'
def hist(tag):
    return {r[1]: np.array([float(x) for x in r[2:]]) for r in csv.reader(open(SRC + f'hist_{tag}.csv'), delimiter=';') if len(r) > 2}
I = F.model('I', '/home/claude/helico2/helico2_init.msh', '/home/claude/helico2/dyn_I.npz')
O = F.model('O', '/home/claude/helico2/helico2_opt.msh', '/home/claude/helico2/dyn_O.npz')
R = F.rotor_loader(); HI, HO = hist('I'), hist('O')
PW, PH = 900, 600
COL = {'I': (178, 38, 30), 'O': (27, 127, 59)}

def legend(d, x, y, h):
    n = len(F.BANDS); bh = h / n
    d.text((x - 10, y - 40), 'σ von Mises', font=FB(14), fill='#111'); d.text((x - 10, y - 22), '(MPa)', font=FT(13), fill='#111')
    for i in range(n):
        c = F.BCOL[i][::-1]; yy = y + h - (i + 1) * bh
        d.rectangle([x, yy, x + 26, yy + bh], fill=tuple(int(v) for v in c))
        lab = f'≥ {F.BANDS[i]}' if i == n - 1 else f'{F.BANDS[i]} – {F.BANDS[i+1]}'
        d.text((x + 32, yy + bh / 2 - 8), lab, font=FT(12), fill='#111')

def make(kind, cam, title, fname, cut=False):
    frames = []
    K0=int(os.environ.get('K0','0'))
    for k in range(K0,len(O['t'])):
        t = O['t'][k]; k25 = 2 * k
        W = 2 * PW + 150; Hh = PH + 150
        cv = Image.new('RGB', (W, Hh), 'white'); d = ImageDraw.Draw(cv)
        d.rectangle([0, 0, W, 46], fill=(18, 36, 72)); d.text((16, 10), title, font=FB(21), fill='white')
        az = math.degrees(F.OM * t) % 360
        d.text((16, 54), f'Calcul COMSOL transitoire  ·  t = {t:.4f} s'.replace('.', ',') + f'  ·  rotor 410 tr/min, azimut {az:.0f}°  ·  250 km/h, vent latéral 15 m/s, ressource 2,5 g  ·  déformée ×{F.SCALE:g}', font=FT(15), fill='#222')
        for c, (tag, M, Hx, head) in enumerate((('I', I, HI, 'MODÈLE INITIAL'), ('O', O, HO, 'MODÈLE OPTIMISÉ'))):
            x0 = c * (PW + 10); y0 = 84
            img = F.sim_view(M, k, cam, PW, PH, k / 13 * 0.5, R, t, cut=cut)
            cv.paste(Image.fromarray(img[:, :, ::-1]), (x0, y0))
            d.rectangle([x0, y0, x0 + 280, y0 + 34], fill=COL[tag]); d.text((x0 + 12, y0 + 6), head, font=FB(18), fill='white')
            txt = [f'Mât : {Hx["mat_rotor"][k25]:.0f} MPa', f'Barres : {Hx["barres_suspension"][k25]:.0f} MPa', f'Cadres : {Hx["cadre"][k25]:.0f} MPa']
            for j, l in enumerate(txt):
                bb = d.textbbox((x0 + 12, y0 + PH - 30 - 24 * (2 - j)), l, font=FB(15)); d.rectangle([bb[0] - 5, bb[1] - 3, bb[2] + 5, bb[3] + 3], fill=(255, 255, 255))
                d.text((x0 + 12, y0 + PH - 30 - 24 * (2 - j)), l, font=FB(15), fill=COL[tag])
        legend(d, 2 * PW + 40, 160, 420)
        d.text((16, Hh - 34), 'Peau composite : von Mises max dans l\'épaisseur du stratifié. Pales du rotor principal : calcul non linéaire (centrifuge + portance + inertie) par azimut. Même échelle pour les deux modèles.', font=FT(13), fill='#444')
        frames.append(cv.convert('P', palette=Image.ADAPTIVE, colors=200)); cv.save(f'{OUT}/{fname}_{k:02d}.png'); print(fname, k, flush=True)
        seq = frames * 2
    seq[0].save(f'{OUT}/{fname}.gif', save_all=True, append_images=seq[1:], duration=160, loop=0, optimize=False)

if __name__ == '__main__':
    camE = F.Cam(-128, 20, (4.9, 0, 1.35), 13.0, PW, PH, 0.95)
    camC = F.Cam(-120, 24, (4.2, 0, 1.3), 10.5, PW, PH, 0.95)
    which = sys.argv[1] if len(sys.argv) > 1 else 'all'
    if which in ('all', 'ext'): make('ext', camE, 'Hélicoptère en vol — contraintes de von Mises sur toute la structure (initial / optimisé)', 'P02_vol_simulation')
    if which in ('all', 'cut'): make('cut', camC, 'Structure interne en vol (peau transparente) — mât, paliers, bâti, barres, cadres, plancher (initial / optimisé)', 'P02_vol_structure', cut=True)
