"""ISO 6336-3 méthode B : facteurs Y_F et Y_S d'une denture droite extérieure."""
import numpy as np
def inv(a): return np.tan(a) - a
def YFS(m, z, x, rho_m, eps, ra=None):
    al = np.radians(20); hfP = 1.25 * m; rho = rho_m * m
    E = np.pi / 4 * m - hfP * np.tan(al) - (1 - np.sin(al)) * rho / np.cos(al)
    G = rho / m - hfP / m + x
    H = 2 / z * (np.pi / 2 - E / m) - np.pi / 3
    th = np.pi / 6
    for _ in range(200): th = 2 * G / z * np.tan(th) - H
    sFn = m * (z * np.sin(np.pi / 3 - th) + np.sqrt(3) * (G / np.cos(th) - rho / m))
    rF = m * (rho / m + 2 * G**2 / (np.cos(th) * (z * np.cos(th)**2 - 2 * G)))
    r = m * z / 2; rb = r * np.cos(al); ra = ra or r + m * (1 + x); pb = np.pi * m * np.cos(al)
    ren = np.sqrt((np.sqrt(ra**2 - rb**2) - pb * (eps - 1))**2 + rb**2)
    aen = np.arccos(rb / ren)
    ge = (0.5 * np.pi + 2 * np.tan(al) * x) / z + inv(al) - inv(aen)
    aFen = aen - ge
    hFe = 0.5 * m * ((np.cos(ge) - np.sin(ge) * np.tan(aFen)) * 2 * ren / m - z * np.cos(np.pi / 3 - th) - G / np.cos(th) + rho / m)
    YF = 6 * hFe / m * np.cos(aFen) / ((sFn / m)**2 * np.cos(al))
    L = sFn / hFe; qs = sFn / (2 * rF)
    YS = (1.2 + 0.13 * L) * qs**(1 / (1.21 + 2.3 / L))
    return dict(ren=ren, sFn=sFn, rhoF=rF, hFe=hFe, YF=YF, YS=YS, YFS=YF * YS, qs=qs)
if __name__ == "__main__":
    for n, x, rho, eps in (("A", 0, 0.1, 1.635), ("B", 0, 0.38, 1.635), ("C", 0.3, 0.38, 1.589)):
        d = YFS(3, 20, x, rho, eps)
        Ft = 2 * 400e3 / 60
        print(n, {k: round(v, 3) for k, v in d.items()}, "sigF0=", round(Ft / (30 * 3) * d["YFS"], 1))
