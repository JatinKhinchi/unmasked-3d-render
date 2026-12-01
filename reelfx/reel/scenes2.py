from scenes import *
import json
GD=os.path.join(HERE,'geo')
# ---------- aisle dolly ----------
def aisle(t,d,P=None):
    fr=np.zeros((H,W,3),np.float32);u=U(t,d)
    vgrad(fr,[(0,'#d8deee'),(1,'#8a90a8')])
    # perspective: seats rows shrinking toward vanishing point; camera moves forward
    vp=(W/2,H*0.42)
    fl=L('rfloor','<svg xmlns="http://www.w3.org/2000/svg" width="100" height="100"><rect width="100" height="100" fill="#3a3f58"/></svg>',100,100)
    cv2.fillPoly(fr,[np.array([[0,H],[W,H],[vp[0]+90,vp[1]],[vp[0]-90,vp[1]]],np.int32)],(58,63,88))
    for k in range(9):
        z=((k-u*1.0)%9)/9.0   # 0 near ..1 far
        s=1/(1+z*7.0)
        sx=W/2;sy=vp[1]+(H-vp[1])*s*0.95
        for side in(-1,1):
            x=W/2+side*(380*s+60*s)
            put(fr,L('rseatS','<svg xmlns="http://www.w3.org/2000/svg" width="360" height="520"><rect x="40" y="300" width="280" height="200" rx="40" fill="#1f4a8a"/><rect x="20" y="40" width="320" height="400" rx="80" fill="#2a5fae"/><rect x="70" y="90" width="220" height="280" rx="50" fill="#3472c8"/></svg>',360,520),x-W/2,sy-H/2-250*s,0,C0,0.95*s*1.7)
            wy=vp[1]-250*s*1.2
            put(fr,L('rwinS','<svg xmlns="http://www.w3.org/2000/svg" width="130" height="190"><rect width="130" height="190" rx="60" fill="#10152a"/><rect x="10" y="10" width="110" height="170" rx="52" fill="#1d2848"/></svg>',130,190),(W/2+side*(520*s)-W/2),wy-H/2-80*s,0,C0,s*2.0)
    for i in range(7):
        a=(t*0.9+i/7)%1;put(fr,glow(16,'#ffffff','rdm2'),((i*151)%700)-350,-400+a*900,0,C0,1,0,0.4,add=True)
    return fr
# ---------- PNW map with route ----------
_MAP=None
def pmap():
    global _MAP
    if _MAP is not None:return _MAP
    lon0,lon1,lat0,lat1,ppd=-125.4,-116.9,40.2,49.6,205;w=int((lon1-lon0)*0.74*ppd);h=int((lat1-lat0)*ppd)
    C=dict(c=json.load(open(GD+'/countries.json'))['features'],a=json.load(open(GD+'/admin1.json'))['features'],r=json.load(open(GD+'/rivers.json'))['features'])
    P=lambda lo,la:(int((lo-lon0)*0.74*ppd),int((lat1-la)*ppd))
    im=np.zeros((h,w,3),np.uint8);yy=np.linspace(0,1,h)[:,None,None];im[:]=(np.array([30,100,150])*(1-yy)+np.array([14,56,100])*yy).astype(np.uint8)
    def rings(g):
        return g['coordinates'] if g['type']=='Polygon' else [r for p in g['coordinates'] for r in p] if g['type']=='MultiPolygon' else []
    for f in C['c']:
        for ring in rings(f['geometry']):
            a=np.array([P(x,y) for x,y in ring],np.int32)
            if a[:,0].max()<-50 or a[:,0].min()>w+50 or a[:,1].max()<-50 or a[:,1].min()>h+50:continue
            cv2.fillPoly(im,[a],(228,218,188))
    for f in C['a']:
        for ring in rings(f['geometry']):
            a=np.array([P(x,y) for x,y in ring],np.int32)
            if a[:,0].max()<-50 or a[:,0].min()>w+50 or a[:,1].max()<-50 or a[:,1].min()>h+50:continue
            cv2.polylines(im,[a],True,(186,170,136),3,cv2.LINE_AA)
    for f in C['r']:
        g=f['geometry']
        for ln in ([g['coordinates']] if g['type']=='LineString' else g['coordinates'] if g['type']=='MultiLineString' else []):
            a=np.array([P(x,y) for x,y in ln],np.int32)
            if a.size:cv2.polylines(im,[a],False,(90,150,200),3,cv2.LINE_AA)
    _MAP=(cv2.cvtColor(im,cv2.COLOR_RGB2RGBA),(lon0,lat1,ppd,w,h));_MAP[0][...,3]=255
    return _MAP
