import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from PIL import Image
im=Image.open('/mnt/user-data/uploads/Projet_COMSOL_Multiphysic/_maillages/p04_bc.png').convert('RGB')
f,ax=plt.subplots(figsize=(12,11),dpi=100); ax.imshow(im); ax.axis('off')
L=[((340,236),'Tourillon Ø 100 (articulation sur la voilure)',(20,120)),((430,380),'Fût Ø 140 × 10 (cylindre de l\'amortisseur)',(20,240)),((415,445),'Collier des contrefiches',(20,400)),
   ((600,250),'Contrefiche latérale Ø 70 × 8',(640,180)),((650,190),'Contrefiche de traînée Ø 70 × 8',(660,60)),((430,640),'Tige coulissante Ø 118 × 10',(620,520)),
   ((385,700),'Compas (anti-rotation de la tige)',(10,640)),((380,800),'Essieu Ø 80',(10,800)),((520,830),'Jantes Ø 400 (aluminium)',(650,700)),((560,950),'Pneus Ø 760 × 200',(650,1020))]
for xy,t,xt in L:
    ax.plot(*xy,'o',ms=8,mfc='#1f3a93',mec='w')
    ax.annotate(t,xy=xy,xytext=xt,fontsize=12,weight='bold',bbox=dict(boxstyle='round,pad=0.3',fc='white',ec='#1f3a93',lw=1.8),arrowprops=dict(arrowstyle='-',color='#1f3a93',lw=1.5))
ax.set_ylim(1100,0); plt.tight_layout(); plt.savefig('/home/claude/projet_comsol_multiphysics/2_Dynamique_et_vibrations/P04_train_atterrissage/results/P04_modele_3D.png',bbox_inches='tight'); print('ok')
