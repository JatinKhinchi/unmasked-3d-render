import json,os,sys,subprocess
from scenes import *
def make_ov(sp):
    k=sp[0]
    def f(c,lt):
        if k=='tag':tag(c,lt,sp[1],sp[2],sp[3],sp[4],sp[5] if len(sp)>5 else None)
        elif k=='big':bigword(c,lt,sp[1],sp[2],sp[3],sp[4],sp[5] if len(sp)>5 else 84,tuple(sp[6]) if len(sp)>6 else (1,1,1),t1=sp[7] if len(sp)>7 else None)
        elif k=='stamp':stamp(c,lt,sp[1],sp[2],sp[3],sp[4])
        elif k=='icon':icon(c,lt,sp[1],sp[2],sp[3],sp[4],sp[5] if len(sp)>5 else 1.6)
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
        c.save();cam(1.0)
        for i,ch in enumerate(s.chars):draw_char(c,ch,t,lt,i+int(ch['x']))
        c.restore()
        if d['bg'] not in('map','plain'):dust(c,t,(1,0.9,0.7))
        vignette(c,0.55)
        c.save();cam(0.85)
        for o in s.ov:o(c,lt)
        c.restore()
def frame(shots,t,T):
    surf=cairo.ImageSurface(cairo.FORMAT_RGB24,W,H);c=cairo.Context(surf)
    sh=next((s for s in shots if s.t0<=t<s.t1),shots[-1]);sh.render(c,t)
    i=shots.index(sh);f=0
    if i>0:f=max(f,0.55*(1-ease((t-sh.t0)/0.15)))
    if f>0:c.set_source_rgba(0,0,0,f);c.paint()
    f2=max(1-ease(t/0.5),ease((t-(T-0.8))/0.8))
    if f2>0:c.set_source_rgba(0,0,0,f2);c.paint()
    return surf
def load(path):
    d=json.load(open(path));return [Shot(x) for x in d['shots']],d['T']
if __name__=='__main__':
    import argparse;ap=argparse.ArgumentParser();ap.add_argument('--tl',default='timeline_cut.json');ap.add_argument('--t0',type=float,default=0);ap.add_argument('--t1',type=float,default=1e9);ap.add_argument('--out');ap.add_argument('--qc',default='');a=ap.parse_args()
    shots,T=load(a.tl)
    if a.qc:
        from PIL import Image
        ts=[float(x) for x in a.qc.split(',')];ims=[]
        for t in ts:
            frame(shots,t,T).write_to_png('/tmp/q.png');ims.append(Image.open('/tmp/q.png').resize((480,270)))
        cols=4;rows=(len(ims)+cols-1)//cols;sh=Image.new('RGB',(cols*480,rows*270))
        for i,im in enumerate(ims):sh.paste(im,((i%cols)*480,(i//cols)*270))
        sh.save('/tmp/cq.jpg',quality=85);sys.exit()
    n0=int(a.t0*FPS);n1=min(int(a.t1*FPS),int(T*FPS))
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgra','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','21','-pix_fmt','yuv420p',a.out],stdin=subprocess.PIPE)
    for i in range(n0,n1):p.stdin.write(bytes(frame(shots,i/FPS,T).get_data()))
    p.stdin.close();p.wait()
