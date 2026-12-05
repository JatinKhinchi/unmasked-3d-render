import json,sys,wave,numpy as np,subprocess,os
SR=44100;HERE=os.path.dirname(os.path.abspath(__file__));ROOT=HERE+'/..'
tl=json.load(open(ROOT+'/timeline_cut.json'));T=tl['T'];N=int(T*SR);out=np.zeros(N,np.float32);rng=np.random.default_rng(3)
def lp(x,k):
    from scipy.ndimage import uniform_filter1d as uf;return uf(x,k)
def add(t0,x,g):
    a=int(t0*SR);b=min(N,a+len(x))
    if a<N:out[a:b]+=x[:b-a]*g
def noise(d):return rng.standard_normal(int(d*SR)).astype(np.float32)
def env(x,a=0.05,r=0.2):
    n=len(x);e=np.ones(n,np.float32);ia=int(a*SR);ir=int(r*SR);e[:ia]=np.linspace(0,1,max(ia,1));e[-ir:]=np.linspace(1,0,max(ir,1));return x*e
def rainb(d):return env(lp(noise(d),3)*0.5,0.3,0.4)
def thunder(d=2.2):
    x=lp(noise(d),600);x*=np.exp(-np.linspace(0,4,len(x)));return x*4
def whoosh(d=2.0):
    x=lp(noise(d),40);e=np.sin(np.linspace(0,np.pi,len(x)))**2;return x*e*3
def boom(d=1.2):
    x=lp(noise(d),300)*np.exp(-np.linspace(0,6,int(d*SR)));return x*5
def steps(d,rate=1.9):
    x=np.zeros(int(d*SR),np.float32);t=0
    while t<d-0.1:
        k=lp(noise(0.08),120)*np.exp(-np.linspace(0,9,int(0.08*SR)));x[int(t*SR):int(t*SR)+len(k)]+=k[:len(x)-int(t*SR)]*4;t+=1/rate
    return x
def engine(d):
    t=np.arange(int(d*SR))/SR;return (np.sin(2*np.pi*55*t)*0.3+np.sin(2*np.pi*110*t+np.sin(t*9))*0.15+lp(noise(d),30)*0.5)*np.minimum(1,t*3)
def tick(d):
    x=np.zeros(int(d*SR),np.float32)
    for s in np.arange(0,d,0.5):
        k=np.exp(-np.linspace(0,30,int(0.03*SR)))*np.sin(np.linspace(0,300,int(0.03*SR)));x[int(s*SR):int(s*SR)+len(k)]+=k[:len(x)-int(s*SR)]*0.8
    return x
def murmur(d):return env(lp(noise(d),18)*1.3,0.3,0.3)
def wind(d):return env(lp(noise(d),90)*2.0,0.5,0.5)
for s in tl['shots']:
    t0,t1=s['t0'],s['t1'];d=t1-t0;bg=s['bg']
    if bg in('storm','hole','camp'):
        add(t0,rainb(d),0.12 if bg!='camp' else 0.05)
        if bg=='storm':add(t0+0.3,thunder(),0.35)
    if bg in('hole','trail','border','refugees','bazaar') and s['chars']:add(t0,steps(d),0.3)
    if bg in('jets','airhit','airfield'):add(t0,whoosh(min(d+0.5,3)),0.22)
    if bg=='airhit' or (bg=='jets' and s['args'].get('flak')):add(t0+0.4,boom(),0.3)
    if bg=='road':add(t0,engine(d),0.12)
    if bg in('village','refugees','celeb','court'):add(t0,murmur(d),0.10)
    if bg=='plain' and any(o[0]=='icon' and o[4]=='clock' for o in s['ov']):add(t0,tick(d),0.5)
    if bg=='dig':add(t0,steps(d,4.5)*0.7,0.25)
    if bg in('trail','portrait','map') :add(t0,wind(d),0.05)
out=np.clip(out,-1,1)
w=wave.open('/tmp/sfx.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((out*32767).astype(np.int16).tobytes());w.close()
# voice-only mix (no BGM)
vo=ROOT+'/vo25/vo_only.wav'
if not os.path.exists(vo):
    subprocess.run(['ffmpeg','-y','-v','error']+sum([['-i',ROOT+f'/vo25/S_{k}.mp3'] for k in (1,2,3)],[])+['-filter_complex','[0][1][2]concat=n=3:v=0:a=1','-ac','1','-ar',str(SR),vo],check=True)
subprocess.run(['ffmpeg','-y','-v','error','-i',vo,'-i','/tmp/sfx.wav','-filter_complex',f'[0]volume=1.0[a];[1]volume=0.45[b];[a][b]amix=inputs=2:normalize=0,atrim=0:{T},loudnorm=I=-16:TP=-1.5','-ac','2','-c:a','aac','-b:a','128k',ROOT+'/vo25/cut_audio.m4a'],check=True)
print('audio ok',T)
