import numpy as np,subprocess,sys,wave
from scipy.signal import butter,lfilter
SR=44100
def load(path,dur=None):
    cmd=['ffmpeg','-y','-loglevel','error','-i',path,'-ac','1','-ar',str(SR)]+(['-t',str(dur)] if dur else [])+['-f','f32le','-']
    return np.frombuffer(subprocess.run(cmd,capture_output=True,check=True).stdout,np.float32)
def lp(x,fc,o=2):
    b,a=butter(o,fc/(SR/2));return lfilter(b,a,x)
def synth(dur,bpm=66,seed=7):
    rng=np.random.RandomState(seed);n=int(dur*SR);t=np.arange(n)/SR;beat=60/bpm;bar=beat*4
    chords=[[50,53,57],[46,50,53],[53,57,60],[48,52,55],[50,53,57],[55,58,62],[46,50,53],[57,60,64]]
    out=np.zeros(n,np.float32)
    f=lambda m:440*2**((m-69)/12)
    for i in range(int(dur/bar)+2):
        t0=int(i*bar*SR);t1=min(n,int((i+1)*bar*SR+SR*0.6))
        if t0>=n:break
        ch=chords[(i//2)%8] if (i//16)%2 else chords[i%8];tt=np.arange(t1-t0)/SR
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
    from scipy.ndimage import uniform_filter1d as uf;env=uf(uf(np.abs(vo[:n]),int(SR*0.12)),int(SR*0.35))
    g=1-0.62*np.clip(env/0.10,0,1);return g

if __name__=='__main__':
    import os
    d='/home/claude/unmasked-3d-render/vo25/';vo=np.concatenate([load(d+f'S_{k}.mp3') for k in (1,2,3)]);n=len(vo)
    bg=synth(n/SR)[:n]
    # slow swell sections (tension rises every ~2 min)
    t=np.arange(n)/SR;sw=0.8+0.2*np.sin(2*np.pi*t/150)
    bg=bg*duck(vo,n)*0.32*sw
    fi=int(SR*2);bg[:fi]*=np.linspace(0,1,fi);fo=int(SR*4);bg[-fo:]*=np.linspace(1,0.2,fo)
    mix=vo+bg;mix=np.clip(mix/max(1,np.max(np.abs(mix))/0.97),-1,1)
    raw=(mix*32767).astype(np.int16)
    w=wave.open('/tmp/mix25.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes(raw.tobytes());w.close();print(n/SR)
