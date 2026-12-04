from sc1 import *
# ---------- reusable sprites ----------
_PS={}
def person(col='#222',bundle=False,flag=None,h=260,name=None):
    k=(col,bundle,flag,h)
    if k in _PS:return _PS[k]
    b='<ellipse cx="60" cy="14" rx="30" ry="18" fill="#c8a060"/>' if bundle else ''
    fl=f'<rect x="92" y="-40" width="6" height="150" fill="#3a2a1c"/><rect x="98" y="-40" width="64" height="40" fill="{flag}"/>' if flag else ''
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="180" height="{h}" viewBox="0 -60 180 {h}"><circle cx="60" cy="40" r="18" fill="{col}"/>{b}<path d="M36 62 Q60 52 84 62 L90 170 L30 170Z" fill="{col}"/><path d="M40 170 L52 {h-70} H66 L62 170Z M68 170 L74 {h-70} H88 L80 170Z" fill="{col}"/>{fl}</svg>'
    _PS[k]=L('ps%d'%(len(_PS)),svg,180,h);return _PS[k]
JET=L('jet','<svg xmlns="http://www.w3.org/2000/svg" width="520" height="170"><path d="M10 88 L150 70 L330 20 L390 20 L350 72 L500 78 L512 88 L500 98 L350 104 L390 156 L330 156 L150 106Z" fill="#8a96a8"/><path d="M60 88 L240 76 L340 82 L340 94 L240 100Z" fill="#a8b4c4"/><ellipse cx="420" cy="88" rx="44" ry="9" fill="#2a3446"/><path d="M10 88 L-40 86 L-40 90Z" fill="#ffb060"/></svg>',520,170)
FLAME=glow(160,'#ffb040','flm');FLAME2=glow(160,'#ff5020','flm2');SMOKE=glow(200,'#201c1c','smk')
def explosion(fr,x,y,k,cam,d=1.0,sz=1.0):
    if k<=0 or k>1:return
    put(fr,FLAME,x,y,d,cam,(0.5+2.4*k)*sz,0,(1-k)**1.2,None,True);put(fr,FLAME2,x,y,d,cam,(0.3+1.6*k)*sz,0,(1-k),None,True)
    put(fr,SMOKE,x,y-120*k,d,cam,(0.8+3*k)*sz,0,min(0.6,k*2)*(1-k)*0.9)
def sky_scene(fr,t,cam,mode,speed=30):
    if mode=='night':
        vgrad(fr,STORM);sc_scroll(fr,CLS3,-150,speed,t,cam,0.3,1.3,0.6)
    elif mode=='dusk':
        vgrad(fr,DUSK);sc_scroll(fr,CLD2,-200,speed,t,cam,0.3,1.3,0.55)
    elif mode=='day':
        vgrad(fr,DAYS);sc_scroll(fr,CLD1,-220,speed,t,cam,0.3,1.3,0.8);sc_scroll(fr,CLD2,60,speed*2,t,cam,0.5,1.2,0.6)
    else:
        vgrad(fr,DAWN);sc_scroll(fr,CLD2,-200,speed,t,cam,0.3,1.3,0.55)
