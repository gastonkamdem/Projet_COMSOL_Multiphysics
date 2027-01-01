"""Animation ParaView (résultats Code_Aster) : montée en charge jusqu'à l'épreuve 196 kN, barre Ø80 en contact.
Problème (section ronde) à gauche, solution (trapèze) à droite ; von Mises sur la déformée amplifiée x20 ; caméra en orbite
puis vues de dessous et de la zone critique."""
import sys, json, math
from paraview.simple import *
cfg = json.loads(sys.argv[1]); OUT = cfg['out']; WARP = 20.0; DX = 360
v = CreateRenderView(); v.ViewSize = [1600, 900]; v.OrientationAxesVisibility = 0
v.UseColorPaletteForBackground = 0; v.BackgroundColorMode = 'Gradient'; v.Background = [0.93, 0.95, 0.98]; v.Background2 = [0.50, 0.62, 0.78]
lut = GetColorTransferFunction('VMIS'); lut.ApplyPreset('Jet', True); lut.AutomaticRescaleRangeMode = 'Never'
readers = []
for i, pref in enumerate(cfg['prefs']):
    r = XMLUnstructuredGridReader(FileName=[f'{pref}_000.vtu']); readers.append(r)
    w = WarpByVector(Input=r); w.Vectors = ['POINTS', 'U']; w.ScaleFactor = WARP
    hk = Threshold(Input=w); hk.Scalars = ['CELLS', 'AXE']; hk.LowerThreshold = -1; hk.UpperThreshold = 0.5
    t = Transform(Input=hk); t.Transform.Translate = [i * DX, 0, 0]; d = Show(t, v); ColorBy(d, ('POINTS', 'VMIS')); d.LookupTable = lut; d.Specular = 0.3
    ax = Threshold(Input=w); ax.Scalars = ['CELLS', 'AXE']; ax.LowerThreshold = 0.5; ax.UpperThreshold = 2
    ta = Transform(Input=ax); ta.Transform.Translate = [i * DX, 0, 0]; da = Show(ta, v); da.ColorArrayName = ['POINTS', '']; da.DiffuseColor = [0.42, 0.44, 0.48]; da.Opacity = 0.55
lut.RescaleTransferFunction(0.0, 600.0)
bar = GetScalarBar(lut, v); bar.Title = 'von Mises (MPa)'; bar.ComponentTitle = ''; bar.Visibility = 1; bar.TitleColor = bar.LabelColor = [0.05, 0.1, 0.2]
bar.WindowLocation = 'Any Location'; bar.Position = [0.92, 0.15]; bar.ScalarBarLength = 0.6; bar.RangeLabelFormat = '%-#.0f'; bar.TitleFontSize = 18; bar.LabelFontSize = 16
def txt(s, pos, size=24, col=(0.05, 0.1, 0.2), bold=1):
    t = Text(Text=s); d = Show(t, v); d.WindowLocation = 'Any Location'; d.Position = list(pos); d.FontSize = size; d.Color = list(col); d.Bold = bold; return t
txt('PROBLEME : section ronde Ø70', [0.14, 0.92], col=(0.75, 0.1, 0.1)); txt('SOLUTION : trapeze 64/32 x 80 (meme masse)', [0.52, 0.92], col=(0.1, 0.5, 0.2))
tF = txt('', [0.02, 0.06], 22); txt('Calcul Code_Aster : barre Ø80 en contact, acier Re = 550 MPa ; deformee amplifiee x20', [0.02, 0.02], 16, bold=0)
steps = cfg['steps']; F = cfg['F']; k = [0]
def shot():
    Render(v); SaveScreenshot(f'{OUT}/a{k[0]:04d}.png', v); k[0] += 1
def setstep(j):
    for r, pref in zip(readers, cfg['prefs']): r.FileName = [f'{pref}_{steps[j][cfg["prefs"].index(pref)]:03d}.vtu']; r.FileNameChanged()
    tF.Text = f'Effort : probleme {F[j][0]:.0f} kN, solution {F[j][1]:.0f} kN  (epreuve 196 kN = 2 x CMU)'
def cam(az, el, dist, foc=(DX / 2, 90, 0), ang=30):
    a, e = math.radians(az), math.radians(el)
    v.CameraFocalPoint = list(foc); v.CameraViewUp = [0, 1, 0]; v.CameraViewAngle = ang
    v.CameraPosition = [foc[0] + dist * math.cos(e) * math.sin(a), foc[1] + dist * math.sin(e), foc[2] + dist * math.cos(e) * math.cos(a)]
n = len(steps)
for j in range(n):                               # montée en charge, orbite lente de face vers 3/4
    setstep(j)
    for s in range(4): cam(-10 + 35 * (4 * j + s) / (4 * n), 5, 1250); shot()
for s in range(24): cam(25 + 155 * s / 23, 5 - 10 * s / 23, 1250); shot()       # tour par l'arrière (vue de côté)
for s in range(20): cam(180 + 180 * s / 19, -5 - 40 * s / 19, 1250); shot()     # retour par le dessous
for s in range(24): cam(20, -45 + 40 * s / 23, 1250 - 420 * s / 23, foc=(DX / 2, -20, 0)); shot()   # zoom sur les becs
for s in range(20): shot()
