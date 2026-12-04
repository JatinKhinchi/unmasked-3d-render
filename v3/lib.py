import os,sys,json
os.environ['RW']='1920';os.environ['RH']='1080'
V3=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,V3)
from art import *
import eng
W,H,FPS=eng.W,eng.H,24
FONTS=[os.path.join(V3,'Inter-Black.otf'),'/usr/share/fonts/opentype/inter/Inter-Black.otf','/usr/share/fonts/opentype/inter/Inter-Bold.otf']
class Cam:
    def __init__(s,x=0,y=0,z=1.0):s.x,s.y,s.z=x,y,z
C0=Cam()
def blit_add(dst,src,tx,ty,s=1.0,rot=0,alpha=1.0,pivot=None):
    tmp=np.zeros_like(dst);blit(tmp,src,tx,ty,s,rot,1.0,pivot);dst+=tmp*alpha
def put(fr,img,x,y,d=1.0,cam=C0,s=1.0,rot=0,alpha=1.0,pv=None,add=False):
    sx=W/2+(x-cam.x*d)*cam.z;sy=H/2+(y-cam.y*d)*cam.z;z=s*cam.z
    h,w=img.shape[:2]
    if (max(w,h)*z)<2:return
    r=max(w,h)*z*0.75
    if sx<-r or sx>W+r or sy<-r or sy>H+r:return
    (blit_add if add else blit)(fr,img,sx,sy,z,rot,alpha,pv)
_VG={}
def vgrad(fr,stops):
    k=repr(stops)
    if k not in _VG:
        ys=np.linspace(0,1,H);cols=np.array([[int(c[i:i+2],16) for i in (1,3,5)] for o,c in stops],np.float32);os_=[o for o,c in stops]
        _VG[k]=np.stack([np.interp(ys,os_,cols[:,j]) for j in range(3)],1)[:,None,:].astype(np.float32)
    fr[:]=_VG[k]
def L(name,svg,w,h):return S(svg,w,h,name)
def glow(r,col,name):
    return L(name,f'<svg xmlns="http://www.w3.org/2000/svg" width="{2*r}" height="{2*r}"><defs><radialGradient id="g"><stop offset="0" stop-color="{col}" stop-opacity="1"/><stop offset="1" stop-color="{col}" stop-opacity="0"/></radialGradient></defs><circle cx="{r}" cy="{r}" r="{r}" fill="url(#g)"/></svg>',2*r,2*r)
_FC={}
def _font(sz):
    if sz not in _FC:
        for p in FONTS:
            if os.path.exists(p):_FC[sz]=ImageFont.truetype(p,sz);break
    return _FC[sz]
