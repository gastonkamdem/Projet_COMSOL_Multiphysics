import numpy as np
from scipy.optimize import brentq
E=73100.; sf=900.; b=-0.102; Kc=662.; nc=0.070   # MPa ; Basquin + Ramberg-Osgood cyclique (2024-T3, ordre de grandeur)
def neuber(se):
    """contrainte locale elasto-plastique (Neuber) a partir de la contrainte elastique se"""
    if se<=0: return 0.0
    f=lambda s: s*(s/E+(s/Kc)**(1/nc)) - se**2/E
    if f(se)<=0: return se
    return brentq(f,1e-6,se)
def N_swt(smax,sa):
    if smax<=0 or sa<=0: return np.inf
    return 0.5*((smax*sa)/sf**2)**(1/(2*b))
def life(s_cr, ds_g, gusts):
    """s_cr : contrainte elastique de croisiere 1 g ; ds_g : variation elastique par g ; gusts : [(dn, cycles/vol)]"""
    # cycle sol-air-sol : 0 -> s_cr -> 0 (branche Neuber sur l'amplitude de la boucle : 2x)
    smax=neuber(s_cr); 
    D=1/N_swt(smax, 2*neuber(s_cr/2)/2)   # amplitude de boucle par Neuber sur Delta/2
    for dn,n in gusts:
        hi=neuber(s_cr+ds_g*dn); sa=2*neuber(ds_g*dn/2)/2
        D+=n/N_swt(hi,sa)
    return 1/D
if __name__=="__main__":
    G=[(0.1,10),(0.3,1),(0.5,0.1)]
    for s in [245,400,723]:
        print(s, f"{life(s,0.3*s,G):.3g}")
