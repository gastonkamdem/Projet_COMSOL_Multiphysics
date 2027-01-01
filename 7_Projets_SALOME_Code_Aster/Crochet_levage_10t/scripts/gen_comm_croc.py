"""Fichier de commandes Code_Aster du crochet CMU 10 t : épreuve 2 x CMU (196,2 kN) puis déchargement.
mode 'contact' : la barre (Ø80) descend et appuie sur le bec par contact ; mode 'force' : même effort réparti sur la zone d'appui."""
import sys, math, numpy as np, gmsh
kind, mode, DMAX = sys.argv[1], sys.argv[2], float(sys.argv[3])
FDEMI = 196.2e3 / 2                          # N : charge d'épreuve sur le demi-modèle (plan de symétrie z = 0)
XC, YC, RZ = 0.0, -20.0, 44.0                # zone d'appui : faces du bec à moins de 44 mm de l'axe de la barre Ø80
# aire de la zone d'appui (calculée sur le maillage, triangles du groupe BEC dont les 3 sommets sont dans la zone)
gmsh.initialize(); gmsh.option.setNumber('General.Terminal', 0); gmsh.open(f'crochet_{kind}.msh')
tag = [t for d, t in gmsh.model.getPhysicalGroups(2) if gmsh.model.getPhysicalName(2, t) == 'BEC'][0]
A = 0.0
for e in gmsh.model.getEntitiesForPhysicalGroup(2, tag):
    _, _, nodes = gmsh.model.mesh.getElements(2, e)
    nd = nodes[0].reshape(-1, 6)[:, :3]
    for tri in nd:
        P = np.array([gmsh.model.mesh.getNode(int(n))[0] for n in tri])
        if np.all(np.hypot(P[:, 0] - XC, P[:, 1] - YC) <= RZ):
            A += 0.5 * np.linalg.norm(np.cross(P[1] - P[0], P[2] - P[0]))
