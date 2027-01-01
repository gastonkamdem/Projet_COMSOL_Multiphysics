"""Rendu ParaView de la tour (résultats Code_Aster du PC). Tout l'affichage est fait dans ParaView :
tour en tubes colorés par la contrainte, sol, dalle de béton, ciel (dégradé d'arrière-plan)."""
import sys, json, math, numpy as np
from paraview.simple import *
from paraview import servermanager as sm
from vtkmodules.numpy_interface import dataset_adapter as dsa
OUT = sys.argv[1] if len(sys.argv) > 1 else 'frames'
MODE = sys.argv[2] if len(sys.argv) > 2 else 'test'
import os; os.makedirs(OUT, exist_ok=True)
src = XMLUnstructuredGridReader(FileName=['tour.vtu'])
sec = json.load(open('sections.json'))['A_W']
A = np.array([s[0] for s in sec]); W = np.array([s[1] for s in sec]); box = np.array([s[2] == 'box' for s in sec])
# ---- filtre programmable : combinaison (1-a) x poids + a x ELU des déplacements et des efforts Code_Aster
pf = ProgrammableFilter(Input=src)
pf.Script = f"""
import numpy as np, json
a = float(self.GetInputDataObject(0,0).GetFieldData().GetArray('alpha').GetValue(0)) if self.GetInputDataObject(0,0).GetFieldData().GetArray('alpha') else 0.0
"""
# plus simple : calcul côté client puis injection (données petites)
data = sm.Fetch(src); d = dsa.WrapDataObject(data)
UG, UE = np.array(d.PointData['U_poids']), np.array(d.PointData['U_elu'])
EG, EE = np.array(d.CellData['EF_poids']).reshape(-1, 2, 3), np.array(d.CellData['EF_elu']).reshape(-1, 2, 3)
def sig(EF):
    N = np.abs(EF[:, :, 0]); My = np.abs(EF[:, :, 1]); Mz = np.abs(EF[:, :, 2])
    Mb = np.where(box[:, None], My+Mz, np.hypot(My, Mz))
    return (N/A[:, None] + Mb/W[:, None]).max(axis=1)
from vtkmodules.vtkCommonCore import vtkFloatArray
from vtkmodules.vtkCommonDataModel import vtkUnstructuredGrid
from vtkmodules.vtkIOXML import vtkXMLUnstructuredGridWriter
P0 = np.array(d.Points)
os.makedirs('etats', exist_ok=True)
def write_state(fn, a, scale, U_extra=None):
    """Etat affiché : efforts et déplacements (1-a) x poids + a x ELU (combinaison linéaire des deux calculs Code_Aster)."""
    g = vtkUnstructuredGrid(); g.DeepCopy(data)
    U = (1-a)*UG + a*UE if U_extra is None else U_extra
    s = sig((1-a)*EG + a*EE)
    pts = g.GetPoints()
    for i in range(g.GetNumberOfPoints()): pts.SetPoint(i, *(P0[i] + scale*U[i]))
    arr = vtkFloatArray(); arr.SetName('sigma')
    for vv in s: arr.InsertNextValue(float(vv))
    g.GetCellData().AddArray(arr)
    w = vtkXMLUnstructuredGridWriter(); w.SetFileName(fn); w.SetInputData(g); w.Write()
    return float(s.max())
STATES = []   # (fichier, titre, sous-titre)
write_state('etats/e000.vtu', 0.0, 1.0)
tp = XMLUnstructuredGridReader(FileName=['etats/e000.vtu'])
def set_state(a, scale, U_extra=None):
    fn = f'etats/e{len(STATES)+1:03d}.vtu'; m = write_state(fn, a, scale, U_extra); STATES.append(fn)
    tp.FileName = [fn]; tp.FileNameChanged(); tp.UpdatePipeline(); return m
v = GetActiveViewOrCreate('RenderView'); v.ViewSize = [1200, 1000]
v.OrientationAxesVisibility = 0
try:
    v.UseColorPaletteForBackground = 0
