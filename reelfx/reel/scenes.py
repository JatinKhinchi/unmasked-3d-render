from lib import *
import lib
PLANE=plane();MF=man_fall();BUND=bundle();BILL=bill()
def U(t,d):return min(max(t/d,0),1)
# ---------- 1 airport dusk ----------
def airport(t,d,P=None):
    fr=np.zeros((H,W,3),np.float32);u=U(t,d);cam=Cam(0,-40*u,1.0+0.30*ease(u))
    vgrad(fr,[(0,'#1e2c58'),(.32,'#6d5a8c'),(.52,'#e17f69'),(.7,'#ffb67e'),(1,'#ffd9a0')])
    put(fr,glow(520,'#ffe0a0','rg1'),0,-180,0.2,cam,1,0,0.9,add=True)
    scroll(fr,CL3,-520,18,t,cam,0.3,1.4,0.5)
    mt=L('rmt','<svg xmlns="http://www.w3.org/2000/svg" width="2600" height="520"><defs><linearGradient id="m" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6a5a8a"/><stop offset="1" stop-color="#3d3a66"/></linearGradient></defs><path d="M0 520 L0 300 L220 190 L420 290 L640 120 L900 300 L1180 200 L1460 330 L1740 170 L2040 310 L2300 230 L2600 320 L2600 520Z" fill="url(#m)"/></svg>',2600,520)
    put(fr,mt,0,-40,0.35,cam,1.3)
    term=L('rterm','<svg xmlns="http://www.w3.org/2000/svg" width="1500" height="720"><defs><linearGradient id="b" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5a5f86"/><stop offset="1" stop-color="#2f3452"/></linearGradient><linearGradient id="w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffe3a0"/><stop offset="1" stop-color="#ffb35c"/></linearGradient></defs><rect x="0" y="260" width="1500" height="460" fill="url(#b)"/><rect x="-10" y="236" width="1520" height="40" fill="#1e2238"/><rect x="0" y="230" width="1500" height="8" fill="#ffcf8a" opacity=".8"/>'+"".join(f'<rect x="{50+i*88}" y="330" width="62" height="96" rx="5" fill="url(#w)"/><rect x="{50+i*88}" y="470" width="62" height="96" rx="5" fill="url(#w)"/>' for i in range(16))+'<rect x="1160" y="40" width="120" height="240" fill="#2a2f4a"/><rect x="1120" y="0" width="200" height="60" rx="14" fill="#ffcf8a"/><rect x="560" y="560" width="380" height="160" fill="url(#w)"/></svg>',1500,720)
    put(fr,term,0,170,0.7,cam,1.0)
    ap=L('rap','<svg xmlns="http://www.w3.org/2000/svg" width="2400" height="900"><defs><linearGradient id="a" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4a4660"/><stop offset=".15" stop-color="#34364e"/><stop offset="1" stop-color="#1a1d2c"/></linearGradient></defs><rect width="2400" height="900" fill="url(#a)"/><rect y="110" width="2400" height="8" fill="#f4c04a" opacity=".85"/>'+"".join(f'<rect x="{i*260}" y="330" width="140" height="12" fill="#e8e8ee" opacity=".55"/>' for i in range(10))+'</svg>',2400,900)
    put(fr,ap,0,620,1.0,cam,1.0)
    x=lerp(-1150,160,ease(u));put(fr,PLANE,x,400,1.0,cam,1.5)
    for i,lx in enumerate((-520,40,560)):
        put(fr,glow(90,'#ffd9a0','rgl'),lx+t*-40%1,330,0.9,cam,1,0,0.9,add=True)
    for i in range(5):
        by=-420+i*60+math.sin(t*3+i)*14;put(fr,bird(int(t*6+i)%2),((-t*160+i*260)%1500)-760,by,0.5,cam,1.2,0,0.8)
    return fr
