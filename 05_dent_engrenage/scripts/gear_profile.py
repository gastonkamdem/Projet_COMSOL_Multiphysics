"""Profil exact d'une denture droite taillée par outil-crémaillère (développante + raccordement
trochoïdal), puis secteur de 3 dents pour COMSOL.
Usage : python gear_profile.py m z x rho_a0 sortie.txt"""
import sys
import numpy as np
from shapely.geometry import Polygon, Point
from shapely import affinity
from shapely.ops import unary_union

m, z, x, rho = map(float, sys.argv[1:5]); out = sys.argv[5]
z = int(z)
alpha = np.radians(20.0)
r = m * z / 2                       # rayon primitif
ra = r + m * (1 + x)                # rayon de tête
rf = r - m * (1.25 - x)             # rayon de pied
ri = rf - 3.5 * m                   # rayon intérieur de la jante
p = np.pi * m

# dent d'outil (crémaillère) dans son repère : ligne de référence v = 0, la dent descend vers v < 0
ha0 = 1.25 * m
def rack_teeth(n=9):
    T = []
    w = p / 4
    for k in range(-(n // 2), n // 2 + 1):
        uc = k * p
        # dent d'outil : étroite en bas (tête, v = -ha0), large en haut (v = +H)
        H = 4 * m
        tip_half = w - ha0 * np.tan(alpha)
        top_half = w + H * np.tan(alpha)
        poly = Polygon([(uc - tip_half, -ha0), (uc + tip_half, -ha0), (uc + top_half, H), (uc - top_half, H)])
        if rho > 0:
            poly = poly.buffer(-rho, join_style=2).buffer(rho, resolution=64)
        T.append(poly)
    return unary_union(T)

tool = rack_teeth()
blank = Point(0, 0).buffer(ra, resolution=2048)
gear = blank
phis = np.linspace(-0.9, 0.9, 900)
yref = r + x * m                    # ligne de référence de l'outil, décalée de x m
for phi in phis:
    t = affinity.translate(tool, xoff=-r * phi, yoff=yref)
    t = affinity.rotate(t, -phi, origin=(0, 0), use_radians=True)
    gear = gear.difference(t)

gear = affinity.rotate(gear, np.pi / z, origin=(0, 0), use_radians=True)
# secteur de 3 dents centré sur l'axe y (dent centrale en haut), limité par les milieux des creux
half = 1.5 * 2 * np.pi / z
wedge = Polygon([(0, 0)] + [(1.5 * ra * np.sin(a), 1.5 * ra * np.cos(a)) for a in np.linspace(-half, half, 60)])
ring = Point(0, 0).buffer(ra + 1, resolution=2048).difference(Point(0, 0).buffer(ri, resolution=2048))
sector = gear.intersection(wedge).intersection(ring)
if sector.geom_type != "Polygon":
    sector = max(sector.geoms, key=lambda g: g.area)
sector = sector.simplify(0.0003)
xy = np.array(sector.exterior.coords)[:-1]
np.savetxt(out, xy, fmt="%.5f")
print(f"r={r} ra={ra:.3f} rf={rf:.3f} ri={ri:.3f} rb={r*np.cos(alpha):.3f} points={len(xy)} area={sector.area:.1f}")