except Exception: pass
v.BackgroundColorMode = 'Gradient'; v.Background2 = [0.20, 0.42, 0.78]; v.Background = [0.80, 0.88, 0.97]   # ciel : haut bleu, horizon clair
# une famille de barres = un tube de rayon constant (pas de moyenne de rayon aux nœuds)
rad = {0: 0.5, 1: 0.305, 2: 0.203, 3: 0.3, 4: 0.3, 5: 0.5}
tubes = []
for f_, r_ in rad.items():
    th = Threshold(Input=tp); th.Scalars = ['CELLS', 'famille']
    try: th.LowerThreshold = f_ - 0.1; th.UpperThreshold = f_ + 0.1
    except Exception: th.ThresholdRange = [f_ - 0.1, f_ + 0.1]
    su = ExtractSurface(Input=th); tb = Tube(Input=su); tb.Radius = r_; tb.NumberofSides = 14; tb.Capping = 1
    dd = Show(tb, v); ColorBy(dd, ('CELLS', 'sigma')); dd.Specular = 0.35; dd.SpecularPower = 40; tubes.append(dd)
td = tubes[0]
lut = GetColorTransferFunction('sigma'); lut.ApplyPreset('Jet', True); lut.RescaleTransferFunction(0.0, 355.0); lut.AutomaticRescaleRangeMode = 'Never'
bar = GetScalarBar(lut, v); bar.Title = 'Contrainte normale max (MPa)'; bar.ComponentTitle = ''; bar.Visibility = 1
bar.TitleColor = bar.LabelColor = [0.05, 0.05, 0.1]; bar.TitleFontSize = 18; bar.LabelFontSize = 16; bar.WindowLocation = 'Any Location'; bar.Position = [0.86, 0.12]; bar.ScalarBarLength = 0.5
bar.RangeLabelFormat = '%-#.0f'; bar.CustomLabels = [0, 100, 200, 300, 355]; bar.UseCustomLabels = 1; bar.AddRangeLabels = 0
# sol (sable/terre), dalle de béton sous la tour, zone d'eau (golfe) : objets construits dans ParaView
ground = Plane(Origin=[-1500, -1500, -0.05], Point1=[1500, -1500, -0.05], Point2=[-1500, 400, -0.05]); gd = Show(ground, v); gd.DiffuseColor = gd.AmbientColor = [0.86, 0.80, 0.66]; gd.Ambient = 0.3
gd.ColorArrayName = [None, '']
pad = Box(XLength=40, YLength=40, ZLength=1.2, Center=[14, 0, 0.6]); pdp = Show(pad, v); pdp.ColorArrayName = [None, '']; pdp.DiffuseColor = [0.72, 0.72, 0.70]
for xx, yy in ((8.5, -5.5), (19.5, -5.5), (19.5, 5.5), (8.5, 5.5)):
    f = Box(XLength=3, YLength=3, ZLength=1.5, Center=[xx, yy, 1.2]); fd = Show(f, v); fd.ColorArrayName = [None, '']; fd.DiffuseColor = [0.6, 0.6, 0.58]
sea = Plane(Origin=[-1500, 400, -0.02], Point1=[1500, 400, -0.02], Point2=[-1500, 3000, -0.02]); sd = Show(sea, v); sd.ColorArrayName = [None, '']; sd.DiffuseColor = [0.36, 0.62, 0.80]; sd.Ambient = 0.45; sd.Specular = 0.3
arw = Arrow(TipLength=0.3, TipRadius=0.12, ShaftRadius=0.045)
arwT = Transform(Input=arw); arwT.Transform.Scale = [30, 30, 30]; arwT.Transform.Rotate = [0, 0, 90]; arwT.Transform.Translate = [14, -75, 95]
ad = Show(arwT, v); ad.ColorArrayName = [None, '']; ad.DiffuseColor = [0.95, 0.95, 0.98]; ad.Visibility = 0
lbl = Text(Text='vent'); ld = Show(lbl, v); ld.Visibility = 0
txt = Text(Text=''); tx = Show(txt, v); tx.FontSize = 22; tx.Color = [1, 1, 1]; tx.Shadow = 1; tx.WindowLocation = 'Upper Left Corner'; tx.Bold = 1
txt2 = Text(Text=''); tx2 = Show(txt2, v); tx2.FontSize = 17; tx2.Color = [0.05, 0.05, 0.12]; tx2.WindowLocation = 'Lower Left Corner'
cam = v.GetActiveCamera()
Render(v)
def shot(name, pos, foc, ang=30):
    v.CameraPosition = list(pos); v.CameraFocalPoint = list(foc); v.CameraViewUp = [0, 0, 1]; v.CameraViewAngle = ang
    v.CenterOfRotation = list(foc); Render(v); v.ResetCameraClippingRange() if hasattr(v, 'ResetCameraClippingRange') else None; Render(v); SaveScreenshot(f'{OUT}/{name}.png', v, ImageResolution=[1200, 1000])
