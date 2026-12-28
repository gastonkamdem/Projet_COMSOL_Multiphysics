"""Graphiques temporels lisibles (données COMSOL inchangées) : effort au sol, contraintes de von Mises, course de l'amortisseur."""
import numpy as np, pandas as pd, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
from PIL import Image
CI, CO = '#C62828', '#1565C0'                  # conception initiale (rouge), optimisée (bleu)
LAB = {'P': 'Conception initiale (orifice fixe Ø 28 mm)', 'S': 'Conception optimisée (aiguille de dosage)'}
TMIN, TMAX = -0.10, 0.45
class Graph:
    def __init__(self, hist, s0, s2, W=1800, H=600):
        self.W, self.H = W, H
        h = pd.read_csv(hist, sep=';'); se = {'P': pd.read_csv(s0), 'S': pd.read_csv(s2)}
        self.d = {}
        for cs in 'PS':
            a = se[cs][se[cs].t <= TMAX]; b = h[(h.cas == cs) & (h.t <= TMAX)]
            t = np.r_[TMIN, -1e-6, a.t.values]
            self.d[cs] = dict(tF=t, F=np.r_[0, 0, a.Ft.values/1e3], S=np.r_[0, 0, np.clip(a.s.values, 0, None)],
                              tS=np.r_[TMIN, -1e-6, b.t.values], fut=np.r_[0, 0, b.fut.values], tige=np.r_[0, 0, b.tige.values])
            s = a.s.values; smax = s.max(); i_last = np.where(s >= smax-0.5)[0][-1]
            self.d[cs]['t_cmax'] = a.t.values[np.where(s >= smax-0.5)[0][0]]; self.d[cs]['t_det'] = a.t.values[i_last]; self.d[cs]['smax'] = smax
    def frame(self, t, cases='PS'):
        plt.rcParams.update({'font.size': 15, 'font.family': 'DejaVu Sans'})
        fig, ax = plt.subplots(1, 3, figsize=(self.W/100, self.H/100), dpi=100)
        fig.subplots_adjust(left=0.05, right=0.99, top=0.80, bottom=0.15, wspace=0.24)
        spec = [('F', 'tF', 'Effort transmis au sol', 'F (kN)', (0, 120)),
                ('sig', 'tS', 'Contrainte de von Mises maximale', 'σ (MPa)', (0, 1200)),
                ('S', 'tF', "Compression de l'amortisseur", 'course s (mm)', (0, 400))]
        for k, (key, tk, ttl, yl, ylim) in enumerate(spec):
            a = ax[k]
            a.axvspan(TMIN*1e3, 0, color='#ECEFF1', zorder=0); a.text(-50, ylim[1]*0.04, 'approche', ha='center', fontsize=12, color='#546E7A')
            a.axvline(0, color='#455A64', lw=1.5, ls='--', zorder=1)
            a.grid(True, color='#DDDDDD', lw=0.8); a.set_axisbelow(True)
            for cs, col in [c for c in (('P', CI), ('S', CO)) if c[0] in cases]:
                d = self.d[cs]
                if key == 'sig':
                    a.plot(d[tk]*1e3, d['fut'], color=col, lw=3.0); a.plot(d[tk]*1e3, d['tige'], color=col, lw=2.0, ls=(0, (5, 2.5)), alpha=0.9)
                else:
                    a.plot(d[tk]*1e3, d[key], color=col, lw=3.2)
                a.axvline(d['t_cmax']*1e3, color=col, lw=1.2, ls=':', zorder=1)
            if key == 'sig':
                a.axhline(860, color='black', lw=1.4, ls='-.'); a.text(TMAX*1e3-5, 875, 'Re acier = 860 MPa', ha='right', va='bottom', fontsize=12)
            if key == 'S':
                a.axhline(350, color='black', lw=1.4, ls='-.'); a.text(TMAX*1e3-5, 357, 'butée (350 mm)', ha='right', va='bottom', fontsize=12)
            a.set_xlim(TMIN*1e3, TMAX*1e3); a.set_ylim(*ylim)
            a.set_xlabel('temps t (ms)', fontsize=15); a.set_ylabel(yl, fontsize=15); a.tick_params(labelsize=14, width=1.2, length=5)
            a.set_title(ttl, fontsize=17, fontweight='bold', pad=34)
            a.axvline(t*1e3, color='black', lw=2.6, zorder=5)
            vals = []
            for cs, col in [c for c in (('P', CI), ('S', CO)) if c[0] in cases]:
                d = self.d[cs]
                if key == 'sig':
                    v1, v2 = np.interp(t, d[tk], d['fut']), np.interp(t, d[tk], d['tige'])
                    a.plot(t*1e3, v1, 'o', ms=10, mfc=col, mec='white', mew=2, zorder=6); vals.append((f'fût {v1:4.0f} · tige {v2:4.0f}', col))
                else:
                    v = np.interp(t, d[tk], d[key]); a.plot(t*1e3, v, 'o', ms=10, mfc=col, mec='white', mew=2, zorder=6)
                    vals.append((f'{v:5.1f} kN' if key == 'F' else f'{v:5.0f} mm', col))
            for j, (txt, col) in enumerate(vals):    # valeurs instantanées, au-dessus du cadre (ne masquent pas les courbes)
                a.text((0.5*j+0.25) if len(cases) == 2 else 0.5, 1.035, txt, transform=a.transAxes, ha='center', va='bottom', fontsize=14, fontweight='bold', color=col)
        for a in ax: a.text(0, ax[0].get_ylim()[1], '', fontsize=1)
        ax[0].annotate('contact', xy=(0, 112), xytext=(6, 112), fontsize=12, color='#455A64', va='center')
        ax[2].text(self.d['P']['t_cmax']*1e3-4, 385, 'butée atteinte', fontsize=12, color=CI, va='top', ha='right')
        if 'S' in cases: ax[2].text(self.d['S']['t_cmax']*1e3+6, 205, 'compression max.', fontsize=12, color=CO, va='top', ha='left')
        ax[2].text(330, 25, 'détente →', fontsize=13, color='#455A64', ha='center')
        from matplotlib.lines import Line2D
        hd = [Line2D([], [], color=CI, lw=4)] + ([Line2D([], [], color=CO, lw=4)] if 'S' in cases else []) + [Line2D([], [], color='gray', lw=3), Line2D([], [], color='gray', lw=2, ls=(0, (5, 2.5))), Line2D([], [], color='black', lw=2.6)]
        lb = [LAB['P']] + ([LAB['S']] if 'S' in cases else []) + ['σ : fût (trait plein)', 'σ : tige (tirets)', f'instant t = {t*1e3:+.0f} ms']
        fig.legend(hd, lb,
                   loc='upper center', ncol=len(lb), fontsize=13.5, frameon=False, bbox_to_anchor=(0.5, 1.0), handlelength=2.2)
        fig.canvas.draw(); im = Image.fromarray(np.asarray(fig.canvas.buffer_rgba())[..., :3].copy()); plt.close(fig); return im
if __name__ == '__main__':
    import sys
    R = sys.argv[1]
    g = Graph(f'{R}/comsol/P04v2_historique.csv', f'{R}/comsol/serie_0.csv', f'{R}/comsol/serie_2.csv')
    g.frame(float(sys.argv[2])).save('/tmp/graph.png'); print(g.d['P']['t_cmax'], g.d['P']['t_det'], g.d['S']['t_cmax'], g.d['S']['t_det'])
