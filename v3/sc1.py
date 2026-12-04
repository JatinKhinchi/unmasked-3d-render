from lib import *
def clouds(name,col,seed,w=2600,h=520,n=9,op=.5,blur=18):
    r=random.Random(seed);g=""
    for _ in range(n):
        cx,cy=r.uniform(0,w),r.uniform(90,h-90);rx=r.uniform(190,420)
        for k in range(4):g+=f'<ellipse cx="{(cx+r.uniform(-rx*.6,rx*.6)):.0f}" cy="{cy+r.uniform(-24,24):.0f}" rx="{rx*r.uniform(.4,.8):.0f}" ry="{rx*r.uniform(.12,.2):.0f}" fill="{col}"/>'
    return L(name,f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}"><defs><filter id="b"><feGaussianBlur stdDeviation="{blur}"/></filter></defs><g filter="url(#b)" opacity="{op}">{g}</g></svg>',w,h)
def stars(name,n=150,w=2400,h=900,seed=3):
    r=random.Random(seed);g="".join(f'<circle cx="{r.uniform(0,w):.0f}" cy="{r.uniform(0,h):.0f}" r="{r.choice([1.4,1.8,2.4,3.0]):.1f}" fill="#fff" opacity="{r.uniform(.35,1):.2f}"/>' for _ in range(n))
    return L(name,f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}">{g}</svg>',w,h)
STORM=[(0,'#06080f'),(.5,'#10172b'),(.85,'#222c48'),(1,'#303c5e')]
DAWN=[(0,'#2a3558'),(.5,'#8a6a8a'),(.8,'#f0a070'),(1,'#ffd9a0')]
DAYS=[(0,'#7fb4dc'),(.6,'#c6e3f0'),(1,'#f4eed6')]
DUSK=[(0,'#27305a'),(.45,'#8a5a86'),(.8,'#f08a6a'),(1,'#ffc98a')]
CLS1=clouds('s1c1','#566080',1,op=.75);CLS2=clouds('s1c2','#394462',2,op=.8);CLS3=clouds('s1c3','#7d89ae',3,op=.5)
CLD1=clouds('s1d1','#ffffff',4,op=.7);CLD2=clouds('s1d2','#e8eef8',5,op=.55)
SK1=skyline('sk1',2600,640,11,'#05070d',lit=0.10);SK2=skyline('sk2',2600,520,12,'#0a0f1c',lit=0.16);SK3=skyline('sk3',2600,420,13,'#121a2e',lit=0.22,n=30)
def sc_scroll(fr,img,y,speed,t,cam,d,s=1.0,alpha=1.0,add=False):
    w=img.shape[1]*s;off=(-t*speed)%w;x=-off-w
    while x<W/cam.z+w+abs(cam.x*d):
        put(fr,img,x+w/2,y,d,cam,s,0,alpha,None,add);x+=w
def storm_bg(fr,t,cam,speed=40):
    vgrad(fr,STORM)
    sc_scroll(fr,CLS2,-330,speed*0.3,t,cam,0.25,1.4,0.9);sc_scroll(fr,CLS1,-120,speed*0.6,t,cam,0.45,1.3,0.9);sc_scroll(fr,CLS3,120,speed,t,cam,0.7,1.2,0.7)
def city_night(t,d,v=0):
    u=t/d;fr=np.zeros((H,W,3),np.float32);cam=smoothcam(u,(-120+v*60,0,1.0),(160+v*40,-20,1.22))
    storm_bg(fr,t,cam)
    fl=flash(t,[0.9+0.3*v,2.1])
    put(fr,bolt(3+v),-300+v*500,-450,0.4,cam,1.0,0,0.9 if fl>0 else 0,None,True)
    put(fr,SK1,0,160,0.5,cam,1.0);put(fr,SK2,500,260,0.75,cam,1.0);put(fr,SK3,-300,380,1.0,cam,1.0)
    overlay_flash(fr,fl);rain(fr,t,seed=4+v);return fr
def clock(t,d,v=0):
    u=t/d;fr=np.zeros((H,W,3),np.float32);vgrad(fr,[(0,'#14110f'),(1,'#2a221c')]);cam=smoothcam(u,(0,0,1.0),(0,0,1.18))
    put(fr,glow(700,'#ffb866','clk_g'),0,0,0.9,cam,1.0,0,0.35,None,True)
    S_=520
    face=np.zeros((S_*2+40,S_*2+40,4),np.uint8);c=(S_+20,S_+20)
    cv2.circle(face,c,S_+10,(30,24,20,255),-1,cv2.LINE_AA);cv2.circle(face,c,S_-8,(236,228,208,255),-1,cv2.LINE_AA);cv2.circle(face,c,S_-8,(70,50,36,255),10,cv2.LINE_AA)
    for i in range(60):
        a=i*math.pi/30;r0=S_-30 if i%5 else S_-62;cv2.line(face,(int(c[0]+r0*math.cos(a)),int(c[1]+r0*math.sin(a))),(int(c[0]+(S_-18)*math.cos(a)),int(c[1]+(S_-18)*math.sin(a))),(40,32,28,255),6 if i%5==0 else 3,cv2.LINE_AA)
    mins=30*ease(min(1,u*1.15));hr=12+mins/60
    ha=(hr%12)/12*2*math.pi-math.pi/2;ma=mins/60*2*math.pi-math.pi/2;sa=(t*6)%60/60*2*math.pi-math.pi/2
    cv2.line(face,c,(int(c[0]+S_*0.5*math.cos(ha)),int(c[1]+S_*0.5*math.sin(ha))),(30,24,20,255),22,cv2.LINE_AA)
    cv2.line(face,c,(int(c[0]+S_*0.78*math.cos(ma)),int(c[1]+S_*0.78*math.sin(ma))),(30,24,20,255),14,cv2.LINE_AA)
    cv2.line(face,c,(int(c[0]+S_*0.82*math.cos(sa)),int(c[1]+S_*0.82*math.sin(sa))),(180,40,30,255),5,cv2.LINE_AA);cv2.circle(face,c,20,(180,40,30,255),-1,cv2.LINE_AA)
    put(fr,face,0,0,1.0,cam,0.9,0);rain(fr,t,n=120,alpha=0.12,seed=9);return fr
def storm_sky(t,d,v=0):
    u=t/d;fr=np.zeros((H,W,3),np.float32);cam=smoothcam(u,(0,80,1.0),(80,-60,1.2));storm_bg(fr,t,cam,speed=90)
    ts=[0.4,1.3,2.2];fl=flash(t,ts)
    for i,T in enumerate(ts):
        if 0<=t-T<0.3:put(fr,bolt(20+i+v),-500+i*520,-430,0.5,cam,1.2,0,1,None,True)
    overlay_flash(fr,fl);rain(fr,t,n=380,seed=7);return fr
LAMP=L('s1lamp','<svg xmlns="http://www.w3.org/2000/svg" width="80" height="560"><rect x="34" y="60" width="12" height="500" fill="#0c0f18"/><path d="M10 70 Q40 20 70 70Z" fill="#0c0f18"/><rect x="26" y="62" width="28" height="14" rx="5" fill="#d8c890"/></svg>',80,560)
WIN=L('s1win','<svg xmlns="http://www.w3.org/2000/svg" width="200" height="260"><rect width="200" height="260" fill="#0a0e18"/><rect x="14" y="16" width="172" height="228" fill="#f5c470"/><path d="M100 16V244M14 130H186" stroke="#0a0e18" stroke-width="8"/></svg>',200,260)
def lamps_out(t,d,v=0):
    u=t/d;fr=np.zeros((H,W,3),np.uint8).astype(np.float32);cam=smoothcam(u,(-200,0,1.0),(300,-10,1.15));storm_bg(fr,t,cam)
    put(fr,SK2,300,260,0.75,cam,1.0);put(fr,SK3,-200,380,0.9,cam,1.0)
    vgrad_g=np.linspace(0,1,H)[:,None,None]
    gnd=np.zeros((H,W,3),np.float32);gnd[:]=(14,18,28)
    fr[int(H*0.72):]=gnd[int(H*0.72):]
    for i in range(8):
        x=-700+i*330;on=u<(0.12+i*0.11)
        put(fr,LAMP,x,150,1.0,cam,1.0)
        if on:put(fr,glow(260,'#ffe0a0','lg'),x+0,-80,1.0,cam,1.0,0,0.85,None,True)
    for i in range(4):
        x=-500+i*620;on=u<(0.3+i*0.14)
        if on:put(fr,WIN,x,-30,0.95,cam,1.1)
    rain(fr,t,seed=12);overlay_flash(fr,flash(t,[2.3]));return fr
def camp_wall(t,d,v=0):
    u=t/d;fr=np.zeros((H,W,3),np.float32);cam=smoothcam(u,(-450,0,1.0),(450,-10,1.18));storm_bg(fr,t,cam,speed=60)
    B=brick('cw',3600,420,(86,60,52),3,(40,34,36));BL=B.copy();BL[...,:3]=(BL[...,:3]*0.55).astype(np.uint8)
    put(fr,BL,0,250,0.7,cam,1.3);put(fr,B,0,330,1.0,cam,1.3)
    put(fr,barbed(3600,2),0,70,1.0,cam,1.3)
    TW=L('tower','<svg xmlns="http://www.w3.org/2000/svg" width="220" height="520"><rect x="30" y="150" width="14" height="370" fill="#10131c"/><rect x="176" y="150" width="14" height="370" fill="#10131c"/><path d="M40 330 L180 330 M40 440 L180 440 M40 330 L180 440 M180 330 L40 440" stroke="#10131c" stroke-width="6"/><rect x="10" y="80" width="200" height="80" fill="#10131c"/><path d="M0 84 L110 20 L220 84Z" fill="#0a0d14"/><rect x="40" y="100" width="140" height="34" fill="#d8b860"/></svg>',220,520)
    put(fr,TW,500,-120,1.0,cam,1.3);beam(fr,int(W/2+(500-cam.x)*cam.z+ (110)*cam.z),int(H/2+(-20-cam.y)*cam.z),1.1+0.6*math.sin(t*1.3),1500,0.16,0.35)
    rain(fr,t,seed=14);overlay_flash(fr,flash(t,[1.9]));return fr
def hole_exit(t,d,v=0):
    u=t/d;fr=np.zeros((H,W,3),np.float32);cam=smoothcam(u,(0,0,1.0),(40,20,1.35))
    B=brick('he',2600,1500,(72,52,46),5,(36,30,32),bw=110,bh=46)
    put(fr,B,0,0,1.0,cam,1.0);
    hole=np.zeros((300,420,4),np.uint8);cv2.ellipse(hole,(210,150),(190,120),0,0,360,(2,2,5,255),-1,cv2.LINE_AA);hole[...,:3]=cv2.GaussianBlur(hole[...,:3],(0,0),3)
    put(fr,hole,0,60,1.0,cam,1.0)
    P=dark()
    for i in range(3):
        k=ease(min(1,max(0,(u-0.08-i*0.24)/0.42)))
        if k<=0:continue
        x=lerp(-40,-380+i*300,k);y=lerp(80,330,k)
        put_char(fr,P,x,y,1.0,cam,1.5,t+i,walk=True,speed=3.0,lean=-18*(1-k)+0,flip=False)
    overlay_flash(fr,flash(t,[1.2]),(160,180,230));rain(fr,t,n=240,alpha=0.22,seed=22);return fr
def trio_walk(t,d,v=0):
    u=t/d;fr=np.zeros((H,W,3),np.float32);cam=smoothcam(u,(0,0,1.0),(0,-10,1.12));storm_bg(fr,t,cam,speed=80)
    sc_scroll(fr,SK2,260,60,t,cam,0.8,1.0);sc_scroll(fr,SK3,380,160,t,cam,1.0,1.0)
    fr[int(H*0.74):]=(18,22,32)
    PL=[pilot(),pilot(jacket='#55613f',pants='#55613f',skin='#c99870'),pilot(jacket='#42503a',pants='#42503a',skin='#e0b088')]
    for i,P in enumerate(PL):
        put_char(fr,P,-260+i*250,360,1.0,cam,1.18-0.07*i,t+i*0.4,walk=True,speed=6.0)
    fl=flash(t,[0.9]);overlay_flash(fr,fl);rain(fr,t,seed=30);return fr
def ico_gun():return L('igun','<svg xmlns="http://www.w3.org/2000/svg" width="260" height="200"><path d="M20 60 H190 V100 H120 L100 170 H60 L72 100 H20Z" fill="#cfd4dc"/></svg>',260,200)
def ico_money():return L('imon','<svg xmlns="http://www.w3.org/2000/svg" width="260" height="170"><rect width="260" height="170" rx="14" fill="#8fd08a"/><circle cx="130" cy="85" r="44" fill="#4a9a5a"/><rect x="12" y="12" width="236" height="146" rx="8" fill="none" stroke="#2f7a3a" stroke-width="6"/></svg>',260,170)
def ico_map():return L('imap','<svg xmlns="http://www.w3.org/2000/svg" width="260" height="200"><path d="M10 30 L90 10 L170 34 L250 12 V170 L170 192 L90 168 L10 190Z" fill="#e8dcb4"/><path d="M90 10V168M170 34V192" stroke="#b09c66" stroke-width="4"/></svg>',260,200)
ICONS=[ico_gun(),ico_money(),ico_map()]
def empty_hands(t,d,v=0):
    u=t/d;fr=np.zeros((H,W,3),np.float32);vgrad(fr,[(0,'#0d1220'),(1,'#1d2740')]);cam=smoothcam(u,(0,0,1.0),(0,0,1.15))
    for i in range(2):
        hand=np.zeros((520,300,4),np.uint8);sk=(214,170,134,255)
        cv2.rectangle(hand,(100,260),(200,520),(60,70,48,255),-1)
        cv2.ellipse(hand,(150,210),(82,100),0,0,360,sk,-1,cv2.LINE_AA)
        for k,a in enumerate([-30,-12,6,22]):
            x=150+int(46*math.sin(math.radians(a))*2);cv2.ellipse(hand,(110+k*28,int(100-abs(k-1.5)*8)),(15,58),0,0,360,sk,-1,cv2.LINE_AA)
        cv2.ellipse(hand,(70,200),(18,52),-35,0,360,sk,-1,cv2.LINE_AA)
        put(fr,hand,-260+i*520,60+math.sin(t*2+i)*8,1.0,cam,1.5,(-8 if i==0 else 8)+math.sin(t*3+i)*3)
    for i,ic in enumerate(ICONS):
        k=ease(min(1,max(0,(u-0.18-i*0.2)/0.25)));
        if k<=0:continue
        x=-500+i*500;y=-320+k*0
        put(fr,ic,x,y,1.0,cam,0.7*k+0.3,math.sin(t*2+i)*4,k)
        if u>0.3+i*0.2:
            kk=min(1,(u-0.3-i*0.2)/0.12);sx,sy=W/2+(x-cam.x)*cam.z,H/2+(y-cam.y)*cam.z
            cv2.line(fr,(int(sx-110),int(sy-90)),(int(sx-110+220*kk),int(sy-90+180*kk)),(235,60,50),16,cv2.LINE_AA)
            if kk>0.5:cv2.line(fr,(int(sx+110),int(sy-90)),(int(sx+110-220*(kk-0.5)*2),int(sy-90+180*(kk-0.5)*2)),(235,60,50),16,cv2.LINE_AA)
    return fr
KNIFE=L('knife','<svg xmlns="http://www.w3.org/2000/svg" width="620" height="120"><path d="M0 40 L420 30 Q470 50 420 84 L0 80Z" fill="#cfd5dd"/><path d="M0 40 L420 30" stroke="#fff" stroke-width="4"/><rect x="410" y="34" width="210" height="52" rx="22" fill="#2b241f"/></svg>',620,120)
FORK=L('fork','<svg xmlns="http://www.w3.org/2000/svg" width="640" height="140"><path d="M0 20 H250 Q300 70 250 70 H0Z M0 80 H250 Q300 70 250 70Z" fill="#cfd5dd"/><path d="M0 10 H260 V30 H0Z M0 40 H260 V60 H0Z M0 70 H260 V90 H0Z M0 100 H260 V120 H0Z" fill="#cfd5dd"/><rect x="250" y="50" width="390" height="40" rx="18" fill="#cfd5dd"/></svg>',640,140)
def knife_fork(t,d,v=0):
    u=t/d;fr=np.zeros((H,W,3),np.float32);cam=smoothcam(u,(-80,0,1.0),(80,10,1.2))
    B=brick('kf',2800,1500,(112,78,60),8,(52,44,42),bw=150,bh=62);put(fr,B,0,0,1.0,cam,1.0)
    put(fr,glow(900,'#ffd9a0','kfg'),-300,-300,0.9,cam,1.0,0,0.35,None,True)
    sx=math.sin(t*9)*40
    put(fr,KNIFE if v%2==0 else FORK,200+sx,70+math.sin(t*9)*4,1.0,cam,1.0,-6+math.sin(t*9)*2)
    r=random.Random(5)
    for i in range(46):
        ph=(t*0.9+i*0.173)%1;x0=-300+r.uniform(-60,60);vx=r.uniform(-60,60)
        put(fr,glow(14,'#e8d8c0','dust'),x0+vx*ph,70+ph*420+r.uniform(0,30),1.0,cam,1.0,0,(1-ph)*0.9)
    fr*=0.92;return fr
def compass(t,d,v=0):
    u=t/d;fr=np.zeros((H,W,3),np.float32);vgrad(fr,[(0,'#161c2c'),(1,'#2e3a58')]);cam=smoothcam(u,(0,0,1.0),(0,0,1.25))
    put(fr,glow(800,'#9ab4ff','cmpg'),0,0,0.9,cam,1.0,0,0.25,None,True)
    S_=380;face=np.zeros((2*S_+40,2*S_+40,4),np.uint8);c=(S_+20,S_+20)
    cv2.circle(face,c,S_,(60,50,40,255),-1,cv2.LINE_AA);cv2.circle(face,c,S_-26,(224,214,184,255),-1,cv2.LINE_AA)
    for i in range(36):
        a=i*math.pi/18;r0=S_-60 if i%9 else S_-90;cv2.line(face,(int(c[0]+r0*math.cos(a)),int(c[1]+r0*math.sin(a))),(int(c[0]+(S_-34)*math.cos(a)),int(c[1]+(S_-34)*math.sin(a))),(50,40,34,255),5,cv2.LINE_AA)
    cv2.putText(face,'N',(c[0]-22,c[1]-S_+150),cv2.FONT_HERSHEY_DUPLEX,2.0,(180,40,30),5,cv2.LINE_AA)
    put(fr,face,0,0,1.0,cam,1.0)
    ang=-90+math.exp(-3.2*u)*math.sin(u*28)*70+ (1-ease(u))*40
    nd=np.zeros((2*S_+40,2*S_+40,4),np.uint8);a=math.radians(ang)
    cv2.line(nd,c,(int(c[0]+S_*0.66*math.cos(a)),int(c[1]+S_*0.66*math.sin(a))),(200,40,32,255),16,cv2.LINE_AA)
    cv2.line(nd,c,(int(c[0]-S_*0.5*math.cos(a)),int(c[1]-S_*0.5*math.sin(a))),(230,230,236,255),16,cv2.LINE_AA);cv2.circle(nd,c,22,(40,30,24,255),-1,cv2.LINE_AA)
    put(fr,nd,0,0,1.0,cam,1.0)
    # battery + wire bits
    bat=L('bat','<svg xmlns="http://www.w3.org/2000/svg" width="220" height="90"><rect width="190" height="90" rx="10" fill="#3a3f48"/><rect x="190" y="28" width="26" height="34" fill="#9aa0aa"/><rect x="20" y="20" width="60" height="50" fill="#d8b030"/></svg>',220,90)
    put(fr,bat,-720,300+math.sin(t*1.6)*10,1.05,cam,1.0,-12);return fr
BUS=L('bus','<svg xmlns="http://www.w3.org/2000/svg" width="900" height="360"><rect x="20" y="40" width="860" height="250" rx="32" fill="#b9382e"/><rect x="20" y="170" width="860" height="40" fill="#e8d8a0"/><g fill="#1a2030">'+''.join(f'<rect x="{60+i*130}" y="70" width="104" height="80" rx="10"/>' for i in range(6))+'</g><g fill="#ffd98a" opacity=".55">'+''.join(f'<rect x="{66+i*130}" y="76" width="92" height="68" rx="8"/>' for i in range(6))+'</g><rect x="20" y="290" width="860" height="22" fill="#2a2a2e"/><circle cx="190" cy="318" r="48" fill="#111"/><circle cx="190" cy="318" r="22" fill="#666"/><circle cx="700" cy="318" r="48" fill="#111"/><circle cx="700" cy="318" r="22" fill="#666"/><rect x="866" y="200" width="30" height="40" fill="#fff0b0"/></svg>',900,360)
def road_scene(fr,t,cam,mode='night'):
    if mode=='night':
        vgrad(fr,STORM);sc_scroll(fr,CLS3,-150,40,t,cam,0.3,1.3,0.7);sc_scroll(fr,SK3,260,100,t,cam,0.6,1.0);fr[int(H*0.66):]=(26,28,34)
    elif mode=='dawn':
        vgrad(fr,DAWN);sc_scroll(fr,CLD2,-200,30,t,cam,0.3,1.2,0.6);sc_scroll(fr,SK3,230,120,t,cam,0.6,1.0,0.7);fr[int(H*0.66):]=(86,78,70)
    else:
        vgrad(fr,DAYS);sc_scroll(fr,CLD1,-200,30,t,cam,0.3,1.2,0.8);fr[int(H*0.66):]=(150,130,100)
    cv2.rectangle(fr,(0,int(H*0.64)),(W,int(H*0.66)),(10,12,16),-1)
def bus_night(t,d,v=0):
    u=t/d;fr=np.zeros((H,W,3),np.float32);cam=smoothcam(u,(-100,0,1.0),(100,0,1.1));road_scene(fr,t,cam,'night')
    for x in range(-2,12):
        xx=(x*260-t*900)%2900-500;cv2.rectangle(fr,(int(xx),int(H*0.86)),(int(xx+130),int(H*0.86)+10),(220,214,170),-1)
    bx=lerp(-1100,900,ease(u*0.95+0.03))
    put(fr,glow(700,'#ffe9a0','bhead'),bx+720,160,1.0,cam,1.0,0,0.7,None,True)
    put(fr,BUS,bx,60+math.sin(t*14)*3,1.0,cam,1.05)
    beam(fr,int(W/2+(bx+740-cam.x)*cam.z),int(H/2+(60+200-cam.y)*cam.z),0.0,1400,0.28,0.35)
    rain(fr,t,seed=41,alpha=0.28);return fr
TONGA=L('tonga','<svg xmlns="http://www.w3.org/2000/svg" width="900" height="460"><path d="M60 250 Q60 150 200 150 H420 Q470 150 470 250Z" fill="#7a4a2a"/><rect x="40" y="250" width="440" height="22" fill="#4a2e1c"/><path d="M470 250 L760 240" stroke="#4a2e1c" stroke-width="10"/><path d="M650 130 Q700 70 760 110 L840 120 Q870 130 860 160 L800 190 L780 300 L760 400 H730 L720 300 L690 400 H660 L670 290 Q600 260 610 190Z" fill="#6a4a30"/><path d="M700 100 Q730 60 760 80" stroke="#2a1a10" stroke-width="12" fill="none"/></svg>',900,460)
def tonga(t,d,v=0):
    u=t/d;fr=np.zeros((H,W,3),np.float32);cam=smoothcam(u,(-80,0,1.0),(80,0,1.08));road_scene(fr,t,cam,'dawn')
    bx=lerp(-1300,800,ease(u*0.9+0.05))
    wh=np.zeros((240,240,4),np.uint8);cv2.circle(wh,(120,120),110,(34,26,20,255),-1,cv2.LINE_AA);cv2.circle(wh,(120,120),84,(150,110,70,255),8,cv2.LINE_AA)
    for k in range(8):
        a=k*math.pi/4;cv2.line(wh,(120,120),(int(120+100*math.cos(a)),int(120+100*math.sin(a))),(150,110,70,255),6,cv2.LINE_AA)
    bob=math.sin(t*10)*5
    put(fr,TONGA,bx,100+bob,1.0,cam,1.0)
    put(fr,wh,bx+210,330,1.0,cam,1.0,t*260)
    for i in range(30):
        ph=(t*1.4+i*0.11)%1;put(fr,glow(40,'#d8c9a8','dst'),bx-200-ph*300+i*3,380+ph*-40+(i%5)*6,1.0,cam,1.0,0,(1-ph)*0.35)
    return fr
def feet_walk(t,d,v=0):
    u=t/d;fr=np.zeros((H,W,3),np.float32);vgrad(fr,[(0,'#6a584a'),(1,'#2c241e')]);cam=Cam(0,0,1.0)
    gy=int(H*0.78);fr[gy:]=(52,46,42)
    for x in range(-2,14):
        xx=int((x*200+t*500)%2800-400);cv2.line(fr,(xx,gy+30),(xx+120,gy+40),(66,58,50),4)
    sw=math.sin(t*6.0)
    for i,(c1,c2) in enumerate([('#d9a67e','#1c2a44'),('#c99870','#3a3028'),('#e0b088','#1c3a2c')]):
        P=char_parts(jacket=c2,pants=c2,skin=c1,hair='#1c1510',shirt='#bbb',tie=c2,shoe='#14100c')
        put_char(fr,P,-500+i*520,700,1.0,cam,2.6,t+i,walk=True,speed=6.0,phase=i*1.3)
    return fr
