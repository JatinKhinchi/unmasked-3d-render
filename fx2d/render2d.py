import os,sys,time,argparse
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from scenes2d import *
T=[0,5.4,10.5,20.8]
def frame(i):
    t=i/FPS;DUR=T[-1]
    if t<T[1]:
        fr=shotA(t,T[1])
        pop_text(fr,'24 NOVEMBER 1971',t,0.7,4.9,int(W*0.04),int(H*0.13),int(54*W/1920))
        pop_text(fr,'2:50 PM  ·  PORTLAND, USA',t,1.7,5.2,int(W*0.04),int(H*0.23),int(40*W/1920));end=T[1]
    elif t<T[2]:
        fr=shotB(t-T[1],T[2]-T[1]);end=T[2]
    else:
        fr=shotC(t-T[2],T[3]-T[2]);end=T[3]
        pop_text(fr,'$20',t,18.3,20.6,int(W*0.40),int(H*0.30),int(110*W/1920),col=(150,255,160))
    fr=finish(np.clip(fr,0,255).astype(np.uint8),t)
    if end-t<3.2/FPS and end<DUR:fr=cv2.blur(fr,(int(W*0.07),1))
    return fr
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--i0',type=int);ap.add_argument('--i1',type=int);ap.add_argument('--out')
    a=ap.parse_args()
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','24','-i','-','-c:v','libx264','-preset','fast','-crf','16','-pix_fmt','yuv420p',a.out],stdin=subprocess.PIPE)
    t0=time.time()
    for i in range(a.i0,a.i1):
        p.stdin.write(frame(i).tobytes())
    p.stdin.close();p.wait();print('DONE',a.i0,a.i1,round(time.time()-t0,1))
