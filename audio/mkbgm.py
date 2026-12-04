import numpy as np,subprocess,sys,wave
from scipy.signal import butter,lfilter
SR=44100
def load(path,dur=None):
    cmd=['ffmpeg','-y','-loglevel','error','-i',path,'-ac','1','-ar',str(SR)]+(['-t',str(dur)] if dur else [])+['-f','f32le','-']
    return np.frombuffer(subprocess.run(cmd,capture_output=True,check=True).stdout,np.float32)
def lp(x,fc,o=2):
    b,a=butter(o,fc/(SR/2));return lfilter(b,a,x)
def synth(dur,bpm=72,seed=1):
    rng=np.random.RandomState(seed);n=int(dur*SR);t=np.arange(n)/SR;beat=60/bpm;bar=beat*4
    chords=[[57,60,64],[53,57,60],[48,52,55],[55,59,62]]
    out=np.zeros(n,np.float32)
    f=lambda m:440*2**((m-69)/12)
    for i in range(int(dur/bar)+2):
        t0=int(i*bar*SR);t1=min(n,int((i+1)*bar*SR+SR*0.6))
        if t0>=n:break
        ch=chords[i%4];tt=np.arange(t1-t0)/SR
        env=np.minimum(1,tt/0.9)*np.exp(-np.maximum(0,tt-bar)*3.0)
        pad=np.zeros(len(tt))
        for m in ch:
            for det in (-0.003,0,0.003):
                pad+=np.sin(2*np.pi*f(m-12)*(1+det)*tt)+0.4*np.sin(2*np.pi*f(m)*(1+det)*tt)
        out[t0:t1]+=(pad*env*0.05).astype(np.float32)
        bass=np.sin(2*np.pi*f(ch[0]-24)*tt)*np.exp(-tt*0.9)*0.0
        for b in range(4):
            tb=b*beat;mask=tt>=tb;k=np.where(mask,tt-tb,0)
            kick=np.sin(2*np.pi*(52+90*np.exp(-k*22))*k)*np.exp(-k*9)*mask*(0.22 if b in (0,2) else 0.0)
            pl=np.sin(2*np.pi*f(ch[(b+1)%3]+12)*k)*np.exp(-k*3.2)*mask*0.05
            hat=rng.randn(len(tt))*np.exp(-k*55)*mask*0.02
            seg=kick+pl+lp(hat,9000) if False else kick+pl+hat
            out[t0:t1]+=seg.astype(np.float32)
    out=lp(out,5200);return out/np.max(np.abs(out))*0.9
def duck(vo,n):
    env=np.abs(vo[:n]);k=int(SR*0.12);env=np.convolve(env,np.ones(k)/k,'same');env=np.convolve(env,np.ones(int(SR*0.35))/int(SR*0.35),'same')
    g=1-0.62*np.clip(env/0.10,0,1);return g
if __name__=='__main__':
    vo=load(sys.argv[1],float(sys.argv[3]) if len(sys.argv)>3 else None);n=len(vo);bg=synth(n/SR)
    bg=bg[:n]*duck(vo,n)*0.30
    # fade in/out
    fi=int(SR*1.5);bg[:fi]*=np.linspace(0,1,fi);fo=int(SR*3);bg[-fo:]*=np.linspace(1,0.3,fo)
    mix=vo*1.0+bg;mix=np.clip(mix/ max(1,np.max(np.abs(mix))/0.97),-1,1)
    raw=(mix*32767).astype(np.int16)
    w=wave.open(sys.argv[2],'wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes(raw.tobytes());w.close()
