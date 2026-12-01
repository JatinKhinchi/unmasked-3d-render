import os,sys
os.environ['RW']='1080';os.environ['RH']='1920'
RH_=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.dirname(RH_))
from art import *
from scenes2d import plane,car,glow,bird
import eng
W,H,FPS=eng.W,eng.H,24
FONTS=[os.path.join(RH_,'Inter-Black.otf'),os.path.join(RH_,'..','Inter-Black.otf'),os.path.join(RH_,'..','..','assets','Inter-Black.otf'),'/usr/share/fonts/opentype/inter/Inter-Black.otf','/usr/share/fonts/opentype/inter/Inter-Bold.otf']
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
def vgrad(fr,stops,x0=0,x1=1):
    k=repr(stops)
    if k not in _VG:
        ys=np.linspace(0,1,H);cols=np.array([[int(c[i:i+2],16) for i in (1,3,5)] for o,c in stops],np.float32);os_=[o for o,c in stops]
        _VG[k]=np.stack([np.interp(ys,os_,cols[:,j]) for j in range(3)],1)[:,None,:].astype(np.float32)
    fr[:]=_VG[k]
def L(name,svg,w,h):return S(svg,w,h,name)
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
    dd.text((4-bb[0]+st*0,4-bb[1]),txt,font=f,fill=col+(255,),stroke_width=st,stroke_fill=(0,0,0,255))
    _TX[k]=np.array(im);return _TX[k]
def backout(x):c=1.70158;x=min(max(x,0),1);return 1+(c+1)*(x-1)**3+c*(x-1)**2
def label(fr,txt,t,t0,t1,x,y,sz=96,col=(255,255,255),slam=False):
    if t<t0 or t>t1:return
    k=(t-t0)/0.30;k2=(t1-t)/0.22
    a=min(1,k*1.5,max(0,k2));sc=(backout(k)*(1.0 if not slam else 1.0))*(1+(0.35*(1-min(k,1)) if slam else 0))
    if sc<=0.01:return
    im=textimg(txt,sz,col)
    blit(fr,im,x,y+math.sin(t*3)*4,sc,0,a)
def shake(fr,a,t,hz=17):
    dx=int(math.sin(t*hz*6.28)*a);dy=int(math.cos(t*hz*5.1)*a*0.7);fr[:]=np.roll(np.roll(fr,dx,1),dy,0)
# ---------- shared art ----------
def _stars(w=1700,h=1950,n=170,seed=3):
    r=random.Random(seed);g="".join(f'<circle cx="{r.uniform(0,w):.0f}" cy="{r.uniform(0,h):.0f}" r="{r.choice([1.5,2,2.6,3.4]):.1f}" fill="#fff" opacity="{r.uniform(.35,1):.2f}"/>' for _ in range(n))
    return L('rstars',f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}">{g}</svg>',w,h)
