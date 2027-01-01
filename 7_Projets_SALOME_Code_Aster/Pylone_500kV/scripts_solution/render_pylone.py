"""Rendu ParaView du pylône (résultats Code_Aster) : barres en tubes colorées par la contrainte, câbles avec flèche et
déversement (statique des câbles, non calculés par éléments finis), sol et ciel construits dans ParaView."""
import re, json, math, os, sys, numpy as np
from paraview.simple import *
from vtkmodules.vtkCommonDataModel import vtkUnstructuredGrid, VTK_LINE, vtkPolyData, vtkCellArray
from vtkmodules.vtkCommonCore import vtkPoints, vtkFloatArray, vtkIntArray
from vtkmodules.vtkIOXML import vtkXMLUnstructuredGridWriter, vtkXMLPolyDataWriter
OUT = sys.argv[1]; MODE = sys.argv[2]
os.makedirs(OUT, exist_ok=True); os.makedirs('etats', exist_ok=True)
geo = json.load(open('pylone_geo.json')); eg = geo['elem_group']
txt = open('pylone_imp.mail').read()
cb = txt[txt.index('COOR_3D'):txt.index('FINSF', txt.index('COOR_3D'))]
co = {int(m.group(1)): np.array(list(map(float, m.group(2, 3, 4)))) for m in re.finditer(r'^N(\d+) (\S+) (\S+) (\S+)$', cb, flags=re.M)}
sb = txt[txt.index('SEG2'):txt.index('FINSF', txt.index('SEG2'))]
el = [(int(m.group(2)), int(m.group(3))) for m in re.finditer(r'^M(\d+) N(\d+) N(\d+)$', sb, flags=re.M)]
def gno(name): m = re.search(r'GROUP_NO\n' + name + r'\n(.*?)\nFINSF', txt, flags=re.S); return [int(x[1:]) for x in m.group(1).split()]
PH = [gno(f'PH{i}')[0] for i in range(1, 7)]; GW = [gno('GW1')[0], gno('GW2')[0]]
FR = json.load(open(os.environ.get('FRAMES', 'frames.json')))['frames']
fam = sorted(set(eg)); famid = [fam.index(g) for g in eg]
RAD = {'MONT_A': .16, 'MONT_B': .16, 'MONT_C': .13, 'DIAG_A': .09, 'DIAG_B': .08, 'DIAG_C': .08, 'HORIZ_A': .07, 'HORIZ_C': .08, 'DIAPH': .05, 'CONS_M': .07, 'CONS_T': .045, 'POINTE': .05, 'REDOND': .045}
def write_tower(fn, U, s):
    g = vtkUnstructuredGrid(); p = vtkPoints()
    for n in range(1, len(co)+1): p.InsertNextPoint(*((co[n] + np.array(U.get(n, [0, 0, 0])))/1000.0))
    g.SetPoints(p)
    for a, b in el: g.InsertNextCell(VTK_LINE, 2, [a-1, b-1])
    ar = vtkFloatArray(); ar.SetName('sigma'); [ar.InsertNextValue(float(min(v, 400.0))) for v in s]; g.GetCellData().AddArray(ar)
    fa = vtkIntArray(); fa.SetName('famille'); [fa.InsertNextValue(i) for i in famid]; g.GetCellData().AddArray(fa)
    w = vtkXMLUnstructuredGridWriter(); w.SetFileName(fn); w.SetInputData(g); w.Write()
# --- câbles (statique des câbles) : chaîne d'isolateurs 5 m, demi-portées de 200 m, flèche 10,6 m, déversement atan(vent/poids)
W_C, W_G = 4*1.621*9.81, 0.60*9.81            # N/m
def wind_c(V, z): return 0.5*1.225*V*V*(max(z, 5)/10)**0.32*0.75*4*0.0286   # N/m faisceau
def wind_g(V, z): return 0.5*1.225*V*V*(max(z, 5)/10)**0.32*0.75*0.0175
def write_cables(fn, U, V):
    pts = vtkPoints(); lines = vtkCellArray(); kind = vtkIntArray(); kind.SetName('type')
    def poly(P, k):
        ids = [pts.InsertNextPoint(*q) for q in P]; lines.InsertNextCell(len(ids), ids); kind.InsertNextValue(k)
    for n in PH + GW:
        A = (co[n] + np.array(U.get(n, [0, 0, 0])))/1000.0; cond = n in PH
        w, wv = (wind_c(V, A[2]), W_C) if cond else (wind_g(V, A[2]), W_G)
        phi = math.atan2(w, wv); e = np.array([math.sin(phi), 0.0, -math.cos(phi)])     # direction de la « pesanteur apparente »
        B = A + 5.0*e if cond else A                                                     # bas de la chaîne d'isolateurs
        if cond: poly([A, B], 1)
        f = (10.6 if cond else 8.0)*math.hypot(w, wv)/wv                                  # flèche sous charge résultante (même tension)
        for sgn in (1, -1):
            P = [B + np.array([0, sgn*y, 0]) + e*f*(1-(1-y/200.0)**2) for y in np.linspace(0, 200, 41)]
            poly(P, 0 if cond else 2)
    pd = vtkPolyData(); pd.SetPoints(pts); pd.SetLines(lines); pd.GetCellData().AddArray(kind)
    w = vtkXMLPolyDataWriter(); w.SetFileName(fn); w.SetInputData(pd); w.Write()