def mapxy(lo,la):
    im,(lon0,lat1,ppd,w,h)=pmap();return (lo-lon0)*0.74*ppd-w/2,(lat1-la)*ppd-h/2
def route_map(t,d,P=None):
    fr=np.zeros((H,W,3),np.float32);u=U(t,d);im,_=pmap()
    pa=mapxy(-122.68,45.59);pb=mapxy(-122.30,47.45)
    cam=Cam(lerp(pa[0],pb[0],ease(u))*0.0,lerp(pa[1]+30,pb[1]-20,ease(u)),lerp(2.5,2.1,u))
    fr[:]=np.array([14,56,100],np.float32)
    put(fr,im,0,0,1.0,cam,1.0)
    # route line
    k=ease(min(1,u*1.15));pts=[(lerp(pa[0],pb[0],i/40*k)+0,lerp(pa[1],pb[1],i/40*k)) for i in range(41)]
    sx=lambda p:(int(W/2+(p[0]-cam.x)*cam.z),int(H/2+(p[1]-cam.y)*cam.z))
    pp=np.array([sx(p) for p in pts],np.int32);ov=fr.copy()
    for i in range(0,len(pp)-1,2):cv2.line(ov,tuple(pp[i]),tuple(pp[min(i+1,len(pp)-1)]),(40,80,255),14,cv2.LINE_AA) if False else None
    cv2.polylines(ov,[pp],False,(255,255,255),12,cv2.LINE_AA);cv2.polylines(ov,[pp],False,(255,70,50),7,cv2.LINE_AA)
    fr[:]=ov
    # pins
    for p,col in((pa,(255,200,60)),(pb,(80,200,255))):
        x,y=sx(p);r=int(26+6*math.sin(t*6));cv2.circle(fr,(x,y),r+18,(255,255,255),-1);cv2.circle(fr,(x,y),r,col,-1)
    # plane on route
    p=pts[min(40,int(k*40))];x,y=sx(p);ang=math.degrees(math.atan2(pb[1]-pa[1],pb[0]-pa[0]))
    put(fr,PLANE,(p[0]-cam.x)*cam.z,(p[1]-cam.y)*cam.z,0,C0,0.3,ang)
    # city labels
    for nm,p in (('PORTLAND',pa),('SEATTLE',pb)):
        x,y=sx(p);im2=textimg(nm,54,(255,255,255));blit(fr,im2,x+(150 if nm=='SEATTLE' else 160),y,1.0,0,min(1,max(0,(t-0.2)/0.3)))
    return fr
