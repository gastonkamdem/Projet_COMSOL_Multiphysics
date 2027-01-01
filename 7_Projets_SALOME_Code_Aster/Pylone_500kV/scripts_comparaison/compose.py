"""Animation comparative problème / solution au MÊME vent (calculs Code_Aster) : le vent monte jusqu'à la ruine du
pylône d'origine ; le pylône renforcé est montré à la même vitesse de vent (son propre calcul), images côte à côte."""
import json, sys, numpy as np
from PIL import Image, ImageDraw, ImageFont
PB, SO, CMP = sys.argv[1], sys.argv[2], sys.argv[3]          # dossiers : problème, solution, images de sortie
def load(d):
    F = json.load(open(f'{d}/frames.json'))['frames']
    return F, [i for i, f in enumerate(F) if f['phase'] == 'statique'], [i for i, f in enumerate(F) if f['phase'] == 'dynamique']
P, S = load(PB), load(SO)
def static_at(M, v):                                             # dernier état statique calculé dont le vent est <= v
    F, st, _ = M; return max([i for i in st if F[i]['V'] * 3.6 <= v + 0.5] or [st[0]])
seq = []
for v in np.arange(0, 222, 6): seq.append((static_at(P, v), static_at(S, v)))              # montée du vent
for i in P[2]: seq.append((i, static_at(S, P[0][i]['V'] * 3.6)))                          # ruine du problème, solution au même vent
seq += [seq[-1]] * 20
font = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 30); small = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 21)
W = H = 900
for j, (a, b) in enumerate(seq):
    img = Image.new('RGB', (2 * W + 20, H + 110), 'white'); dr = ImageDraw.Draw(img)
    img.paste(Image.open(f'{PB}/seqall/q{a:04d}.png').convert('RGB').resize((W, H)), (0, 55))
    img.paste(Image.open(f'{SO}/seqall/q{b:04d}.png').convert('RGB').resize((W, H)), (W + 20, 55))
    dr.text((20, 10), "Problème : pylône d'origine, pied 12 m (62,5 t)", fill=(190, 20, 20), font=font)
    dr.text((W + 40, 10), 'Solution : pied élargi à 18 m (96,7 t)', fill=(20, 130, 50), font=font)
    dr.text((20, H + 62), "Même vent, mêmes câbles, mêmes défauts initiaux. Couleur : contrainte dans l'acier calculée par Code_Aster (0 à 355 MPa).", fill=(20, 20, 20), font=small)
    img.save(f'{CMP}/cmp_{j:04d}.png')
print(len(seq), 'images ; dernier état : problème', P[0][seq[-1][0]]['V'] * 3.6, 'solution', S[0][seq[-1][1]]['V'] * 3.6)
