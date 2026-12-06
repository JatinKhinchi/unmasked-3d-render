import json,os,sys,subprocess
from scenes import *
from look import clouds,halo,grain_paper,bloom,INDOOR
from PIL import Image
from functools import lru_cache
HERE=os.path.dirname(os.path.abspath(__file__))
SUBS=json.load(open(HERE+'/subs/subs.json')) if os.path.exists(HERE+'/subs/subs.json') else []
NOSUB=os.environ.get('NOSUB')
def compass(c,t,t0,x,y,s):
    if t<t0:return
    k=pop(t,t0)*s;c.save();c.translate(x,y);c.scale(S(k),S(k));c.arc(0,0,64,0,6.3);fs(c,hexc('b08a3a'));c.arc(0,0,52,0,6.3);fs(c,hexc('f1e6c8'),2.5)
    for a in range(0,360,45):
        r=math.radians(a);c.move_to(44*math.sin(r),-44*math.cos(r));c.line_to(52*math.sin(r),-52*math.cos(r));stroke(c,2.5)
    n=math.sin(t*1.7)*0.35;c.save();c.rotate(n);poly(c,[(0,-44),(9,0),(-9,0)]);fs(c,hexc('c83a2a'),2);poly(c,[(0,44),(9,0),(-9,0)]);fs(c,hexc('4a4a50'),2);c.restore();c.arc(0,0,5,0,6.3);fs(c,hexc('2a2a2e'),2);c.restore()
def make_ov(sp):
    k=sp[0]
    def f(c,lt):
        if k=='tag':tag(c,lt,sp[1],sp[2],sp[3],sp[4],sp[5] if len(sp)>5 else None)
        elif k=='big':bigword(c,lt,sp[1],sp[2],sp[3],sp[4],sp[5] if len(sp)>5 else 84,tuple(sp[6]) if len(sp)>6 else (1,1,1),t1=sp[7] if len(sp)>7 else None)
        elif k=='stamp':stamp(c,lt,sp[1],sp[2],sp[3],sp[4])
        elif k=='icon':
            if sp[4]=='compass':compass(c,lt,sp[1],sp[2],sp[3],sp[5] if len(sp)>5 else 2.5)
            else:icon(c,lt,sp[1],sp[2],sp[3],sp[4],sp[5] if len(sp)>5 else 1.6)
        elif k=='count':counter(c,lt,sp[1],sp[2],sp[3],sp[4],sp[5],sp[6],prefix=sp[7] if len(sp)>7 else '',size=sp[8] if len(sp)>8 else 110)
        elif k=='cap':caption(c,lt,sp[1],sp[2],sp[3],y=sp[4] if len(sp)>4 else 960)
    return f
class Shot:
    def __init__(s,d):
        s.d=d;s.t0=d['t0'];s.t1=d['t1'];s.chars=[dict(C(**{k:v for k,v in ch.items() if k in('n','x','s','pose','expr','flip','y')}),**{k:v for k,v in ch.items() if k in('walk','dx','dy','talk','g','e')}) for ch in d.get('chars',[])]
        s.ov=[make_ov(o) for o in d.get('ov',[])]
    def render(s,c,t):
        d=s.d;lt=t-s.t0;dur=s.t1-s.t0;z0,z1=d.get('zoom',[1.0,1.12]);z=lerp(z0,z1,ease(lt/dur));fx,fy=d.get('focus',[W/2,H*0.55]);v=d.get('v',0)
        def cam(dep):
            zz=1+(z-1)*dep;c.translate(fx,fy);c.scale(zz,zz);c.translate(-fx-lt*5*dep*d.get('pan',1),-fy)
        c.save();cam(0.6);BG[d['bg']](c,t,lt,v,**d.get('args',{})) if d['bg'] in('map','road','jets') else BG[d['bg']](c,t,lt,v);c.restore()
        if d['bg'] not in INDOOR and d['bg']!='plain':
            c.save();cam(0.45);clouds(c,t,v);c.restore()
        c.save();cam(1.0)
        for ch in s.chars:halo(c,ch['x'],H*0.52,420,t,0.16)
        for i,ch in enumerate(s.chars):draw_char(c,ch,t,lt,i+int(ch['x']))
        c.restore()
        if d['bg'] not in('map','plain'):dust(c,t,(1,0.9,0.7))
        vignette(c,0.55)
        c.save();cam(0.85)
        for o in s.ov:o(c,lt)
        c.restore()