HIL1=hills('h1',2800,520,2,'#4a5c4a','#2c3a2c',0.5);HIL2=hills('h2',2800,520,7,'#6a7c5a','#3c4a34',0.45);HIL3=hills('h3',2800,520,9,'#8a9a6a','#5a6a44',0.4)
PK1=peaks('pk1',3200,620,4,'#6b6f85','#a49aa8',True);PK2=peaks('pk2',3200,520,6,'#4c5470','#7a7790')
# ---------- maps ----------
SAHL={'Pakistan':(96,160,104),'India':(226,170,98),'Bangladesh':(120,200,150),'Afghanistan':(200,190,150)}
def mapcam(P,lon,lat,z,w,h):return Cam(P(lon,lat)[0]-w/2,P(lat=lat,lo=lon)[1]-h/2,z)
def geo_scene(t,d,key,reg,hl,c0,c1,pts=None,route=(0,1),pins=(),labels=(),rings=()):
    u=t/d;img,P=regionmap(key,*reg,hl=hl);h,w=img.shape[:2]
    fr=np.zeros((H,W,3),np.float32);vgrad(fr,[(0,'#24507a'),(1,'#16385a')])
    cam=Cam(*[lerp(a,b,ease(u)) for a,b in zip((P(c0[0],c0[1])[0]-w/2,P(c0[0],c0[1])[1]-h/2,c0[2]),(P(c1[0],c1[1])[0]-w/2,P(c1[0],c1[1])[1]-h/2,c1[2]))])
    put(fr,img,0,0,1.0,cam,1.0)
    if pts:
        a,b=route;uu=min(1,max(0,(u-a)/(b-a)));route_draw(fr,P,pts,uu,cam,-w/2,-h/2)
    for (nm,lo,la,col) in pins:
        x,y=P(lo,la);pin(fr,x-w/2,y-h/2,cam,1.0,col,14,t);mlabel(fr,nm,x-w/2+10,y-h/2-46,cam,1.0,38)
    for (nm,lo,la,sz) in labels:
        x,y=P(lo,la);mlabel(fr,nm,x-w/2,y-h/2,cam,1.0,sz)
    return fr
PKREG=(69,75.5,31.5,35.5,300)
PKPTS=[(73.04,33.6),(72.3,33.9),(71.58,34.01),(71.37,33.99),(71.15,34.1)]
def map_route(t,d,v=0):
    return geo_scene(t,d,'PK',PKREG,{'Pakistan':(214,196,150),'Afghanistan':(190,176,140),'India':(206,186,150)},(73.0,33.6,1.0),(71.3,34.0,2.4),PKPTS,(0.05,0.95),
        pins=[('RAWALPINDI',73.04,33.6,(255,90,70)),('PESHAWAR',71.58,34.01,(255,200,60)),('LANDI KOTAL',71.15,34.1,(255,90,70))])
def map_afg(t,d,v=0):
    return geo_scene(t,d,'PK',PKREG,{'Pakistan':(214,196,150),'Afghanistan':(176,200,150),'India':(206,186,150)},(71.6,34.0,1.6),(71.0,34.2,3.0),PKPTS,(0.0,0.01),
        pins=[('LANDI KOTAL',71.15,34.1,(255,90,70))],labels=[('AFGHANISTAN',69.9,34.5,56),('PAKISTAN',72.3,34.6,56)])
def gate(t,d,v=0):
    u=t/d;fr=np.zeros((H,W,3),np.float32);cam=smoothcam(u,(-120,0,1.0),(80,10,1.22));sky_scene(fr,t,cam,'dawn')
    put(fr,PK1,0,40,0.4,cam,1.0);put(fr,PK2,300,140,0.6,cam,1.0);put(fr,HIL3,0,260,0.85,cam,1.0)
    fr[int(H*0.68):]=(120,108,90)
    hut=L('hut','<svg xmlns="http://www.w3.org/2000/svg" width="360" height="300"><rect x="20" y="100" width="320" height="200" fill="#8a7a64"/><path d="M0 110 L180 30 L360 110Z" fill="#5a4a3a"/><rect x="60" y="150" width="90" height="80" fill="#2a3040"/><rect x="200" y="150" width="90" height="80" fill="#2a3040"/></svg>',360,300)
    put(fr,hut,-520,170,1.0,cam,1.0)
    arm=int(lerp(0,60,ease(min(1,u*2.2))))
    bar=np.zeros((60,1000,4),np.uint8);
    for i in range(10):cv2.rectangle(bar,(i*100,10),(i*100+50,50),(230,60,50,255) if i%2==0 else (240,240,240,255),-1)
    put(fr,bar,160,380,1.0,cam,1.0,-arm*0.9,1.0,(0,30))
    cv2.rectangle(fr,(int(W/2+(-200-cam.x)*cam.z),int(H/2+(160-cam.y)*cam.z)),(int(W/2+(-170-cam.x)*cam.z),int(H/2+(420-cam.y)*cam.z)),(240,240,240),-1)
    P=pilot();put_char(fr,P,-100+u*220,440,1.0,cam,1.3,t,walk=True,speed=5.0)
    return fr