# ---------- note handoff (cabin close) ----------
def handoff(t,d,P=None):
    fr=np.zeros((H,W,3),np.float32);u=U(t,d);cam=Cam(lerp(-90,90,u),0,1.15)
    vgrad(fr,[(0,'#b8bfd4'),(.5,'#8a91ab'),(1,'#3a3f58')])
    for i in range(3):
        put(fr,L('rwinS2','<svg xmlns="http://www.w3.org/2000/svg" width="300" height="420"><rect width="300" height="420" rx="140" fill="#10152a"/><rect x="18" y="18" width="264" height="384" rx="124" fill="#1d2848"/></svg>',300,420),-500+i*500,-520,0.6,cam)
        put(fr,STARS,0,-400,0.2,cam,0.3,0,0.2)
    m=char_parts(jacket='#14171f',pants='#14171f',skin='#d3a37d',hair='#1a1410',shirt='#f1f1ee',tie='#05060a',glasses=True)
    f=char_parts(jacket='#2f6aa0',pants='#2f6aa0',skin='#efc29c',hair='#4a2a18',shirt='#f6f0e6',tie='#2f6aa0',dress=True)
    seatimg=L('rseat2','<svg xmlns="http://www.w3.org/2000/svg" width="420" height="640"><rect x="30" y="360" width="360" height="260" rx="50" fill="#1f4a8a"/><rect x="10" y="30" width="400" height="460" rx="100" fill="#2a5fae"/></svg>',420,640)
    put(fr,seatimg,-250,300,1.0,cam,1.6)
    seated(fr,m,W/2+(-250-cam.x)*cam.z,H/2+(330-0)*cam.z+120,3.3*cam.z,flip=False,arm=lerp(-20,-90,ease(u)))
    draw_char(fr,f,W/2+(300-cam.x)*cam.z,H/2+(760)*cam.z,t,walk=False,flip=True,scale=3.6*cam.z,arm_front=lerp(0,-70,ease(u)),shadow=False)
    pap=L('rpap','<svg xmlns="http://www.w3.org/2000/svg" width="130" height="170"><rect width="130" height="170" rx="6" fill="#f6f2e2"/><rect x="16" y="30" width="96" height="8" fill="#555"/><rect x="16" y="56" width="80" height="8" fill="#666"/><rect x="16" y="82" width="90" height="8" fill="#555"/></svg>',130,170)
    k=ease(u*1.2);put(fr,pap,lerp(-80,110,k)*1.0,lerp(80,60,k)-120,1.0,cam,1.3,lerp(-10,20,k)+math.sin(t*8)*3)
    return fr
# ---------- note close-up + bomb ----------
def note(t,d,P=None):
    fr=np.zeros((H,W,3),np.float32);u=U(t,d);cam=Cam(0,0,1.0+0.5*ease(u))
    vgrad(fr,[(0,'#2b2f48'),(1,'#121524')])
    pap=L('rpap2','<svg xmlns="http://www.w3.org/2000/svg" width="780" height="1000"><rect width="780" height="1000" rx="14" fill="#f6f2e2"/>'+"".join(f'<rect x="70" y="{150+i*110}" width="{[540,480,600,420,520,360][i]}" height="22" rx="8" fill="#3a3a3a" opacity=".8"/>' for i in range(6))+'<circle cx="640" cy="860" r="80" fill="none" stroke="#c8281e" stroke-width="10" opacity=".0"/></svg>',780,1000)
    put(fr,pap,0,40,1.0,cam,1.0,lerp(-6,3,u))
    cs=L('rbc','<svg xmlns="http://www.w3.org/2000/svg" width="640" height="380"><rect x="20" y="110" width="600" height="250" rx="22" fill="#6b4a2a"/><rect x="40" y="130" width="560" height="210" rx="12" fill="#5a3d22"/><rect x="270" y="80" width="100" height="44" rx="16" fill="none" stroke="#2a1a0c" stroke-width="12"/></svg>',640,380)
    put(fr,cs,0,520,0.9,cam,1.0+0.0)
    red=0.5+0.5*math.sin(t*9);put(fr,glow(520,'#ff2a1a','rrg'),0,520,0.9,cam,1.2,0,0.18+0.4*red*ease(u),add=True)
    return fr
