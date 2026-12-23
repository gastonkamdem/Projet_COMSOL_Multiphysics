"""E02 : rendu réaliste de l'assemblage réel (deux brides, joint, 8 vis M16 et écrous), en vue éclatée.
Mêmes cotes que le modèle COMSOL. Usage : python rendu_piece_reelle.py dossier_sortie
Produit E02_reel_probleme.png (bride plate, joint large) et E02_reel_solution.png (bride à collerette, joint étroit)."""
import sys
import numpy as np
import pyvista as pv

pv.OFF_SCREEN = True
out = sys.argv[1]

# 1. Cotes communes (mm)
ri, ro = 51.15, 57.15          # tube Ø114,3 × 6
Rf, tf = 110.0, 20.0           # bride Ø220 × 20
Rb, n_vis = 90.0, 8            # cercle de perçage Ø180, 8 vis
Lt = 120.0                     # longueur de tube représentée de chaque côté
CUT = 360.0                    # révolution complète
E = 70.0                       # éclaté : la bride supérieure est soulevée de E pour montrer le joint

PROFILS = {
    # profil (r, z) de la bride + tube, au-dessus du joint (z > 1 mm)
    "probleme": dict(rg1=57.5, bride=[(ri, 1), (Rf, 1), (Rf, 21), (63.15, 21), (ro, 27), (ro, 21 + Lt), (ri, 21 + Lt)]),
    "solution": dict(rg1=70.0, bride=[(ri, 1), (Rf, 1), (Rf, 21), (69.0, 21), (67.0, 21.5), (65.8, 22.6), (65.5, 23),
                                      (ro, 41), (ro, 21 + Lt), (ri, 21 + Lt)]),
}


def revolution(profil, miroir=False, dz=0.0):
    """Solide de révolution autour de z ; miroir : bride inférieure ; dz : décalage de l'éclaté."""
    pts = np.array([[r, 0.0, (-z if miroir else z) + dz] for r, z in profil])
    ligne = pv.lines_from_points(np.vstack([pts, pts[:1]]))
    return ligne.extrude_rotate(resolution=180, angle=CUT, capping=False).clean().triangulate().compute_normals(feature_angle=30, split_vertices=True)


def assemblage(cas):
    P = PROFILS[cas]
    pl = pv.Plotter(off_screen=True, window_size=(1600, 1300), lighting="light kit")
    pl.set_background("white")
    acier = dict(color="#b4bac1", ambient=0.3, diffuse=0.75, specular=0.6, specular_power=30, smooth_shading=True)
    pl.add_mesh(revolution(P["bride"], False, E), **acier)
    pl.add_mesh(revolution(P["bride"], True), **acier)
    joint = [(P["rg1"], -0.97), (81.0, -0.97), (81.0, 0.97), (P["rg1"], 0.97)]
    pl.add_mesh(revolution(joint), color="#d9c38f", ambient=0.15, smooth_shading=True, specular=0.1)
    for k in range(n_vis):
        a = np.deg2rad(22.5 + 45 * k)
        if np.rad2deg(a) > CUT:                     # vis dans le quart enlevé
            continue
        c = (Rb * np.cos(a), Rb * np.sin(a))
        pl.add_mesh(pv.Cylinder(center=(*c, E / 2), direction=(0, 0, 1), radius=8, height=2 * (21 + 13 + 6) + E, resolution=40),
                    color="#9a9ea4", ambient=0.3, specular=0.7, specular_power=40, smooth_shading=True)
        for s in (1, -1):
            ecrou = pv.Cylinder(center=(*c, s * 27.5 + (E if s > 0 else 0)), direction=(0, 0, 1), radius=24 / np.sqrt(3), height=13, resolution=6)
            ecrou.rotate_z(np.rad2deg(a), point=(*c, 0), inplace=True)
            pl.add_mesh(ecrou, color="#5f646b", ambient=0.3, specular=0.6, specular_power=30)
    pl.camera_position = [(430, -430, 380), (0, 0, 45), (0, 0, 1)]
    pl.enable_parallel_projection()          # projection orthogonale : pas d'effet de perspective, tubes haut et bas de même taille
    pl.enable_parallel_projection()   # projection orthogonale : pas d'effet de perspective, les deux tubes ont la même taille
    pl.camera.zoom(0.8)
    pl.screenshot(f"{out}/E02_reel_{cas}.png")


for cas in PROFILS:
    assemblage(cas)
