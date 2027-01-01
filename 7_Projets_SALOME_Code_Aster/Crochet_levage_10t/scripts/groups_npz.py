"""Extraction des triangles (sommets) de chaque groupe physique de surface et de la peau du crochet, pour les figures."""
import sys, gmsh, numpy as np
kind = sys.argv[1]
gmsh.initialize(); gmsh.option.setNumber('General.Terminal', 0); gmsh.open(f'crochet_{kind}.msh')
tags, xyz, _ = gmsh.model.mesh.getNodes(); xyz = xyz.reshape(-1, 3); idx = {int(t): i for i, t in enumerate(tags)}
D = {'xyz': xyz}
for dim, pt in gmsh.model.getPhysicalGroups(2):
    name = gmsh.model.getPhysicalName(2, pt); tri = []
    for e in gmsh.model.getEntitiesForPhysicalGroup(2, pt):
        _, _, nodes = gmsh.model.mesh.getElements(2, e); tri += [[idx[int(n)] for n in c[:3]] for c in nodes[0].reshape(-1, 6)]
    D[name] = np.array(tri)
skin = {}
for dim, pt in gmsh.model.getPhysicalGroups(3):
    name = gmsh.model.getPhysicalName(3, pt); tets = []
    for v in gmsh.model.getEntitiesForPhysicalGroup(3, pt):
        _, _, nodes = gmsh.model.mesh.getElements(3, v); tets.append(nodes[0].reshape(-1, 10)[:, :4])
    T = np.vectorize(idx.get)(np.vstack(tets))
    F = np.vstack([T[:, [0, 2, 1]], T[:, [0, 1, 3]], T[:, [1, 2, 3]], T[:, [0, 3, 2]]])   # faces orientées vers l'extérieur
    key = np.sort(F, axis=1); _, inv, cnt = np.unique(key, axis=0, return_inverse=True, return_counts=True)
    skin[name] = F[cnt[inv.ravel()] == 1]                                                # faces vues une seule fois = peau
D['PEAU_CROCHET'] = np.array(skin['CROCHET']); D['PEAU_AXE'] = np.array(skin['AXE'])
np.savez(f'groups_{kind}.npz', **D); print({k: v.shape for k, v in D.items()})