# ---------- 2 ticket counter ----------
def counter(t,d,P=None):
    fr=np.zeros((H,W,3),np.float32);u=U(t,d);cam=Cam(0,0,1.0+0.25*ease(u))
    vgrad(fr,[(0,'#3a4160'),(1,'#1d2238')])
    for i in range(6):put(fr,L('rwin','<svg xmlns="http://www.w3.org/2000/svg" width="220" height="360"><rect width="220" height="360" rx="10" fill="#ffd89a" opacity=".35"/></svg>',220,360),-420+i*170,-560,0.3,cam)
    desk=L('rdesk','<svg xmlns="http://www.w3.org/2000/svg" width="1500" height="900"><rect width="1500" height="900" fill="#5a3d28"/><rect width="1500" height="40" fill="#8a6644"/><rect y="40" width="1500" height="860" fill="#4a3220"/></svg>',1500,900)
    put(fr,desk,0,560,1.0,cam)
    tick=L('rtick','<svg xmlns="http://www.w3.org/2000/svg" width="560" height="260"><rect width="560" height="260" rx="16" fill="#f4f1e6"/><rect x="0" y="0" width="560" height="44" rx="16" fill="#c8281e"/><rect x="30" y="80" width="360" height="14" fill="#8a8a8a"/><rect x="30" y="112" width="260" height="14" fill="#aaa"/><rect x="30" y="160" width="200" height="40" fill="#222"/><circle cx="460" cy="170" r="50" fill="none" stroke="#c8281e" stroke-width="6"/></svg>',560,260)
    k=ease(u*1.4);put(fr,tick,lerp(700,0,k),250,1.0,cam,1.0,lerp(8,-3,k))
    bx=lerp(-760,-120,ease(min(1,u*1.2)));put(fr,BILL,bx,60+math.sin(t*5)*5,1.0,cam,1.6,lerp(-12,6,u))
    hand=L('rhand','<svg xmlns="http://www.w3.org/2000/svg" width="420" height="200"><rect x="-10" y="40" width="240" height="120" rx="40" fill="#20242e"/><rect x="200" y="50" width="30" height="100" fill="#f1f1ee"/><path d="M220 60 Q330 40 400 70 Q420 90 400 112 Q330 140 220 140Z" fill="#e0ad86"/><rect x="330" y="50" width="70" height="26" rx="13" fill="#e0ad86"/></svg>',420,200)
    put(fr,hand,bx-330,65+math.sin(t*5)*5,1.0,cam,1.5,lerp(-12,6,u))
    for i in range(9):
        a=(t*0.6+i/9)%1;put(fr,glow(30,'#ffe0a0','rdust'),((i*173)%900)-450+math.sin(t+i)*30,-500+a*1000,0.8,cam,1,0,0.5,add=True)
    return fr
# ---------- 3 briefcase cash burst ----------
def case_burst(t,d,P=None):
    fr=np.zeros((H,W,3),np.float32);u=U(t,d);cam=Cam(0,0,1.0+0.12*ease(u))
    vgrad(fr,[(0,'#1c2b25'),(1,'#0b1512')])
    put(fr,L('rrays2',"<svg xmlns='http://www.w3.org/2000/svg' width='1600' height='1600'><defs><radialGradient id='f'><stop offset='0' stop-color='#9fffb0' stop-opacity='.55'/><stop offset='1' stop-color='#9fffb0' stop-opacity='0'/></radialGradient></defs><circle cx='800' cy='800' r='800' fill='url(#f)'/></svg>",1600,1600),0,120,0.5,cam,1.4,t*8,0.8,add=True)
    case=L('rcase','<svg xmlns="http://www.w3.org/2000/svg" width="760" height="420"><rect x="20" y="120" width="720" height="290" rx="24" fill="#6b4a2a"/><rect x="40" y="140" width="680" height="250" rx="14" fill="#2a1a0c"/><rect x="330" y="96" width="100" height="40" rx="14" fill="none" stroke="#2a1a0c" stroke-width="10"/><rect x="20" y="260" width="720" height="16" fill="#4a3018"/></svg>',760,420)
    lid=L('rlid','<svg xmlns="http://www.w3.org/2000/svg" width="760" height="330"><rect x="20" y="20" width="720" height="290" rx="24" fill="#7b5632"/><rect x="40" y="40" width="680" height="250" rx="14" fill="#5a3d22"/></svg>',760,330)
    open_=ease(min(1,u*3));put(fr,case,0,380,1.0,cam,1.2)
    put(fr,lid,0,380-170*1.2,1.0,cam,1.2,-open_*105,1,(380,310))
    for i in range(34):
        r=random.Random(i);t0=0.12+r.random()*0.5;a=t-t0*d*0.5
        if a<0:continue
        vx=r.uniform(-520,520);vy=-r.uniform(900,1700);x=vx*a;y=380+vy*a+1500*a*a*0.5
        put(fr,BUND if i%3 else BILL,x,y-80,1.0,cam,r.uniform(.8,1.5),a*r.uniform(-260,260)+r.uniform(0,90),1.0)
    return fr
