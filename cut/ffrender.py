import json,os,sys,math,random,subprocess
import numpy as np,cairo
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import ffchar as F
from ffchar import hx
from look import grain_paper,bloom
from shotrender import grade_np
import shotrender as SR
W,H,FPS=1920,1080,30
def ease(x):x=max(0,min(1,x));return x*x*(3-2*x)
def lerp(a,b,k):return a+(b-a)*k
def R(s):return random.Random(s)
def grad(c,y0,y1,c0,c1,x=0,w=W):
    g=cairo.LinearGradient(0,y0,0,y1);g.add_color_stop_rgba(0,*c0);g.add_color_stop_rgba(1,*c1);c.rectangle(x,y0,w,y1-y0);c.set_source(g);c.fill()
# ---------- layers: sx = wx - cam*depth
def skyline(c,cam,depth,base,col,seed,t,lights=1.0,hmax=300,wmin=60,wmax=150,win=True,domes=True):
    r=R(seed);x=-200;off=cam*depth
    while x<W*3:
        w=r.uniform(wmin,wmax);h=r.uniform(hmax*0.35,hmax);sx=x-off%(W*2.2)+0
        sx=(x-off)%(W*3)-300
        c.rectangle(sx,base-h,w,h+400);c.set_source_rgba(*col);c.fill()
        if domes and r.random()<0.3:
            c.arc(sx+w/2,base-h,w*0.4,math.pi,0);c.set_source_rgba(*col);c.fill();c.rectangle(sx+w/2-2,base-h-w*0.4-26,4,26);c.fill()
        if win:
            for yy in range(int(base-h+14),int(base-6),26):
                for xx in range(int(sx+10),int(sx+w-14),22):
                    if r.random()<0.33*lights:
                        c.rectangle(xx,yy,9,12);c.set_source_rgba(1,0.76,0.38,0.85);c.fill()
                    else:r.random()
        x+=w+r.uniform(2,24)
def clouds_dark(c,t,cam,col=(0.12,0.1,0.16),a=0.9,seed=3):
    r=R(seed)
    for i in range(10):
        x=((r.uniform(0,W*1.6)+t*14-cam*0.05)%(W*1.6))-200;y=r.uniform(20,330);w=r.uniform(300,620);h=r.uniform(60,120)
        g=cairo.RadialGradient(x,y,5,x,y,w*0.55);g.add_color_stop_rgba(0,*col,a*0.9);g.add_color_stop_rgba(1,*col,0)
        c.save();c.translate(x,y);c.scale(1,h/(w*0.55));c.translate(-x,-y);c.set_source(g);c.arc(x,y,w*0.55,0,6.3);c.fill();c.restore()
def rain(c,t,n=260,a=0.38,sp=1500,sl=1.0,seed=5,cam=0):
    r=R(seed);c.set_line_width(2)
    for i in range(n):
        x=r.uniform(-300,W+300);y=(r.uniform(0,H)+t*sp*r.uniform(0.8,1.15))%(H+160)-80;l=r.uniform(26,50)*sl
        c.set_source_rgba(0.75,0.82,1,a*r.uniform(0.5,1));c.move_to(x-(cam*0.3)%40,y);c.line_to(x-l*0.22-(cam*0.3)%40,y+l);c.stroke()
def flash(c,t,seed=1,freq=0.5):
    k=(t*freq+seed*0.31)%1.0
    if k<0.07:c.set_source_rgba(0.85,0.88,1,0.6*(1-k/0.07));c.paint()
    elif 0.12<k<0.16:c.set_source_rgba(0.85,0.88,1,0.3*(1-(k-0.12)/0.04));c.paint()
def searchlight(c,x,y,t,ang0,sw=0.35,L=1500,a=0.22):
    ang=ang0+math.sin(t*0.8+x*0.01)*sw;c.save();c.translate(x,y);c.rotate(ang)
    g=cairo.LinearGradient(0,0,0,L);g.add_color_stop_rgba(0,1,0.92,0.7,a);g.add_color_stop_rgba(1,1,0.92,0.7,0)
    c.move_to(0,0);c.line_to(-110,L);c.line_to(110,L);c.close_path();c.set_source(g);c.fill();c.restore()
def tower(c,sx,base,t,lit=True):
    c.rectangle(sx-14,base-300,28,300);c.set_source_rgba(0.07,0.06,0.09,1);c.fill()
    c.rectangle(sx-46,base-350,92,56);c.set_source_rgba(0.1,0.09,0.12,1);c.fill();c.move_to(sx-58,base-350);c.line_to(sx,base-392);c.line_to(sx+58,base-350);c.close_path();c.fill()
    if lit:c.rectangle(sx-30,base-338,60,14);c.set_source_rgba(1,0.78,0.3,1);c.fill();searchlight(c,sx,base-330,t,0.5+(sx%7)*0.1)