def mistake(t,d,v=0):
    u=t/d;fr=geo_scene(t,d,'PK',PKREG,{'Pakistan':(214,196,150),'Afghanistan':(190,176,140),'India':(206,186,150)},(71.3,34.0,2.6),(71.15,34.1,3.4),PKPTS,(0.0,0.01),pins=[])
    img,P=regionmap('PK',*PKREG);h,w=img.shape[:2];x,y=P(71.15,34.1);cam=Cam(*[lerp(a,b,ease(u)) for a,b in zip((P(71.3,34.0)[0]-w/2,P(71.3,34.0)[1]-h/2,2.6),(x-w/2,y-h/2,3.4))])
    for k in range(3):
        ph=(t*1.3+k*0.33)%1;sx,sy=W/2+(x-w/2-cam.x)*cam.z,H/2+(y-h/2-cam.y)*cam.z
        cv2.circle(fr,(int(sx),int(sy)),int((20+260*ph)*cam.z/3),(235,60,50),max(2,int(8*(1-ph))),cv2.LINE_AA)
    fr[:]=fr*0.78+np.array([60,0,0],np.float32)*0.3;shake(fr,5*math.sin(u*3.1)**2,t)
    blit(fr,textimg('!',420,(255,80,60)),W/2+380,H/2-120,1.0+0.1*math.sin(t*8),0,1.0);return fr
def name_vanish(t,d,v=0):
    u=t/d;fr=np.zeros((H,W,3),np.float32);vgrad(fr,[(0,'#d8c89c'),(1,'#a8946a')]);cam=smoothcam(u,(0,0,1.0),(0,0,1.15))
    for i in range(40):
        y=-540+i*30;cv2.line(fr,(0,int(y+540)),(W,int(y+540)),(190,174,134),1)
    tx=textimg('LANDI KHANA',230,(70,40,28),stroke=3);h,w=tx.shape[:2]
    k=min(1,max(0,(u-0.35)/0.55))
    r=np.random.RandomState(3);nparts=70
    for i in range(nparts):
        x0=r.uniform(0,w-60);y0=r.uniform(0,h-40);piece=tx[int(y0):int(y0)+40,int(x0):int(x0)+60]
        if piece.size==0 or piece[...,3].max()==0:continue
        px=-w/2+x0+k*r.uniform(200,900)*(1 if r.rand()>0.3 else -0.4);py=-h/2+y0-20+k*r.uniform(-300,260)
        a=max(0,1-k*1.25)
        put(fr,piece,px,py,1.0,cam,1.0,k*r.uniform(-200,200),a)
    if k<0.02:put(fr,tx,0,0,1.0,cam,1.0)
    pin(fr,0,120,cam,1.0,(235,60,50),18,t);return fr
def hourglass(t,d,v=0):
    u=t/d;fr=np.zeros((H,W,3),np.float32);vgrad(fr,[(0,'#1a1420'),(1,'#3a2a3c')]);cam=smoothcam(u,(0,0,1.0),(0,0,1.2))
    rot=ease(min(1,max(0,(u-0.45)/0.45)))*180
    hg=np.zeros((700,420,4),np.uint8)
    cv2.rectangle(hg,(10,0),(410,30),(160,110,60,255),-1);cv2.rectangle(hg,(10,670),(410,700),(160,110,60,255),-1)
    cv2.fillPoly(hg,[np.array([(40,30),(380,30),(230,350),(380,670),(40,670),(190,350)],np.int32)],(180,215,235,90),cv2.LINE_AA)
    cv2.polylines(hg,[np.array([(40,30),(380,30),(230,350),(380,670),(40,670),(190,350)],np.int32)],True,(220,235,245,255),6,cv2.LINE_AA)
    top=1-0.8*ease(u*1.1);bot=0.2+0.8*ease(u*1.1)
    cv2.fillPoly(hg,[np.array([(60+(1-top)*100,30+(1-top)*300),(360-(1-top)*100,30+(1-top)*300),(215,330),(205,330)],np.int32)],(232,196,110,255)) if top>0.05 else None
    cv2.fillPoly(hg,[np.array([(70+(1-bot)*110,670-bot*290),(350-(1-bot)*110,670-bot*290),(380,670),(40,670)],np.int32)],(232,196,110,255))
    cv2.line(hg,(210,340),(210,int(670-bot*290)),(232,196,110,255),5)
    put(fr,hg,0,0,1.0,cam,1.15,rot);return fr