write_tower('etats/t0.vtu', {}, np.zeros(len(el))); write_cables('etats/c0.vtp', {}, 0.0)
tw = XMLUnstructuredGridReader(FileName=['etats/t0.vtu']); cab = XMLPolyDataReader(FileName=['etats/c0.vtp'])
v = GetActiveViewOrCreate('RenderView'); v.ViewSize = [1200, 1000]; v.OrientationAxesVisibility = 0
try: v.UseColorPaletteForBackground = 0
except Exception: pass
v.BackgroundColorMode = 'Gradient'; v.Background2 = [0.22, 0.44, 0.78]; v.Background = [0.82, 0.89, 0.97]
lut = GetColorTransferFunction('sigma'); lut.ApplyPreset('Jet', True); lut.RescaleTransferFunction(0.0, 355.0); lut.AutomaticRescaleRangeMode = 'Never'
reps = []
for i, g in enumerate(fam):
    th = Threshold(Input=tw); th.Scalars = ['CELLS', 'famille']
    try: th.LowerThreshold = i - 0.1; th.UpperThreshold = i + 0.1
    except Exception: th.ThresholdRange = [i - 0.1, i + 0.1]
    tb = Tube(Input=ExtractSurface(Input=th)); tb.Radius = RAD[g]; tb.NumberofSides = 10
    d = Show(tb, v); ColorBy(d, ('CELLS', 'sigma')); d.Specular = 0.3; reps.append(d)
lut.RescaleTransferFunction(0.0, 355.0); lut.AutomaticRescaleRangeMode = 'Never'
cd = Show(Tube(Input=cab, Radius=0.09, NumberofSides=8), v); cd.ColorArrayName = [None, '']; cd.DiffuseColor = [0.18, 0.18, 0.2]
bar = GetScalarBar(lut, v); bar.Title = 'Contrainte dans l acier (MPa)'; bar.ComponentTitle = ''; bar.TitleColor = bar.LabelColor = [0.05, 0.05, 0.1]
bar.TitleFontSize = 18; bar.LabelFontSize = 15; bar.WindowLocation = 'Any Location'; bar.Position = [0.87, 0.1]; bar.ScalarBarLength = 0.45
bar.UseCustomLabels = 1; bar.CustomLabels = [0, 100, 200, 300, 355]; bar.AddRangeLabels = 0; reps[0].SetScalarBarVisibility(v, True)
ground = Plane(Origin=[-800, -800, -0.05], Point1=[800, -800, -0.05], Point2=[-800, 800, -0.05]); gd = Show(ground, v); gd.ColorArrayName = [None, '']; gd.DiffuseColor = [0.55, 0.66, 0.42]; gd.Ambient = 0.3
for x, y in ((9, -9), (9, 9), (-9, 9), (-9, -9)):
    f = Box(XLength=2.2, YLength=2.2, ZLength=0.8, Center=[x, y, 0.3]); fd = Show(f, v); fd.ColorArrayName = [None, '']; fd.DiffuseColor = [0.65, 0.65, 0.62]
