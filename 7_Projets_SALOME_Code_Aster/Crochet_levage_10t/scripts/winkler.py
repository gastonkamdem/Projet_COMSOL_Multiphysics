"""Poutre courbe (Winkler-Bach) : contrainte dans la section horizontale passant par le centre du bec (section critique).
Variables : ri rayon intérieur (intrados), h hauteur radiale de la section, A aire, R rayon du centre de gravité,
rn rayon de l'axe neutre = A / int(dA/r), e = R - rn, M = F R (moment de la force par rapport au centre de gravité)."""
import math
def section(kind, ri, n=20000):
    # retourne A, R, rn et la largeur b(r)
    if kind == 'rond':
        D = 70.0; h = D
        b = lambda r: 2*math.sqrt(max((D/2)**2 - (r - (ri + D/2))**2, 0))
    else:
        b1, b2, h = 64.0, 32.0, 80.0
        b = lambda r: b1 + (b2 - b1)*(r - ri)/h
    dr = h/n; rs = [ri + (k+0.5)*dr for k in range(n)]
    A = sum(b(r)*dr for r in rs); R = sum(b(r)*r*dr for r in rs)/A; I1 = sum(b(r)/r*dr for r in rs)
    return A, R, A/I1, h
def sig(kind, F, ri=60.0):
    A, R, rn, h = section(kind, ri); e = R - rn; M = F*R
    s = lambda r: F/A - M*(r - rn)/(A*e*r)          # traction positive : la charge ouvre le crochet, intrados en traction
    return A, R, rn, e, s(ri), s(ri + h)
for kind in ('rond', 'trapeze'):
    A, R, rn, e, si, so = sig(kind, 196.2e3)
    print(f"{kind:8s} A = {A:.0f} mm2, R = {R:.1f} mm, rn = {rn:.1f} mm, e = {e:.2f} mm : intrados {si:.0f} MPa, extrados {so:.0f} MPa (F = 196 kN)")
