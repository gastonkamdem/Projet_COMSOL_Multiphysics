"""E15 : vérification analytique du rotor de Jeffcott par un modèle à deux masses.

Masse 1 : disque (m1), porté par l'arbre de raideur ka.
Masse 2 : supports suspendus (m2), portés par la suspension 2k et amortis par 2c.
Calcule les fréquences propres, la vitesse critique et l'orbite forcée par le balourd,
pour l'arbre d'origine (Ø20) et l'arbre optimisé (Ø23).
"""
import numpy as np

# 1. Données (relevées sur le modèle COMSOL)
m_d = 2.774          # masse du disque (kg)
m_a = 0.912          # masse de l'arbre et des bagues intérieures hors disque (kg)
m_s = 5.577          # masse des deux supports suspendus (kg)
k = 1e7              # raideur radiale de suspension d'un support (N/m)
c = 1000.0           # amortissement radial d'un support (N.s/m)
e = 20e-6            # excentricité du balourd (m)
N = 8600.0           # vitesse de service (tr/min)
f_r = 181.2          # fréquence du rotor sur appuis bloqués, arbre Ø20 (Hz, COMSOL)
j = 0.5e-3           # jeu radial roue/carter (m)



def masses(ma):
    """Masses équivalentes du disque et des supports (répartition de la masse de l'arbre)."""
    return m_d + 17 / 35 * ma, m_s + 18 / 35 * ma


def systeme(ka, ma=m_a):
    """Matrices de masse, raideur et amortissement du modèle à deux masses."""
    m1, m2 = masses(ma)
    M = np.array([[m1, 0.0], [0.0, m2]])
    K = np.array([[ka, -ka], [-ka, ka + 2 * k]])
    C = np.array([[0.0, 0.0], [0.0, 2 * c]])
    return M, K, C


def frequences(ka, ma=m_a):
    M, K, _ = systeme(ka, ma)
    w2 = np.linalg.eigvals(np.linalg.solve(M, K))
    return np.sort(np.sqrt(w2.real)) / (2 * np.pi)


def orbite(ka, f, ma=m_a):
    """Amplitudes du disque et des supports sous balourd à la fréquence f (Hz)."""
    M, K, C = systeme(ka, ma)
    W = 2 * np.pi * f
    F = np.array([m_d * e * W**2, 0.0])
    X = np.linalg.solve(K + 1j * W * C - W**2 * M, F)
    return np.abs(X)


if __name__ == "__main__":
    ka20 = masses(m_a)[0] * (2 * np.pi * f_r) ** 2     # raideur réelle de l'arbre Ø20
    # arbre Ø23 : raideur en d^4, masse de l'arbre en d^2
    for nom, ka, ma in (("Ø20", ka20, m_a), ("Ø23", ka20 * (23 / 20) ** 4, m_a * (23 / 20) ** 2)):
        f1, f2 = frequences(ka, ma)
        fs = N / 60
        x_s = orbite(ka, fs, ma)
        x_c = orbite(ka, f1, ma)
        print(f"Arbre {nom} : f1 = {f1:6.1f} Hz (vitesse critique {60 * f1:6.0f} tr/min), f2 = {f2:6.1f} Hz")
        print(f"   orbite en service : {x_s[0] * 1e6:5.0f} µm, à la critique : {x_c[0] * 1e6:5.0f} µm "
              f"({'contact' if x_c[0] > j else 'pas de contact'}), marge = {(60 * f1 - N) / N * 100:4.1f} %")
    print(f"Force de balourd en service : {m_d * e * (2 * np.pi * N / 60) ** 2:5.1f} N")
