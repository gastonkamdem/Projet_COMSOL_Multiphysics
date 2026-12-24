"""Ciel derrière les vitres transparentes (rendu COMSOL, fond blanc)."""
import numpy as np, sys
from PIL import Image, ImageFilter
def sky(w,h,seed=3):
    rng=np.random.default_rng(seed)
    y=np.linspace(0,1,h)[:,None]
    top=np.array([70,130,200]); bot=np.array([190,215,240])
    img=(top*(1-y)+bot*y)[:,:,None].transpose(0,2,1).repeat(w,1).astype(float)
    # nuages : bruit basse fréquence
    n=np.zeros((h,w))
    for s,a in [(128,1),(64,0.5),(32,0.2)]:
        g=rng.random((h//s+2,w//s+2)); g=np.array(Image.fromarray((g*255).astype(np.uint8)).resize((w,h),Image.BICUBIC))/255
        n+=a*g
    n=(n-n.min())/(n.max()-n.min()); band=np.exp(-((y-0.62)/0.18)**2)
    c=np.clip((n-0.5)*2.5,0,1)*band; c=np.array(Image.fromarray((c*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(8)))/255.
    img=img*(1-c[:,:,None])+255*c[:,:,None]*0.97
    return img
def compose(src,dst):
    a=np.array(Image.open(src).convert('RGB')).astype(float)
    h,w,_=a.shape; s=sky(w,h)
    br=a.mean(2); sat=a.max(2)-a.min(2)
    m=((br>228)&(sat<30)).astype(np.uint8)*255
    m=np.array(Image.fromarray(m).filter(ImageFilter.GaussianBlur(1.2)))/255.
    out=a*(1-m[:,:,None])+(0.85*s+0.15*a)*m[:,:,None]
    Image.fromarray(out.clip(0,255).astype(np.uint8)).save(dst)
if __name__=='__main__': compose(sys.argv[1],sys.argv[2])
