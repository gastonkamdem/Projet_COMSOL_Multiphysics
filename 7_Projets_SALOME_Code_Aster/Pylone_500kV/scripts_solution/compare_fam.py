"""Ajuste les familles du modèle renforcé pour qu'aucune ne soit moins bonne que dans le modèle d'origine (taux à 40 m/s)."""
import subprocess, re, os
REF = {'MONT_A': 0.79, 'MONT_B': 0.59, 'MONT_C': 0.71, 'DIAG_A': 0.63, 'DIAG_B': 0.75, 'DIAG_C': 0.85, 'HORIZ_A': 0.78, 'HORIZ_C': 0.83, 'DIAPH': 0.28, 'CONS_M': 0.5, 'CONS_T': 0.54, 'POINTE': 0.27}
CAT = [(60, 6), (70, 7), (80, 8), (90, 9), (100, 10), (110, 10), (120, 12), (130, 12), (150, 15), (160, 16), (180, 18), (200, 20), (200, 24), (250, 25), (250, 28)]
env = dict(os.environ, PATH='/opt/aster/bin:' + os.environ['PATH'])
for it in range(8):
    subprocess.run('python3 mesh_pylone.py > /dev/null && python3 gen_comm.py > /dev/null && run_aster lin.export > run.log 2>&1', shell=True, env=env)
    out = subprocess.run('python3 vcrit.py', shell=True, capture_output=True, text=True).stdout
    fam = eval(out.strip().split('\n')[-1].split(':', 1)[1]); vc = re.search(r'V = ([\d.]+) m/s', out).group(1)
    t = open('sections.py').read(); SEC = eval(re.search(r'SEC = (\{.*?\})', t, re.S).group(1))
    worse = [g for g in REF if fam[g] > REF[g] + 0.005]
    print(it, 'Vcrit', vc, 'moins bonnes :', {g: (fam[g], REF[g]) for g in worse})
    if not worse: break
    for g in worse:
        k = CAT.index(tuple(SEC[g])); SEC[g] = CAT[min(k+1, len(CAT)-1)]
    t = re.sub(r'SEC = \{.*?\}', 'SEC = ' + repr(SEC), t, flags=re.S); open('sections.py', 'w').write(t)
print(open('sections.py').read().split('\n')[2]); print(out.split('\n')[-2])
