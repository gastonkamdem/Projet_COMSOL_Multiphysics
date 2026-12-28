import sys, numpy as np
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image
from P04_assemblage_image import frame
from P04_graphiques import Graph
R = '/home/claude/projet_comsol_multiphysics/2_Dynamique_et_vibrations/P04_train_atterrissage'
A = '/mnt/user-data/uploads/Projet_COMSOL_Multiphysic/P04_train_atterrissage'
T = [i*0.02 for i in range(-5, 0)] + [i*0.01 for i in range(46)]
g = Graph(f'{R}/comsol/P04v2_historique.csv', f'{R}/comsol/serie_0.csv', f'{R}/comsol/serie_2.csv')
cm = np.array(Image.open(f'{A}/anim/cmap.png').convert('RGB'))[200]; sm = cm.astype(int).sum(1); nz = np.where((sm < 735) & (sm > 60))[0]; cm = cm[nz[0]+3:nz[-1]-2]
def gif(view, cases, out, still=None, scale=0.75):
    frs, durs = [], []
    for i, t in enumerate(T):
        if cases == 'P': fa, fb = f'{A}/anim2/fr3/IP{i:02d}.png', f'{A}/anim2/fr3/LP{i:02d}.png'
        else: fa, fb = f'{A}/anim2/fr3/{view}P{i:02d}.png', f'{A}/anim2/fr3/{view}S{i:02d}.png'
        im = frame(view, fa, fb, t, g, cm, cases=cases)
        if still is not None and i == still[0]: im.save(still[1])
        frs.append(im.resize((int(im.width*scale), int(im.height*scale)), Image.LANCZOS)); durs.append(240 if t < 0 else 120)
    durs[-1] = 2500
    mos = Image.new('RGB', (frs[0].width, frs[0].height*4))
    for k, j in enumerate((2, 12, 28, 45)): mos.paste(frs[j], (0, k*frs[0].height))
    pal = mos.quantize(colors=255, method=Image.Quantize.FASTOCTREE)
    q = [f.quantize(palette=pal, dither=Image.Dither.FLOYDSTEINBERG) for f in frs]
    q[0].save(out, save_all=True, append_images=q[1:], duration=durs, loop=0)
    print(out, len(q))
if __name__ == '__main__':
    v, c, out = sys.argv[1], sys.argv[2], sys.argv[3]
    st = (int(sys.argv[4]), sys.argv[5]) if len(sys.argv) > 5 else None
    gif(v, c, out, st)
