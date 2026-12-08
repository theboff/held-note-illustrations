from PIL import Image, ImageFilter
import numpy as np
def make(src,out,feather=100,gain=1.5,floor=0.10,blank=(),hard=(0,0,0,0)):
    im=Image.open(src).convert('L'); a=np.array(im).astype(float); H,W=a.shape
    bg=np.array(im.resize((24,24),Image.BILINEAR).resize(im.size,Image.BICUBIC)).astype(float)
    bg=np.maximum(bg,np.percentile(a,75))
    al=np.clip((1-np.clip(a/bg,0,1)-floor)*gain,0,1)
    yy,xx=np.mgrid[0:H,0:W]
    d=np.minimum(np.minimum(xx,W-1-xx),np.minimum(yy,H-1-yy)).astype(float)
    ramp=np.clip((d-8)/feather,0,1); ramp=ramp*ramp*(3-2*ramp)   # smoothstep fade near the picture edge
    al*=ramp
    ml,mr,mt,mb=hard
    if ml: al[:,:ml]=0
    if mr: al[:,-mr:]=0
    if mt: al[:mt,:]=0
    if mb: al[-mb:,:]=0
    for (x0,y0,x1,y1) in blank: al[y0:y1,x0:x1]=0
    al=np.where(al<0.06,0,al)
    from scipy import ndimage as ndi
    lab,n=ndi.label(ndi.binary_dilation(al>0.12,iterations=6))
    if n>1:
        areas=ndi.sum(np.ones_like(al),lab,range(1,n+1)); big=areas.max()
        keep=np.zeros(n+1,bool); keep[1:]=areas>=big*0.03     # drop signatures and stray specks
        al=np.where(keep[lab],al,0)
    A=(al*255).astype('uint8')
    rgba=np.zeros(a.shape+(4,),dtype='uint8'); rgba[...,0]=28;rgba[...,1]=26;rgba[...,2]=24;rgba[...,3]=A
    img=Image.fromarray(rgba,'RGBA')
    bb=Image.fromarray(A).point(lambda v:255 if v>40 else 0).filter(ImageFilter.MaxFilter(9)).getbbox()
    p=16; bb=(max(0,bb[0]-p),max(0,bb[1]-p),min(W,bb[2]+p),min(H,bb[3]+p))
    c=img.crop(bb); c.save(out); return c
