"""Dimensionnement itératif des familles de cornières pour le vent de projet (40 m/s, rafale 3 s) :
chaque famille est ajustée au plus petit profil du catalogue dont le taux de travail reste <= 0,85."""
import subprocess, re, json, os
CAT = [(60, 6), (70, 7), (80, 8), (90, 9), (100, 10), (110, 10), (120, 12), (130, 12), (150, 15), (160, 16), (180, 18), (200, 20), (200, 24), (250, 25), (250, 28)]
env = dict(os.environ, PATH='/opt/aster/bin:' + os.environ['PATH'])
for it in range(10):
    subprocess.run('python3 mesh_pylone.py > /dev/null && python3 gen_comm.py > /dev/null && run_aster lin.export > run.log 2>&1', shell=True, env=env)
    out = subprocess.run('python3 vcrit.py', shell=True, capture_output=True, text=True).stdout
    fam = eval(out.strip().split('\n')[-1].split(':', 1)[1]); vc = re.search(r'V = ([\d.]+) m/s', out).group(1)
    t = open('sections.py').read(); SEC = eval(re.search(r'SEC = (\{.*?\})', t, re.S).group(1))
    changed = False
    for g, u in fam.items():
        k = CAT.index(tuple(SEC[g])) if tuple(SEC[g]) in CAT else 0
        if u > 0.85 and k < len(CAT)-1: SEC[g] = CAT[k+1]; changed = True
        elif u < 0.45 and k > 0 and g not in ('DIAPH', 'POINTE', 'CONS_T'): SEC[g] = CAT[k-1]; changed = True
    print(it, 'Vcrit', vc, fam)
    if not changed: break
    t = re.sub(r'SEC = \{.*?\}', 'SEC = ' + repr(SEC), t, flags=re.S); open('sections.py', 'w').write(t)
print(open('sections.py').read().split('\n')[3])
