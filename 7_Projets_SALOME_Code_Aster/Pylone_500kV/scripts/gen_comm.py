"""Génère les fichiers de commandes Code_Aster du pylône (linéaire et non linéaire)."""
import json, math, os
from sections import SEC, props, fibres
geo = json.load(open('pylone_geo.json'))
VREF = 10.0          # m/s : le vent de référence ; le facteur de charge eta donne V = VREF * sqrt(eta)
RHO_AIR = 1.225
def qfac(z_mm): return (max(z_mm/1000.0, 5.0)/10.0)**0.32          # profil de vent (exposant 0,16 sur V)
# câbles (hypothèses) -------------------------------------------------------------------------------
L_SPAN = 400.0                       # portée (m) de chaque côté : portée-vent = portée-poids = 400 m
COND = dict(n=4, d=0.0286, m=1.621)  # faisceau de 4 conducteurs type ACSR « Zebra » (Ø 28,6 mm, 1,621 kg/m)
GWIRE = dict(n=1, d=0.0175, m=0.60)  # câble de garde
INSUL = 2000.0                       # N, chaîne d'isolateurs 500 kV
G_SPAN = 0.75                        # facteur de portée (rafale non simultanée sur 400 m)
def cable_loads(c, z_mm):
    W = c['n']*c['m']*9.81*L_SPAN                                              # N, poids
    F = 0.5*RHO_AIR*VREF**2*qfac(z_mm)*G_SPAN*1.0*c['n']*c['d']*L_SPAN            # N, vent à VREF
    return W, F
def header(modelisation):
    s = "DEBUT(LANG='FR')\nMA = LIRE_MAILLAGE(FORMAT='ASTER', UNITE=20)\n"
    s += f"MO = AFFE_MODELE(MAILLAGE=MA, AFFE=_F(TOUT='OUI', PHENOMENE='MECANIQUE', MODELISATION='{modelisation}'))\n"
    return s
def cara(multifibre):
    occ = []
    for g, (b, t) in SEC.items():
        p = props(b, t)
        occ.append(f"    _F(GROUP_MA='{g}', SECTION='GENERALE', CARA=('A','IY','IZ','AY','AZ','EY','EZ','JX','JG','IYR2','IZR2','RY','RZ','RT'), "
                   f"VALE=({p['A']:.1f}, {p['I']:.1f}, {p['I']:.1f}, 2.0, 2.0, 0.0, 0.0, {p['J']:.1f}, 1.0, 0.0, 0.0, {b/2:.1f}, {b/2:.1f}, {t:.1f})),  # L{b}x{t}")
    s = ""
    if multifibre:
        s += "GF = DEFI_GEOM_FIBRE(FIBRE=(\n" + "\n".join(f"    _F(GROUP_FIBRE='F_{g}', CARA='SURFACE', COOR_AXE_POUTRE=(0.0, 0.0), VALE={fibres(b, t)})," for g, (b, t) in SEC.items()) + "))\n"
    s += "CARA = AFFE_CARA_ELEM(MODELE=MO, POUTRE=(\n" + "\n".join(occ) + "\n    )"
    if multifibre:
        s += ",\n    GEOM_FIBRE=GF, MULTIFIBRE=(" + ", ".join(f"_F(GROUP_MA='{g}', GROUP_FIBRE='F_{g}', PREC_AIRE=0.2, PREC_INERTIE=2.0)" for g in SEC) + ")"
    return s + "\n)\n"