def trio_stand(t,d,v=0):
    u=t/d;fr=np.zeros((H,W,3),np.float32);cam=smoothcam(u,(-60,0,1.0),(60,-10,1.2));sky_scene(fr,t,cam,'dusk')
    put(fr,PK2,0,60,0.4,cam,1.0);put(fr,HIL2,0,230,0.7,cam,1.0);put(fr,HIL1,300,330,0.9,cam,1.0);fr[int(H*0.72):]=(40,48,38)
    PL=[pilot(),pilot(jacket='#55613f',pants='#55613f',skin='#c99870'),pilot(jacket='#42503a',pants='#42503a',skin='#e0b088')]
    for i,P in enumerate(PL):put_char(fr,P,-300+i*300,430,1.0,cam,1.35,t+i,walk=False,bob=False)
    return fr
def bars(t,d,v=0):
    u=t/d;fr=np.zeros((H,W,3),np.float32);vgrad(fr,[(0,'#aab4c4'),(1,'#e8e0c4')]);cam=smoothcam(u,(0,0,1.0),(0,0,1.15))
    k=ease(max(0,(u-0.45)/0.5))
    for i in range(9):
        x=-640+i*160;bar=np.zeros((1200,40,4),np.uint8);cv2.rectangle(bar,(0,0),(40,1200),(36,38,46,255),-1);cv2.rectangle(bar,(6,0),(14,1200),(90,94,108,255),-1)
        dirn=-1 if i<4 else (1 if i>4 else 0)
        put(fr,bar,x+dirn*k*900*(0.6+0.1*i%3),k*(i%3-1)*140,1.0,cam,1.0,dirn*k*50,max(0,1-k*0.8))
    for i in range(2):
        hand=np.zeros((300,200,4),np.uint8);sk=(214,170,134,255);cv2.ellipse(hand,(100,100),(70,80),0,0,360,sk,-1,cv2.LINE_AA);cv2.rectangle(hand,(40,150),(160,300),(70,80,56,255),-1)
        put(fr,hand,-80+i*160,260+k*500,1.0,cam,1.0,0,1)
    return fr
def archive(t,d,v=0):
    u=t/d;fr=np.zeros((H,W,3),np.float32);vgrad(fr,[(0,'#1c1814'),(1,'#3a3026')]);cam=smoothcam(u,(0,0,1.0),(60,-20,1.2));r=random.Random(7)
    for i in range(14):
        w_,h_=r.randint(260,380),r.randint(340,480);pg=np.zeros((h_,w_,4),np.uint8);pg[...,:3]=(r.randint(210,236),r.randint(200,224),r.randint(170,196));pg[...,3]=255
        for yy in range(30,h_-20,24):cv2.line(pg,(24,yy),(w_-24-r.randint(0,120),yy),(90,80,66),3)
        cv2.rectangle(pg,(24,24),(w_-24,70),(60,50,40),-1)
        x0=r.uniform(-800,800);y0=r.uniform(-300,300);ph=(t*0.12+r.random())%1
        put(fr,pg,x0+ph*120,y0-ph*220+math.sin(t+i)*30,0.8+0.4*r.random(),cam,0.7,r.uniform(-30,30)+ph*40,min(1,ph*4)*min(1,(1-ph)*3)*0.9)
    put(fr,glow(900,'#ffd9a0','arg'),200,-200,0.9,cam,1.0,0,0.25,None,True);return fr