t1 = Text(Text=''); d1 = Show(t1, v); d1.FontSize = 22; d1.Color = [1, 1, 1]; d1.Shadow = 1; d1.Bold = 1; d1.WindowLocation = 'Upper Left Corner'
t2 = Text(Text=''); d2 = Show(t2, v); d2.FontSize = 17; d2.Color = [0.05, 0.05, 0.12]; d2.WindowLocation = 'Lower Left Corner'
t3 = Text(Text=''); d3 = Show(t3, v); d3.FontSize = 44; d3.Color = [0.75, 0.05, 0.05]; d3.Bold = 1; d3.WindowLocation = 'Any Location'; d3.Position = [0.03, 0.80]
Render(v)
def cam(pos, foc, ang=32):
    v.CameraPosition = list(pos); v.CameraFocalPoint = list(foc); v.CameraViewUp = [0, 0, 1]; v.CameraViewAngle = ang
k = [0]
def state(f, tag):
    write_tower(f'etats/t{tag}.vtu', {int(n): u for n, u in f['U'].items()}, f['s']); write_cables(f'etats/c{tag}.vtp', {int(n): u for n, u in f['U'].items()}, f['V'])
    tw.FileName = [f'etats/t{tag}.vtu']; tw.FileNameChanged(); cab.FileName = [f'etats/c{tag}.vtp']; cab.FileNameChanged()
def shot(name=None):
    Render(v); SaveScreenshot(f'{OUT}/{name or "f%04d" % k[0]}.png', v, ImageResolution=[1200, 1000]); k[0] += 1
ST = [f for f in FR if f['phase'] == 'statique']; DY = [f for f in FR if f['phase'] == 'dynamique']
SIDE = ((110, -118, 34), (2, 0, 33))
def label(f, note):
    t3.Text = f"{f['V']*3.6:.0f} km/h"; t1.Text = 'Quel vent fait tomber ce pylône 500 kV ?'
    smax = max(f['s']); t2.Text = note + f" - contrainte max {min(smax, 355):.0f}{'+' if smax > 355 else ''} MPa - calcul Code_Aster, déplacements réels (x1)"
if MODE == 'fig':
    state(ST[1], 'a'); label(ST[1], 'Vent faible'); cam(*SIDE); shot('fig_poids')
    f = [x for x in ST if x['V'] >= 40][0]; state(f, 'b'); label(f, 'Vent de projet'); cam(*SIDE); shot('fig_projet')
    state(ST[-1], 'c'); label(ST[-1], 'Dernier équilibre statique'); cam(*SIDE); shot('fig_limite')
    state(DY[-1], 'd'); label(DY[-1], 'Effondrement (fût flambé sous les consoles, au-dessus de 36 m ; le pied tient)'); cam(*SIDE); shot('fig_ruine')
    cam((30, -28, 7), (6, 0, 4), 45); shot('fig_pied_ruine')
if MODE == 'anim':
    for i, f in enumerate(ST[1:]):
        state(f, f's{i}'); label(f, 'Le vent monte (statique)'); a = -0.9 + 0.35*i/len(ST)
        cam((2 + 160*math.cos(a), 160*math.sin(a), 34), (2, 0, 33)); shot()
    for i, f in enumerate(DY):
        state(f, f'd{i}'); label(f, f"Ruine (dynamique) t = {f['inst']-DY[0]['inst']:.2f} s")
        a = -0.55 + 0.25*i/len(DY); cam((2 + 160*math.cos(a), 160*math.sin(a), 34), (3, 0, 32)); shot()
    f = DY[-1]; label(f, 'Montant sous le vent flambé à 2-4 m du sol')
    for i in range(10): cam((6 + 30*math.cos(-0.9+0.04*i), 30*math.sin(-0.9+0.04*i), 7), (6, 0, 4), 45); shot()
if MODE == 'dbg':
    state(ST[18], 'z'); Render(v); print('LUT', lut.RGBPoints[:4], lut.RGBPoints[-4:], 'mode', lut.AutomaticRescaleRangeMode)
    print(reps[0].ColorArrayName, reps[0].LookupTable)