gmsh.finalize()
print('aire zone appui (demi) mm2 :', round(A, 1))
contact = mode == 'contact'
grp = "('CROCHET', 'AXE', 'MAIT', 'ESCL')" if contact else "('CROCHET', 'PATCH')"
s = f"""# Crochet CMU 10 t, section {kind}, charge par {'axe en contact' if contact else 'force répartie'} - Code_Aster
DEBUT(LANG='FR')
MA = LIRE_MAILLAGE(FORMAT='ASTER', UNITE=20)
MA = DEFI_GROUP(reuse=MA, MAILLAGE=MA, CREA_GROUP_NO=_F(GROUP_MA=('OEIL', 'SYM', 'AXE_SYM', 'AXE_BOUT')))
MA = DEFI_GROUP(reuse=MA, MAILLAGE=MA, CREA_GROUP_NO=(
    _F(NOM='BOUT_BEC', OPTION='ENV_SPHERE', POINT=(95.0, 0.0, 0.0), RAYON=18.0, PRECISION=18.0),
    _F(NOM='INTRADOS', OPTION='ENV_SPHERE', POINT=(0.0, -60.0, 0.0), RAYON=1.0, PRECISION=1.0)))
MA = DEFI_GROUP(reuse=MA, MAILLAGE=MA, CREA_GROUP_MA=_F(NOM='ZONE', OPTION='CYLINDRE', POINT=({XC}, {YC}, 0.0),
    VECT_NORMALE=(0.0, 0.0, 1.0), RAYON={RZ}, CRIT_NOEUD='TOUS'))
MA = DEFI_GROUP(reuse=MA, MAILLAGE=MA, CREA_GROUP_MA=_F(NOM='PATCH', INTERSEC=('ZONE', 'BEC')))
# surfaces de contact réduites à la zone utile : bas du bec (maître) et moitié basse de l'axe (esclave)
MA = DEFI_GROUP(reuse=MA, MAILLAGE=MA, CREA_GROUP_MA=(
    _F(NOM='ZC', OPTION='CYLINDRE', POINT=({XC}, {YC}, 0.0), VECT_NORMALE=(0.0, 0.0, 1.0), RAYON=60.0, CRIT_NOEUD='AU_MOINS_UN'),
    _F(NOM='ZB', OPTION='BANDE', POINT=(0.0, {YC} - 20.0, 0.0), VECT_NORMALE=(0.0, 1.0, 0.0), DIST=20.1, CRIT_NOEUD='AU_MOINS_UN')))
MA = DEFI_GROUP(reuse=MA, MAILLAGE=MA, CREA_GROUP_MA=(_F(NOM='MAIT', INTERSEC=('ZC', 'BEC')), _F(NOM='ESCL', INTERSEC=('ZB', 'AXE_S'))))
MO = AFFE_MODELE(MAILLAGE=MA, AFFE=_F(GROUP_MA={grp}, PHENOMENE='MECANIQUE', MODELISATION='3D'))
MA = MODI_MAILLAGE(reuse=MA, MAILLAGE=MA, ORIE_PEAU=_F(GROUP_MA_PEAU={"('MAIT', 'ESCL')" if contact else "('PATCH',)"}))
# crochet : acier 34CrMo4 trempé-revenu, Re = 550 MPa, écrouissage linéaire 2000 MPa ; axe 42CrMo4 élastique
ACIER = DEFI_MATERIAU(ELAS=_F(E=210000.0, NU=0.3), ECRO_LINE=_F(D_SIGM_EPSI=2000.0, SY=550.0))
AXEM = DEFI_MATERIAU(ELAS=_F(E=210000.0, NU=0.3))
CM = AFFE_MATERIAU(MAILLAGE=MA, AFFE=(_F(GROUP_MA='CROCHET', MATER=ACIER),{" _F(GROUP_MA='AXE', MATER=AXEM)," if contact else ''}))
BLOQ = AFFE_CHAR_MECA(MODELE=MO, DDL_IMPO=(_F(GROUP_NO='OEIL', DX=0, DY=0, DZ=0), _F(GROUP_NO='SYM', DZ=0)))
"""
if contact:
    s += f"""AXB = AFFE_CHAR_MECA(MODELE=MO, DDL_IMPO=(_F(GROUP_NO='AXE_SYM', DZ=0), _F(GROUP_NO='AXE_BOUT', DX=0)))
TIR = AFFE_CHAR_MECA(MODELE=MO, DDL_IMPO=_F(GROUP_NO='AXE_BOUT', DY=-1.0))   # descente imposée de la barre (x FD)
# descente DMAX = {DMAX} mm (calée sur la raideur du calcul 'force' pour atteindre ~196 kN), puis retour à 0
FD = DEFI_FONCTION(NOM_PARA='INST', VALE=(0.0, 0.0, 1.0, {DMAX}, 2.0, 0.0))
CONT = DEFI_CONTACT(MODELE=MO, FORMULATION='DISCRETE', ZONE=_F(GROUP_MA_MAIT='MAIT', GROUP_MA_ESCL='ESCL', ALGO_CONT='CONTRAINTE'))
EXC = (_F(CHARGE=BLOQ), _F(CHARGE=AXB), _F(CHARGE=TIR, FONC_MULT=FD))
"""
else:
    s += f"""PRESS = AFFE_CHAR_MECA(MODELE=MO, FORCE_FACE=_F(GROUP_MA='PATCH', FY={-FDEMI / A:.5f}))   # {FDEMI:.0f} N / {A:.1f} mm2
FD = DEFI_FONCTION(NOM_PARA='INST', VALE=(0.0, 0.0, 1.0, 1.0, 2.0, 0.0))
EXC = (_F(CHARGE=BLOQ), _F(CHARGE=PRESS, FONC_MULT=FD))
"""
s += f"""L = DEFI_LIST_REEL(DEBUT=0.0, INTERVALLE={"(_F(JUSQU_A=0.8, NOMBRE=8), _F(JUSQU_A=1.0, NOMBRE=4), _F(JUSQU_A=2.0, NOMBRE=4))" if contact else "(_F(JUSQU_A=1.0, NOMBRE=20), _F(JUSQU_A=2.0, NOMBRE=10))"})
LI = DEFI_LIST_INST(DEFI_LIST=_F(LIST_INST=L), ECHEC=_F(SUBD_NIVEAU=6))
RES = STAT_NON_LINE(MODELE=MO, CHAM_MATER=CM, EXCIT=EXC, {"CONTACT=CONT," if contact else ''}
    COMPORTEMENT=(_F(GROUP_MA='CROCHET', RELATION='VMIS_ISOT_LINE'),{" _F(GROUP_MA='AXE', RELATION='ELAS')," if contact else ''}),
    INCREMENT=_F(LIST_INST=LI), NEWTON=_F(REAC_ITER=1), CONVERGENCE=_F(ITER_GLOB_MAXI=40), SOLVEUR=_F(METHODE='MUMPS'))
RES = CALC_CHAMP(reuse=RES, RESULTAT=RES, CRITERES='SIEQ_NOEU', VARI_INTERNE='VARI_NOEU', FORCE='REAC_NODA', GROUP_MA='CROCHET')
T = POST_RELEVE_T(ACTION=(
    _F(OPERATION='EXTRACTION', INTITULE='REAC_OEIL', RESULTAT=RES, NOM_CHAM='REAC_NODA', GROUP_NO='OEIL', RESULTANTE='DY'),
    _F(OPERATION='MOYENNE', INTITULE='BOUT_BEC', RESULTAT=RES, NOM_CHAM='DEPL', GROUP_NO='BOUT_BEC', NOM_CMP=('DX', 'DY'))))
IMPR_TABLE(TABLE=T, UNITE=8)
T2 = POST_RELEVE_T(ACTION=(
    _F(OPERATION='EXTREMA', INTITULE='VMIS', RESULTAT=RES, NOM_CHAM='SIEQ_NOEU', NOM_CMP='VMIS', GROUP_MA='CROCHET'),
    _F(OPERATION='EXTREMA', INTITULE='P', RESULTAT=RES, NOM_CHAM='VARI_NOEU', NOM_CMP='V1', GROUP_MA='CROCHET')))
IMPR_TABLE(TABLE=T2, UNITE=8, FILTRE=_F(NOM_PARA='EXTREMA', VALE_K='MAX'))
IMPR_RESU(FORMAT='MED', UNITE=80, RESU=_F(RESULTAT=RES, NOM_CHAM=('DEPL', 'SIEQ_NOEU', 'VARI_NOEU')))
FIN()
"""
open(f'crochet_{kind}_{mode}.comm', 'w').write(s)
open(f'crochet_{kind}_{mode}.export', 'w').write(f"""P time_limit 7000
P memory_limit 6000
P ncpus 2
P mpi_nbcpu 1
F comm /home/claude/croc/crochet_{kind}_{mode}.comm D 1
F mail /home/claude/croc/crochet_{kind}.mail D 20
F mess /home/claude/croc/{kind}_{mode}.mess R 6
F resu /home/claude/croc/{kind}_{mode}.resu R 8
F rmed /home/claude/croc/{kind}_{mode}.rmed R 80
""")