def brickwall(c,sx0,top,bot,w,col=(0.30,0.20,0.17),seed=2,dim=1.0):
    c.rectangle(sx0,top,w,bot-top);c.set_source_rgba(*[v*dim for v in col],1);c.fill()
    r=R(seed);bh=34;bw=78
    for j,y in enumerate(range(int(top),int(bot),bh)):
        o=(j%2)*bw/2
        for x in range(int(sx0-o),int(sx0+w),bw):
            k=r.uniform(0.82,1.12);c.rectangle(x+2,y+2,bw-4,bh-4);c.set_source_rgba(*[min(1,v*k*dim) for v in col],1);c.fill()
def wet_ground(c,y,col=(0.1,0.09,0.13),t=0,cam=0,puddles=True,seed=4):
    grad(c,y,H,(*col,1),(col[0]*0.5,col[1]*0.5,col[2]*0.55,1),-100,W+200)
    if puddles:
        r=R(seed)
        for i in range(9):
            x=((r.uniform(0,W*2)-cam)%(W*2))-200;yy=y+r.uniform(30,H-y-30);w=r.uniform(110,260)
            c.save();c.translate(x,yy);c.scale(1,0.14);c.arc(0,0,w,0,6.3);c.set_source_rgba(0.35,0.4,0.55,0.35);c.fill();c.restore()
