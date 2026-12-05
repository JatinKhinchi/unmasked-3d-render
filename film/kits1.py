from sets import *
KITS={}
def kit(f):KITS[f.__name__]=f;return f
def char(fr,P,wx,gy,cam,d,t,s=1.0,**kw):
    x=W/2+(wx-cam.x*d)*cam.z;y=H/2+(gy-cam.y*d)*cam.z
    if x<-300 or x>W+300:return
    draw_char(fr,P,x,y,t,scale=s*cam.z,**kw)
def seat(fr,P,wx,gy,cam,d,s=1.0,flip=False,arm=0.0):
    x=W/2+(wx-cam.x*d)*cam.z;y=H/2+(gy-cam.y*d)*cam.z
    seated(fr,P,x,y-70*s*cam.z,s*cam.z,flip=flip,arm=arm)
def pick(r,a):return a[r.randrange(len(a))]
def rcam(r,t,d,span=420,z0=(1.0,1.12),dy=40):
    sgn=r.choice([-1,1]);x0=r.uniform(-span,span)*0.4;za=r.uniform(*z0);zb=za+r.choice([-1,1])*r.uniform(.05,.14)
    return cam_at(t,d,(x0,r.uniform(-dy,dy),za),(x0+sgn*span,r.uniform(-dy,dy),max(.9,zb)))
# ---------------- rain / night chase ----------------
@kit
def rain_walk(t,d,p):
    r=R(p['seed']);tod=p.get('tod','storm');fr=np.zeros((H,W,3),np.float32)
    cam=cam_at(t,d,(-200,0,1.0),(200+r.uniform(0,120),0,1.06))
    outdoor(fr,t,cam,tod=tod,seed=p['seed']%9,houses_=True,trees_=r.random()<.6,ridges=True,clouds_=False)
    road(fr,cam,y=300,col='#23262d',band=210,d=1.0,t=t)
    for i,lx in enumerate([-600,300,1200,2100]):
        put(fr,LAMPIMG,lx,-80,0.95,cam);put(fr,GLOW,lx+130,-80+20,0.95,cam,2.2,0,0.55+0.2*math.sin(t*9+i*3),add=True)
    n=p.get('n',3)
    for i in range(n):
        char(fr,PL[i%3],-80+i*140+t*70+(cam.x*0),430,cam,1.0,t,s=0.95,speed=7,phase=i)
    rain(fr,t,1.0,seed=p['seed']);rain(fr,t,.6,seed=p['seed'],layer=3,col=(150,170,200),ang=.3)
    lightning(fr,t,p['seed']%5,period=1.9)
    return fr
LAMPIMG=lamp=None
def _init_assets():
    global LAMPIMG,GLOW
    cv=Cv(260,900);cv.Rr(118,100,142,900,rgba('#14161c'));cv.Rr(60,94,210,114,rgba('#14161c'),r=8);cv.Rr(64,110,144,124,rgba('#ffe9b0'),r=5)
    LAMPIMG=cv.out();GLOW=glowimg(240,'#ffd78a')
_init_assets()
@kit
def hole_out(t,d,p):
    r=R(p['seed']);fr=np.zeros((H,W,3),np.float32)
    vgrad(fr,[(0,'#05070c'),(1,'#10141c')])
    z=lerp(1.0,1.35,ease(t/d));cam=Cam(r.uniform(-60,60)*0,lerp(0,-40,t/d),z)
    BW=getattr(hole_out,'bw',None)
    if BW is None:hole_out.bw=BW=brickwall(2400,1500,base='#6a4a3a',mortar='#2c2420',bw=140,bh=60)
    tmp=BW.astype(np.float32);put(fr,BW,0,0,1.0,cam)
    # darken edges / night grade
    fr*=0.55
    # hole
    hx_,hy_=W/2+(0-cam.x)*cam.z,H/2+(40-cam.y)*cam.z;rw,rh=190*cam.z,150*cam.z
    m=np.zeros((H,W),np.uint8);cv2.ellipse(m,(int(hx_),int(hy_)),(int(rw),int(rh)),0,0,360,255,-1,cv2.LINE_AA)
    a=m[...,None].astype(np.float32)/255;fr[:]=fr*(1-a)+np.array((6,7,10),np.float32)*a
    # crawling figure
    u=min(1,t/d*1.6);yy=hy_+rh*0.6-u*rh*1.1
    if u>0.02:
        sh=np.zeros((H,W),np.uint8);cv2.circle(sh,(int(hx_),int(yy-rh*0.1)),int(46*cam.z),255,-1,cv2.LINE_AA)
        cv2.ellipse(sh,(int(hx_),int(yy+70*cam.z)),(int(86*cam.z),int(72*cam.z)),0,180,360,255,-1,cv2.LINE_AA)
        mm=m*0+sh;mk=(np.minimum(sh,255)[...,None].astype(np.float32)/255);fr[:]=fr*(1-mk)+np.array((22,28,20),np.float32)*mk
    # rim light from the outside
    rain(fr,t,.5,seed=p['seed'],ang=.2);lightning(fr,t,p['seed']%4,period=1.4,flash=.35)
    return fr
