import os,sys,math,random
os.environ['RW']='1920';os.environ['RH']='1080'
FH=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,FH)
from art import *
import eng
W,H,FPS=eng.W,eng.H,24
FONTS=[os.path.join(FH,'Inter-Black.otf'),os.path.join(FH,'..','assets','Inter-Black.otf'),'/usr/share/fonts/opentype/inter/Inter-Black.otf','/usr/share/fonts/opentype/inter/Inter-Bold.otf']
class Cam:
    def __init__(s,x=0,y=0,z=1.0):s.x,s.y,s.z=x,y,z
C0=Cam()
def cam_at(t,d,a,b,ez=None):
    u=ease(t/max(d,1e-3)) if ez is None else ez(t/max(d,1e-3))
    return Cam(lerp(a[0],b[0],u),lerp(a[1],b[1],u),lerp(a[2],b[2],u))
def blit_add(dst,src,tx,ty,s=1.0,rot=0,alpha=1.0,pivot=None):
    tmp=np.zeros_like(dst);blit(tmp,src,tx,ty,s,rot,1.0,pivot);dst+=tmp*alpha
def put(fr,img,x,y,d=1.0,cam=C0,s=1.0,rot=0,alpha=1.0,pv=None,add=False,flip=False):
    sx=W/2+(x-cam.x*d)*cam.z;sy=H/2+(y-cam.y*d)*cam.z;z=s*cam.z
    h,w=img.shape[:2]
    if (max(w,h)*z)<2:return
    r=max(w,h)*z*0.75
    if sx<-r or sx>W+r or sy<-r or sy>H+r:return
    if flip:img=img[:,::-1];pv=(w-pv[0],pv[1]) if pv else None
    (blit_add if add else blit)(fr,np.ascontiguousarray(img),sx,sy,z,rot,alpha,pv)
_VG={}
def vgrad(fr,stops):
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
    st=stroke if stroke is not None else max(4,sz//10);f=_font(sz);d=ImageDraw.Draw(Image.new('RGBA',(8,8)))
    bb=d.textbbox((0,0),txt,font=f,stroke_width=st);w,h=bb[2]-bb[0]+8,bb[3]-bb[1]+8
    im=Image.new('RGBA',(w,h),(0,0,0,0));dd=ImageDraw.Draw(im)
    dd.text((4-bb[0],4-bb[1]),txt,font=f,fill=col+(255,),stroke_width=st,stroke_fill=(0,0,0,255))
    _TX[k]=np.array(im);return _TX[k]
def backout(x):c=1.70158;x=min(max(x,0),1);return 1+(c+1)*(x-1)**3+c*(x-1)**2
def label(fr,txt,t,t0,t1,x,y,sz=96,col=(255,255,255),slam=False):
    if t<t0 or t>t1:return
    k=(t-t0)/0.28;k2=(t1-t)/0.2
    a=min(1,k*1.5,max(0,k2));sc=backout(k)*(1+(0.3*(1-min(k,1)) if slam else 0))
    if sc<=0.01:return
    blit(fr,textimg(txt,sz,col),x,y+math.sin(t*3)*3,sc,0,a)
def shake(fr,a,t,hz=17):
    dx=int(math.sin(t*hz*6.28)*a);dy=int(math.cos(t*hz*5.1)*a*0.7);fr[:]=np.roll(np.roll(fr,dx,1),dy,0)
R=lambda s:random.Random(s)
def hx(c):
    if len(c)==4:c='#'+''.join(ch*2 for ch in c[1:])
    return tuple(int(c[i:i+2],16) for i in (1,3,5))
def tint(fr,col,k):fr*= (1-k);fr+= np.array(hx(col),np.float32)*k
def rect(fr,x0,y0,x1,y1,col,a=1.0):
    x0,y0,x1,y1=int(max(0,x0)),int(max(0,y0)),int(min(W,x1)),int(min(H,y1))
    if x1<=x0 or y1<=y0:return
    c=np.array(col if not isinstance(col,str) else hx(col),np.float32)
    fr[y0:y1,x0:x1]=fr[y0:y1,x0:x1]*(1-a)+c*a
def poly(fr,pts,col,a=1.0):
    m=np.zeros((H,W),np.uint8);cv2.fillPoly(m,[np.array(pts,np.int32)],255)
    mm=(m[...,None].astype(np.float32)/255*a);c=np.array(col if not isinstance(col,str) else hx(col),np.float32)
    fr[:]=fr*(1-mm)+c*mm
def circle(fr,x,y,r,col,a=1.0):
    m=np.zeros((H,W),np.uint8);cv2.circle(m,(int(x),int(y)),int(max(1,r)),255,-1,cv2.LINE_AA)
    mm=(m[...,None].astype(np.float32)/255*a);c=np.array(col if not isinstance(col,str) else hx(col),np.float32)
    fr[:]=fr*(1-mm)+c*mm
def line(fr,p0,p1,col,w=3,a=1.0):
    m=np.zeros((H,W),np.uint8);cv2.line(m,(int(p0[0]),int(p0[1])),(int(p1[0]),int(p1[1])),255,int(w),cv2.LINE_AA)
    mm=(m[...,None].astype(np.float32)/255*a);c=np.array(col if not isinstance(col,str) else hx(col),np.float32)
    fr[:]=fr*(1-mm)+c*mm