def calendar_back(t,d,v=0):
    u=t/d;fr=np.zeros((H,W,3),np.float32);vgrad(fr,[(0,'#1c2236'),(1,'#303e5c')]);cam=smoothcam(u,(0,0,1.0),(0,0,1.2))
    yr=int(round(1972-ease(min(1,u*1.4))*1));k=(u*7)%1
    pg=np.zeros((700,560,4),np.uint8);pg[...,:3]=(244,240,228);pg[...,3]=255;cv2.rectangle(pg,(0,0),(560,150),(190,50,44),-1)
    put(fr,pg,0,0,1.0,cam,1.0)
    put(fr,textimg(str(yr),300,(190,50,44),stroke=0),0,-60,1.0,cam,0.8)
    put(fr,textimg(str(int(12-ease(u)*11)),220,(40,40,50),stroke=0),0,130,1.0,cam,1.0)
    return fr
def crowd_flags(t,d,v=0):
    u=t/d;fr=np.zeros((H,W,3),np.float32);cam=smoothcam(u,(-200,0,1.0),(200,-10,1.1));sky_scene(fr,t,cam,'day');put(fr,HIL3,0,200,0.6,cam,1.0);fr[int(H*0.6):]=(120,104,78)
    r=random.Random(4);cols=['#222','#5a2a1c','#1c3a2c','#2a2a5a','#4a3a1c']
    for row,(sc,y,dd,n) in enumerate([(0.75,120,0.85,34),(1.0,250,1.0,30),(1.35,400,1.15,22)]):
        for i in range(n):
            x=-1400+i*(2800/n)+r.uniform(-40,40);fl='#1c8a4c' if (i%3==0) else (('#c8302c') if i%7==0 else None)
            put(fr,person(r.choice(cols),False,fl),x,y+math.sin(t*5+i)*8*sc,dd,cam,sc,math.sin(t*4+i)*2)
    return fr
def refugees(t,d,v=0):
    u=t/d;fr=np.zeros((H,W,3),np.float32);cam=smoothcam(u,(-250,0,1.0),(250,0,1.08));sky_scene(fr,t,cam,'day',20)
    put(fr,HIL3,0,190,0.5,cam,1.0);put(fr,HIL2,0,270,0.8,cam,1.0);fr[int(H*0.62):]=(142,122,86)
    r=random.Random(9);cols=['#8a3a2c','#2c5a8a','#6a5a2c','#5a2c6a','#2c6a4a','#aa7a2c']
    for i in range(18):
        x=-1100+i*170+r.uniform(-30,30)+u*0;y=170+r.uniform(-20,40)+(i%3)*50;dd=1.0+(i%3)*0.08
        put(fr,person(r.choice(cols),i%2==0),x,y+abs(math.sin(t*4+i))*-14,dd,cam,0.95+0.18*(i%3),math.sin(t*4+i)*3)
    return fr
def border_tension(t,d,v=0):
    u=t/d;reg=(60,98,5,40,55);img,P=regionmap('SA',*reg,hl=SAHL);h,w=img.shape[:2]
    fr=np.zeros((H,W,3),np.float32);vgrad(fr,[(0,'#24507a'),(1,'#16385a')])
    cam=Cam(*[lerp(a,b,ease(u)) for a,b in zip((P(80,24)[0]-w/2,P(80,24)[1]-h/2,0.95),(P(75,26)[0]-w/2,P(75,26)[1]-h/2,1.5))])
    put(fr,img,0,0,1.0,cam,1.0)
    for (a,b) in [((74.2,31.5),(74.4,28.0)),((70.5,25.5),(71.0,29.0)),((88.5,26.5),(89.5,22.5))]:
        pass
    # arrows
    for k,(a,b) in enumerate([((81,28),(76,30)),((84,22),(76,26)),((87,24),(91,22.8)),((89,21),(91,23.2))]):
        pa=P(*a);pb=P(*b);pu=min(1,max(0,(u*1.4-k*0.1)))
        e=(pa[0]+(pb[0]-pa[0])*pu-w/2,pa[1]+(pb[1]-pa[1])*pu-h/2);s_=(pa[0]-w/2,pa[1]-h/2)
        for (x0,y0,x1,y1) in [(s_[0],s_[1],e[0],e[1])]:
            p0=(int(W/2+(x0-cam.x)*cam.z),int(H/2+(y0-cam.y)*cam.z));p1=(int(W/2+(x1-cam.x)*cam.z),int(H/2+(y1-cam.y)*cam.z))
            cv2.arrowedLine(fr,p0,p1,(235,60,50),12,cv2.LINE_AA,0,0.25)
    for nm,lo,la,sz in [('INDIA',78,22,70),('PAKISTAN',68,29,52),('EAST PAKISTAN',90.2,24.2,34)]:
        x,y=P(lo,la);mlabel(fr,nm,x-w/2,y-h/2,cam,1.0,sz)
    return fr
