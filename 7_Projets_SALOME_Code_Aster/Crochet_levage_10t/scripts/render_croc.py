"""Rendus ParaView du crochet : cartes de von Mises (MPa) sur la déformée, côte à côte (gauche / droite)."""
import sys, json
from paraview.simple import *
cfg = json.loads(sys.argv[1])       # {"cases":[["vtu/rond_force",20,"titre"],...], "out":..., "warp":1, "field":"VMIS", "range":[0,600], "view":"face"}
v = CreateRenderView(); v.ViewSize = cfg.get('size', [1600, 1000]); v.OrientationAxesVisibility = 0
v.UseColorPaletteForBackground = 0; v.BackgroundColorMode = 'Gradient'
v.Background = [0.93, 0.95, 0.98]; v.Background2 = [0.55, 0.66, 0.80]
lut = GetColorTransferFunction(cfg.get('field', 'VMIS')); lut.ApplyPreset('Jet', True)
lut.RescaleTransferFunction(*cfg.get('range', [0, 600])); lut.AutomaticRescaleRangeMode = 'Never'
dx = cfg.get('dx', 330)
for i, case in enumerate(cfg['cases']):
    pref, step, title = case[:3]; pin = case[3] if len(case) > 3 else True
    r = XMLUnstructuredGridReader(FileName=[f'{pref}_{step:03d}.vtu'])
    w = WarpByVector(Input=r); w.Vectors = ['POINTS', 'U']; w.ScaleFactor = cfg.get('warp', 1.0)
    hk = Threshold(Input=w); hk.Scalars = ['CELLS', 'AXE']; hk.LowerThreshold = -1; hk.UpperThreshold = 0.5
    t = Transform(Input=hk); t.Transform.Translate = [i * dx, 0, 0]
    d = Show(t, v); ColorBy(d, ('POINTS', cfg.get('field', 'VMIS'))); d.LookupTable = lut
    d.Specular = 0.3
    if not pin: ax = None
    if pin:
     ax = Threshold(Input=w); ax.Scalars = ['CELLS', 'AXE']; ax.LowerThreshold = 0.5; ax.UpperThreshold = 2
     ta = Transform(Input=ax); ta.Transform.Translate = [i * dx, 0, 0]
     da = Show(ta, v); da.ColorArrayName = ['POINTS', '']; da.DiffuseColor = [0.45, 0.47, 0.5]; da.Specular = 0.6
    tx = Text(Text=title); td = Show(tx, v); td.WindowLocation = 'Any Location'
    td.Justification = 'Center'; td.Position = cfg.get('tpos', [[0.37, 0.9], [0.63, 0.9]])[i]; td.FontSize = 26; td.Color = [0.05, 0.1, 0.2]; td.Bold = 1
lut.RescaleTransferFunction(*cfg.get('range', [0, 600]))
bar = GetScalarBar(lut, v); bar.Title = cfg.get('bartitle', 'von Mises (MPa)'); bar.ComponentTitle = ''
bar.Visibility = 1; bar.TitleColor = bar.LabelColor = [0.05, 0.1, 0.2]; bar.TitleFontSize = 20; bar.LabelFontSize = 18
bar.WindowLocation = 'Any Location'; bar.Position = [0.9, 0.2]; bar.ScalarBarLength = 0.55; bar.RangeLabelFormat = cfg.get('fmt', '%-#.0f')
n = len(cfg['cases']); cx = (n - 1) * dx / 2
view = cfg.get('view', 'face')
v.CameraFocalPoint = [cx, 110, 0]; v.CameraViewUp = [0, 1, 0]
v.CameraPosition = [cx, 110, 1400] if view == 'face' else [cx + 420, -160, 1150]
v.CameraViewAngle = 30 if n == 2 else 22
if 'campos' in cfg: v.CameraPosition = cfg['campos']; v.CameraFocalPoint = cfg['camfoc']; v.CameraViewAngle = cfg.get('ang', 30)
Render(v); SaveScreenshot(cfg['out'], v)