_TX={}
def textimg(txt,sz,col=(255,255,255),stroke=None):
    k=(txt,sz,col,stroke)
    if k in _TX:return _TX[k]
    st=stroke if stroke is not None else max(4,sz//9);f=_font(sz);d=ImageDraw.Draw(Image.new('RGBA',(8,8)))
    bb=d.textbbox((0,0),txt,font=f,stroke_width=st);w,h=bb[2]-bb[0]+8,bb[3]-bb[1]+8
    im=Image.new('RGBA',(w,h),(0,0,0,0));dd=ImageDraw.Draw(im)
    dd.text((4-bb[0],4-bb[1]),txt,font=f,fill=col+(255,),stroke_width=st,stroke_fill=(0,0,0,255))
    _TX[k]=np.array(im);return _TX[k]
def backout(x):c=1.70158;x=min(max(x,0),1);return 1+(c+1)*(x-1)**3+c*(x-1)**2
def label(fr,txt,t,t0,t1,x,y,sz=84,col=(255,255,255),slam=False):
    if t<t0 or t>t1:return
    k=(t-t0)/0.30;k2=(t1-t)/0.22
    a=min(1,k*1.5,max(0,k2));sc=backout(k)*(1+(0.35*(1-min(k,1)) if slam else 0))
    if sc<=0.01:return
    blit(fr,textimg(txt,sz,col),x,y+math.sin(t*3)*3,sc,0,a)
def shake(fr,a,t,hz=17):
    dx=int(math.sin(t*hz*6.28)*a);dy=int(math.cos(t*hz*5.1)*a*0.7);fr[:]=np.roll(np.roll(fr,dx,1),dy,0)
def put_char(fr,P,wx,gy,d,cam,base,t,**kw):
    x=W/2+(wx-cam.x*d)*cam.z;y=H/2+(gy-cam.y*d)*cam.z
    if x<-300 or x>W+300:return
    draw_char(fr,P,x,y,t,scale=base*cam.z,**kw)
def smoothcam(u,a,b):
    e=ease(u);return Cam(lerp(a[0],b[0],e),lerp(a[1],b[1],e),lerp(a[2],b[2],e))
# ------------ procedural art ------------
import functools
memo=functools.lru_cache(maxsize=None)
def rgba(h,w):return np.zeros((h,w,4),np.uint8)
def hexc(c):return tuple(int(c[i:i+2],16) for i in (1,3,5))
@memo
def skyline(name,w,h,seed,col='#0b1020',win=(255,205,120),dome=True,n=26,hmin=0.25,hmax=0.9,lit=0.18):
    r=random.Random(seed);im=rgba(h,w);c=hexc(col)+(255,);x=0
    while x<w:
        bw=r.randint(70,190);bh=int(h*r.uniform(hmin,hmax))
        cv2.rectangle(im,(x,h-bh),(x+bw,h),c,-1)
        kind=r.random()
        if dome and kind<0.2:
            cv2.ellipse(im,(x+bw//2,h-bh),(bw//2,int(bw*0.4)),0,180,360,c,-1);cv2.rectangle(im,(x+bw//2-3,h-bh-int(bw*0.4)-40),(x+bw//2+3,h-bh-int(bw*0.4)),c,-1)
        elif dome and kind<0.34:
            mx=x+bw-12;cv2.rectangle(im,(mx,h-bh-170),(mx+14,h-bh),c,-1);cv2.ellipse(im,(mx+7,h-bh-170),(11,18),0,180,360,c,-1);cv2.circle(im,(mx+7,h-bh-196),5,c,-1)
        for wy in range(h-bh+14,h-14,26):
            for wx in range(x+10,x+bw-12,22):
                if r.random()<lit:cv2.rectangle(im,(wx,wy),(wx+9,wy+13),win+(255,),-1)
        x+=bw+r.randint(0,14)
    return im
@memo
def brick(name,w,h,base=(120,70,52),seed=1,mortar=(70,60,56),bw=64,bh=26):
    r=np.random.RandomState(seed);im=np.zeros((h,w,3),np.uint8);im[:]=mortar
    for j,y in enumerate(range(0,h,bh)):
        off=0 if j%2==0 else bw//2
        for x in range(-off,w,bw):
            j2=r.randint(-14,14);c=tuple(int(max(0,min(255,v+j2+r.randint(-5,5)))) for v in base)
            cv2.rectangle(im,(x+2,y+2),(x+bw-2,y+bh-2),c,-1)
    out=np.dstack([im,np.full((h,w),255,np.uint8)]);return out
@memo
def concrete(w,h,base=(110,112,118),seed=2):
    r=np.random.RandomState(seed);n=r.randn(h//8+1,w//8+1).astype(np.float32);n=cv2.resize(n,(w,h),interpolation=cv2.INTER_CUBIC)
    im=np.clip(np.array(base,np.float32)+n[...,None]*7,0,255).astype(np.uint8);return np.dstack([im,np.full((h,w),255,np.uint8)])
@memo
def barbed(w,seed=1,h=90):
    r=random.Random(seed);im=rgba(h,w);pts=[(x,int(h/2+math.sin(x*0.05)*h*0.28)) for x in range(0,w,4)]
    cv2.polylines(im,[np.array(pts,np.int32)],False,(30,30,34,255),3,cv2.LINE_AA)
    pts2=[(x,int(h/2-math.sin(x*0.05)*h*0.28)) for x in range(0,w,4)];cv2.polylines(im,[np.array(pts2,np.int32)],False,(30,30,34,255),3,cv2.LINE_AA)
    for x in range(10,w,34):
        y=int(h/2+math.sin(x*0.05)*h*0.28);cv2.line(im,(x-7,y-7),(x+7,y+7),(30,30,34,255),3);cv2.line(im,(x-7,y+7),(x+7,y-7),(30,30,34,255),3)
    return im
@memo
def hills(name,w,h,seed,col1,col2,amp=0.5,rough=0.5):
    r=np.random.RandomState(seed);xs=np.arange(w);y=np.zeros(w)
    for k,(f,a) in enumerate([(1.0,1.0),(2.3,0.55),(5.1,0.28),(11.0,0.12)]):
        y+=a*np.sin(xs/w*2*np.pi*f*(1.4)+r.rand()*6.28)
    y=(y-y.min())/(y.max()-y.min());top=(h*(1-amp)+y*h*amp*0.9).astype(int)
    im=rgba(h,w);c1=np.array(hexc(col1),np.float32);c2=np.array(hexc(col2),np.float32)
    g=np.linspace(0,1,h)[:,None,None];col=(c1*(1-g)+c2*g).astype(np.uint8)
    col=np.broadcast_to(col,(h,w,3)).copy()
    mask=(np.arange(h)[:,None]>=top[None,:]);im[...,:3]=col;im[...,3]=mask*255;return im
@memo
def peaks(name,w,h,seed,col1,col2,snow=False):
    r=random.Random(seed);pts=[(0,h)];x=0;y=h*0.5
    while x<w:
        x+=r.uniform(120,300);y=max(h*0.1,min(h*0.85,y+r.uniform(-170,170)));pts.append((x,y))
    pts.append((w,h));im=rgba(h,w);arr=np.array(pts,np.int32)
    g=np.linspace(0,1,h)[:,None,None];c1=np.array(hexc(col1),np.float32);c2=np.array(hexc(col2),np.float32)
    col=np.broadcast_to((c1*(1-g)+c2*g).astype(np.uint8),(h,w,3)).copy();m=np.zeros((h,w),np.uint8);cv2.fillPoly(m,[arr],255)
    im[...,:3]=col;im[...,3]=m
    if snow:
        for (px,py) in pts[1:-1]:
            if py<h*0.4:cv2.fillPoly(im,[np.array([(px-60,py+70),(px,py),(px+60,py+70)],np.int32)],(235,240,250,255))
    return im
_RN={}
def rain(fr,t,n=320,ang=0.28,sp=1500,Ln=70,alpha=0.32,seed=1,col=(200,215,255)):
    rng=np.random.RandomState(seed);x0=rng.rand(n)*(W+800);y0=rng.rand(n)*H;ph=0.7+0.6*rng.rand(n)
    ov=np.zeros((H,W),np.float32)
    for i in range(n):
        y=(y0[i]+t*sp*ph[i])%(H+Ln)-Ln;x=(x0[i]-y*ang)%(W+800)-200
        cv2.line(ov,(int(x),int(y)),(int(x-ang*Ln),int(y+Ln)),1.0,1,cv2.LINE_AA)
    fr+=ov[...,None]*np.array(col,np.float32)*alpha
def flash(t,times,dur=0.45):
    v=0.0
    for T in times:
        d=t-T
        if 0<=d<dur:v=max(v,(1-d/dur)**2*(0.55+0.45*(1 if int(d*30)%3!=1 else 0.3)))
    return v
_BOLT={}
def bolt(seed,hh=760):
    if seed in _BOLT:return _BOLT[seed]
    r=random.Random(seed);im=rgba(hh+60,500);x=250;y=0;pts=[(x,y)]
    while y<hh:
        y+=r.randint(40,90);x+=r.randint(-60,60);pts.append((x,y))
    arr=np.array(pts,np.int32);g=np.zeros((hh+60,500),np.uint8)
    cv2.polylines(g,[arr],False,255,9,cv2.LINE_AA);gb=cv2.GaussianBlur(g,(0,0),14)
    cv2.polylines(g,[arr],False,255,4,cv2.LINE_AA)
    im[...,0]=np.clip(g.astype(int)+gb//2,0,255);im[...,1]=np.clip(g.astype(int)+gb//2,0,255);im[...,2]=255;im[...,3]=np.clip(gb*1.4+g,0,255)
    _BOLT[seed]=im;return im
def beam(fr,x,y,ang,length=1400,wid=0.20,alpha=0.35,col=(255,240,190)):
    ov=np.zeros((H,W),np.float32);a0,a1=ang-wid/2,ang+wid/2
    pts=np.array([(x,y),(x+length*math.cos(a0),y+length*math.sin(a0)),(x+length*math.cos(a1),y+length*math.sin(a1))],np.int32)
    cv2.fillPoly(ov,[pts],1.0);ov=cv2.GaussianBlur(ov,(0,0),20)
    fr+=ov[...,None]*np.array(col,np.float32)*alpha
def overlay_flash(fr,v,col=(210,225,255)):
    if v>0:fr+=np.array(col,np.float32)*v*0.55
# characters
def pilot(**k):
    d=dict(jacket='#4a5a3a',pants='#4a5a3a',skin='#d9a67e',hair='#1c1510',shirt='#6a7a50',tie='#4a5a3a',hat=False);d.update(k);return char_parts(**d)
def dark(**k):
    d=dict(jacket='#0a0d16',pants='#0a0d16',skin='#2a2f40',hair='#05060a',shirt='#12151f',tie='#0a0d16',shoe='#05060a');d.update(k);return char_parts(**d)
# region map
_C=None
def _load():
    global _C
    if _C is None:_C=json.load(open(V3+'/geo/countries.json'))['features']
    return _C
def _rings(g):
    if g['type']=='Polygon':return g['coordinates']
    if g['type']=='MultiPolygon':return [r for p in g['coordinates'] for r in p]
    return []
_MAPS={}
def regionmap(key,lon0,lon1,lat0,lat1,ppd,hl=None,land=(214,204,170),sea=(36,84,128),hlcol=(228,120,84)):
    if key in _MAPS:return _MAPS[key]
    w=int((lon1-lon0)*0.86*ppd);h=int((lat1-lat0)*ppd)
    P=lambda lo,la:(int((lo-lon0)*0.86*ppd),int((lat1-la)*ppd))
    im=np.zeros((h,w,3),np.uint8);yy=np.linspace(0,1,h)[:,None,None];im[:]=(np.array(sea)*(1-yy*0.4)).astype(np.uint8)
    hl=hl or {}
    for f in _load():
        nm=f['properties']['NAME'];col=hl.get(nm,land)
        for ring in _rings(f['geometry']):
            a=np.array([P(x,y) for x,y in ring],np.int32)
            if a[:,0].max()<-50 or a[:,0].min()>w+50 or a[:,1].max()<-50 or a[:,1].min()>h+50:continue
            cv2.fillPoly(im,[a],col);cv2.polylines(im,[a],True,(120,108,84),max(2,int(ppd/60)),cv2.LINE_AA)
    out=np.dstack([im,np.full((h,w),255,np.uint8)]);_MAPS[key]=(out,P);return _MAPS[key]
def route_draw(fr,P,pts,u,cam,x0,y0,col=(255,90,70),wid=8,d=1.0,dots=True):
    # P maps lon/lat -> map px ; map image is placed centered at (x0,y0)
    n=len(pts);tot=u*(n-1);seg=[]
    xy=[(P(*p)[0]+x0,P(*p)[1]+y0) for p in pts]
    for i in range(n-1):
        k=min(1,max(0,tot-i))
        if k<=0:break
        a,b=xy[i],xy[i+1];e=(a[0]+(b[0]-a[0])*k,a[1]+(b[1]-a[1])*k)
        seg.append((a,e))
    for a,b in seg:
        sa=(W/2+(a[0]-cam.x*d)*cam.z,H/2+(a[1]-cam.y*d)*cam.z);sb=(W/2+(b[0]-cam.x*d)*cam.z,H/2+(b[1]-cam.y*d)*cam.z)
        ov=fr.astype(np.uint8) if False else None
        cv2.line(fr,(int(sa[0]),int(sa[1])),(int(sb[0]),int(sb[1])),col,max(2,int(wid*cam.z)),cv2.LINE_AA)
    if seg:
        e=seg[-1][1];sx,sy=W/2+(e[0]-cam.x*d)*cam.z,H/2+(e[1]-cam.y*d)*cam.z
        cv2.circle(fr,(int(sx),int(sy)),int(14*cam.z),(255,255,255),-1,cv2.LINE_AA);cv2.circle(fr,(int(sx),int(sy)),int(9*cam.z),col,-1,cv2.LINE_AA)
def pin(fr,x,y,cam,d=1.0,col=(255,80,70),r=16,t=0,pulse=True):
    sx,sy=W/2+(x-cam.x*d)*cam.z,H/2+(y-cam.y*d)*cam.z
    if pulse:
        k=(t*1.2)%1;cv2.circle(fr,(int(sx),int(sy)),int((r+60*k)*cam.z),col,max(1,int(4*(1-k)+1)),cv2.LINE_AA)
    cv2.circle(fr,(int(sx),int(sy)),int(r*cam.z),(255,255,255),-1,cv2.LINE_AA);cv2.circle(fr,(int(sx),int(sy)),int(r*0.65*cam.z),col,-1,cv2.LINE_AA)
def mlabel(fr,txt,x,y,cam,d=1.0,sz=44,col=(255,255,255)):
    sx,sy=W/2+(x-cam.x*d)*cam.z,H/2+(y-cam.y*d)*cam.z
    blit(fr,textimg(txt,sz,col,stroke=max(3,sz//10)),sx,sy,cam.z**0.5,0,1.0)