def loads():
    s = "# --- vent sur les barres : pression q(z) = 0,5 rho V^2 (z/10)^0,32 ; Cf = 2,0 (cornières) ; largeur = aile\n"
    s += f"def q(z): return 0.5*{RHO_AIR}*{VREF}**2*(max(z/1000.0, 5.0)/10.0)**0.32      # N/m2, z en mm\n"
    fl = []
    for g, (b, t) in SEC.items():
        s += f"FV_{g} = FORMULE(VALE='q(Z)*2.0*{b/1000.0}/1000.0', q=q, NOM_PARA='Z')     # N/mm\n"
        fl.append(f"    _F(GROUP_MA='{g}', TYPE_CHARGE='VENT', FX=FV_{g})")
    vt = "    FORCE_POUTRE=(\n" + ",\n".join(fl) + "),\n"
    fw, fv = [], []
    for i, t in enumerate(geo['tips']):
        W, F = cable_loads(COND, t['z']); W += INSUL
        fv.append(f"_F(GROUP_NO='PH{i+1}', FZ={-W:.1f})"); fw.append(f"_F(GROUP_NO='PH{i+1}', FX={F:.1f})")
    for i, p in enumerate(geo['gw']):
        W, F = cable_loads(GWIRE, p[2])
        fv.append(f"_F(GROUP_NO='GW{i+1}', FZ={-W:.1f})"); fw.append(f"_F(GROUP_NO='GW{i+1}', FX={F:.1f})")
    s += "# --- câbles : poids (fixe) et vent à VREF (proportionnel à V^2)\n"
    s += "CAB_P = AFFE_CHAR_MECA(MODELE=MO, FORCE_NODALE=(" + ", ".join(fv) + "))\n"
    fwf = [f.replace("FX=", "FX=DEFI_CONSTANTE(VALE=").replace(")", "))") for f in fw]
    s += "# --- vent : tour + câbles réunis dans UNE charge (pilotable)\n"
    s += "VENT = AFFE_CHAR_MECA_F(MODELE=MO,\n" + vt + "    FORCE_NODALE=(" + ", ".join(fwf) + "))\n"
    return s
