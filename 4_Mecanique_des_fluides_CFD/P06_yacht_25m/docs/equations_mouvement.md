# P06 : équations du mouvement du bateau (modèle dynamique)

**Variables**

| Variable | Description | Valeur (maquette 1:50) |
|---|---|---|
| $X$, $Y$, $\psi$ | position et cap | calculés |
| $U$, $r$ | vitesse d'avance, vitesse de rotation en lacet | calculés |
| $z$, $\theta$, $\varphi$ | pilonnement, tangage, roulis | calculés |
| $m$ | masse du bateau (égale au déplacement calculé par COMSOL) | 0,966 kg |
| $a_{11}$ | masse d'eau ajoutée en avance | $0{,}05\,m$ (estimée) |
| $T$ | poussée des hélices, régulée pour suivre la vitesse de consigne | limitée par $P_{max} = 2{,}567$ W |
| $R(U)$ | résistance de l'eau, interpolée sur les 4 vitesses calculées | **CFD eau COMSOL** |
| $X_w$ | traînée du vent, $\tfrac12 \rho_a\, C_dA\, V_{app}\lvert V_{app}\rvert$ | $C_dA = 3{,}615\times10^{-3}$ m² (**CFD air COMSOL**) |
| $V_{app}$ | vent apparent = vitesse + vent vrai de face | |
| $T_N$, $K_N$ | constante de temps et gain de giration (Nomoto) | 1,5 et 1,2 (estimés) |
| $L_{wl}$ | longueur à la flottaison | 487 mm |
| $\delta$ | angle de safran : 10° de 30,5 à 41 s | imposé |
| $m_{ii}$ | masse ou inertie, eau ajoutée comprise | estimées |
| $c_{33}$, $c_{44}$, $c_{55}$ | raideurs hydrostatiques $\rho g A_w$, $\rho g V\,GM_t$, $\rho g V\,GM_l$ | $A_w$, $V$ calculés ; $GM_t = 20{,}2$ mm, $GM_l = 789$ mm |
| $b_{ii}$ | amortissements, $2\zeta\sqrt{c\,m}$ | $\zeta$ = 0,25 (pilonnement, tangage), 0,08 (roulis), estimés |
| $F_3$, $M_5$, $M_4$ | force et moments de la houle (pression de la vague non perturbée intégrée sur la flottaison) | houle 10 mm, longueur 500 mm |
| $M_t$ | moment de gîte en virage, $-m\,U\,r\,(KG - T/2)$ | $KG$ = 46 mm, $T$ = 30 mm |

**Équations résolues par COMSOL**

| Mouvement | Équation | Ce qu'elle traduit |
|---|---|---|
| Trajectoire | $\dot X = U\cos\psi \qquad \dot Y = U\sin\psi \qquad \dot\psi = r$ | le bateau avance selon son cap |
| Avance | $(m + a_{11})\,\dot U = T - R(U) - X_w$ | la poussée accélère le bateau, l'eau et le vent le freinent |
| Virage (Nomoto) | $T_N \dfrac{L_{wl}}{U}\,\dot r + r = K_N \dfrac{U}{L_{wl}}\,\delta$ | le safran fait tourner le bateau d'autant plus vite qu'il va vite |
| Pilonnement | $m_{33}\ddot z + b_{33}\dot z + c_{33} z = F_3(t)$ | oscillateur : la vague soulève, l'eau rappelle |
| Tangage | $m_{55}\ddot\theta + b_{55}\dot\theta + c_{55}\theta = M_5(t)$ | idem en rotation avant-arrière |
| Roulis | $m_{44}\ddot\varphi + b_{44}\dot\varphi + c_{44}\varphi = M_4(t) + M_t$ | la vague et la force centrifuge du virage font gîter, la stabilité ($GM_t$) redresse |

Où trouver ces équations dans [P06_yacht_dynamique.mph](comsol/P06_yacht_dynamique.mph) : *Composant › EDO et EAD globales › Équations globales 1* (une ligne par mouvement), coefficients dans *Définitions globales › Paramètres* et *Définitions globales › Variables*.

[Retour au README](../README.md)