def title(t, t2='', vent=False): txt.Text = t; txt2.Text = t2; ad.Visibility = 1 if vent else 0

# ---------------- figures fixes et animation ----------------
def orbit(ang, dist=330, zc=62, zf=66):
    return (14+dist*math.cos(ang), dist*math.sin(ang), zc), (14, 0, zf)
k = [0]
def frame(pos, foc, ang=30):
    shot(f'f{k[0]:04d}', pos, foc, ang); k[0] += 1
if MODE in ('anim', 'fig'):
    mG = set_state(0.0, 50.0)
if MODE == 'fig':
    title('Tour seule avant la pose du lanceur : poids propre + bras', f'Calcul Code_Aster - déformée x50 - contrainte max {mG:.0f} MPa (Re = 355 MPa)')
    shot('fig_poids', *orbit(-0.75))
    mE = set_state(1.0, 10.0); title('Ouragan de calcul : 1,2 x poids + vent 75 m/s suivant +Y (flèche)', f'Calcul Code_Aster - déformée x10 - contrainte max {mE:.0f} MPa (Re = 355 MPa)', True)
    shot('fig_ouragan', *orbit(-0.75))
    title('Pied de tour sous l ouragan', 'Montants sous le vent : 277 MPa ; diagonales : 182 MPa (déformée x10)'); shot('fig_pied', (52, -46, 14), (14, 0, 9), 40)
    title('Attache des bras de levage sous l ouragan', 'Bras : 281 MPa, taux de travail 0,79 (déformée x10)'); shot('fig_bras', (-38, -70, 150), (6, 2, 128), 35)
if MODE == 'anim':
    N1 = 48
    for i in range(N1):
        title('Tour seule avant la pose du lanceur : poids propre + bras (1 477 t)', f'Calcul Code_Aster - déformée x50 - contrainte max {mG:.0f} MPa, limite d élasticité 355 MPa')
        frame(*orbit(-0.75 + 2*math.pi*i/N1))
    N2 = 30
    for i in range(N2+1):
        a = i/N2; m = set_state(a, 10.0)
        title('Montée du vent d ouragan jusqu au cas de calcul (vent 75 m/s suivant +Y)', f'Charge = poids + {100*a:.0f} % du supplément ELU (1,2 x poids + vent) - déformée x10 - contrainte max {m:.0f} MPa', a > 0)
        frame((14+330*math.cos(-0.35), 330*math.sin(-0.35), 60), (14, 8, 66))
    title('Pied de tour sous l ouragan : zone la plus chargée', 'Montants sous le vent 277 MPa, diagonales 182 MPa - taux de travail max 0,81 (déformée x10)')
    for i in range(14): frame((14+55*math.cos(-0.9+0.03*i), 55*math.sin(-0.9+0.03*i), 14), (14, 0, 9), 40)
    title('Attache des bras de levage sous l ouragan', 'Bras 281 MPa, taux de travail 0,79 (déformée x10)')
    for i in range(14): frame((6+75*math.cos(-1.9+0.03*i), 75*math.sin(-1.9+0.03*i), 150), (6, 2, 128), 35)
    title('Vue de dessus', 'Sommet et bras : déplacement latéral sous l ouragan (déformée x10)')
    for i in range(10): frame((14+40*math.cos(-1.2+0.03*i), 40*math.sin(-1.2+0.03*i), 420), (14, 4, 100), 30)
    title('Vue de dessous, depuis le pied de la tour', 'Treillis des quatre faces (déformée x10)')
    for i in range(10): frame((14+24*math.cos(-0.8+0.05*i), 24*math.sin(-0.8+0.05*i), 3), (14, 2, 80), 60)
