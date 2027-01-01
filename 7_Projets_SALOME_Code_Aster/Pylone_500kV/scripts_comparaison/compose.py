"""Animation comparative problème / solution : même vent croissant (calculs Code_Aster), images côte à côte."""
# Dossiers attendus : probleme/ et solution/ (frames.json de build_frames.py, images seqall/ de render_pylone.py en mode seq), cmp/ pour les images.
import json, numpy as np
from PIL import Image, ImageDraw, ImageFont
def load(d):
    F = json.load(open(f'{d}/frames.json'))['frames']
    st = [i for i, f in enumerate(F) if f['phase'] == 'statique']; dy = [i for i, f in enumerate(F) if f['phase'] == 'dynamique']
    return F, st, dy
P = load('probleme'); S = load('solution')
# échelle de vent commune (km/h) : pas de 8 km/h jusqu'à 200, puis 1,5 km/h
V = list(np.arange(0, 200, 8)) + list(np.arange(200, 262, 1.5))
def timeline(M, n_total):
    F, st, dy = M; vmax = F[st[-1]]['V'] * 3.6; out = []; k = 0
    for v in V:
        if v <= vmax: out.append(max([i for i in st if F[i]['V'] * 3.6 <= v + 1e-6] or [st[0]]))
        else: out.append(dy[min(k, len(dy) - 1)]); k += 1
    while len(out) < n_total: out.append(dy[min(k, len(dy) - 1)]); k += 1
    return out
N = len(V) + len(S[2]) + 8
tp, ts = timeline(P, N), timeline(S, N)
font = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 30); small = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 20)
W, H = 900, 900
frames = []
for j in range(N):
    img = Image.new('RGB', (2 * W + 20, H + 110), 'white'); dr = ImageDraw.Draw(img)
    img.paste(Image.open(f'probleme/seqall/q{tp[j]:04d}.png').convert('RGB').resize((W, H)), (0, 55))
    img.paste(Image.open(f'solution/seqall/q{ts[j]:04d}.png').convert('RGB').resize((W, H)), (W + 20, 55))
    dr.text((20, 10), "Problème : pylône d'origine, pied 12 m (62,5 t)", fill=(190, 20, 20), font=font)
    dr.text((W + 40, 10), 'Solution : pied élargi à 16 m (83,9 t)', fill=(20, 130, 50), font=font)
    dr.text((20, H + 65), 'Même vent croissant, mêmes câbles, mêmes défauts initiaux. Couleurs : contrainte Code_Aster (0-355 MPa). Câbles : statique des câbles.', fill=(20, 20, 20), font=small)
    frames.append(img)
    if j in (30, 60, N - 1): img.save(f'comp_{j}.png')
frames[0].save('pylone_probleme_solution.gif', save_all=True, append_images=[f.resize((1100, 605)) for f in frames[1:]], duration=110, loop=0) if False else None
small_frames = [f.resize((1100, int(1100 * f.size[1] / f.size[0]))) for f in frames]
small_frames[0].save('pylone_probleme_solution.gif', save_all=True, append_images=small_frames[1:] + [small_frames[-1]] * 15, duration=110, loop=0)
for j, f in enumerate(frames): f.save(f'cmp/cmp_{j:04d}.png')
print(N, 'images')