def barbed(c,sx0,sx1,y):
    c.set_source_rgba(0.05,0.05,0.07,1);c.set_line_width(3);c.move_to(sx0,y);
    for x in range(int(sx0),int(sx1),22):c.line_to(x+11,y+(8 if (x//22)%2 else -8))
    c.stroke()
    for x in range(int(sx0),int(sx1),64):c.move_to(x-6,y-9);c.line_to(x+6,y+9);c.move_to(x+6,y-9);c.line_to(x-6,y+9);c.stroke()
# ---------- backgrounds
def bg_night_city(c,t,cam,a):
    L=a.get('lights',1.0)
    grad(c,0,H*0.7,(0.09,0.07,0.14,1),(0.33,0.2,0.3,1))
    clouds_dark(c,t,cam,(0.1,0.08,0.13),0.95)
    skyline(c,cam,0.15,760,(0.12,0.09,0.15,1),11,t,L,320,70,160)
    skyline(c,cam,0.35,830,(0.07,0.05,0.09,1),12,t,L*0.8,260,80,190)
    for i in range(3):tower(c,((i*760+300)-cam*0.5)%2300-200,830,t,L>0.2)
    wet_ground(c,830,(0.09,0.08,0.11),t,cam*0.8)
def bg_prison(c,t,cam,a):
    L=a.get('lights',0.0)
    grad(c,0,H*0.6,(0.06,0.05,0.1,1),(0.22,0.14,0.22,1))
    clouds_dark(c,t,cam,(0.08,0.06,0.1),0.9)
    skyline(c,cam,0.1,610,(0.08,0.06,0.1,1),21,t,L,260)
    brickwall(c,-200-cam*0.9,520,860,W+800,(0.27,0.18,0.15),7,0.85)
    barbed(c,-200,W+200,500);barbed(c,-200,W+200,478)
    for i in range(2):tower(c,((i*1100+260)-cam*0.5)%2300-200,520,t)
    hx_=a.get('hx',1000)-cam*0.9
    c.save();c.translate(hx_,830);c.scale(1,0.5);c.arc(0,0,96,math.pi,0);c.close_path();c.set_source_rgba(0.01,0.01,0.02,1);c.fill();c.restore()
    c.save();c.translate(hx_,830);c.scale(1,0.5);c.arc(0,0,96,math.pi,0);c.set_source_rgba(0.5,0.38,0.3,1);c.set_line_width(7);c.stroke();c.restore()
    wet_ground(c,830,(0.12,0.1,0.12),t,cam)
def bg_road(c,t,cam,a):
    tod=a.get('tod',0)
    pal=[((0.1,0.09,0.17,1),(0.42,0.3,0.4,1)),((0.22,0.2,0.38,1),(0.86,0.52,0.4,1)),((0.28,0.38,0.62,1),(0.95,0.8,0.62,1)),((0.4,0.5,0.7,1),(0.9,0.8,0.7,1))][tod]
    grad(c,0,H*0.62,*pal)
    if tod>=1:
        sx=1380-cam*0.02;g=cairo.RadialGradient(sx,520,10,sx,520,360);g.add_color_stop_rgba(0,1,0.85,0.55,0.8);g.add_color_stop_rgba(1,1,0.7,0.4,0);c.set_source(g);c.paint()
    if tod==0:clouds_dark(c,t,cam,(0.1,0.08,0.14),0.8)
    else:clouds_dark(c,t,cam,(0.7,0.55,0.6),0.35,5)
    def ridge(base,col,amp,seed,depth,per=360):
        r=R(seed);pts=[];x=-400
        while x<W*3:pts.append((x,base-r.uniform(amp*0.3,amp)));x+=r.uniform(per*0.6,per)
        off=cam*depth;c.move_to(-400,base+500)
        for x,y in pts:c.line_to((x-off)%(W*3)-400 if False else x-off%(W*3),y)
        c.line_to(W*3,base+500);c.close_path();c.set_source_rgba(*col);c.fill()
    base=tod
    k=[0.45,0.7,1.0,1.0][tod]
    ridge(640,(0.2*k+0.05,0.18*k+0.04,0.3*k+0.06,1),300,31,0.08);ridge(720,(0.16*k+0.04,0.13*k+0.04,0.22*k+0.05,1),200,32,0.18,300)
    skyline(c,cam,0.4,800,(0.1*k+0.03,0.09*k+0.03,0.14*k+0.04,1),41,t,0.9 if tod==0 else 0.2,120,60,130,True,False)
    grad(c,800,H,(0.16*k+0.04,0.14*k+0.04,0.18*k+0.05,1),(0.07*k+0.02,0.06*k+0.02,0.09*k+0.03,1),-100,W+200)
    # road
    grad(c,860,H,(0.2*k+0.05,0.18*k+0.05,0.22*k+0.06,1),(0.1*k+0.03,0.09*k+0.03,0.12*k+0.04,1),-100,W+200)
    for x in range(-400,W*3,260):
        sx=x-cam%260 if False else (x-cam)%(W+520)-260
        c.rectangle(sx,950,140,10);c.set_source_rgba(0.85,0.8,0.6,0.55);c.fill()
    for x in range(0,W*4,700):   # poles
        sx=(x-cam*0.8)%(W+700)-300
        c.rectangle(sx,430,10,430);c.set_source_rgba(0.08,0.07,0.1,1);c.fill();c.rectangle(sx-50,450,110,8);c.fill()
    for x in range(0,W*4,520):   # trees
        sx=(x+120-cam*0.9)%(W+520)-260;c.rectangle(sx+10,740,10,120);c.set_source_rgba(0.06,0.05,0.08,1);c.fill();c.arc(sx+15,720,52,0,6.3);c.fill()
    if a.get('bus'):
        bx=lerp(a['bus'][0],a['bus'][1],a['_k']);c.save();c.translate(bx,900)
        c.rectangle(-300,-190,600,170);c.set_source_rgba(0.7,0.18,0.14,1);c.fill();c.rectangle(-300,-110,600,22);c.set_source_rgba(0.9,0.7,0.2,1);c.fill()
        for i in range(6):c.rectangle(-270+i*95,-170,70,55);c.set_source_rgba(1,0.85,0.5,0.9);c.fill()
        for wx in(-190,190):c.arc(wx,-10,38,0,6.3);c.set_source_rgba(0.05,0.05,0.06,1);c.fill();c.arc(wx,-10,16,0,6.3);c.set_source_rgba(0.5,0.5,0.55,1);c.fill()
        c.restore()
def bg_wall(c,t,cam,a):
    grad(c,0,H,(0.12,0.09,0.12,1),(0.2,0.14,0.14,1))
    brickwall(c,-100,0,H,W+200,(0.36,0.25,0.2),9,0.9)
    if a.get('hole'):
        c.save();c.translate(a.get('x',960),a.get('y',620));c.scale(1,0.8);c.arc(0,0,140,0,6.3);c.set_source_rgba(0.01,0.01,0.015,1);c.fill();c.restore()
        c.save();c.translate(a.get('x',960),a.get('y',620));c.scale(1,0.8);c.arc(0,0,140,0,6.3);c.set_source_rgba(0.6,0.45,0.33,1);c.set_line_width(10);c.stroke();c.restore()
    # warm lamp light
    g=cairo.RadialGradient(a.get('lx',300),180,10,a.get('lx',300),180,760);g.add_color_stop_rgba(0,1,0.78,0.4,0.28);g.add_color_stop_rgba(1,1,0.6,0.2,0);c.set_source(g);c.paint()
BGF={'city':bg_night_city,'prison':bg_prison,'road':bg_road,'wall':bg_wall}
# ---------- shot
class FShot:
    def __init__(s,d):s.d=d;s.t0=d['t0'];s.t1=d['t1']
    def render(s,c,t):
        d=s.d;dur=s.t1-s.t0;lt=max(0,min(dur,t-s.t0));k=ease(lt/dur)
        z0,z1=d.get('zoom',[1.0,1.1]);z=lerp(z0,z1,k);fx,fy=d.get('focus',[W/2,H*0.6]);cam0,cam1=d.get('cam',[0,0]);cam=lerp(cam0,cam1,lt/dur)
        c.save();c.translate(fx,fy);c.scale(z,z);c.translate(-fx,-fy)
        BGF[d['bg']](c,t,cam,dict(d.get('args',{}),_k=lt/dur))
        if d.get('rain',1):rain(c,t,cam=cam,n=230)
        # characters
        for ch in d.get('cast',[]):
            x=lerp(ch['x0'],ch['x1'],lt/dur)-cam*ch.get('par',0.0);y=ch.get('y',900)
            dl=ch.get('delay',0)
            if lt<dl and ch.get('hide_before',False):continue
            c.save()
            if 'clip' in ch:c.rectangle(ch['clip'][0]-cam*0.9,0,W*3,H);c.clip()
            act=ch['act']
            if ch.get('act2') and lt>ch.get('sw',1e9):act=ch['act2']
            F.draw_char(c,ch['n'],x,y,t+ch.get('ph',0),act,ch.get('sc',1.0),ch.get('flip',False),ch.get('prop'),ch.get('speed',1.0))
            c.restore()
        if d.get('fg'):d['fg']
        c.restore()
        if d.get('flash',1):flash(c,t,d.get('fseed',1),d.get('ffreq',0.45))
        # vignette
        g=cairo.RadialGradient(W/2,H/2,H*0.35,W/2,H/2,H*1.0);g.add_color_stop_rgba(0,0,0,0,0);g.add_color_stop_rgba(1,0,0,0,0.6);c.rectangle(0,0,W,H);c.set_source(g);c.fill()
def raw(sh,t):
    s=cairo.ImageSurface(cairo.FORMAT_RGB24,W,H);c=cairo.Context(s);sh.render(c,t);return np.frombuffer(s.get_data(),np.uint8).reshape(H,W,4).astype(np.float32).copy()
def frame(shots,t,T):
    i=next((j for j,s in enumerate(shots) if s.t0<=t<s.t1),len(shots)-1);sh=shots[i]
    a=raw(sh,t);XF=0.45
    if i>0 and t-sh.t0<XF:
        b=raw(shots[i-1],t);k=ease((t-sh.t0)/XF);a=b*(1-k)+a*k
    f2=max(1-ease(t/0.5),ease((t-(T-0.8))/0.8))
    a=grade_np(a);a=grain_paper(a,t);a=bloom(a)
    if f2>0:a[...,:3]*=(1-f2)
    a=SR.sub_overlay(a,t);np.clip(a,0,255,out=a);return a.astype(np.uint8)
def load(p):
    d=json.load(open(p));return [FShot(x) for x in d['shots']],d['T']
if __name__=='__main__':
    import argparse;ap=argparse.ArgumentParser();ap.add_argument('--tl');ap.add_argument('--t0',type=float,default=0);ap.add_argument('--t1',type=float,default=1e9);ap.add_argument('--out');ap.add_argument('--qc',default='');a=ap.parse_args()
    shots,T=load(a.tl)
    if a.qc:
        from PIL import Image
        ts=[float(x) for x in a.qc.split(',')];ims=[Image.fromarray(frame(shots,t,T)[...,[2,1,0]]).resize((480,270)) for t in ts]
        cols=4;rows=(len(ims)+cols-1)//cols;sh=Image.new('RGB',(cols*480,rows*270))
        for i,im in enumerate(ims):sh.paste(im,((i%cols)*480,(i//cols)*270))
        sh.save('/tmp/fq.jpg',quality=85);sys.exit()
    n0=int(a.t0*FPS);n1=min(int(a.t1*FPS),int(T*FPS))
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgra','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','21','-pix_fmt','yuv420p',a.out],stdin=subprocess.PIPE)
    for i in range(n0,n1):p.stdin.write(frame(shots,i/FPS,T).tobytes())
    p.stdin.close();p.wait()
