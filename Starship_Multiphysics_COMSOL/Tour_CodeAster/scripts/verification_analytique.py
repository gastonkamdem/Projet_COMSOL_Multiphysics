"""Vérification à la main de la tour (Code_Aster) : masse, vent total, moment de renversement, effort dans les montants,
flèche en tête et première fréquence propre.  Unités SI (m, N, kg) sauf mention."""
import math
# --- Données (mêmes hypothèses que tour.comm)
H, b = 138.5, 11.0                    # hauteur (m), entraxe des montants (m)
nb = 14; h = H/nb                     # étages
E, rho, g = 210e9, 7850.0, 9.81
A_M = (1.0**2 - 0.92**2)              # montant caisson 1000 x 40 (m2)
A_T = math.pi*(0.610-0.020)*0.020     # traverse Ø610 x 20
A_D = math.pi*(0.406-0.016)*0.016     # diagonale Ø406 x 16
Ld = math.hypot(b, h)                 # longueur d'une diagonale
m_struct = rho*(4*H*A_M + (15*4*b + 2*b*math.sqrt(2))*A_T + 14*4*2*Ld*A_D)
m_tot = m_struct + 282.6e3 + 60e3 + 10.5e3   # bras : masse modélisée dans Code_Aster
print(f"Masse : structure {m_struct/1e3:.0f} t, totale {m_tot/1e3:.0f} t (Code_Aster 1 477 t)")
# --- Vent ASCE 7 : q(z) = 0,613 Kz Kd V^2, Kz = 2,01 (z/213,36)^(2/11,5), G = 0,85
V, Kd, G = 75.1, 0.85, 0.85
q = lambda z: 0.613*2.01*(max(z, 4.6)/213.36)**(2/11.5)*Kd*V**2
sinb = h/Ld                            # diagonales des faces // au vent : composante normale sin^2
w = lambda z: q(z)*G*(4*2.0*1.0 + 2*1.2*0.61*0 + 0)   # montants (par m de hauteur)
# efforts par mètre de hauteur, toutes barres (sans masquage, comme le modèle)
def wz(z):
    f = q(z)*G*4*2.0*1.0                                   # 4 montants
    f += q(z)*G*1.2*0.61*2*b/h                            # traverses // X (2 par niveau), réparties sur h
    f += q(z)*G*1.2*0.406*(2*2*Ld)/h                       # diagonales des faces x-z (normales au vent)
    f += q(z)*G*1.2*0.406*(2*2*Ld)*sinb**2/h               # diagonales des faces y-z (inclinées)
    return f
N = 2000; dz = H/N; zs = [(i+0.5)*dz for i in range(N)]
F = sum(wz(z)*dz for z in zs)
# bras (longerons + montants des 2 bras, longueur 2 x 14,6 m x 2 + 10 x 3,2 m) et bras QD
Fb = q(130.4)*G*2.0*0.6*(2*2*14.6 + 10*3.2) + q(92.2)*G*2.0*0.6*3.9
M = sum(wz(z)*z*dz for z in zs) + q(130.4)*G*2.0*0.6*(2*2*14.6 + 10*3.2)*130.4 + q(92.2)*G*2.0*0.6*3.9*92.2
print(f"Vent total : {(F+Fb)/1e6:.2f} MN (Code_Aster 8,24 MN) ; moment de renversement : {M/1e6:.0f} MN.m (Code_Aster 642 MN.m)")
Nl = M/(2*b) + 1.2*m_tot*g/4
print(f"Montant sous le vent, pied : N = M/(2b) + 1,2 m g/4 = {Nl/1e6:.1f} MN en compression (Code_Aster 32,4 MN)")
# --- Flèche en tête : flexion de la poutre treillis (I = 4 A_M (b/2)^2) + cisaillement des diagonales
I = 4*A_M*(b/2)**2
def Mz(z): return sum(wz(s)*(s-z)*dz for s in zs if s > z) + Fb*(130.4-z if z < 130.4 else 0)
def Vz(z): return sum(wz(s)*dz for s in zs if s > z) + (Fb if z < 130.4 else 0)
zz = [i*H/200 for i in range(201)]
flex = sum(Mz(z)*(H-z)/(E*I)*(H/200) for z in zz)
# cisaillement : 2 faces // au vent, croix de Saint-André : rigidité de panneau K = 2 * 2 E A_D cos^2(a) sin(a) (par face)
ca = b/Ld; Kface = 2*E*A_D*ca**2*sinb   # N par unité de déformation de cisaillement (deux diagonales)
cis = sum(Vz(z)/(2*Kface)*(H/200) for z in zz)
print(f"Flèche en tête sous ELU : flexion {flex*1e3:.0f} mm + cisaillement {cis*1e3:.0f} mm = {(flex+cis)*1e3:.0f} mm (Code_Aster 905 mm)")
# --- Première fréquence (Rayleigh, poutre console de masse répartie + masse en tête)
mlin = m_struct/H; Mt = 300e3
k_tip = 1/(H**3/(3*E*I) + H/(2*Kface))
f1 = 1/(2*math.pi)*math.sqrt(k_tip/(0.24*mlin*H + Mt*(130.4/H)**2))
print(f"1re fréquence (Rayleigh) : {f1:.2f} Hz (Code_Aster 0,40 et 0,43 Hz)")