def airbase_dusk(t,d,v=0):
    u=t/d;fr=np.zeros((H,W,3),np.float32);cam=smoothcam(u,(-150,0,1.0),(150,-10,1.15));sky_scene(fr,t,cam,'dusk')
    put(fr,glow(900,'#ffd090','sun'),500,150,0.3,cam,1.0,0,0.7,None,True);put(fr,HIL2,0,250,0.6,cam,1.0)
    fr[int(H*0.62):]=(52,52,60);cv2.rectangle(fr,(0,int(H*0.62)),(W,int(H*0.62)+6),(20,20,26),-1)
    for x in range(-2,14):
        xx=(x*300-int(cam.x*0.9))%3000-500;cv2.rectangle(fr,(xx,int(H*0.84)),(xx+150,int(H*0.84)+12),(220,210,170),-1)
    hang=L('hangar','<svg xmlns="http://www.w3.org/2000/svg" width="700" height="260"><path d="M0 260 V120 Q350 -40 700 120 V260Z" fill="#3a404c"/><rect x="200" y="130" width="300" height="130" fill="#14181f"/></svg>',700,260)
    put(fr,hang,-500,200,0.9,cam,1.0);put(fr,hang,900,200,0.9,cam,1.0)
    for i,x in enumerate([-60,330,620]):
        put(fr,JET,x,330,1.0,cam,0.7,0,1.0)
    bl=0.5+0.5*math.sin(t*5);put(fr,glow(60,'#ff4030','bk'),700,60,0.9,cam,1.0,0,bl,None,True);return fr
def jets_attack(t,d,v=0):
    u=t/d;fr=np.zeros((H,W,3),np.float32);cam=smoothcam(u,(0,0,1.0),(0,0,1.1));sky_scene(fr,t,cam,'dusk',140)
    sc_scroll(fr,HIL3,230,200,t,cam,0.6,1.0);sc_scroll(fr,HIL1,330,520,t,cam,1.0,1.0);fr[int(H*0.78):]=(46,40,38)
    for i in range(3):
        x=lerp(-1500+i*200,1500+i*200,ease(min(1,u*1.0+0.05)));y=-80+i*70+math.sin(t*3+i)*12
        put(fr,JET,x,y,1.0,cam,0.8-0.1*i,math.sin(t*3+i)*2);put(fr,glow(100,'#ffd8a0','af'),x-260,y,1.0,cam,1.0,0,0.8,None,True)
        for k in range(14):put(fr,glow(40,'#ddd','ct'),x-260-k*70,y+4,1.0,cam,1.0,0,max(0,0.35-k*0.025))
    return fr
