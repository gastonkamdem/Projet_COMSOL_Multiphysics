"""Construit tour.vtu (maillage Code_Aster + champs Code_Aster) pour le rendu ParaView.
Champs : déplacements (poids, ELU, mode 1, flambement 1) ; efforts N, MFY, MFZ par élément (poids, ELU) ;
contrainte SIPM max par élément (poids, ELU) ; famille de barres et rayon d'affichage."""
import re, numpy as np, json
txt = open('tour.mail').read()
cb = txt[txt.index('COOR_3D'):txt.index('FINSF', txt.index('COOR_3D'))]
co = {int(m.group(1)): tuple(map(float, m.group(2, 3, 4))) for m in re.finditer(r'^N(\d+) (\S+) (\S+) (\S+)$', cb, flags=re.M)}
sb = txt[txt.index('SEG2'):txt.index('FINSF', txt.index('SEG2'))]
el = {int(m.group(1)): (int(m.group(2)), int(m.group(3))) for m in re.finditer(r'^M(\d+) N(\d+) N(\d+)$', sb, flags=re.M)}
famn = ['MONTANT', 'TRAVERSE', 'DIAGONALE', 'BRAS', 'BRAS_QD', 'CHARIOT']
fam = {}
for gm in re.finditer(r'GROUP_MA\n(\w+)\n(.*?)FINSF', txt, flags=re.S):
    if gm.group(1) in famn:
        for e in gm.group(2).split(): fam[int(e[1:])] = famn.index(gm.group(1))
nn = max(co); ne = max(el)
def rd(f):
    rows = [l for l in open(f) if ';' in l]; h = [c.strip() for c in rows[0].split(';')]
    return [dict(zip(h, [c.strip() for c in r.split(';')])) for r in rows[1:]]
def depl(f):
    U = np.zeros((nn, 3))
    for r in rd(f): U[int(r['NOEUD'])-1] = [float(r['DX']), float(r['DY']), float(r['DZ'])]
    return U
def sipm(f):
    s = np.zeros(ne)
    for r in rd(f): i = int(r['MAILLE'])-1; s[i] = max(s[i], abs(float(r['SIXXMIN'])), abs(float(r['SIXXMAX'])))
    return s
def efge(f):
    a = np.zeros((ne, 2, 3)); seen = {}
    for r in rd(f):
        i = int(r['MAILLE'])-1; k = seen.get(i, 0); seen[i] = k+1
        a[i, min(k, 1)] = [float(r['N']), float(r['MFY']), float(r['MFZ'])]
    return a
from vtkmodules.vtkCommonCore import vtkPoints, vtkFloatArray, vtkIntArray
from vtkmodules.vtkCommonDataModel import vtkUnstructuredGrid, VTK_LINE
from vtkmodules.vtkIOXML import vtkXMLUnstructuredGridWriter
g = vtkUnstructuredGrid(); p = vtkPoints()
for n in range(1, nn+1): p.InsertNextPoint(*[c/1000.0 for c in co[n]])      # en mètres pour la scène
g.SetPoints(p)
for e in range(1, ne+1): g.InsertNextCell(VTK_LINE, 2, [el[e][0]-1, el[e][1]-1])
def add_pt(name, U):
    a = vtkFloatArray(); a.SetName(name); a.SetNumberOfComponents(3)
    for v in U: a.InsertNextTuple3(*(v/1000.0))
    g.GetPointData().AddArray(a)
def add_cell(name, v, nc=1):
    a = vtkFloatArray(); a.SetName(name); a.SetNumberOfComponents(nc)
    for x in v: a.InsertNextTuple(list(np.atleast_1d(x)))
    g.GetCellData().AddArray(a)
for nm, f in (('U_poids', 'depl_poids.csv'), ('U_elu', 'depl_vent.csv'), ('U_mode1', 'depl_mode1.csv'), ('U_flamb1', 'depl_flamb1.csv')): add_pt(nm, depl(f))
add_cell('sig_poids', sipm('sipm_poids.csv')); add_cell('sig_elu', sipm('sipm_vent.csv'))
EG, EW = efge('efge_poids.csv'), efge('efge_vent.csv')
add_cell('EF_poids', EG.reshape(ne, 6), 6); add_cell('EF_elu', EW.reshape(ne, 6), 6)
fa = vtkIntArray(); fa.SetName('famille')
for e in range(1, ne+1): fa.InsertNextValue(fam[e])
g.GetCellData().AddArray(fa)
rad = {0: 0.5, 1: 0.305, 2: 0.203, 3: 0.3, 4: 0.3, 5: 0.5}
add_cell('rayon', [rad[fam[e]] for e in range(1, ne+1)])
w = vtkXMLUnstructuredGridWriter(); w.SetFileName('tour.vtu'); w.SetInputData(g); w.Write()
# contrôle : contrainte recalculée depuis les efforts = SIPM Code_Aster ?
def sec(f):
    import math
    if f in (0, 5): H, t = (1000, 40) if f == 0 else (1000, 100); A = H**2-(H-2*t)**2; W = (H**4-(H-2*t)**4)/12/(H/2); return A, W, 'box'
    if f in (3, 4): H, t = 600, 25; A = H**2-(H-2*t)**2; W = (H**4-(H-2*t)**4)/12/(H/2); return A, W, 'box'
    D, t = (610, 20) if f == 1 else (406, 16); A = math.pi*(D-t)*t; I = math.pi/64*(D**4-(D-2*t)**4); return A, I/(D/2), 'tube'
S = np.array([sec(fam[e]) for e in range(1, ne+1)], dtype=object)
def sig_from(EF):
    out = np.zeros(ne)
    for i in range(ne):
        A, W, k = S[i]
        for j in range(2):
            N, My, Mz = EF[i, j]
            out[i] = max(out[i], abs(N)/A + ((abs(My)+abs(Mz)) if k == 'box' else np.hypot(My, Mz))/W)
    return out
sw = sipm('sipm_vent.csv'); sf = sig_from(EW)
print('écart max contrainte (efforts -> formule) vs SIPM Code_Aster :', float(np.max(np.abs(sf-sw))), 'MPa ; max SIPM', float(sw.max()))
json.dump({'A_W': [[float(a), float(w), k] for a, w, k in S]}, open('sections.json', 'w'))