# ---------- 4 parachutes ----------
def chutes(t,d,P=None):
    fr=np.zeros((H,W,3),np.float32);u=U(t,d);cam=Cam(0,0,1.0+0.1*u)
    vgrad(fr,[(0,'#16233f'),(1,'#0b1220')])
    put(fr,STARS,0,0,0.2,cam,1,0,0.6)
    chute=lambda c:L('rch'+c[1:],f'<svg xmlns="http://www.w3.org/2000/svg" width="420" height="440"><path d="M20 230 Q40 40 210 30 Q380 40 400 230 Q340 190 300 230 Q250 190 210 230 Q170 190 120 230 Q80 190 20 230Z" fill="{c}"/><path d="M210 30 Q250 120 210 230" stroke="#00000033" stroke-width="6" fill="none"/><g stroke="#e8e8e8" stroke-width="4"><path d="M20 230 L210 410"/><path d="M120 230 L210 410"/><path d="M210 230 L210 410"/><path d="M300 230 L210 410"/><path d="M400 230 L210 410"/></g><rect x="170" y="400" width="80" height="34" rx="8" fill="#3a3a3a"/></svg>',420,440)
    cols=['#d9442b','#f2f2ee','#e6a822','#3a8ad9']
    pos=[(-250,-420),(250,-380),(-250,100),(250,140)]
    for i,(x,y) in enumerate(pos):
        t0=i*0.28;k=backout((t-t0)/0.35) if t>=t0 else 0
        put(fr,chute(cols[i]),x,y+math.sin(t*2+i)*18,1.0,cam,1.0*k,math.sin(t*1.6+i)*5)
    k=ease(min(1,t/0.3));put(fr,L('rstack','<svg xmlns="http://www.w3.org/2000/svg" width="500" height="260">'+"".join(f'<rect x="{10+(i%3)*8}" y="{190-i*30}" width="460" height="46" rx="10" fill="#5fbf6a"/><rect x="{10+(i%3)*8+190}" y="{190-i*30}" width="70" height="46" fill="#e8d9a0"/>' for i in range(6))+'</svg>',500,260),0,640,1.0,cam,1.4*k)
    return fr
# ---------- seattle tarmac ----------
def seattle(t,d,P=None):
    fr=np.zeros((H,W,3),np.float32);u=U(t,d);cam=Cam(lerp(-200,200,u),0,1.1)
    night_sky(fr,t,cam,speed=15)
    skyl=L('rskl','<svg xmlns="http://www.w3.org/2000/svg" width="2400" height="640">'+"".join(f'<rect x="{x}" y="{640-h}" width="{w}" height="{h}" fill="#10162e"/>'+"".join(f'<rect x="{x+10+(j%3)*22}" y="{640-h+14+(j//3)*30}" width="12" height="16" fill="#ffd27a" opacity="{0.9 if (j*7+x)%5 else 0.2}"/>' for j in range(int(h/30)*3)) for x,w,h in [(30,120,320),(190,100,460),(330,150,260),(520,110,500),(660,170,360),(870,120,300),(1030,140,540),(1200,160,380),(1400,110,300),(1560,170,480),(1760,130,330),(1930,150,420)])+'</svg>',2400,640)
    put(fr,skyl,0,230,0.55,cam,1.2)
    ap=L('rap2','<svg xmlns="http://www.w3.org/2000/svg" width="2600" height="900"><rect width="2600" height="900" fill="#1a1e30"/><rect y="40" width="2600" height="8" fill="#f4c04a" opacity=".8"/></svg>',2600,900)
    put(fr,ap,0,680,1.0,cam,1.0)
    put(fr,PLANE,-330,430,1.0,cam,1.5)
    tx=lerp(900,-200,ease(u));put(fr,car('#c8a020','rtruck'),tx,640,1.0,cam,1.5)
    put(fr,glow(260,'#ffe9a0','rhl'),tx-190,660,1.0,cam,1,0,0.7,add=True)
    bagx=lerp(tx,-330,ease(max(0,u-0.4)/0.6));put(fr,L('rbag','<svg xmlns="http://www.w3.org/2000/svg" width="190" height="200"><rect x="10" y="40" width="170" height="150" rx="26" fill="#7a5a34"/><rect x="60" y="14" width="70" height="40" rx="18" fill="none" stroke="#4a331c" stroke-width="12"/></svg>',190,200),bagx,540-math.sin(u*3.14)*160,1.0,cam,1.0,u*40)
    for lx in(-900,-300,300,900):put(fr,glow(110,'#ffd9a0','rgl2'),lx,360,0.9,cam,1,0,0.9,add=True)
    return fr
