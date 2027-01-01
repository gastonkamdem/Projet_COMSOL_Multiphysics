"""npz (Code_Aster) -> une série .vtu par instant (tétraèdres linéaires, champs VMIS, p, U), modèle complet par symétrie z."""
import sys, numpy as np, vtk
from vtk.util.numpy_support import numpy_to_vtk, numpy_to_vtkIdTypeArray
src, pref = sys.argv[1], sys.argv[2]
d = np.load(src); P = d['xyz']; T = d['tets']; axe = d['axe']
n = len(P); Pm = P * [1, 1, -1]; Tm = T[:, [0, 2, 1, 3]] + n
PP = np.vstack([P, Pm]); TT = np.vstack([T, Tm]); AX = np.r_[axe, axe]
for k, t in enumerate(d['t_DEPL']):
    U = np.nan_to_num(d['DEPL'][k]); Um = U * [1, 1, -1]
    vm = d['SIEQ_NOEU'][k][:, 0]; p = d['VARI_NOEU'][k][:, 0]
    g = vtk.vtkUnstructuredGrid(); pts = vtk.vtkPoints(); pts.SetData(numpy_to_vtk(PP.astype(float), deep=1)); g.SetPoints(pts)
    cells = np.hstack([np.full((len(TT), 1), 4), TT]).astype(np.int64).ravel()
    ca = vtk.vtkCellArray(); ca.SetCells(len(TT), numpy_to_vtkIdTypeArray(cells, deep=1)); g.SetCells(vtk.VTK_TETRA, ca)
    for name, arr in (('U', np.vstack([U, Um])), ('VMIS', np.r_[vm, vm]), ('P', np.r_[p, p])):
        a = numpy_to_vtk(np.ascontiguousarray(np.nan_to_num(arr, nan=-1.0)), deep=1); a.SetName(name); g.GetPointData().AddArray(a)
    c = numpy_to_vtk(AX.astype(float), deep=1); c.SetName('AXE'); g.GetCellData().AddArray(c)
    w = vtk.vtkXMLUnstructuredGridWriter(); w.SetFileName(f'{pref}_{k:03d}.vtu'); w.SetInputData(g); w.SetDataModeToBinary(); w.Write()
print(pref, len(d['t_DEPL']), 'instants')
