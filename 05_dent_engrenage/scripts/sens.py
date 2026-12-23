"""E16 : flèches du sens de rotation, communes aux animations.
Le pignon (en bas) tourne dans le sens trigonométrique, la roue (en haut) dans le sens horaire.
Au point de contact, les deux dentures défilent vers la gauche de l'image."""
import numpy as np

ROUGE, BLEU = "#c0392b", "#1f4e9c"


def fleche_arc(dr, cx, cy, R, a0, a1, col, w=4, tete=14):
    """Arc de cercle de a0 à a1 (degrés, sens mathématique, axe y de l'image vers le bas),
    terminé par une pointe en a1."""
    a = np.radians(np.linspace(a0, a1, 40))
    pts = [(cx + R * np.cos(t), cy - R * np.sin(t)) for t in a]
    dr.line(pts, fill=col, width=w, joint="curve")
    t = a[-1]; sgn = np.sign(a1 - a0)
    tx, ty = -np.sin(t) * sgn, -np.cos(t) * sgn          # tangente dans le sens du mouvement
    nx, ny = np.cos(t), -np.sin(t)                        # normale sortante
    x, y = pts[-1]
    dr.polygon([(x + tx * tete, y + ty * tete), (x - tx * 4 + nx * tete * 0.6, y - ty * 4 + ny * tete * 0.6),
                (x - tx * 4 - nx * tete * 0.6, y - ty * 4 - ny * tete * 0.6)], fill=col)


def fleche_droite(dr, x0, y0, x1, y1, col, w=4, tete=14):
    dr.line((x0, y0, x1, y1), fill=col, width=w)
    L = np.hypot(x1 - x0, y1 - y0); tx, ty = (x1 - x0) / L, (y1 - y0) / L; nx, ny = -ty, tx
    dr.polygon([(x1 + tx * 4, y1 + ty * 4), (x1 - tx * tete + nx * tete * 0.6, y1 - ty * tete + ny * tete * 0.6),
                (x1 - tx * tete - nx * tete * 0.6, y1 - ty * tete - ny * tete * 0.6)], fill=col)


def sens_vue_ensemble(dr, cp, cw, Rp, Rw, font):
    """cp, cw : centres du pignon et de la roue (pixels) ; Rp, Rw : rayons des flèches (pixels)."""
    fleche_arc(dr, cp[0], cp[1], Rp, 215, 325, ROUGE, w=max(4, int(Rp / 25)), tete=max(14, int(Rp / 7)))                  # pignon : sens trigonométrique
    dr.text((cp[0] + Rp * 0.98, cp[1] + Rp * 0.48), "sens\ntrigonométrique", font=font, fill=ROUGE)
    fleche_arc(dr, cw[0], cw[1], Rw, 125, 55, BLEU, w=max(4, int(Rp / 25)), tete=max(14, int(Rp / 7)))                    # roue : sens horaire
    dr.text((cw[0] + Rw * 0.78, cw[1] - Rw * 0.80), "sens\nhoraire", font=font, fill=BLEU)


def sens_zoom(dr, x, y, font, fontb):
    """Cartouche : sens de rotation et sens de défilement des dents au point de contact."""
    dr.rounded_rectangle((x, y, x + 322, y + 84), 6, fill="white", outline="#111")
    dr.text((x + 8, y + 5), "Au contact, les dents défilent vers la gauche", font=fontb, fill="#111")
    fleche_droite(dr, x + 56, y + 38, x + 12, y + 38, BLEU, w=3, tete=11)
    dr.text((x + 64, y + 29), "roue menée, sens horaire", font=font, fill=BLEU)
    fleche_droite(dr, x + 56, y + 64, x + 12, y + 64, ROUGE, w=3, tete=11)
    dr.text((x + 64, y + 55), "pignon moteur, sens trigonométrique", font=font, fill=ROUGE)
