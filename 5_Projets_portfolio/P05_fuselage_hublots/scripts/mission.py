import numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
t=np.linspace(0,100,1001)   # min
alt=np.interp(t,[0,5,25,80,95,100],[0,0,11600,11600,0,0])
def isa(h):
    T=np.where(h<11000,288.15-0.0065*h,216.65); p=np.where(h<11000,101325*(T/288.15)**5.2559,22632*np.exp(-(h-11000)/6341.6)); return T,p
T,p=isa(alt)
cab=np.minimum(alt,2438); _,pc=isa(cab)            # cabine 8000 ft maxi
dP=(pc-p)/1e5
V=np.interp(t,[0,5,6,25,80,95,99,100],[0,0,80,230,230,80,70,0])
q=0.5*(p/(287*T))*V**2/1e3
nz=1+np.where((t>25)&(t<80),0.08*np.sin(2*np.pi*t/1.7)+0.04*np.sin(2*np.pi*t/0.37),0)
fig,ax=plt.subplots(4,1,figsize=(11,9),sharex=True)
ax[0].plot(t,alt/1000,color="#1f4fbf",lw=2); ax[0].set_ylabel("Altitude (km)")
ax[1].plot(t,dP,color="#c62828",lw=2); ax[1].set_ylabel("ΔP cabine (bar)"); ax[1].text(50,0.45,"cycle sol-air-sol : 1 cycle de fatigue par vol",ha="center",color="#c62828")
ax[2].plot(t,q,color="#e08a00",lw=2); ax[2].set_ylabel("Pression\ndynamique (kPa)")
ax[3].plot(t,nz,color="#1b8a3a",lw=1); ax[3].set_ylabel("Facteur de\ncharge (g)"); ax[3].set_xlabel("Temps de vol (min)"); ax[3].text(52,1.16,"rafales : petits cycles superposés",ha="center",color="#1b8a3a")
for a in ax: a.spines[["top","right"]].set_visible(False); a.grid(alpha=.3)
fig.suptitle("Ce que voit le fuselage pendant un vol (profil type monocouloir, croisière à 38 000 ft)")
fig.tight_layout(); fig.savefig("P05_mission.png",dpi=110)
print("dPmax=%.3f bar  q=%.2f kPa  Text=%.1f C"%(dP.max(),q.max(),T.min()-273.15))
