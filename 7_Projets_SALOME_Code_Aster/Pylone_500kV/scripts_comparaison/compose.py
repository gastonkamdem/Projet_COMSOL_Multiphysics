"""Animation comparative problème / solution, toutes choses égales par ailleurs : à chaque image, les deux pylônes
sont au MÊME vent (même coefficient eta = (V/10)^2). Problème : calcul de ruine (statique piloté puis dynamique) ;
solution : calcul statique aux mêmes niveaux de vent (meme_vent.comm). Images côte à côte."""
import json, sys
from PIL import Image, ImageDraw, ImageFont
PB, SO, CMP = sys.argv[1], sys.argv[2], sys.argv[3]         # dossiers : problème, solution, images de sortie
FP = json.load(open(f'{PB}/frames.json'))['frames']; FS = json.load(open(f'{SO}/frames_meme_vent.json'))['frames']
def sol(eta): return min(range(len(FS)), key=lambda k: abs(FS[k]['eta'] - (eta or 0.0)))
seq = [(i, sol(f['eta'])) for i, f in enumerate(FP)]
seq += [seq[-1]] * 20
font = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 30); small = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 21)
W = H = 900; ecart = 0.0
for j, (a, b) in enumerate(seq):
    ecart = max(ecart, abs(FP[a]['V'] - FS[b]['V']) * 3.6)
    img = Image.new('RGB', (2 * W + 20, H + 110), 'white'); dr = ImageDraw.Draw(img)
    img.paste(Image.open(f'{PB}/seqall/q{a:04d}.png').convert('RGB').resize((W, H)), (0, 55))
    img.paste(Image.open(f'{SO}/seqmv/q{b:04d}.png').convert('RGB').resize((W, H)), (W + 20, 55))
    dr.text((20, 10), "Problème : pylône d'origine, pied 12 m (62,5 t)", fill=(190, 20, 20), font=font)
    dr.text((W + 40, 10), 'Solution : pied élargi à 18 m (96,7 t)', fill=(20, 130, 50), font=font)
    dr.text((20, H + 62), "Même vent à chaque image, mêmes câbles, mêmes défauts initiaux. Couleur : contrainte dans l'acier calculée par Code_Aster (0 à 355 MPa).", fill=(20, 20, 20), font=small)
    img.save(f'{CMP}/cmp_{j:04d}.png')
print(len(seq), 'images ; écart de vent max entre les deux panneaux : %.2f km/h' % ecart)