import numpy as np
def grade_np(a):
    g=a[...,:3].mean(2,keepdims=True);a[...,:3]=a[...,:3]*0.84+g*0.16
    a[...,0]*=0.88;a[...,1]*=0.96;a[...,2]*=1.05
    yy=np.linspace(0,1,H,dtype=np.float32)[:,None,None];a[...,:3]+=yy*10*np.array([0.2,0.5,1.0],np.float32)
    np.clip(a,0,255,out=a);return a
@lru_cache(maxsize=64)
def subimg(f):return np.asarray(Image.open(HERE+'/subs/'+f).convert('RGBA'),dtype=np.float32)
def sub_overlay(a,t):
    if NOSUB:return a
    cur=next((q for q in SUBS if q['t0']<=t<q['t1']),None)
    if not cur:return a
    im=subimg(cur['f']);h,w=im.shape[:2];x0=(W-w)//2;y0=H-h-52
    xr=0;
    for ta,tb,x in cur['words']:
        if t>=ta:xr=x
    al=min(1,(t-cur['t0'])/0.12,(cur['t1']-t)/0.12)
    m=im[...,3:4]/255.0;col=im[...,[2,1,0]]
    dim=np.zeros((h,w,1),np.float32)+0.5;dim[:,:max(1,int(xr)),:]=1.0
    reg=a[y0:y0+h,x0:x0+w,:3];k=m*dim*al;reg[:]=reg*(1-k)+col*k
    return a
def raw(shots,t):
    surf=cairo.ImageSurface(cairo.FORMAT_RGB24,W,H);c=cairo.Context(surf)
    sh=next((s for s in shots if s.t0<=t<s.t1),shots[-1]);sh.render(c,t)
    return surf,sh
def frame(shots,t,T):
    surf,sh=raw(shots,t);i=shots.index(sh);XF=0.4
    a=np.frombuffer(surf.get_data(),np.uint8).reshape(H,W,4).astype(np.float32).copy()
    if i>0 and t-sh.t0<XF:
        s2,_=raw([shots[i-1]],t);b=np.frombuffer(s2.get_data(),np.uint8).reshape(H,W,4).astype(np.float32);k=ease((t-sh.t0)/XF);a=b*(1-k)+a*k
    f2=max(1-ease(t/0.5),ease((t-(T-0.8))/0.8))
    a=grade_np(a);a=grain_paper(a,t);a=bloom(a)
    if f2>0:a[...,:3]*=(1-f2)
    a=sub_overlay(a,t);np.clip(a,0,255,out=a);return a.astype(np.uint8)
def load(path):
    d=json.load(open(path));return [Shot(x) for x in d['shots']],d['T']
if __name__=='__main__':
    import argparse;ap=argparse.ArgumentParser();ap.add_argument('--tl',default='timeline_cut.json');ap.add_argument('--t0',type=float,default=0);ap.add_argument('--t1',type=float,default=1e9);ap.add_argument('--out');ap.add_argument('--qc',default='');a=ap.parse_args()
    shots,T=load(a.tl)
    if a.qc:
        from PIL import Image
        ts=[float(x) for x in a.qc.split(',')];ims=[]
        for t in ts:
            ims.append(Image.fromarray(frame(shots,t,T)[...,[2,1,0]]).resize((480,270)))
        cols=4;rows=(len(ims)+cols-1)//cols;sh=Image.new('RGB',(cols*480,rows*270))
        for i,im in enumerate(ims):sh.paste(im,((i%cols)*480,(i//cols)*270))
        sh.save('/tmp/cq.jpg',quality=85);sys.exit()
    n0=int(a.t0*FPS);n1=min(int(a.t1*FPS),int(T*FPS))
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgra','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','21','-pix_fmt','yuv420p',a.out],stdin=subprocess.PIPE)
    for i in range(n0,n1):p.stdin.write(frame(shots,i/FPS,T).tobytes())
    p.stdin.close();p.wait()