def bombs_runway(t,d,v=0):
    u=t/d;fr=np.zeros((H,W,3),np.float32);cam=smoothcam(u,(0,0,1.0),(0,20,1.15));sky_scene(fr,t,cam,'night')
    fr[int(H*0.55):]=(40,42,50)
    pts=np.array([(W*0.1,H),(W*0.45,H*0.55),(W*0.55,H*0.55),(W*0.9,H)],np.int32);cv2.fillPoly(fr,[pts],(68,70,80))
    for k in range(10):
        pp=((k*0.1+t*0.8)%1);y=H*0.55+(H*0.45)*pp**1.8;wd=6+60*pp**1.8;cv2.rectangle(fr,(int(W/2-wd/2),int(y)),(int(W/2+wd/2),int(y+10+34*pp)),(220,214,170),-1)
    for i in range(5):
        k=(t-0.2-i*0.45)/1.1;x=-320+i*160+(i%2)*70;y=260+i*55
        explosion(fr,x*1.0,y,k,cam,1.0,1.1)
    ex=flash(t,[0.2,0.65,1.1,1.55,2.0],0.25);overlay_flash(fr,ex,(255,220,170));shake(fr,8*ex,t);return fr
def runway_fire(t,d,v=0):
    u=t/d;fr=np.zeros((H,W,3),np.float32);cam=smoothcam(u,(0,0,1.0),(80,-30,1.2));sky_scene(fr,t,cam,'night')
    fr[int(H*0.7):]=(30,26,28);r=random.Random(3)
    hang=L('hangar','<svg xmlns="http://www.w3.org/2000/svg" width="700" height="260"><path d="M0 260 V120 Q350 -40 700 120 V260Z" fill="#3a404c"/><rect x="200" y="130" width="300" height="130" fill="#14181f"/></svg>',700,260)
    put(fr,hang,-200,330,0.9,cam,1.3)
    for i in range(34):
        ph=(t*1.2+i*0.137)%1;x=-380+r.uniform(0,760)*1.0;y=320-ph*520
        put(fr,FLAME if i%2 else FLAME2,x,y,0.95,cam,(0.5+ph*0.9),0,(1-ph)*0.9,None,True)
    for i in range(16):
        ph=(t*0.5+i*0.21)%1;put(fr,SMOKE,-300+r.uniform(0,600)+ph*80,160-ph*700,0.95,cam,1.2+ph*1.5,0,(1-ph)*0.65)
    put(fr,glow(1200,'#ff7a30','fg'),-100,200,0.95,cam,1.0,0,0.35+0.1*math.sin(t*9),None,True);return fr
def radar(t,d,v=0):
    u=t/d;fr=np.zeros((H,W,3),np.float32);fr[:]=(6,18,12);cam=smoothcam(u,(0,0,1.0),(0,0,1.12))
    cx,cy=int(W/2),int(H/2+10)
    for r in (140,280,420,560):cv2.circle(fr,(cx,cy),int(r*cam.z),(30,140,70),2,cv2.LINE_AA)
    cv2.line(fr,(0,cy),(W,cy),(24,100,56),1);cv2.line(fr,(cx,0),(cx,H),(24,100,56),1)
    ang=t*2.6
    ov=np.zeros((H,W),np.float32)
    for k in range(40):
        a=ang-k*0.03;cv2.line(ov,(cx,cy),(int(cx+700*math.cos(a)),int(cy+700*math.sin(a))),max(0,1-k/40),4,cv2.LINE_AA)
    fr+=ov[...,None]*np.array([60,255,120],np.float32)*0.7
    r=random.Random(5)
    for i in range(9):
        a0=r.uniform(0,6.28);rr=r.uniform(120,520)*(1-0.4*ease(u));x=cx+rr*math.cos(a0);y=cy+rr*math.sin(a0)
        cv2.circle(fr,(int(x),int(y)),int(10*cam.z),(255,90,70),-1,cv2.LINE_AA);cv2.circle(fr,(int(x),int(y)),int((22+10*math.sin(t*6+i))*cam.z),(255,90,70),2,cv2.LINE_AA)
    return fr