def _clouds(name,col,seed,w=2400,h=520,n=9,op=.5,blur=18):
    r=random.Random(seed);g=""
    for _ in range(n):
        cx,cy=r.uniform(0,w),r.uniform(90,h-90);rx=r.uniform(190,420)
        for k in range(4):g+=f'<ellipse cx="{(cx+r.uniform(-rx*.6,rx*.6)):.0f}" cy="{cy+r.uniform(-24,24):.0f}" rx="{rx*r.uniform(.4,.8):.0f}" ry="{rx*r.uniform(.12,.2):.0f}" fill="{col}"/>'
    return L(name,f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}"><defs><filter id="b"><feGaussianBlur stdDeviation="{blur}"/></filter></defs><g filter="url(#b)" opacity="{op}">{g}</g></svg>',w,h)
STARS=_stars();CL1=_clouds('rcl1','#c9d0f0',1);CL2=_clouds('rcl2','#8f98c8',2,op=.6);CL3=_clouds('rcl3','#e8ecff',3,op=.35)
NIGHT=[(0,'#050a1f'),(.45,'#101a46'),(.8,'#26306a'),(1,'#3d4784')]
def scroll(fr,img,y,speed,t,cam=C0,d=1.0,s=1.0,alpha=1.0,x0=0):
    w=img.shape[1]*s;off=(x0-t*speed)%w
    xx=-off-w/2
    while xx<W/cam.z/2+w:
        put(fr,img,xx+w/2-W/2*0+0,y,d,cam,s,0,alpha);xx+=w
def night_sky(fr,t,cam=C0,stars=True,cl=True,speed=60):
    vgrad(fr,NIGHT)
    if stars:
        tw=0.75+0.25*math.sin(t*2.3);put(fr,STARS,0,0,0.15,cam,1,0,tw)
    if cl:
        scroll(fr,CL2,-300,speed*0.5,t,cam,0.35,1.5,0.7);scroll(fr,CL1,300,speed,t,cam,0.6,1.3,0.6);scroll(fr,CL3,650,speed*1.8,t,cam,0.9,1.4,0.5)
def man_fall(P=None):
    return L('manfall','''<svg xmlns="http://www.w3.org/2000/svg" width="260" height="300" viewBox="-130 -150 260 300"><g stroke="#161a24" stroke-width="22" stroke-linecap="round" fill="none"><path d="M0 -20 L-82 -52"/><path d="M0 -20 L76 -66"/><path d="M-6 52 L-66 120"/><path d="M8 52 L88 100"/></g><rect x="-28" y="-44" width="56" height="104" rx="20" fill="#161a24"/><path d="M-10 -40 L0 -14 L10 -40Z" fill="#f1f1ee"/><path d="M-3 -30 L3 -30 L5 14 L0 24 L-5 14Z" fill="#05060a"/><circle cx="0" cy="-76" r="27" fill="#d3a37d"/><path d="M-27 -82 Q0 -112 27 -82 Q0 -92 -27 -82Z" fill="#1a1410"/><rect x="-24" y="-80" width="20" height="10" rx="5" fill="#05060a"/><rect x="4" y="-80" width="20" height="10" rx="5" fill="#05060a"/><g transform="translate(88 -80) rotate(20)"><rect x="-26" y="-18" width="52" height="36" rx="5" fill="#6b4a2a"/><rect x="-8" y="-24" width="16" height="8" fill="#3a2614"/></g></svg>''',260,300)
def bundle():
    return L('bundle','<svg xmlns="http://www.w3.org/2000/svg" width="150" height="80"><rect width="150" height="80" rx="8" fill="#5fbf6a"/><rect x="6" y="6" width="138" height="68" rx="5" fill="none" stroke="#2c7a3c" stroke-width="4"/><circle cx="75" cy="40" r="22" fill="#2c7a3c" opacity=".6"/><rect x="62" y="0" width="26" height="80" fill="#e8d9a0"/><text x="14" y="30" font-family="Inter" font-weight="900" font-size="26" fill="#1d5a2a">20</text></svg>',150,80)
def bill():
    return L('bill1','<svg xmlns="http://www.w3.org/2000/svg" width="300" height="140"><rect width="300" height="140" rx="10" fill="#8fd08a"/><rect x="9" y="9" width="282" height="122" rx="6" fill="none" stroke="#2f7a3a" stroke-width="4"/><circle cx="150" cy="70" r="36" fill="#2f7a3a" opacity=".55"/><text x="20" y="42" font-family="Inter" font-weight="900" font-size="34" fill="#1d5a2a">20</text><text x="236" y="122" font-family="Inter" font-weight="900" font-size="34" fill="#1d5a2a">20</text></svg>',300,140)
def seated(fr,P,x,hipy,s,flip=False,arm=0.0,alpha=1.0):
    f=-1 if flip else 1
    def put_(k,px,py,ox,oy,ang):
        a=P[k];w=a.shape[1];im=cv2.flip(a,1) if flip else a
        blit(fr,im,px,py,s,ang*f,alpha,((w-ox,oy) if flip else (ox,oy)))
    put_('torso',x,hipy-74*s,50,75,0);put_('head',x+f*6*s,hipy-148*s+6*s,58,118,0);put_('arm',x+f*4*s,hipy-148*s+22*s,20,12,arm)
AGT=char_parts(jacket='#20242e',pants='#20242e',skin='#e6b48c',hair='#2a2018',shirt='#fff',tie='#9a1d2a')
AGT2=char_parts(jacket='#3a3f4a',pants='#2a2d36',skin='#cf9a72',hair='#12100e',shirt='#e8e8ee',tie='#1d3b6a')
