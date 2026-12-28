"""Décor (piste + ciel) rendu par lancer de rayons avec la même caméra que COMSOL, puis train COMSOL superposé.
Le décor n'appartient pas au domaine de calcul : il est purement visuel."""
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFilter
CAMS = {'I': dict(C=(3900., -1800., 1550.), T=(0., 0., 1000.), fov=30.),
        'L': dict(C=(150., -5800., 950.), T=(0., 0., 1000.), fov=24.)}
OFF = (-2.5, -11.5)            # décalage mesuré entre la projection théorique et l'image COMSOL (calibrage par repères au sol)
YC = 3500.                     # axe de piste (mm) ; train principal à 3,5 m de l'axe
rng = np.random.default_rng(7)
def _tile(n, blur):
    a = rng.normal(size=(n, n)).astype(np.float32)
    if blur:   # flou périodique : on floute une copie 3x3 puis on garde le centre
        big = np.tile(a, (3, 3)); a = cv2.GaussianBlur(big, (0, 0), blur)[n:2*n, n:2*n]
    return (a - a.mean()) / (a.std() + 1e-9)
GRAIN, MACRO, STREAK = _tile(1024, 0.8), _tile(512, 12), _tile(512, 3)
def sample(tile, x, y, scale):  # échantillonnage périodique d'une texture (scale = mm par pixel de texture)
    n = tile.shape[0]
    return cv2.remap(tile, (x/scale % n).astype(np.float32), (y/scale % n).astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_WRAP)
def basis(cam):
    C, T = np.array(cam['C']), np.array(cam['T']); f = (T-C)/np.linalg.norm(T-C)
    r = np.cross(f, [0, 0, 1.]); r /= np.linalg.norm(r); u = np.cross(r, f); return C, f, r, u
def sky_img(W, H, horizon):
    y = np.arange(H)[:, None]/H; top, bot = np.array([40, 105, 190.]), np.array([175, 205, 232.])
    k = np.clip(y/max(horizon/H, 0.05), 0, 1)**0.8
    img = (top + (bot-top)*k[..., None]) * np.ones((1, W, 1)); img = Image.fromarray(img.astype(np.uint8))
    cl = Image.new('L', (W, H), 0); d = ImageDraw.Draw(cl); rr = np.random.default_rng(11)
    for _ in range(9):
        x0, y0, s = rr.uniform(-100, W), rr.uniform(0.08, 0.6)*horizon, rr.uniform(35, 75)
        for k2 in range(6): d.ellipse([x0+k2*s*0.55-s, y0-s*0.45+rr.uniform(-10, 10), x0+k2*s*0.55+s, y0+s*0.4], fill=150)
    cl = cl.filter(ImageFilter.GaussianBlur(14))
    return Image.composite(Image.new('RGB', (W, H), (248, 250, 253)), img, cl)
def ground(view, W, H, scroll, wheel_h, ss=2):
    """Image RGB du décor ; scroll = défilement de la piste (mm) ; wheel_h = hauteur des roues au-dessus de la piste (mm)."""
    cam = CAMS[view]; C, f, r, u = basis(cam)
    Ws, Hs = W*ss, H*ss; F = (Ws/2)/np.tan(np.radians(cam['fov']/2))
    uu, vv = np.meshgrid((np.arange(Ws)+0.5)/ss - OFF[0], (np.arange(Hs)+0.5)/ss - OFF[1])
    uu, vv = uu*ss, vv*ss
    d = f[None, None] + ((uu-Ws/2)/F)[..., None]*r + (-(vv-Hs/2)/F)[..., None]*u
    dz = d[..., 2]; hit = dz < -1e-4; s = np.where(hit, -C[2]/np.where(hit, dz, -1), 0)
    X = C[0] + s*d[..., 0]; Y = C[1] + s*d[..., 1]; dist = s*np.linalg.norm(d, axis=-1)
    xg = X - scroll
    g = sample(GRAIN, xg, Y, 3.0); m = sample(MACRO, xg, Y, 40.0)
    asph = 64 + 7*g + 6*m                                              # asphalte gris foncé, grain fin + variations
    rub = np.clip(1-np.abs(Y)/600, 0, 1)*(0.55+0.45*np.clip(sample(STREAK, xg/12, Y, 6.0), -1, 1))   # dépôts de gomme dans la trace des roues
    asph = asph*(1-0.18*rub)
    dy = np.abs(Y-YC)
    white = ((dy < 450) & (np.mod(xg, 50000) < 30000))                 # axe : tirets de 30 m, intervalles de 20 m
    white |= (np.abs(dy-22500) < 450)                                  # bandes latérales
    for k in range(3):                                                 # marques de zone de toucher (3 barres de chaque côté)
        c = 9900 + k*2400
        white |= (np.abs(dy-c) < 900) & (np.mod(xg, 150000) < 22500)
    white |= (np.abs(dy-18000) < 4500) & (np.mod(xg-60000, 150000) < 45000)  # marques de point visé
    paint = 228 + 8*g - 25*np.clip(m, 0, 2)*0.4
    col = np.where(white, paint, asph)
    grass = dy > 30000                                                 # accotements en herbe
    rgb = np.stack([col, col*1.01, col*1.04], -1)
    grs = np.stack([78+10*m+5*g, 98+10*m+5*g, 58+6*m], -1)
    rgb = np.where(grass[..., None], grs, rgb)
    # ombre de contact sous chaque roue (s'élargit et s'éclaircit avec la hauteur)
    sh = np.zeros_like(X)
    for yw in (-250., 250.):
        sx, sy = 480+0.35*wheel_h, 150+0.25*wheel_h
        sh += np.exp(-((X/sx)**2 + ((Y-yw)/sy)**2)**1.2)
    sh += 0.5*np.exp(-((X/320)**2 + (Y/700)**2))
    rgb = rgb*(1-np.clip(sh, 0, 1)[..., None]*0.75*np.exp(-wheel_h/700))
    haze = 1-np.exp(-dist/90000); hz = np.array([182, 198, 214.])
    rgb = rgb*(1-haze[..., None]) + hz*haze[..., None]
    hor = int(np.argmax(hit.any(1)))/ss if hit.any() else H
    sky = np.array(sky_img(W, H, hor)).astype(np.float32)
    rgb = np.where(hit[..., None], rgb, 0)
    img = cv2.resize(rgb.astype(np.float32), (W, H), interpolation=cv2.INTER_AREA)
    msk = cv2.resize(hit.astype(np.float32), (W, H), interpolation=cv2.INTER_AREA)[..., None]
    out = img + sky*(1-msk)
    return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8))
if __name__ == '__main__':
    import sys
    g = ground(sys.argv[1], 900, 900, float(sys.argv[2]), float(sys.argv[3]))
    if len(sys.argv) > 4:
        tr = Image.open(sys.argv[4]).convert('RGBA'); g.paste(tr, (0, 0), tr)
    g.save(sys.argv[5] if len(sys.argv) > 5 else '/tmp/g.png')