# ---------- takeoff with fighters ----------
def takeoff(t,d,P=None):
    fr=np.zeros((H,W,3),np.float32);u=U(t,d);cam=Cam(lerp(-100,300,u),lerp(0,-250,ease(u)),1.0)
    night_sky(fr,t,cam,speed=150)
    ap=L('rap3','<svg xmlns="http://www.w3.org/2000/svg" width="4000" height="700"><rect width="4000" height="700" fill="#161a2c"/><rect y="30" width="4000" height="8" fill="#f4c04a" opacity=".7"/></svg>',4000,700)
    put(fr,ap,0,640,1.0,cam,1.0)
    for i in range(14):put(fr,glow(70,'#ffe0a0','rrwl'),((i*300-t*900)%4200)-2000,665,1.0,cam,1,0,0.9,add=True)
    x=lerp(-700,140,ease(u));y=lerp(480,140,ease(u)**2);put(fr,PLANE,x,y,1.0,cam,1.35,-lerp(0,14,ease(u)))
    jet=L('rjet','<svg xmlns="http://www.w3.org/2000/svg" width="360" height="110"><path d="M10 60 L120 44 L300 50 L350 62 L300 74 L110 78Z" fill="#aab2c6"/><path d="M130 50 L220 8 L240 12 L200 52Z" fill="#8f98ae"/><path d="M130 72 L222 108 L244 104 L200 70Z" fill="#8f98ae"/><path d="M8 58 L-14 40 L24 52Z" fill="#6a7390"/><circle cx="2" cy="62" r="10" fill="#ff9a3a"/></svg>',360,110)
    for k,(dx,dy) in enumerate(((-520,-260),(-330,-440))):
        a=ease(min(1,max(0,(u-0.35)/0.5)));put(fr,jet,x+dx*(0.4+0.6*a)-300+300*a,y+dy*a-80,1.0,cam,1.2,-8,a)
    return fr
