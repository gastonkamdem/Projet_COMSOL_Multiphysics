"""Vérification à la main du pylône 500 kV (hypothèses de pylone_lin.comm / pylone_ruine.comm). Unités : N, m."""
import json, math
from sections import SEC, props
geo = json.load(open('pylone_geo.json'))
rho, g = 7850.0, 9.81
m = sum(props(*SEC[gr])['A']*1e-6*L*1e-3*rho for gr, L in geo['members'])
print(f"Masse d'acier : sum rho A L = {m/1e3:.1f} t (Code_Aster 96,7 t)")
Wc = 4*1.621*g*400 + 2000; Wg = 0.60*g*400
Nv = m*g + 6*Wc + 2*Wg
print(f"Charge verticale : m g + 6 phases + 2 câbles de garde = {Nv/1e3:.0f} kN (réaction Code_Aster 1118 kN)")
# vent à 10 m/s
q = lambda V, z: 0.5*1.225*V*V*(max(z, 5)/10)**0.32
Fc = [0.75*q(10, t['z']/1000)*4*0.0286*400 for t in geo['tips']]; Fg = [0.75*q(10, p[2]/1000)*0.0175*400 for p in geo['gw']]
Mc = sum(F*t['z']/1000 for F, t in zip(Fc, geo['tips'])) + sum(F*p[2]/1000 for F, p in zip(Fg, geo['gw']))
print(f"Vent sur les câbles à 10 m/s : {(sum(Fc)+sum(Fg))/1e3:.1f} kN, moment au pied {Mc/1e3:.0f} kN.m")
M10 = 2434e3                  # moment de renversement total à 10 m/s (Code_Aster, réaction au pied)
b = 18.0                      # écartement des pieds (m) : pied élargi
# effort dans le montant sous le vent : deux montants reprennent M/b, plus le quart du poids
def N_leg(V): return (V/10)**2*M10/(2*b) + Nv/4
A = props(*SEC['MONT_A'])['A']*1e-6; iv = props(*SEC['MONT_A'])['iv']*1e-3; Npl = A*355e6
def V_for(N): return 10*math.sqrt((N - Nv/4)*2*b/M10)
eps = math.sqrt(235/355)
for k, txt in ((1.0, 'barre articulée (vérification réglementaire)'), (0.5, 'montant continu encastré aux noeuds')):
    lam = k*4.11/iv/(93.9*eps); phi = 0.5*(1+0.34*(lam-0.2)+lam*lam); chi = 1/(phi+math.sqrt(phi*phi-lam*lam))
    print(f"Flambement du montant du pied (panneau 4,11 m, k = {k}) - {txt} : chi = {chi:.2f}, N = {chi*Npl/1e6:.2f} MN -> V = {V_for(chi*Npl):.1f} m/s")
print(f"Écrasement plastique du montant (N = A fy = {Npl/1e6:.2f} MN) : V = {V_for(Npl):.1f} m/s")
print(f"Code_Aster (grands déplacements + plasticité + défauts) : dernier équilibre à 77,6 m/s, ruine dans le fût au-dessus de 36 m ; montant du pied N = {N_leg(77.6)/1e6:.2f} MN, encore sous sa limite")