def radio(t,d,v=0):
    u=t/d;fr=np.zeros((H,W,3),np.float32);vgrad(fr,[(0,'#2a1c14'),(1,'#4a3224')]);cam=smoothcam(u,(0,0,1.0),(0,0,1.2))
    rd=L('radio','<svg xmlns="http://www.w3.org/2000/svg" width="900" height="560"><rect x="20" y="40" width="860" height="500" rx="40" fill="#7a4a2a"/><rect x="60" y="80" width="360" height="420" rx="20" fill="#3a2a1c"/><g stroke="#2a1c10" stroke-width="6">'+''.join(f'<line x1="80" y1="{110+i*26}" x2="400" y2="{110+i*26}"/>' for i in range(15))+'</g><rect x="470" y="90" width="370" height="110" rx="10" fill="#e8d8a0"/><circle cx="560" cy="360" r="70" fill="#2a1c10"/><circle cx="740" cy="360" r="70" fill="#2a1c10"/><rect x="480" y="420" width="350" height="22" rx="8" fill="#d8b050"/></svg>',900,560)
    put(fr,rd,0,0,1.0,cam,1.2,math.sin(t*20)*0.4)
    for k in range(5):
        ph=(t*0.9+k*0.2)%1;cv2.circle(fr,(int(W/2-280-0*cam.z),int(H/2-10)),int((90+ph*620)*cam.z),(240,220,150),max(1,int(6*(1-ph))),cv2.LINE_AA)
    needle=int(W/2+(-60+((math.sin(t*3)+1)*0.5)*360)*cam.z*1.2);cv2.line(fr,(needle,int(H/2-140*cam.z)),(needle,int(H/2-70*cam.z)),(200,40,30),6,cv2.LINE_AA);return fr
def fronts(t,d,v=0):
    u=t/d;reg=(60,98,5,40,55);img,P=regionmap('SA',*reg,hl=SAHL);h,w=img.shape[:2]
    fr=np.zeros((H,W,3),np.float32);vgrad(fr,[(0,'#24507a'),(1,'#16385a')])
    c0=(78,26,1.05);c1=(84,25,1.3);cam=Cam(*[lerp(a,b,ease(u)) for a,b in zip((P(c0[0],c0[1])[0]-w/2,P(c0[0],c0[1])[1]-h/2,c0[2]),(P(c1[0],c1[1])[0]-w/2,P(c1[0],c1[1])[1]-h/2,c1[2]))])
    put(fr,img,0,0,1.0,cam,1.0)
    for k,(a,b) in enumerate([((74.5,31.5),(72.2,30.6)),((75,28),(72.5,27.6)),((72.5,24),(69.5,24.5)),((88,25.6),(90.0,24.4)),((92.5,23),(90.7,23.5)),((89,22),(90.2,23.2))]):
        pu=min(1,max(0,u*1.5-k*0.06));pa=P(*a);pb=P(*b)
        p0=(int(W/2+(pa[0]-w/2-cam.x)*cam.z),int(H/2+(pa[1]-h/2-cam.y)*cam.z));p1=(int(W/2+(pa[0]+(pb[0]-pa[0])*pu-w/2-cam.x)*cam.z),int(H/2+(pa[1]+(pb[1]-pa[1])*pu-h/2-cam.y)*cam.z))
        cv2.arrowedLine(fr,p0,p1,(235,60,50),14,cv2.LINE_AA,0,0.3)
    return fr
def days(t,d,v=0):
    u=t/d;fr=np.zeros((H,W,3),np.float32);vgrad(fr,[(0,'#1c2236'),(1,'#303e5c')]);cam=smoothcam(u,(0,0,1.0),(0,0,1.1))
    cur=3+int(min(13,u*14))
    for i in range(14):
        dday=3+i;x=-900+(i%7)*300;y=-150+(i//7)*300;done=dday<=cur
        cv2.rectangle(fr,(int(W/2+x-120),int(H/2+y-120)),(int(W/2+x+120),int(H/2+y+120)),(236,232,220) if not done else (200,60,52),-1)
        blit(fr,textimg(str(dday),150,(250,250,250) if done else (40,40,50),stroke=0 if not done else 5),W/2+x,H/2+y,1.0,0,1)
        if done:
            cv2.line(fr,(int(W/2+x-110),int(H/2+y-110)),(int(W/2+x+110),int(H/2+y+110)),(250,250,250),8,cv2.LINE_AA)
    blit(fr,textimg('DECEMBER 1971',90,(255,214,40)),W/2,H/2-420,1.0,0,1);return fr