# ---------- clock 8:13 ----------
def clock(t,d,P=None):
    fr=np.zeros((H,W,3),np.float32);u=U(t,d);cam=Cam(0,0,1.0+0.12*u)
    vgrad(fr,[(0,'#0b1022'),(1,'#1a2146')]);put(fr,STARS,0,0,0.2,cam,1,0,0.7)
    face=L('rclk','<svg xmlns="http://www.w3.org/2000/svg" width="900" height="900"><circle cx="450" cy="450" r="440" fill="#f3efe0"/><circle cx="450" cy="450" r="440" fill="none" stroke="#1a1a22" stroke-width="22"/>'+"".join(f'<rect x="{447-(5 if i%3 else 9)}" y="40" width="{10 if i%3 else 18}" height="{36 if i%3 else 56}" fill="#1a1a22" transform="rotate({i*30} 450 450)"/>' for i in range(12))+'</svg>',900,900)
    put(fr,glow(700,'#ffe9a0','rclkg'),0,0,1.0,cam,1.5,0,0.25,add=True)
    put(fr,face,0,0,1.0,cam,1.0)
    k=ease(min(1,t/(d*0.8)));hrs=(7+ (8+13/60-7)*k)%12;mins=((13/60*k)*60+ (1-k)*0+(k*0))
    tot=lerp(19*60+40,20*60+13,k)  # minutes
    mm=tot%60;hh=(tot/60)%12
    for ang,ln,wd,col in ((hh*30+mm*0.5,230,26,(26,26,34)),(mm*6,330,16,(26,26,34))):
        a=math.radians(ang);x0,y0=W/2,H/2;x1,y1=x0+math.sin(a)*ln*cam.z,y0-math.cos(a)*ln*cam.z
        cv2.line(fr,(int(x0),int(y0)),(int(x1),int(y1)),col,int(wd*cam.z),cv2.LINE_AA)
    cv2.circle(fr,(W//2,H//2),int(24*cam.z),(200,40,30),-1)
    return fr
# ---------- cockpit ----------
def cockpit(t,d,P=None):
    fr=np.zeros((H,W,3),np.float32);u=U(t,d);cam=Cam(0,0,1.15)
    night_sky(fr,t,C0,speed=500)
    put(fr,L('rwsh','<svg xmlns="http://www.w3.org/2000/svg" width="1100" height="1700"><path d="M0 0 L1100 0 L1100 1700 L0 1700Z M110 140 Q550 40 990 140 L1000 1000 L100 1000Z" fill="#0b0e18" fill-rule="evenodd"/><path d="M110 140 L1000 140" stroke="#222a44" stroke-width="12"/></svg>',1100,1700),0,0,0,C0,1.0)
    panel=L('rpan','<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="420"><rect width="1200" height="420" fill="#161a2a"/><rect y="0" width="1200" height="14" fill="#2a3350"/>'+"".join(f'<circle cx="{110+i*130}" cy="{110+(i%2)*110}" r="42" fill="#0b0e18" stroke="#3a4360" stroke-width="6"/><circle cx="{110+i*130}" cy="{110+(i%2)*110}" r="8" fill="{["#ff3a2a","#3aff7a","#ffd23a"][i%3]}"/>' for i in range(8))+'</svg>',1200,420)
    put(fr,panel,0,620,0,C0,1.0)
    if u>0.25:
        for i in range(8):
            if int(t*10+i)%3==0:put(fr,glow(60,'#ff3a2a','rwarn'),-450+i*130,610,0,C0,1,0,0.8,add=True)
    pl=char_parts(jacket='#1f2b4a',pants='#1a2238',skin='#e4b08a',hair='#3a2a1c',shirt='#fff',tie='#222',hat=True)
    for sx,fl in((-260,False),(260,True)):
        seated(fr,pl,W/2+sx,H/2+330,3.2,flip=fl,arm=-10)
    shake(fr,min(1,u*3)*26*(1-u*0.3),t,17)
    return fr
# ---------- intercom ----------
def intercom(t,d,P=None,red=False,slam=False):
    fr=np.zeros((H,W,3),np.float32);u=U(t,d);cam=Cam(0,0,1.0+0.35*ease(u))
    vgrad(fr,[(0,'#232842'),(1,'#0d1020')])
    box=L('rbox','<svg xmlns="http://www.w3.org/2000/svg" width="620" height="900"><rect width="620" height="900" rx="50" fill="#2d3248"/><rect x="40" y="40" width="540" height="820" rx="36" fill="#1a1d2e"/><rect x="110" y="120" width="400" height="300" rx="24" fill="#0b0e18"/>'+"".join(f'<rect x="{110+(i%4)*104}" y="{490+(i//4)*100}" width="88" height="70" rx="14" fill="#3a4262"/>' for i in range(12))+'</svg>',620,900)
    put(fr,box,0,60,1.0,cam)
    col='#ff2a1a' if red else '#3aff7a'
    pulse=0.6+0.4*math.sin(t*10)
    put(fr,glow(160,col,'rig'+col[1:]),0,-20,1.0,cam,1.2+0.3*pulse,0,0.9,add=True)
    for i in range(4):
        a=((t*1.3)+i/4)%1
        r=cv2.circle
        ring=L('rring','<svg xmlns="http://www.w3.org/2000/svg" width="600" height="600"><circle cx="300" cy="300" r="290" fill="none" stroke="#ffffff" stroke-width="10"/></svg>',600,600)
        put(fr,ring,0,-20,1.0,cam,0.3+1.6*a,0,(1-a)*0.7)
    return fr
# ---------- corridor silence ----------
def corridor(t,d,P=None):
    fr=np.zeros((H,W,3),np.float32);u=U(t,d)
    vgrad(fr,[(0,'#10131f'),(1,'#06070d')]);vp=(W/2,H*0.45)
    cv2.fillPoly(fr,[np.array([[0,H],[W,H],[vp[0]+70,vp[1]],[vp[0]-70,vp[1]]],np.int32)],(26,30,44))
    for k in range(10):
        z=((k-u*1.4)%10)/10.0;s=1/(1+z*8)
        a=0.9 if (int(t*14+k*3)%7) else 0.15
        y=vp[1]-(vp[1])*s*0.9
        put(fr,glow(int(200),'#cfe0ff','rcl'),0,y-H/2+60,0,C0,s*1.2,0,a*0.8,add=True)
        for side in(-1,1):
            cv2.rectangle(fr,(int(W/2+side*430*s-20*s),int(vp[1]-420*s)),(int(W/2+side*430*s+20*s),int(vp[1]+260*s)),(40,46,66),-1)
    put(fr,glow(300,'#9fb8ff','rvp'),0,vp[1]-H/2,0,C0,2.0,0,0.35,add=True)
    return fr