if MODE in ('mesh', 'cl'):
    t3.Text = ''; state({'U': {}, 's': [0]*len(el), 'V': 0.0}, 'm')
    for d in reps: ColorBy(d, ('CELLS', 'famille'))
    fl = GetColorTransferFunction('famille'); fl.InterpretValuesAsCategories = 1
    ann = []; cols = [[.55, .55, .6], [.35, .35, .4], [.2, .2, .25], [.95, .6, .1], [.85, .4, .1], [.7, .25, .1], [.2, .45, .8], [.1, .3, .6], [.55, .75, .95], [.5, .8, .3], [.3, .6, .2], [.8, .2, .6]]
    lab_ = {'CONS_M': 'Membrures de consoles', 'CONS_T': 'Treillis de consoles', 'DIAG_A': 'Diagonales bas', 'DIAG_B': 'Diagonales milieu', 'DIAG_C': 'Diagonales haut',
            'DIAPH': 'Diaphragmes', 'HORIZ_A': 'Ceintures du fût', 'HORIZ_C': 'Ceintures zone consoles', 'MONT_A': 'Montants 0-20 m', 'MONT_B': 'Montants 20-36 m', 'MONT_C': 'Montants 36-66 m', 'POINTE': 'Pointe et câbles de garde', 'REDOND': 'Maintiens des montants (renfort)'}
    import importlib.util; spec = importlib.util.spec_from_file_location('sections', 'sections.py'); secm = importlib.util.module_from_spec(spec); spec.loader.exec_module(secm)
    for i, gname in enumerate(fam): b_, t_ = secm.SEC[gname]; ann += [str(i), f'{lab_[gname]} : L{b_}x{t_}']
    fl.Annotations = ann; fl.IndexedColors = [c for i in range(len(fam)) for c in cols[i]]
    bar.Visibility = 0; reps[0].SetScalarBarVisibility(v, True); fb = GetScalarBar(fl, v); fb.Title = ''; fb.LabelColor = [1, 1, 1]; fb.LabelFontSize = 15
    fb.TextPosition = 'Ticks left/bottom, annotations right/top'; fb.WindowLocation = 'Any Location'; fb.Position = [0.02, 0.42]; fb.ScalarBarLength = 0.5
    cd.Visibility = 0 if MODE == 'mesh' else 1
if MODE == 'mesh':
    nd = Show(tw, v); nd.SetRepresentationType('Points'); nd.PointSize = 4; nd.RenderPointsAsSpheres = 1; nd.ColorArrayName = [None, '']; nd.DiffuseColor = [0.05, 0.05, 0.05]
    t1.Text = 'Modèle Code_Aster : 1 500 poutres multifibres (cornières S355), 1 086 nœuds'; t2.Text = 'Pylône double terne 66 m, base élargie 18 x 18 m ; 96,7 t d acier ; défaut de rectitude L/200 et faux aplomb 1/379'
    cam((75, -80, 36), (0, 0, 33), 38); shot('fig_modele')
    t1.Text = 'Maillage : 4 éléments par barre, section en fibres (flambement et plasticité)'; t2.Text = 'Pied de tour : montants L250 x 35, empattement 18 m'
    cam((22, -24, 9), (4, 0, 5), 45); shot('fig_maillage')
if MODE == 'cl':
    def arrow(pos, vec, L, col):
        a = Arrow(TipLength=0.25, TipRadius=0.1, ShaftRadius=0.035); t = Transform(Input=a); x, y, z = vec
        t.Transform.Scale = [L, L, L]; t.Transform.Rotate = [0, -math.degrees(math.asin(z)), math.degrees(math.atan2(y, x))]; t.Transform.Translate = list(pos)
        d = Show(t, v); d.ColorArrayName = [None, '']; d.DiffuseColor = col
    def lab(text, pos, col=(1, 1, 1)):
        tt = Text(Text=text); d = Show(tt, v); d.WindowLocation = 'Any Location'; d.Position = list(pos); d.FontSize = 18; d.Color = list(col); d.Bold = 1
    for zz in range(4, 66, 6): arrow((-22, -6, zz), (1, 0, 0), 7*(max(zz, 5)/10)**0.32, [0.2, 0.45, 0.95])
    for t_ in geo['tips']:
        x, z = t_['x']/1000, t_['z']/1000; arrow((x - 7 if x < 0 else x - 7, 0, z - 5), (1, 0, 0), 6, [0.1, 0.35, 0.9]); arrow((x, 0, z + 7), (0, 0, -1), 6, [0.1, 0.6, 0.2])
    for x, y in ((9, -9), (9, 9), (-9, 9), (-9, -9)):
        c = Box(XLength=2.6, YLength=2.6, ZLength=2.6, Center=[x, y, 1.3]); dd = Show(c, v); dd.ColorArrayName = [None, '']; dd.DiffuseColor = [0.85, 0.1, 0.1]
    lab('Vent croissant suivant X : tour q(z) + conducteurs', (0.30, 0.92)); lab('Conducteurs : poids 27 kN par phase + vent', (0.55, 0.62))
    lab('Encastrement des 4 pieds', (0.42, 0.05), (0.75, 0, 0)); fb.Visibility = 0
    t1.Text = 'Conditions aux limites et charges'; t2.Text = 'Poids fixe ; vent sur la tour et les câbles piloté jusqu à la ruine (statique, puis dynamique)'
    cam((60, -120, 34), (0, 0, 33), 36); shot('fig_conditions_limites')
