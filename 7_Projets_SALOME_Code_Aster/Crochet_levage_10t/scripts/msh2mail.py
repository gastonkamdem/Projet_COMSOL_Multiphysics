"""Conversion du maillage gmsh (.msh, ordre 2) au format natif Code_Aster (.mail) avec groupes physiques nommés.
Ordre des nœuds TETRA10 : convention MED/Aster (inversion 2-3 de gmsh, comme le convertisseur MED de gmsh)."""
import sys, gmsh, numpy as np
kind = sys.argv[1]
gmsh.initialize(); gmsh.option.setNumber('General.Terminal', 0); gmsh.open(f'crochet_{kind}.msh')
tags, xyz, _ = gmsh.model.mesh.getNodes(); xyz = xyz.reshape(-1, 3)
PERM = {11: [0, 2, 1, 3, 6, 5, 4, 7, 8, 9], 9: [0, 1, 2, 3, 4, 5]}
NOM = {11: 'TETRA10', 9: 'TRIA6'}; NN = {11: 10, 9: 6}
out = ['TITRE', f'crochet {kind}', 'FINSF', 'COOR_3D']
out += [f'N{int(t)} {x:.6f} {y:.6f} {z:.6f}' for t, (x, y, z) in zip(tags, xyz)] + ['FINSF']
groups = {}; cells = {11: [], 9: []}; nid = 0
for dim, pt in gmsh.model.getPhysicalGroups():
    if dim not in (2, 3): continue
    name = gmsh.model.getPhysicalName(dim, pt); lst = []
    for e in gmsh.model.getEntitiesForPhysicalGroup(dim, pt):
        et, _, nodes = gmsh.model.mesh.getElements(dim, e)
        for t, nd in zip(et, nodes):
            for c in nd.reshape(-1, NN[t]):
                nid += 1; cells[t].append((nid, c[PERM[t]])); lst.append(nid)
    groups[name] = lst
for t in (11, 9):
    out.append(NOM[t])
    out += [f'M{i} ' + ' '.join(f'N{int(n)}' for n in c) for i, c in cells[t]]
    out.append('FINSF')
for g, lst in groups.items():
    out += ['GROUP_MA', g] + [' '.join(f'M{i}' for i in lst[k:k + 10]) for k in range(0, len(lst), 10)] + ['FINSF']
out.append('FIN')
open(f'crochet_{kind}.mail', 'w').write('\n'.join(out) + '\n')
print(kind, {g: len(l) for g, l in groups.items()})
