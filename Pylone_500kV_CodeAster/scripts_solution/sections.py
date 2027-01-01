"""Cornières à ailes égales (mm) : caractéristiques et fibres. Partagé par les fichiers de commandes."""
import math
SEC = {'MONT_A': (250, 28), 'MONT_B': (250, 28), 'MONT_C': (200, 20), 'DIAG_A': (160, 16), 'DIAG_B': (150, 15), 'DIAG_C': (150, 15), 'HORIZ_A': (120, 12), 'HORIZ_C': (130, 12), 'DIAPH': (80, 8), 'CONS_M': (90, 9), 'CONS_T': (70, 7), 'POINTE': (80, 8), 'REDOND': (80, 8)}
def props(b, t):
    A = t*(2*b - t)
    e = (b*b + b*t - t*t)/(2*(2*b - t))               # centre de gravité depuis le talon
    I = t*(b-e)**3/3 + b*e**3/3 - (b-t)*(e-t)**3/3     # inertie / axe géométrique passant par G
    Iuv = b**4/24*(1 - (1 - t/b)**4) if False else None
    # axes principaux : u (fort) et v (faible)
    Iyz = -(t*b*(b/2-e)*(t/2-e) + t*(b-t)*((b+t)/2-e)*(t/2-e))   # produit d'inertie / axes géométriques
    Iv = I - abs(Iyz); Iu = I + abs(Iyz)
    J = (2*b - t)*t**3/3
    return dict(A=A, e=e, I=I, Iu=Iu, Iv=Iv, iv=math.sqrt(Iv/A), J=J)
def fibres(b, t, n=8):
    """fibres (y, z, aire) dans le repère du centre de gravité ; ailes le long de y et de z"""
    p = props(b, t); e = p['e']; out = []
    for k in range(n):                                  # aile 1 : le long de y, épaisseur en z
        L = b/n; out += [k*L + L/2 - e, t/2 - e, L*t]
    for k in range(n):                                  # aile 2 : le long de z (sans le coin)
        L = (b - t)/n; out += [t/2 - e, t + k*L + L/2 - e, L*t]
    return tuple(out)
if __name__ == '__main__':
    for g, (b, t) in SEC.items():
        p = props(b, t); print(g, f'L{b}x{t}', {k: round(v, 1) for k, v in p.items()})
