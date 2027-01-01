"""Figures ParaView : géométrie 3D (problème / solution, barre Ø80), conditions aux limites, maillage."""
import sys, numpy as np, vtk
from paraview.simple import *
from vtk.util.numpy_support import numpy_to_vtk, numpy_to_vtkIdTypeArray
def poly(P, T, mirror=False):
    if mirror: P = P * [1, 1, -1]; T = T[:, [0, 2, 1]]
    pd = vtk.vtkPolyData(); pts = vtk.vtkPoints(); pts.SetData(numpy_to_vtk(np.ascontiguousarray(P, float), deep=1)); pd.SetPoints(pts)
    ca = vtk.vtkCellArray(); ca.SetCells(len(T), numpy_to_vtkIdTypeArray(np.hstack([np.full((len(T), 1), 3), T]).astype(np.int64).ravel(), deep=1))
    pd.SetPolys(ca); src = TrivialProducer(); src.GetClientSideObject().SetOutput(pd); return src
def view(size=(1600, 1000)):
    v = CreateRenderView(); v.ViewSize = list(size); v.OrientationAxesVisibility = 0
    v.UseColorPaletteForBackground = 0; v.BackgroundColorMode = 'Gradient'; v.Background = [0.93, 0.95, 0.98]; v.Background2 = [0.55, 0.66, 0.80]
    return v
def label(v, txt, pos, size=24, color=(0.05, 0.1, 0.2)):
    t = Text(Text=txt); d = Show(t, v); d.WindowLocation = 'Any Location'; d.Position = list(pos); d.FontSize = size; d.Color = list(color); d.Bold = 1
def show(v, src, color, dx=0, op=1.0, edges=False, spec=0.4):
    t = Transform(Input=src); t.Transform.Translate = [dx, 0, 0]; d = Show(t, v); d.ColorArrayName = ['POINTS', '']
    d.DiffuseColor = list(color); d.Opacity = op; d.Specular = spec
    if edges: d.SetRepresentationType('Surface With Edges'); d.EdgeColor = [0.15, 0.15, 0.2]
    return d
G = {k: np.load(f'groups_{k}.npz') for k in ('rond', 'trapeze')}
STEEL, BAR = [0.62, 0.64, 0.68], [0.85, 0.55, 0.15]
# 1. géométrie 3D complète : problème à gauche, solution à droite
v = view()
for i, k in enumerate(('rond', 'trapeze')):
    g = G[k]
    for m in (False, True):
        show(v, poly(g['xyz'], g['PEAU_CROCHET'], m), STEEL, i * 360); show(v, poly(g['xyz'], g['PEAU_AXE'], m), BAR, i * 360)
label(v, 'PROBLEME : section ronde Ø70', [0.13, 0.9]); label(v, 'SOLUTION : section trapezoidale 64/32 x 80', [0.55, 0.9])
label(v, 'barre de charge Ø80 (jeu 16 mm a l\'ouverture)', [0.33, 0.06], 20, (0.55, 0.3, 0.0))
v.CameraFocalPoint = [180, 110, 0]; v.CameraPosition = [180 + 500, 110 - 250, 1250]; v.CameraViewUp = [0, 1, 0]; v.CameraViewAngle = 30
Render(v); SaveScreenshot('figs/croc_geometrie.png', v)
# 2. conditions aux limites (demi-modèle section ronde)
v = view(); g = G['rond']
show(v, poly(g['xyz'], g['PEAU_CROCHET']), STEEL, op=0.35)
show(v, poly(g['xyz'], g['SYM']), [0.2, 0.75, 0.3]); show(v, poly(g['xyz'], g['OEIL']), [0.1, 0.3, 0.95])
show(v, poly(g['xyz'], g['PEAU_AXE']), BAR, op=0.9); show(v, poly(g['xyz'], g['AXE_BOUT']), [0.9, 0.1, 0.1])
ar = Arrow(TipLength=0.3, TipRadius=0.12, ShaftRadius=0.04); ta = Transform(Input=ar)
ta.Transform.Translate = [0, 90, 72]; ta.Transform.Rotate = [0, 0, -90]; ta.Transform.Scale = [90, 90, 90]
da = Show(ta, v); da.ColorArrayName = ['POINTS', '']; da.DiffuseColor = [0.9, 0.1, 0.1]
label(v, 'Encastrement : demi-trou haut de l\'oeil', [0.55, 0.85], 22, (0.1, 0.3, 0.95))
label(v, 'Symetrie : plan median (z = 0)', [0.55, 0.79], 22, (0.15, 0.6, 0.25))
label(v, 'Barre Ø80 : descente imposee sur sa face d\'extremite', [0.55, 0.73], 22, (0.85, 0.1, 0.1))
label(v, 'Contact barre / bec (sans frottement)', [0.55, 0.67], 22, (0.6, 0.35, 0.0))
v.CameraFocalPoint = [0, 120, 30]; v.CameraPosition = [-650, 250, 900]; v.CameraViewUp = [0, 1, 0]; v.CameraViewAngle = 30
Render(v); SaveScreenshot('figs/croc_conditions_limites.png', v)
# 3. maillage (zone du bec), problème / solution
v = view()
for i, k in enumerate(('rond', 'trapeze')):
    g = G[k]; show(v, poly(g['xyz'], g['PEAU_CROCHET']), [0.8, 0.82, 0.86], i * 300, edges=True, spec=0.1)
    show(v, poly(g['xyz'], g['PEAU_AXE']), BAR, i * 300, edges=True, spec=0.1)
label(v, 'Tetraedres quadratiques (TETRA10), 5 mm au bec, 12 mm ailleurs', [0.2, 0.92], 22)
v.CameraFocalPoint = [150, 0, 0]; v.CameraPosition = [150 + 350, -150, 650]; v.CameraViewUp = [0, 1, 0]; v.CameraViewAngle = 30
Render(v); SaveScreenshot('figs/croc_maillage.png', v)
