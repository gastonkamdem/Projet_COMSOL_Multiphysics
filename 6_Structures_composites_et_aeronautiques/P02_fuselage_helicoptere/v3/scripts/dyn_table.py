import csv, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
S='/mnt/user-data/uploads/Projet_COMSOL_Multiphysic/P02_fuselage_helicoptere/v3/'
H={t:{r[1]:np.array([float(x) for x in r[2:]]) for r in csv.reader(open(S+f'hist_{t}.csv'),delimiter=';')} for t in 'IO'}
st='mat_rotor conge_mat palier_superieur palier_inferieur barres_suspension moyeu_rotor arbre_moteur supports_moteur commandes_vol arbre_anticouple moyeu_anticouple arbre_queue goussets'.split()
al='bati_transmission boite_transmission moteur patins reservoir sieges_pilotes sieges_passagers supports_sieges tableau_bord baie_avionique baie_electrique equipements_hydrauliques boite_renvoi_90'.split()
MAT={**{g:('Acier 4340',860,1000,260) for g in st},**{g:('Al 2024',325,470,100) for g in al}}
for g in 'cadre capotage cloison_arriere derive pales_anticouple plateforme_BTP poutre_queue raidisseurs stabilisateur cadres_poutre_queue'.split(): MAT[g]=('Carbone équivalent',400,600,160)
for g in 'verriere vitre_menton vitre_porte_av vitre_porte_ar'.split(): MAT[g]=('Acrylique',70,75,20)
MAT['cloison_pare_feu']=('Titane',880,950,400); MAT['plancher']=('Sandwich',60,70,25)
rows=[]
for g in H['I']:
    if g.startswith('depl') or g=='moyeu_rotor': continue
    m,Re,Rm,Se=MAT[g]; a=H['I'][g]; b=H['O'].get(g)
    def ev(x):
        mx,mn=x.max(),x.min(); sa,sm=(mx-mn)/2,(mx+mn)/2; return mx, Re/mx, 1/(sa/Se+sm/Rm)
    ri=ev(a); ro=ev(b)
    rows.append((g,m,*ri,*ro))
rows.sort(key=lambda r:-r[2]/MAT[r[0]][1])
with open('dynamique_I_O.csv','w') as f:
    f.write('piece;materiau;I_sigma_max_MPa;I_Re_sur_sigma;I_Goodman;O_sigma_max_MPa;O_Re_sur_sigma;O_Goodman\n')
    for r in rows: f.write(';'.join([r[0],r[1]]+[f'{v:.2f}' for v in r[2:]])+'\n')
for r in rows[:16]: print(f'{r[0]:24s} {r[2]:7.1f} {r[3]:5.2f} {r[4]:5.2f} | {r[5]:7.1f} {r[6]:5.2f} {r[7]:5.2f}')
for k in ('depl_boite_mm','depl_queue_mm','depl_plancher_mm'): print(k, H['I'][k].max().round(1), H['O'][k].max().round(1))
worse=[r[0] for r in rows if r[5]>r[2]*1.02 and r[5]>5]; print('PIRE en dyn:',worse,[ (r[0],round(r[2],1),round(r[5],1)) for r in rows if r[0] in worse])
# figure temporelle
t=np.arange(25)*0.00305*1000
fig,axs=plt.subplots(2,3,figsize=(14,7.5),dpi=120)
for ax,(g,lab) in zip(axs.flat,[('mat_rotor','Mât rotor (acier)'),('barres_suspension','Barres de suspension (acier)'),('cadre','Cadres (carbone)'),('plateforme_BTP','Plateforme de boîte (carbone)'),('patins','Patins (Al 2024)'),('poutre_queue','Poutre de queue (carbone)')]):
    ax.plot(t,H['I'][g],color='#c0392b',lw=2.2,label='Initial'); ax.plot(t,H['O'][g],color='#1b7f3b',lw=2.2,label='Optimisé')
    ax.set_title(lab,fontsize=11); ax.set_xlabel('t (ms) — 2 passages de pale'); ax.set_ylabel('σ VM max (MPa)'); ax.grid(alpha=.3); ax.set_ylim(0,None)
axs[0,0].legend()
fig.suptitle('Calcul COMSOL transitoire — contrainte maximale de chaque pièce en fonction du temps (mêmes charges)',fontsize=12)
plt.tight_layout(); plt.savefig('anim2/P02_dynamique_courbes.png')