# ---------- 4 the jump ----------
def jump(t,d,P=None):
    fr=np.zeros((H,W,3),np.float32);u=U(t,d);cam=Cam(0,u*600,1.0)
    night_sky(fr,t,C0,speed=20)
    # clouds streak upward
    for i in range(14):
        r=random.Random(i);y=((r.uniform(0,2600)-t*1500*(0.7+r.random()*0.8))%2700)-800;put(fr,CL1 if i%2 else CL3,r.uniform(-700,700),y,0,C0,0.9,0,0.55)
    # plane fuselage tail at top
    pl_y=-760+u*-1000
    put(fr,PLANE,300,pl_y,0,C0,1.6,0)
    r2=lambda a:a
    ph=ease(min(1,u*2.2));x=lerp(-60,0,ph)+math.sin(t*3)*14;y=lerp(-640,150,ph)
    put(fr,glow(300,'#ffffff','rjg'),x,y,0,C0,1.2,0,0.25,add=True)
    put(fr,MF,x,y,0,C0,1.5+0.9*ph,math.sin(t*2.2)*14-8)
    for i in range(10):
        a=(t*3+i/10)%1;put(fr,glow(24,'#ffffff','rbub'),((i*131)%800)-400,900-a*1900,0,C0,1,0,0.45,add=True)
    return fr
# ---------- 5 empty seat 18-E ----------
def seat(t,d,P=None):
    fr=np.zeros((H,W,3),np.float32);u=U(t,d);cam=Cam(0,0,1.0+0.9*ease(u)**1.3)
    vgrad(fr,[(0,'#2a3350'),(1,'#10131f')])
    wall=L('rwall','<svg xmlns="http://www.w3.org/2000/svg" width="1400" height="1000"><rect width="1400" height="1000" fill="#c9cfe0"/><rect y="520" width="1400" height="480" fill="#8a90a8"/>'+"".join(f'<rect x="{80+i*270}" y="150" width="150" height="220" rx="70" fill="#14192e"/><rect x="{92+i*270}" y="162" width="126" height="196" rx="60" fill="#1d2848"/>' for i in range(5))+'</svg>',1400,1000)
    put(fr,wall,0,-300,0.6,cam,1.2)
    seatimg=L('rseat','<svg xmlns="http://www.w3.org/2000/svg" width="760" height="1000"><rect x="150" y="760" width="460" height="200" rx="46" fill="#1f4a8a"/><rect x="120" y="120" width="520" height="700" rx="120" fill="#2a5fae"/><rect x="190" y="180" width="380" height="520" rx="80" fill="#3472c8"/><rect x="250" y="40" width="260" height="120" rx="50" fill="#2a5fae"/><rect x="70" y="520" width="90" height="300" rx="36" fill="#18386a"/><rect x="600" y="520" width="90" height="300" rx="36" fill="#18386a"/><rect x="330" y="80" width="100" height="40" rx="8" fill="#e8e8ee"/></svg>',760,1000)
    put(fr,seatimg,0,100,1.0,cam,1.0)
    put(fr,glow(620,'#fff2c0','rsp'),0,-330+math.sin(t*2)*40,1.0,cam,1.4,0,0.28+0.1*math.sin(t*5),add=True)
    for i in range(16):
        a=(t*0.35+i/16)%1;put(fr,glow(14,'#ffffff','rdm'),((i*97)%900)-450+math.sin(t*2+i)*40,500-a*1100,1.0,cam,1,0,0.7,add=True)
    return fr
