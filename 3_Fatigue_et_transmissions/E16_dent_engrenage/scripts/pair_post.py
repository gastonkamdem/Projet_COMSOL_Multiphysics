"""E16 : exploitation du modèle complet pignon/roue avec contact.
Interpole chaque position au couple nominal (400 N·m), puis trace et anime."""
import sys, glob, os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from PIL import Image, ImageDraw, ImageFont

src, out = sys.argv[1], sys.argv[2]
T = 400.0
K = 1.25 * 1.10 * 1.20
SFE = {"A": 1000.0, "C": 1200.0}            # C : pied renforcé par grenaillage
RA = {"A": (33.0, 63.0), "C": (33.9, 62.1)}  # rayons de tête pignon, roue
A_ENT = 90.1

def load(v):
    d = np.genfromtxt(f"{src}/paire_{v}.csv", delimiter=",", names=True, invalid_raise=False)
    rows = {}
    for r in d:
        if np.isnan(r["M_Nm"]) or r["M_Nm"] <= 0:
            continue
        rows.setdefault(round(float(r["th_deg"]), 3), []).append(r)
    res = []
    for th, rs in sorted(rows.items()):
        M = np.array([r["M_Nm"] for r in rs]); s = np.array([r["sig_MPa"] for r in rs])
        sh = np.array([0 if np.isnan(r["share"]) else r["share"] for r in rs])
        if M.max() < 0.6 * T or M.max() > 5 * T:
            continue
        o = np.argsort(M)
        res.append((th, np.interp(T, M[o], s[o]), np.interp(T, M[o], sh[o])))
    return np.array(res)

data = {v: load(v) for v in ("A", "C") if os.path.exists(f"{src}/paire_{v}.csv")}
for v, r in data.items():
    np.savetxt(f"{out}/E16_paire_{v}_400Nm.csv", r, delimiter=",", fmt="%.4f",
               header="angle_pignon_deg,contrainte_pied_MPa,part_de_charge", comments="")
    i = np.argmax(r[:, 1])
    print(v, "max", r[i], "S_F", SFE[v] / (K * r[i, 1]))
