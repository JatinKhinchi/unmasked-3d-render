import os,sys,time,argparse,subprocess,importlib
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import W,H
ap=argparse.ArgumentParser();ap.add_argument('--story',default='story_a');ap.add_argument('--i0',type=int);ap.add_argument('--i1',type=int);ap.add_argument('--out');a=ap.parse_args()
story=importlib.import_module(a.story)
p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','24','-i','-','-c:v','libx264','-preset','medium','-b:v','9M','-maxrate','12M','-bufsize','18M','-g','48','-pix_fmt','yuv420p',a.out],stdin=subprocess.PIPE)
t0=time.time()
for i in range(a.i0,min(a.i1,story.NF)):
    p.stdin.write(story.frame(i).tobytes())
    if (i-a.i0)%50==0:print(i,round(time.time()-t0,1),flush=True)
p.stdin.close();p.wait();print('DONE',a.i0,a.i1,round(time.time()-t0,1))