if MODE in ('mesh', 'cl'):
    set_state(0.0, 0.0)
    [ColorBy(dd, ('CELLS', 'famille')) for dd in tubes]; fl = GetColorTransferFunction('famille'); fl.InterpretValuesAsCategories = 1
    fl.Annotations = ['0', 'Montants : caisson 1000 x 40', '1', 'Traverses : tube 610 x 20', '2', 'Diagonales : tube 406 x 16',
                      '3', 'Bras de levage : caisson 600 x 25', '4', 'Bras QD : caisson 600 x 25', '5', 'Chariots : caisson 1000 x 100']
    fl.IndexedColors = [0.55, 0.57, 0.62, 0.20, 0.45, 0.80, 0.95, 0.60, 0.10, 0.85, 0.20, 0.20, 0.55, 0.25, 0.75, 0.30, 0.30, 0.30]
    bar.Visibility = 0; td.SetScalarBarVisibility(v, True); [dd.SetScalarBarVisibility(v, False) for dd in tubes[1:]]; td.SetScalarBarVisibility(v, True); fb = GetScalarBar(fl, v); fb.TextPosition = 'Ticks left/bottom, annotations right/top'; fb.Title = ''; fb.LabelColor = [0.05, 0.05, 0.1]; fb.LabelFontSize = 17
    fb.WindowLocation = 'Any Location'; fb.Position = [0.03, 0.55]; fb.ScalarBarLength = 0.35
if MODE == 'mesh':
    # maillage : nœuds du modèle Code_Aster affichés en points
    pts = Show(tp, v); pts.SetRepresentationType('Points'); pts.PointSize = 3; pts.RenderPointsAsSpheres = 1; pts.ColorArrayName = [None, '']; pts.DiffuseColor = [0.1, 0.1, 0.1]
    title('Modèle Code_Aster : 1 697 poutres (Timoshenko), 1 460 nœuds', 'Tour 138,5 m, section 11 x 11 m, 14 étages ; acier S355')
    shot('fig_modele', *orbit(-0.75)); 
    title('Maillage : 4 éléments par étage de montant, 8 par diagonale et par traverse', 'Les deux diagonales de chaque croix partagent leur nœud central')
    shot('fig_maillage_zoom', (40, -40, 20), (14, 0, 10), 40)
if MODE == 'cl':
    objs = []
    def arrow(pos, vec, L, col):
        a = Arrow(TipLength=0.25, TipRadius=0.1, ShaftRadius=0.035); t = Transform(Input=a)
        import math as m
        x, y, z = vec; yaw = m.degrees(m.atan2(y, x)); pitch = -m.degrees(m.asin(z))
        t.Transform.Scale = [L, L, L]; t.Transform.Rotate = [0, pitch, yaw]; t.Transform.Translate = list(pos)
        dd = Show(t, v); dd.ColorArrayName = [None, '']; dd.DiffuseColor = col
    def lab(text, pos, s=3.0, col=(0.05, 0.05, 0.1)):
        tt = Text(Text=text); dd = Show(tt, v); dd.WindowLocation = 'Any Location'; dd.Position = list(pos); dd.FontSize = 19; dd.Color = list(col); dd.Bold = 1
    qz = lambda z: 0.613*2.01*(max(z, 4.6)/213.36)**(2/11.5)*0.85*75.1**2
    for zz in range(5, 140, 10): arrow((14, -30 - 0.0042*qz(zz), zz), (0, 1, 0), 0.0042*qz(zz), [0.2, 0.45, 0.95])
    fb.Visibility = 0; lab('Vent ASCE 7 : 75 m/s, profil q(z)', (0.22, 0.90), 3, (1, 1, 1))
    for xx, yy in ((8.5, -5.5), (19.5, -5.5), (19.5, 5.5), (8.5, 5.5)):
        c = Box(XLength=3.2, YLength=3.2, ZLength=3.2, Center=[xx, yy, 1.6]); cd = Show(c, v); cd.ColorArrayName = [None, '']; cd.DiffuseColor = [0.85, 0.1, 0.1]
    lab('Encastrement des 4 pieds', (0.50, 0.06), 3, (0.75, 0.0, 0.0))
    arrow((-6, -5.2, 150), (0, 0, -1), 16, [0.1, 0.6, 0.2]); arrow((-6, 5.2, 150), (0, 0, -1), 16, [0.1, 0.6, 0.2])
    lab('Bras de levage + chariots : 293 t', (0.50, 0.92), 3, (1, 1, 1))
    arrow((4.6, -3.0, 108), (0, 0, -1), 14, [0.1, 0.6, 0.2]); lab('Bras QD : 60 t', (0.45, 0.66), 3, (1, 1, 1))
    lab('Poids propre : pesanteur g', (0.66, 0.40), 3, (0.05, 0.05, 0.15))
    title('Conditions aux limites et charges (Code_Aster)', 'Cas 1 : poids + bras (tour seule) ; cas 2 : 1,2 x poids + vent d ouragan')
    shot('fig_conditions_limites', (14+290*math.cos(-0.35), 290*math.sin(-0.35), 75), (8, -12, 72), 34)
