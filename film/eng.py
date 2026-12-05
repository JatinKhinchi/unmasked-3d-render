import os,numpy as np,cv2,subprocess,math,random
from PIL import Image,ImageDraw,ImageFont
W,H,FPS=int(os.environ.get('RW',1920)),int(os.environ.get('RH',1080)),24
HERE=os.path.dirname(os.path.abspath(__file__))
def svg2np(svg,w,h,name):
    p=f'{HERE}/cache/{name}.svg';os.makedirs(f'{HERE}/cache',exist_ok=True);open(p,'w').write(svg)
    subprocess.run(['rsvg-convert','-w',str(w),'-h',str(h),'-o',p[:-4]+'.png',p],check=True)
    im=np.array(Image.open(p[:-4]+'.png').convert('RGBA'));return im
def ease(x):x=min(max(x,0),1);return x*x*(3-2*x)
def lerp(a,b,x):return a+(b-a)*x
def kfv(kfs,t):
    # kfs list of (t,val) ; smooth
    if t<=kfs[0][0]:return kfs[0][1]
    for (t0,v0),(t1,v1) in zip(kfs,kfs[1:]):
        if t<=t1:return lerp(v0,v1,ease((t-t0)/(t1-t0)))
    return kfs[-1][1]
def blit(dst,src,tx,ty,s=1.0,rot=0,alpha=1.0,pivot=None):
    h,w=src.shape[:2]
    px,py=pivot if pivot else (w/2,h/2)
    M=cv2.getRotationMatrix2D((px,py),rot,s)
    M[0,2]+=tx-px;M[1,2]+=ty-py
    # bounding box
    pts=np.array([[0,0,1],[w,0,1],[w,h,1],[0,h,1]]).T;q=(M@pts)
    x0,y0=int(max(q[0].min(),0)),int(max(q[1].min(),0));x1,y1=int(min(q[0].max()+1,W)),int(min(q[1].max()+1,H))
    if x1<=x0 or y1<=y0:return
    M2=M.copy();M2[0,2]-=x0;M2[1,2]-=y0
    r=cv2.warpAffine(src,M2,(x1-x0,y1-y0),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=(0,0,0,0))
    a=(r[...,3:4].astype(np.float32)/255)*alpha
    roi=dst[y0:y1,x0:x1]
    roi[:]=roi*(1-a)+r[...,:3]*a
_fonts={}
def font(sz):
    if sz not in _fonts:_fonts[sz]=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf',sz)
    return _fonts[sz]
def label_img(txt,sz=46,col=(255,255,255)):
    f=font(sz);d=ImageDraw.Draw(Image.new('RGBA',(10,10)));bb=d.textbbox((0,0),txt,font=f)
    w,h=bb[2]-bb[0]+60,bb[3]-bb[1]+40
    im=Image.new('RGBA',(w,h),(0,0,0,0));dd=ImageDraw.Draw(im)
    dd.rounded_rectangle((0,0,w-1,h-1),14,fill=(8,10,16,170))
    dd.rectangle((0,0,6,h-1),fill=(230,170,60,255))
    dd.text((30-bb[0],20-bb[1]),txt,font=f,fill=col+(255,))
    return np.array(im)
class Layer:
    def __init__(s,img,depth=1.0,ox=0,oy=0):s.img=img;s.d=depth;s.ox=ox;s.oy=oy
def vignette():
    y,x=np.mgrid[0:H,0:W];r=np.sqrt(((x-W/2)/(W/2))**2+((y-H/2)/(H/2))**2)
    return (1-0.38*np.clip(r-0.45,0,1)**1.4)[...,None].astype(np.float32)
VIG=vignette()
def finish(fr,t,seed=0,bloom=0.18,tint=(1,1,1)):
    f=fr.astype(np.float32)
    sm=cv2.resize(f,(W//4,H//4),interpolation=cv2.INTER_AREA);hi=np.clip(sm-170,0,None)
    hi=cv2.GaussianBlur(hi,(0,0),6);f+=cv2.resize(hi,(W,H))*bloom*2.2
    f*=VIG;f*=np.array(tint,np.float32)
    rng=np.random.RandomState(int(t*FPS)+seed);f+=rng.randn(H,W,1).astype(np.float32)*3.2
    return np.clip(f,0,255).astype(np.uint8)
