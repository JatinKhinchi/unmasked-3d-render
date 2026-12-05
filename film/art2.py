from base import *
from PIL import ImageFilter
class Cv:
    def __init__(s,w,h,ss=2):
        s.w,s.h,s.ss=w,h,ss;s.im=Image.new('RGBA',(w*ss,h*ss),(0,0,0,0));s.d=ImageDraw.Draw(s.im)
    def P(s,pts,fill):s.d.polygon([(x*s.ss,y*s.ss) for x,y in pts],fill=fill)
    def Rr(s,x0,y0,x1,y1,fill,r=0):
        if r:s.d.rounded_rectangle((x0*s.ss,y0*s.ss,x1*s.ss,y1*s.ss),r*s.ss,fill=fill)
        else:s.d.rectangle((x0*s.ss,y0*s.ss,x1*s.ss,y1*s.ss),fill=fill)
    def E(s,x0,y0,x1,y1,fill):s.d.ellipse((x0*s.ss,y0*s.ss,x1*s.ss,y1*s.ss),fill=fill)
    def Ln(s,pts,fill,w=2):s.d.line([(x*s.ss,y*s.ss) for x,y in pts],fill=fill,width=int(w*s.ss),joint='curve')
    def T(s,x,y,txt,sz,fill,anchor='la'):
        f=ImageFont.truetype(FONTS[2] if os.path.exists(FONTS[2]) else FONTS[0],int(sz*s.ss));s.d.text((x*s.ss,y*s.ss),txt,font=f,fill=fill,anchor=anchor)
    def out(s,blur=0):
        im=s.im.resize((s.w,s.h),Image.LANCZOS)
        if blur:im=im.filter(ImageFilter.GaussianBlur(blur))
        return np.array(im)
def rgba(c,a=255):
    if isinstance(c,str):return hx(c)+(a,)
    return tuple(c)+(a,) if len(c)==3 else tuple(c)
def mix(c1,c2,k):
    a,b=hx(c1),hx(c2);return '#%02x%02x%02x'%tuple(int(a[i]*(1-k)+b[i]*k) for i in range(3))
def ridge(seed,w,h,c_top,c_bot,rough=0.5,base=0.55,snow=False,name=None):
    r=R(seed);y0=h*base;pts=[(0,h),(0,y0)];x=0;y=y0
    while x<w-120:
        x+=r.uniform(40,200)*(1.1-rough*0.4);y=max(h*0.08,min(h*0.92,y+r.uniform(-1,1)*h*0.22*rough));pts.append((min(x,w-80),y))
    pts+=[(w,y0),(w,h)]
    m=Image.new('L',(w*2,h*2),0);ImageDraw.Draw(m).polygon([(a*2,b*2) for a,b in pts],fill=255)
    g=np.zeros((h*2,w*2,3),np.float32);t=np.linspace(0,1,h*2)[:,None,None];g[:]=np.array(hx(c_top))*(1-t)+np.array(hx(c_bot))*t
    ma=np.array(m)[...,None].astype(np.float32)/255
    out=np.concatenate([g,ma*255],2).astype(np.uint8);return cv2.resize(out,(w,h),interpolation=cv2.INTER_AREA)
def houses(seed,w,h,wall=('#b89a6f','#a07f55','#c9ab7c','#9c8a6a'),roof='#6f5a40',night=False,tall=False):
    r=R(seed);cv=Cv(w,h);x=r.uniform(0,40)
    while x<w-60:
        bw=r.uniform(130,260);bh=r.uniform(h*0.36,h*(0.7 if tall else 0.55));col=r.choice(wall);top=h-bh
        cv.Rr(x,top,x+bw,h,rgba(col));cv.Rr(x,top,x+bw,top+10,rgba(mix(col,'#000000',.35)))
        if r.random()<.5:cv.Rr(x+bw*0.1,top-22,x+bw*0.5,top,rgba(mix(col,'#000000',.15)))
        cv.Rr(x+bw*0.14,h-bh*0.46,x+bw*0.14+bw*0.2,h,rgba(mix(col,'#000000',.55)),r=6)
        for i in range(r.choice([1,2,3])):
            wx=x+bw*0.5+i*bw*0.2;wy=top+bh*0.22
            lit=night and r.random()<.6
            cv.Rr(wx,wy,wx+bw*0.12,wy+bh*0.2,rgba('#ffd27a' if lit else mix(col,'#000000',.6)))
        if r.random()<.35:cv.Ln([(x+bw*0.7,top),(x+bw*0.7,top-60)],rgba('#3a3a3a'),3)
        x+=bw+r.uniform(-20,30)
    return cv.out()
def trees(seed,w,h,col='#2f4a2c',trunk='#4a3626',n=None):
    r=R(seed);cv=Cv(w,h);x=r.uniform(0,60)
    while x<w-40:
        th=r.uniform(h*0.5,h*0.95);tw=r.uniform(50,120)
        cv.Rr(x+tw*0.45,h-th*0.45,x+tw*0.55,h,rgba(trunk))
        for k in range(3):cv.E(x+r.uniform(-8,8),h-th+k*th*0.1,x+tw+r.uniform(-8,8),h-th*0.45-k*th*0.0+th*0.1,rgba(mix(col,'#ffffff',r.uniform(0,.12))))
        x+=tw*r.uniform(0.7,1.8)
    return cv.out()
def field(seed,w,h,cols=('#7a8f3c','#8aa047','#6c8236')):
    r=R(seed);cv=Cv(w,h);
    for i in range(0,h,14):
        cv.Rr(0,i,w,i+14,rgba(cols[(i//14)%len(cols)]))
    return cv.out()
def brickwall(w,h,base='#8a5a42',mortar='#4a3a32',seed=1,bw=110,bh=48):
    r=R(seed);cv=Cv(w,h,ss=1);cv.Rr(0,0,w,h,rgba(mortar))
    for j,y in enumerate(range(0,h,bh)):
        off=(bw//2)*(j%2)
        for x in range(-bw,w+bw,bw):
            c=mix(base,r.choice(['#000000','#ffffff','#a06040']),r.uniform(0,.18))
            cv.Rr(x+off+3,y+3,x+off+bw-3,y+bh-3,rgba(c))
    return cv.out()
def clouds(seed,w,h,col='#ffffff',n=8,op=.7,blur=14):
    r=R(seed);cv=Cv(w,h)
    for _ in range(n):
        rx=r.uniform(120,320);cx,cy=r.uniform(rx,w-rx),r.uniform(h*0.25,h*0.75)
        for k in range(5):
            kx=cx+r.uniform(-rx*.7,rx*.7);ky=cy+r.uniform(-20,20);cv.E(kx-rx*.5,ky-rx*.14,kx+rx*.5,ky+rx*.14,rgba(col,int(255*op)))
    return cv.out(blur=blur)
def glowimg(r,col,name=None):
    y,x=np.mgrid[-r:r,-r:r];d=np.sqrt(x*x+y*y)/r;a=np.clip(1-d,0,1)**2
    im=np.zeros((2*r,2*r,4),np.uint8);im[...,:3]=hx(col);im[...,3]=(a*255).astype(np.uint8);return im
def pole(h=900,w=80,col='#2a2622'):
    cv=Cv(w,h);cv.Rr(w/2-5,0,w/2+5,h,rgba(col));cv.Rr(4,60,w-4,70,rgba(col));cv.Rr(10,100,w-10,108,rgba(col));return cv.out()
