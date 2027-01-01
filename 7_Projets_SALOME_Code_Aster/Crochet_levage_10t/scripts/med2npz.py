"""Lecture d'un résultat Code_Aster (.rmed) avec medcoupling : coordonnées, connectivité des tétraèdres
et champs aux nœuds (DEPL, SIEQ_NOEU, VARI_NOEU) à chaque instant -> fichier .npz pour le post-traitement."""
import sys, numpy as np, medcoupling as mc
f = sys.argv[1]; out = sys.argv[2]
mm = mc.MEDFileMesh.New(f); m3 = mm.getMeshAtLevel(0)
xyz = m3.getCoords().toNumPyArray()
conn = m3.getNodalConnectivity().toNumPyArray(); idx = m3.getNodalConnectivityIndex().toNumPyArray()
tets = np.array([conn[idx[k] + 1: idx[k + 1]][:4] for k in range(len(idx) - 1) if idx[k + 1] - idx[k] == 11])
# nom de groupe par maille 3D (CROCHET / AXE)
gid = np.zeros(m3.getNumberOfCells(), int)
for g in mm.getGroupsOnSpecifiedLev(0):
    ids = mm.getGroupArr(0, g).toNumPyArray()
    if g == 'AXE': gid[ids] = 1
vol_is_tet = np.array([idx[k + 1] - idx[k] == 11 for k in range(len(idx) - 1)])
D = {'xyz': xyz, 'tets': tets, 'axe': gid[vol_is_tet]}
fs = mc.MEDFileFields(f)
for name in fs.getFieldsNames():
    ff = fs[name]; key = name.strip()[8:] if name.startswith('RES') else name.strip()
    times, arrs = [], []
    for it, order, t in ff.getTimeSteps():
        fld = mc.ReadFieldNode(f, mm.getName(), 0, name, it, order)
        a = fld.getArray().toNumPyArray()
        full = np.full((len(xyz), a.shape[1] if a.ndim > 1 else 1), np.nan)
        sup = fld.getMesh(); 
        # champ défini sur tout le maillage ou sur un sous-ensemble : on recolle par coordonnées
        if a.shape[0] == len(xyz): full[:] = a.reshape(len(xyz), -1)
        else:
            c = sup.getCoords().toNumPyArray(); from scipy.spatial import cKDTree
            _, j = cKDTree(xyz).query(c); full[j] = a.reshape(len(c), -1)
        times.append(t); arrs.append(full)
    D[key] = np.array(arrs); D['t_' + key] = np.array(times)
    print(name, '->', key, D[key].shape)
np.savez_compressed(out, **D)