@kit
def wall_scrape(t,d,p):
    r=R(p['seed']);fr=np.zeros((H,W,3),np.float32);vgrad(fr,[(0,'#1b1612'),(1,'#2a201a')])
    cam=cam_at(t,d,(-90,20,1.1),(60,-10,1.35))
    BW=getattr(wall_scrape,'bw',None)
    if BW is None:wall_scrape.bw=BW=brickwall(3000,1800,base='#7a5240',mortar='#8a7e6e',bw=220,bh=100,seed=3)
    put(fr,BW,0,0,1.0,cam);fr*=0.7
    # groove
    gy=H/2+(-20-cam.y)*cam.z;gx0=W/2+(-520-cam.x)*cam.z
    prog=0.15+0.85*min(1,t/d);gx1=gx0+prog*900*cam.z
    line(fr,(gx0,gy),(gx1,gy),(20,14,10),int(26*cam.z),0.9)
    # tool
    tx=gx1;ty=gy+math.sin(t*28)*5
    tool=pick(r,[obj_knife_img,obj_fork_img,obj_scissors_img]) if False else TOOLS[p['seed']%3]
    put(fr,tool,(tx-W/2)/cam.z+cam.x+120,(ty-H/2)/cam.z+cam.y-8,1.0,cam,1.0,-8+math.sin(t*28)*3)
    put(fr,HAND,(tx-W/2)/cam.z+cam.x+380,(ty-H/2)/cam.z+cam.y+6,1.0,cam,1.2,-8)
    dust(fr,t,seed=p['seed'],n=50,col=(190,170,140),a=.55,speed=60,size=4)
    # little light
    put(fr,glowimg(500,'#ffcf80'),(tx-W/2)/cam.z+cam.x,(ty-H/2)/cam.z+cam.y,1.0,cam,1.2,0,.25,add=True)
    return fr
TOOLS=[];HAND=None
def _init2():
    global TOOLS,HAND
    TOOLS=[obj_knife(),obj_fork(),obj_scissors()];HAND=hand()
_init2()
@kit
def date_card(t,d,p):
    # animated typographic card: used for dates / places / numbers
    fr=np.zeros((H,W,3),np.float32);r=R(p['seed']);pal=pick(r,[('#0d1b33','#1c3a66'),('#2a1220','#5a2a40'),('#10261f','#1f5a45'),('#241c10','#5a4620'),('#161a2a','#3a3f6e')])
    vgrad(fr,[(0,pal[0]),(1,pal[1])])
    # moving diagonal bars
    for i in range(14):
        x=(i*190-t*60*(1 if i%2 else -1))%(W+400)-200
        poly(fr,[(x,0),(x+60,0),(x-140,H),(x-200,H)],(255,255,255),0.035)
    # slow ring pulse
    for k in range(3):
        rr=((t*0.5+k/3)%1)*900;cv2.circle(fr,(W//2,H//2),int(rr),(255,255,255),2,cv2.LINE_AA) if False else None
    big=p.get('txt','');sub=p.get('sub','')
    u=ease(min(1,t/0.45))
    blit(fr,textimg(big,min(p.get('sz',210),int(1750/max(1,0.66*len(big)))),(255,255,255)),W/2,H/2-40-(1-u)*30,0.85+0.15*u,0,min(1,u*1.4))
    if sub:blit(fr,textimg(sub,p.get('ssz',96),(240,190,70)),W/2,H/2+170,0.9+0.1*u,0,min(1,max(0,(t-0.25)/0.3)))
    return fr
