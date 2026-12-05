import sys,json,os,argparse,subprocess,bisect,numpy as np,cv2
from kits1 import *
import kits2,kits3,kits4,maps2
import eng
ap=argparse.ArgumentParser();ap.add_argument('--tl',default=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','timeline.json'))
ap.add_argument('--t0',type=float,default=0);ap.add_argument('--t1',type=float,default=1e9);ap.add_argument('--out',required=True);ap.add_argument('--crf',default='22')
a=ap.parse_args()
TL=json.load(open(a.tl));SH=TL['shots'];ST=[s['t'] for s in SH]
FADE=0.12
TEXTK={'date_card','numcard','portrait','calendar_flip','map_route','dots_grid'}
CAMS=[(1.0,1.1,.5,.5,.5,.5,0),(1.4,1.25,.4,.6,.4,.6,0),(1.4,1.25,.6,.6,.6,.6,0),(1.2,1.55,.5,.6,.5,.6,0),(1.65,1.25,.5,.62,.5,.62,1),(1.15,1.15,.4,.55,.6,.55,1),(1.4,1.4,.62,.6,.38,.6,0),(1.3,1.0,.45,.6,.45,.6,1)]
def cam(fr,s,t):
    z0,z1,x0,y0,x1,y1,fl=CAMS[s.get('cam',0)%len(CAMS)]
    u=min(1,max(0,(t-s['t'])/s['d']));z=z0+(z1-z0)*u;cx=x0+(x1-x0)*u;cy=y0+(y1-y0)*u
    if fl:fr=fr[:,::-1]
    w=W/z;h=H/z;ox=min(max(cx*W-w/2,0),W-w);oy=min(max(cy*H-h/2,0),H-h)
    M=np.array([[z,0,-ox*z],[0,z,-oy*z]],np.float32)
    return cv2.warpAffine(np.ascontiguousarray(fr),M,(W,H),flags=cv2.INTER_LINEAR)
def shot_frame(s,t):
    p=dict(seed=1);p.update(s['p']);fr=np.clip(KITS[s['kit']](min(max(t-s['t'],0),s['d']),s['d'],p),0,255).astype(np.float32)
    if s['kit'] not in TEXTK:fr=cam(fr,s,t)
    return fr
def ovl(fr,t):
    for o in TL['ovl']:
        if o['t']-0.05<=t<=o['t']+3.0:
            u=t-o['t'];k=min(1,max(u,0)/0.25);k2=min(1,(o['t']+3.0-t)/0.3);al=max(0,min(k,k2))
            im=eng.label_img(o['txt'],54,(255,215,90) if o['kind']=='d' else (255,255,255))
            ox=int((1-k)*-60)
            eng.blit(fr,im,W//2+ox,H-150,1.0,0,al)
def frame(t):
    i=max(0,bisect.bisect_right(ST,t)-1);s=SH[i];fr=shot_frame(s,t)
    if i>0 and t-s['t']<FADE:
        pr=shot_frame(SH[i-1],t);k=(t-s['t'])/FADE;fr=pr*(1-k)+fr*k
    ovl(fr,t);return np.clip(fr,0,255).astype(np.uint8)
n0=int(a.t0*FPS);n1=min(int(a.t1*FPS),int(1681.17*FPS))
cmd=['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf',a.crf,'-pix_fmt','yuv420p',a.out]
pr=subprocess.Popen(cmd,stdin=subprocess.PIPE)
for k in range(n0,n1):
    pr.stdin.write(frame(k/FPS).tobytes())
pr.stdin.close();pr.wait()