common = """BLOQ = AFFE_CHAR_MECA(MODELE=MO, DDL_IMPO=_F(GROUP_NO='BASE', DX=0, DY=0, DZ=0, DRX=0, DRY=0, DRZ=0))
POIDS = AFFE_CHAR_MECA(MODELE=MO, PESANTEUR=_F(GRAVITE=9810.0, DIRECTION=(0.0, 0.0, -1.0)))
"""
mat_lin = "ACIER = DEFI_MATERIAU(ELAS=_F(E=210000.0, NU=0.3, RHO=7.85e-9))\nCM = AFFE_MATERIAU(MAILLAGE=MA, AFFE=_F(TOUT='OUI', MATER=ACIER))\n"
lin = "# Pylône 500 kV : calculs linéaires (poids seul, vent de référence seul) + flambement linéaire - Code_Aster\n"
lin += header('POU_D_E') + mat_lin + cara(False) + common + loads()
lin += """RG = MECA_STATIQUE(MODELE=MO, CHAM_MATER=CM, CARA_ELEM=CARA, EXCIT=(_F(CHARGE=BLOQ), _F(CHARGE=POIDS), _F(CHARGE=CAB_P)))
RW = MECA_STATIQUE(MODELE=MO, CHAM_MATER=CM, CARA_ELEM=CARA, EXCIT=(_F(CHARGE=BLOQ), _F(CHARGE=VENT)))
# (les efforts aux noeuds sont exacts pour RG et RW : une seule charge répartie par calcul, la pesanteur ou le vent)
CALC_CHAMP(reuse=RG, RESULTAT=RG, CONTRAINTE='EFGE_ELNO', FORCE='REAC_NODA')
CALC_CHAMP(reuse=RW, RESULTAT=RW, CONTRAINTE='EFGE_ELNO', FORCE='REAC_NODA')
for nom, R, u in (('POIDS', RG, 10), ('VENT10', RW, 11)):
    T = CREA_TABLE(RESU=_F(RESULTAT=R, NOM_CHAM='EFGE_ELNO', TOUT='OUI', NOM_CMP=('N', 'MFY', 'MFZ')))
    IMPR_TABLE(TABLE=T, UNITE=u, FORMAT='TABLEAU', SEPARATEUR=';')
    T = POST_RELEVE_T(ACTION=_F(OPERATION='EXTRACTION', INTITULE=nom+'_REAC', RESULTAT=R, NOM_CHAM='REAC_NODA', GROUP_NO='BASE', RESULTANTE=('DX', 'DY', 'DZ'), MOMENT=('DRX', 'DRY', 'DRZ'), POINT=(0.0, 0.0, 0.0)))
    IMPR_TABLE(TABLE=T, UNITE=8)
    T = POST_RELEVE_T(ACTION=_F(OPERATION='EXTRACTION', INTITULE=nom+'_SOMMET', RESULTAT=R, NOM_CHAM='DEPL', GROUP_NO='SOMMET', NOM_CMP=('DX', 'DY', 'DZ')))
    IMPR_TABLE(TABLE=T, UNITE=8)
MASSE = POST_ELEM(MODELE=MO, CHAM_MATER=CM, CARA_ELEM=CARA, MASS_INER=_F(TOUT='OUI'))
IMPR_TABLE(TABLE=MASSE, UNITE=8, NOM_PARA=('LIEU', 'MASSE', 'CDG_Z'))
FIN()
"""
open('pylone_lin.comm', 'w').write(lin)
print(open('pylone_lin.comm').read()[:3000])
# ----------------------------------------------------------------------------- calcul non linéaire jusqu'à la ruine
NPAS = 100; UMAX = 2500.0; TDYN = 4.0; DTDYN = 0.005; ARCH = 4; DETA = 10.0; TEXP = 0.05; DTEXP = 4.0e-5; AEXP = 250        # déplacement piloté du sommet suivant X (mm)
nl = "# Pylône 500 kV : vent croissant jusqu'à la ruine - grands déplacements (GROT_GDEP) + plasticité des cornières (multifibre)\n"
nl += header('POU_D_TGM')
nl += """ACIER = DEFI_MATERIAU(ELAS=_F(E=210000.0, NU=0.3, RHO=7.85e-9), ECRO_LINE=_F(D_SIGM_EPSI=2100.0, SY=355.0))
"""
nl += cara(True)
nl += "CMF = DEFI_COMPOR(GEOM_FIBRE=GF, MATER_SECT=ACIER, MULTIFIBRE=(" + ", ".join(f"_F(GROUP_FIBRE='F_{g}', MATER=ACIER, RELATION='VMIS_ISOT_LINE')" for g in SEC) + "))\n"
nl += "CM = AFFE_MATERIAU(MAILLAGE=MA, AFFE=_F(TOUT='OUI', MATER=ACIER), AFFE_COMPOR=_F(TOUT='OUI', COMPOR=CMF))\n"
nl += common + loads()
nl += f"""L1 = DEFI_LIST_REEL(DEBUT=0.0, INTERVALLE=_F(JUSQU_A=1.0, NOMBRE={NPAS}))
LA = DEFI_LIST_INST(DEFI_LIST=_F(LIST_INST=L1), ECHEC=_F(SUBD_NIVEAU=6, SUBD_PAS=2))
# phase 1 (statique) : poids fixe, vent (tour + câbles) piloté par le déplacement du sommet, jusqu'au premier flambement
RES = STAT_NON_LINE(MODELE=MO, CHAM_MATER=CM, CARA_ELEM=CARA,
    EXCIT=(_F(CHARGE=BLOQ), _F(CHARGE=POIDS), _F(CHARGE=CAB_P), _F(CHARGE=VENT, TYPE_CHARGE='FIXE_PILO')),
    COMPORTEMENT=_F(RELATION='MULTIFIBRE', DEFORMATION='GROT_GDEP'),
    PILOTAGE=_F(TYPE='DDL_IMPO', GROUP_NO='SOMMET', NOM_CMP='DX', COEF_MULT={1.0/UMAX:.9f}),
    INCREMENT=_F(LIST_INST=LA, INST_FIN=0.08), NEWTON=_F(REAC_ITER=1), CONVERGENCE=_F(ITER_GLOB_MAXI=40, RESI_GLOB_RELA=1e-5))
try:
    RES = STAT_NON_LINE(reuse=RES, RESULTAT=RES, ETAT_INIT=_F(EVOL_NOLI=RES), MODELE=MO, CHAM_MATER=CM, CARA_ELEM=CARA,
        EXCIT=(_F(CHARGE=BLOQ), _F(CHARGE=POIDS), _F(CHARGE=CAB_P), _F(CHARGE=VENT, TYPE_CHARGE='FIXE_PILO')),
        COMPORTEMENT=_F(RELATION='MULTIFIBRE', DEFORMATION='GROT_GDEP'),
        PILOTAGE=_F(TYPE='DDL_IMPO', GROUP_NO='SOMMET', NOM_CMP='DX', COEF_MULT={1.0/UMAX:.9f}),
        INCREMENT=_F(LIST_INST=LA), NEWTON=_F(REAC_ITER=1), CONVERGENCE=_F(ITER_GLOB_MAXI=40, RESI_GLOB_RELA=1e-5))
except Exception as exc:
    print('ARRET STATIQUE (premier flambement) :', str(exc)[:200])
TE = RECU_TABLE(CO=RES, NOM_PARA=('INST', 'ETA_PILOTAGE'))
IMPR_TABLE(TABLE=TE, UNITE=8)
t_last = TE.EXTR_TABLE().values()['INST'][-1]; eta_last = TE.EXTR_TABLE().values()['ETA_PILOTAGE'][-1]
print('DERNIER ETAT STATIQUE', t_last, eta_last)
for cham, u in (('STRX_ELGA', 10), ('DEPL', 11)):
    T = CREA_TABLE(RESU=_F(RESULTAT=RES, NOM_CHAM=cham, TOUT='OUI', NOM_CMP=('N', 'MFY', 'MFZ') if cham == 'STRX_ELGA' else ('DX', 'DY', 'DZ')))
    IMPR_TABLE(TABLE=T, UNITE=u, FORMAT='TABLEAU', SEPARATEUR=';')
# phase 2 (dynamique) : depuis le dernier état d'équilibre statique, le vent continue de monter lentement ; la dynamique suit le flambement et l'effondrement
EPS = 1.0
FV = DEFI_FONCTION(NOM_PARA='INST', VALE=(0.0, eta_last, {TDYN}, eta_last + {DETA}))      # le vent continue de monter lentement
LD = DEFI_LIST_REEL(DEBUT=0.0, INTERVALLE=_F(JUSQU_A={TDYN}, PAS={DTDYN}))
LDI = DEFI_LIST_INST(DEFI_LIST=_F(LIST_INST=LD), ECHEC=_F(SUBD_NIVEAU=10, SUBD_PAS=2, SUBD_PAS_MINI=1e-6))
try:
    DYN = DYNA_NON_LINE(MODELE=MO, CHAM_MATER=CM, CARA_ELEM=CARA, MASS_DIAG='NON',
        EXCIT=(_F(CHARGE=BLOQ), _F(CHARGE=POIDS), _F(CHARGE=CAB_P), _F(CHARGE=VENT, FONC_MULT=FV)),
        ETAT_INIT=_F(EVOL_NOLI=RES, INST=t_last),
        COMPORTEMENT=_F(RELATION='MULTIFIBRE', DEFORMATION='GROT_GDEP'),
        SCHEMA_TEMPS=_F(SCHEMA='HHT', ALPHA=-0.1, FORMULATION='DEPLACEMENT'),
        INCREMENT=_F(LIST_INST=LDI), NEWTON=_F(REAC_ITER=1),
        CONVERGENCE=_F(ITER_GLOB_MAXI=50, RESI_GLOB_RELA=1e-5), ARCHIVAGE=_F(PAS_ARCH={ARCH}))
except Exception as exc:
    print('ARRET DYNAMIQUE :', str(exc)[:200])
T = POST_RELEVE_T(ACTION=_F(OPERATION='EXTRACTION', INTITULE='SOMMET', RESULTAT=DYN, NOM_CHAM='DEPL', GROUP_NO='SOMMET', NOM_CMP=('DX', 'DY', 'DZ')))
IMPR_TABLE(TABLE=T, UNITE=8)
for cham, u in (('STRX_ELGA', 12), ('DEPL', 13)):
    T = CREA_TABLE(RESU=_F(RESULTAT=DYN, NOM_CHAM=cham, TOUT='OUI', NOM_CMP=('N', 'MFY', 'MFZ') if cham == 'STRX_ELGA' else ('DX', 'DY', 'DZ')))
    IMPR_TABLE(TABLE=T, UNITE=u, FORMAT='TABLEAU', SEPARATEUR=';')
FIN()
"""
open('pylone_ruine.comm', 'w').write(nl)
# ----------------------------------------------------------------------------- flambement linéaire (modèle multifibre)
SREF = json.load(open('vcrit.json'))['s'] if os.path.exists('vcrit.json') else 18.9
fl = "# Pylône 500 kV : flambement linéaire sous poids + vent critique (modèle multifibre : axe faible des cornières)\n"
fl += header('POU_D_TGM') + "ACIER = DEFI_MATERIAU(ELAS=_F(E=210000.0, NU=0.3, RHO=7.85e-9), ECRO_LINE=_F(D_SIGM_EPSI=2100.0, SY=355.0))\n" + cara(True)
fl += "CMF = DEFI_COMPOR(GEOM_FIBRE=GF, MATER_SECT=ACIER, MULTIFIBRE=(" + ", ".join(f"_F(GROUP_FIBRE='F_{g}', MATER=ACIER, RELATION='ELAS')" for g in SEC) + "))\n"
fl += "CM = AFFE_MATERIAU(MAILLAGE=MA, AFFE=_F(TOUT='OUI', MATER=ACIER), AFFE_COMPOR=_F(TOUT='OUI', COMPOR=CMF))\n" + common + loads()
fl += f"""FS = DEFI_CONSTANTE(VALE={SREF:.4f})
LI1 = DEFI_LIST_REEL(DEBUT=0.0, INTERVALLE=_F(JUSQU_A=1.0, NOMBRE=1))
FR = DEFI_FONCTION(NOM_PARA='INST', VALE=(0.0, 0.0, 1.0, {SREF:.4f}))
RS = STAT_NON_LINE(MODELE=MO, CHAM_MATER=CM, CARA_ELEM=CARA,
    EXCIT=(_F(CHARGE=BLOQ), _F(CHARGE=POIDS), _F(CHARGE=CAB_P), _F(CHARGE=VENT, FONC_MULT=FR)),
    COMPORTEMENT=_F(RELATION='MULTIFIBRE', DEFORMATION='PETIT'), INCREMENT=_F(LIST_INST=LI1),
    )
SIG = CREA_CHAMP(TYPE_CHAM='ELGA_SIEF_R', OPERATION='EXTR', RESULTAT=RS, NOM_CHAM='SIEF_ELGA', INST=1.0)
ASSEMBLAGE(MODELE=MO, CHAM_MATER=CM, CARA_ELEM=CARA, CHARGE=BLOQ, NUME_DDL=CO('NU'),
           MATR_ASSE=(_F(MATRICE=CO('K'), OPTION='RIGI_MECA'), _F(MATRICE=CO('KG'), OPTION='RIGI_GEOM', SIEF_ELGA=SIG)))
FLA = CALC_MODES(MATR_RIGI=K, MATR_RIGI_GEOM=KG, TYPE_RESU='MODE_FLAMB', OPTION='BANDE',
                 CALC_CHAR_CRIT=_F(CHAR_CRIT=(-10.0, -0.1)), SOLVEUR_MODAL=_F(DIM_SOUS_ESPACE=60))
FLA = NORM_MODE(reuse=FLA, MODE=FLA, NORME='TRAN')
TF = RECU_TABLE(CO=FLA, NOM_PARA='CHAR_CRIT')
IMPR_TABLE(TABLE=TF, UNITE=8)
for k in range(1, 4):
    T = CREA_TABLE(RESU=_F(RESULTAT=FLA, NOM_CHAM='DEPL', TOUT='OUI', NOM_CMP=('DX', 'DY', 'DZ'), NUME_ORDRE=k))
    IMPR_TABLE(TABLE=T, UNITE=20+k, FORMAT='TABLEAU', SEPARATEUR=';')
FIN()
"""
open('pylone_flamb.comm', 'w').write(fl)