if MODE == 'seq':
    seq = json.load(open(os.environ.get('SEQ', 'seq.json')))
    for j, i in enumerate(seq):
        f = FR[i]; state(f, f'q{j}'); t1.Text = ''
        t3.Text = f"{f['V']*3.6:.0f} km/h"; smax = max(f['s'])
        t2.Text = ('statique' if f['phase'] == 'statique' else 'dynamique') + f" - contrainte max {min(smax, 355):.0f}{'+' if smax > 355 else ''} MPa"
        cam((110, -118, 34), (2, 0, 33)); Render(v); SaveScreenshot(f'{OUT}/q{j:04d}.png', v, ImageResolution=[900, 900])
if MODE == 'change':
    t3.Text = ''; state({'U': {}, 's': [0]*len(el), 'V': 0.0}, 'm'); cd.Visibility = 0
    OLD = {'MONT_A': 'L250x25', 'MONT_B': 'L250x25', 'MONT_C': 'L200x20', 'DIAG_A': 'L150x15', 'DIAG_C': 'L130x12', 'HORIZ_A': 'L110x10', 'HORIZ_C': 'L120x12', 'DIAPH': 'L80x8', 'CONS_T': 'L70x7', 'POINTE': 'L80x8'}
    NOMS = {'MONT_A': 'Montants 0-20 m', 'MONT_B': 'Montants 20-36 m', 'MONT_C': 'Montants 36-66 m', 'CONS_T': 'Consoles (treillis)', 'POINTE': 'Pointe', 'DIAG_A': 'Diagonales bas', 'DIAG_C': 'Diagonales haut',
            'HORIZ_A': 'Ceintures du fût', 'HORIZ_C': 'Ceintures zone consoles', 'DIAPH': 'Diaphragmes'}
    import importlib.util; spec = importlib.util.spec_from_file_location('sections', 'sections.py'); secm = importlib.util.module_from_spec(spec); spec.loader.exec_module(secm)
    for d in reps: ColorBy(d, ('CELLS', 'famille'))
    fl = GetColorTransferFunction('famille'); fl.InterpretValuesAsCategories = 1
    palette = [[0.9, 0.1, 0.1], [0.95, 0.5, 0.05], [0.95, 0.85, 0.1], [0.2, 0.75, 0.2], [0.1, 0.6, 0.9], [0.55, 0.3, 0.85], [0.9, 0.3, 0.7], [0.1, 0.9, 0.9], [0.5, 0.25, 0.1], [0.1, 0.3, 0.6]]
    ann, colors, kc = [], [], 0
    for i, gname in enumerate(fam):
        if gname in OLD:
            b_, t_ = secm.SEC[gname]; ann += [str(i), f'{NOMS[gname]} : {OLD[gname]} -> L{b_}x{t_}']; colors += palette[kc]; kc += 1
        else:
            ann += [str(i), 'inchangé']; colors += [0.72, 0.72, 0.74]
    fl.Annotations = ann; fl.IndexedColors = colors
    bar.Visibility = 0; reps[0].SetScalarBarVisibility(v, True); fb = GetScalarBar(fl, v); fb.Title = ''; fb.LabelColor = [1, 1, 1]; fb.LabelFontSize = 17; fb.LabelBold = 1
    fb.TextPosition = 'Ticks left/bottom, annotations right/top'; fb.WindowLocation = 'Any Location'; fb.Position = [0.02, 0.45]; fb.ScalarBarLength = 0.45
    t1.Text = 'Solution : pied élargi de 12 m à 18 m, aucune barre ajoutée ; sections modifiées en couleur'; t2.Text = 'Mêmes charges, mêmes câbles, mêmes défauts ; 96,7 t d acier au lieu de 62,5 t'
    cam((75, -80, 30), (0, 0, 27), 40); shot('fig_ce_qui_change')
    t1.Text = 'Pied élargi : empattement 18 m au lieu de 12 m, montants L250 x 35'; t2.Text = 'Bras de levier des montants +50 % : effort de compression au vent réduit d un tiers'
    cam((24, -26, 10), (4, 0, 6), 45); shot('fig_ce_qui_change_pied')
