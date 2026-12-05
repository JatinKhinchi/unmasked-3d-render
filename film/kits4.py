from kits3 import *
import geomap as GM
# ---------- map ----------
@kit
def map_route(t,d,p):
    fr=np.zeros((H,W,3),np.float32);u=t/d
    c0=p.get('c0',(72.0,33.0,9));c1=p.get('c1',c0)
    k=ease(u);lon=lerp(c0[0],c1[0],k);lat=lerp(c0[1],c1[1],k);ppd=lerp(c0[2],c1[2],k)*GM.PPD/100.0 if False else lerp(c0[2],c1[2],k)
    GM.view(fr,lon,lat,ppd*10)
    pts=p.get('pts');prog=p.get('prog',(0.05,0.95))
    if pts:
        pr=lerp(prog[0],prog[1],ease(min(1,u*1.1)));GM.route_draw(fr,pts,pr,lon,lat,ppd*10,col=p.get('col',(255,214,60)),w=p.get('w',10))
    for i,(nm,lo,la,t0) in enumerate(p.get('pins',[])):
        x,y=GM.s2(lo,la,lon,lat,ppd*10);GM.pin(fr,x,y,nm,t,t0*d,sz=p.get('psz',46))
    for (lo,la,t0) in p.get('rings',[]):
        x,y=GM.s2(lo,la,lon,lat,ppd*10);tt=((t-t0*d)*0.8)%1
        if t>t0*d:cv2.circle(fr,(int(x),int(y)),int(30+tt*160),(255,90,70),4,cv2.LINE_AA)
    for (lo,la,lo2,la2,t0) in p.get('arrows',[]):
        if t<t0*d:continue
        x,y=GM.s2(lo,la,lon,lat,ppd*10);x2,y2=GM.s2(lo2,la2,lon,lat,ppd*10);kk=min(1,(t-t0*d)/0.9)
        ex,ey=lerp(x,x2,kk),lerp(y,y2,kk);line(fr,(x,y),(ex,ey),(230,60,50),12,1);ang=math.atan2(ey-y,ex-x)
        poly(fr,[(ex+26*math.cos(ang),ey+26*math.sin(ang)),(ex+22*math.cos(ang+2.5),ey+22*math.sin(ang+2.5)),(ex+22*math.cos(ang-2.5),ey+22*math.sin(ang-2.5))],(230,60,50),1)
    return fr
# ---------- number / card ----------
@kit
def numcard(t,d,p):
    fr=np.zeros((H,W,3),np.float32);r=R(p['seed']);u=t/d
    pal=r.choice([('#0d1b33','#22477a'),('#2a1220','#6a2a4a'),('#10261f','#1f6a50'),('#2a1c0e','#70501e'),('#1a1a2e','#4a3a7a')])
    vgrad(fr,[(0,pal[0]),(1,pal[1])])
    for i in range(18):
        x=(i*150-t*70*(1 if i%2 else -1))%(W+300)-150;poly(fr,[(x,0),(x+40,0),(x-160,H),(x-200,H)],(255,255,255),0.04)
    for k in range(3):
        rr=((t*0.4+k/3)%1)*1100;cv2.circle(fr,(W//2,H//2-40),int(rr),(255,255,255),2,cv2.LINE_AA)
    num=p.get('num');txt=p.get('txt','')
    if isinstance(num,(int,float)):
        k=ease(min(1,u*1.5));val=int(num*k);s=f'{val:,}'+p.get('suf','')
    else:s=str(num)
    kk=ease(min(1,t/0.4))
    blit(fr,textimg(s,p.get('sz',300),(255,255,255)),W/2,H/2-30-(1-kk)*40,0.9+0.1*kk,0,min(1,kk*1.5))
    if txt:blit(fr,textimg(txt,100,(255,205,70)),W/2,H/2+210,1.0,0,min(1,max(0,(t-0.3)/0.3)))
    return fr
@kit
def portrait(t,d,p):
    fr=np.zeros((H,W,3),np.float32);r=R(p['seed']);u=t/d
    cam=cam_at(t,d,(0,0,1.0),(0,0,1.08))
    vgrad(fr,[(0,'#10182c'),(1,'#2a3c66')])
    for k in range(4):
        x=(k*520+t*40)%(W+600)-300;put(fr,glowimg(300,'#7a9ae0'),x-W/2,r.uniform(-300,300),1.0,C0,1.0,0,0.14,None,True)
    Pc=PL[p.get('who',0)%3]
    # big bust
    s=3.2
    put(fr,Pc['torso'],-420,230,1.0,cam,s,0);put(fr,Pc['head'],-408,-80+math.sin(t*1.4)*5,1.0,cam,s,0)
    kk=ease(min(1,t/0.4));x0=40
    blit(fr,textimg(p.get('name','NAME'),p.get('nsz',150),(255,255,255)),W/2+330+(1-kk)*120,H/2-110,1.0,0,min(1,kk*1.4))
    sub=p.get('sub','')
    if sub:blit(fr,textimg(sub,76,(255,205,70)),W/2+330+(1-kk)*120,H/2+60,1.0,0,min(1,max(0,(t-0.25)/0.3)))
    if p.get('sub2'):blit(fr,textimg(p['sub2'],64,(190,205,235)),W/2+330,H/2+160,1.0,0,min(1,max(0,(t-0.5)/0.3)))
    return fr
@kit
def dots_grid(t,d,p):
    fr=np.zeros((H,W,3),np.float32);u=t/d;vgrad(fr,[(0,'#14101c'),(1,'#241c34')])
    n=p.get('n',54);cols=p.get('cols',9);rows=(n+cols-1)//cols
    for i in range(n):
        k=min(1,max(0,u*1.6*n/ n-i/n*1.0))
        k=min(1,max(0,(u*1.5-i/n)*5))
        if k<=0:continue
        x=W/2+(i%cols-(cols-1)/2)*150;y=H/2-40+(i//cols-(rows-1)/2)*150
        put(fr,glowimg(60,'#ffcf70'),x-W/2,y-H/2,1.0,C0,1.0,0,0.5*k,None,True);circle(fr,x,y,22*k,(255,214,90))
    blit(fr,textimg(str(p.get('lab',n)),p.get('sz',260),(255,255,255)),W/2,H/2-40,1.0,0,min(1,max(0,(u-0.75)*6))*0.0+0.0)
    return fr
# ---------- gate / crossing ----------
def flag(col,w=280,h=170,wave=0):
    cv=Cv(w,h,ss=1)
    for x in range(0,w,4):
        y=math.sin(x*0.04+wave)*8;cv.Rr(x,y+8,x+4,y+h-8,rgba(col if isinstance(col,str) else col[0]))
    return cv.out()
@functools.lru_cache(maxsize=None)
def TRI(wave):
    cv=Cv(300,190,ss=1)
    for x in range(0,300,3):
        y=math.sin(x*0.045+wave)*9
        cv.Rr(x,y+10,x+3,y+70,rgba('#ff9933'));cv.Rr(x,y+70,x+3,y+120,rgba('#f4f4f0'));cv.Rr(x,y+120,x+3,y+180,rgba('#138808'))
    cv.E(120,y+78 if False else 82,180,138,rgba('#2a3a8a')) if False else None
    return cv.out()
def tri(t):return TRI(round(t*7)%63*0.1)
@kit
def gate_cross(t,d,p):
    r=R(p['seed']);fr=np.zeros((H,W,3),np.float32);u=t/d;tod=p.get('tod','day');mode=p.get('mode','walk')
    cam=cam_at(t,d,(-120,0,1.0),(120,-6,1.08))
    outdoor(fr,t,cam,tod=tod,seed=p['seed']%9,houses_=False,trees_=True,ridges=False,clouds_=True,horizon=140)
    rect(fr,0,H/2+300,W,H,(96,92,86));rect(fr,0,H/2+300,W,H/2+310,(255,255,255),0.5)
    put(fr,IMG('gate',1200,700),0,60,1.0,cam,1.1)
    for k,(fx,col) in enumerate([(-640,'g'),(640,'t')]):
        pl=Cv(40,640);pl.Rr(16,0,24,640,rgba('#2a2a2a'));put(fr,pl.out(),fx,-100,1.0,cam)
        if col=='t':put(fr,tri(t),fx+150,-380,1.0,cam,1.0)
        else:
            put(fr,flag('#1f6a3a'),fx+150,-380,1.0,cam,1.0)
    if mode=='walk':
        for i in range(3):char(fr,PL[i],lerp(-1100,900,ease(u))+i*130,480,cam,1.0,t,s=1.15,speed=6,phase=i)
    elif mode=='crowd':
        for k in range(2):put(fr,CROWD(p['seed']+k,16,'#20181c'),-500+k*700,470,1.0,cam,1.0+0.1*k,0,1.0)
        for i in range(12):
            a=math.sin(t*6+i*1.9)*0.5;x=-900+i*160;put(fr,tri(t+i*.3),x+r.uniform(-20,20),150+math.sin(t*5+i)*20,1.0,cam,0.4,a*20)
        for i in range(3):char(fr,PL[i],lerp(-1200,-300,ease(u))+i*130,480,cam,1.0,t,s=1.15,speed=6,phase=i)
    elif mode=='bus':
        B=IMG('bus');put(fr,B,lerp(-1600,300,ease(u)),300,1.0,cam,1.0)
    elif mode=='line':
        rect(fr,W/2-4,H/2+260,W/2+4,H,(255,255,255),0.9)
        for i in range(3):char(fr,PL[i],lerp(-600,600,ease(u))+i*130-260,480,cam,1.0,t,s=1.15,speed=6,phase=i)
    return fr
# ---------- diyas ----------
@kit
def diya_night(t,d,p):
    r=R(p['seed']);fr=np.zeros((H,W,3),np.float32);u=t/d
    cam=cam_at(t,d,(-100,0,1.0),(100,-10,1.08))
    cell_bg(fr,cam,p['seed'],False,t,floor=(40,34,30));fr*=0.5
    for row in range(2):
        for i in range(14):
            x=-1100+i*170+row*60;y=360+row*70;fl=0.7+0.3*math.sin(t*9+i*2.1+row)
            put(fr,glowimg(130,'#ffb040'),x,y-14,1.0,cam,1.0,0,0.6*fl,None,True);circle(fr,W/2+(x-cam.x)*cam.z,H/2+(y-cam.y)*cam.z,9*cam.z,(255,230,150))
    for i in range(8):
        seat(fr,CAST12[i],-1000+i*270,430,cam,1.0,1.0,flip=i%2,arm=-100+math.sin(t*1.5+i)*6)
    return fr
# ---------- train ride ----------
@kit
def train_ride(t,d,p):
    r=R(p['seed']);fr=np.zeros((H,W,3),np.float32);tod=p.get('tod','day')
    cam=Cam(t*600,0,1.0+0.04*t/d)
    outdoor(fr,t,cam,tod=tod,seed=p['seed']%9,houses_=True,trees_=True,field_=True,ridges=True,clouds_=True,horizon=140)
    rect(fr,0,H/2+300,W,H,(80,70,60));line(fr,(0,H/2+420),(W,H/2+420),(150,155,165),6)
    T=IMG('train');put(fr,T,cam.x+0,370-T.shape[0]/2+60+math.sin(t*22)*2,1.0,cam,1.0)
    if p.get('men'):
        for i in range(3):
            seated(fr,PL[i],W/2+(-400+i*220-0)*cam.z+W*0.02*0,H/2+(130)*cam.z,0.6*cam.z)
    dust(fr,t,seed=p['seed'],n=30,col=(220,200,170),a=.3,speed=-400)
    return fr
# ---------- plane over clouds ----------
@kit
def plane_clouds(t,d,p):
    r=R(p['seed']);fr=np.zeros((H,W,3),np.float32);u=t/d;tod=p.get('tod','dusk')
    cam=cam_at(t,d,(-60,0,1.0),(60,0,1.08))
    outdoor(fr,t,cam,tod=tod,seed=p['seed']%9,houses_=False,trees_=False,ridges=False,clouds_=True,horizon=420)
    Lh=layers('o',p['seed']%9,tod)
    tile(fr,Lh['c1'],160,0.5,cam,x0=-t*80,s=1.6,alpha=0.95);tile(fr,Lh['c2'],280,0.8,cam,x0=-t*140,s=1.8,alpha=0.95)
    J=IMG('jet');x=lerp(-700,500,ease(u));put(fr,J,x,-120+math.sin(t*2)*14,1.0,cam,0.7,-4,1.0)
    tile(fr,Lh['c1'],360,1.1,cam,x0=-t*260,s=2.0,alpha=0.9)
    return fr
# ---------- march / refugee / celebration crowd ----------
@kit
def march(t,d,p):
    r=R(p['seed']);fr=np.zeros((H,W,3),np.float32);tod=p.get('tod','dusk');mode=p.get('mode','refugees')
    cam=Cam(t*90*(1 if not p.get('rev') else -1),0,1.0)
    outdoor(fr,t,cam,tod=tod,seed=p['seed']%9,houses_=True,trees_=True,field_=True,ridges=True,clouds_=True,horizon=140)
    rect(fr,0,H/2+300,W,H,(104,86,64),0.9)
    col='#14101a' if tod in('dusk','night') else '#30262a'
    for k in range(3):
        C_=CROWD(p['seed']+k,18,col);xx=((t*(90+k*40)*(-1 if p.get('rev') else 1))%2400)-1500
        put(fr,C_,xx,380+k*70,1.0,cam,0.9+0.18*k,0,1.0,None,False)
    if mode=='flags':
        for i in range(12):
            put(fr,tri(t+i*.4),-900+i*170+cam.x*0.0,60+math.sin(t*6+i)*20,1.0,C0,0.4,math.sin(t*5+i)*15)
    if mode=='hands':
        for i in range(10):
            xx=-800+i*170;rect(fr,W/2+xx,H/2-40+math.sin(t*3+i)*8,W/2+xx+10,H/2+130,(14,10,18),1.0)
    return fr
# ---------- airfield ----------
@kit
def airfield(t,d,p):
    r=R(p['seed']);fr=np.zeros((H,W,3),np.float32);tod=p.get('tod','dusk');mode=p.get('mode','park');u=t/d
    cam=cam_at(t,d,(-200,0,1.0),(200,-10,1.06))
    outdoor(fr,t,cam,tod=tod,seed=p['seed']%9,houses_=False,trees_=False,ridges=True,clouds_=True,horizon=160)
    rect(fr,0,H/2+290,W,H,(58,60,66));rect(fr,0,H/2+290,W,H/2+296,(240,200,60),0.8)
    J=IMG('jet')
    for i in range(p.get('n',3)):
        jx=-900+i*620;put(fr,J,jx,330-J.shape[0]/2+60,1.0,cam,0.55)
    if mode=='scramble':
        for i in range(3):char(fr,PL[i],lerp(-1400,-80,ease(u))+i*120,500,cam,1.0,t,s=1.1,speed=11,phase=i)
        fl=0.5+0.5*math.sin(t*12);put(fr,glowimg(200,'#ff3030'),W/2-40,-120,1.0,C0,1.0,0,0.5*fl,None,True)
    if mode=='strike':
        for k in range(5):
            tt=(t*1.2+k*.31)%1.5;bx=-800+k*420
            if tt>0.5:boom(fr,bx,320,cam,(tt-0.5)/1.0,1.1)
    if mode=='fire':
        for k in range(7):
            put(fr,FLAME,-900+k*300,340+math.sin(t*9+k)*10,1.0,cam,1.2+0.3*math.sin(t*11+k),0,0.8,None,True)
            put(fr,SMOKE(120),-900+k*300,200-((t*100+k*40)%300),1.0,cam,1.8,0,0.5)
    return fr
# ---------- treaty / table ----------
@kit
def treaty(t,d,p):
    r=R(p['seed']);fr=np.zeros((H,W,3),np.float32);u=t/d
    cam=cam_at(t,d,(0,0,1.0),(0,-6,1.1))
    vgrad(fr,[(0,'#20242e'),(1,'#303846')]);gy=int(H/2+(300-cam.y)*cam.z);rect(fr,0,gy,W,H,(64,60,56))
    put(fr,glowimg(900,'#fff0c0'),0,-200,1.0,cam,1.4,0,0.28,None,True)
    tb=Cv(1100,260);tb.Rr(0,30,1100,100,rgba('#7a5638'),r=8);tb.Rr(60,100,110,260,rgba('#58402a'));tb.Rr(990,100,1040,260,rgba('#58402a'))
    put(fr,tb.out(),0,300,1.0,cam)
    a,b=p.get('a',OFFICER),p.get('b',MIL)
    seat(fr,a,-300,350,cam,1.0,1.1,arm=-40+math.sin(t*3)*8);seat(fr,b,300,350,cam,1.0,1.1,flip=True,arm=-40)
    pc=Cv(300,200);pc.Rr(0,0,300,200,rgba('#f2eee0'),r=6)
    for i in range(6):pc.Rr(24,24+i*26,276-i*18,34+i*26,rgba('#9a958a'))
    put(fr,pc.out(),0,250,1.0,cam,0.9)
    fc=p.get('flags',('#2e7a40','#ff9933'))
    for k,(fx,col) in enumerate([(-780,fc[0]),(780,fc[1])]):
        pl=Cv(40,620);pl.Rr(16,0,24,620,rgba('#2a2a2a'));put(fr,pl.out(),fx,-120,1.0,cam)
        put(fr,flag(col,260,160,t*5+k),fx+140,-360,1.0,cam)
    return fr
# ---------- calendar ----------
@kit
def calendar_flip(t,d,p):
    fr=np.zeros((H,W,3),np.float32);u=t/d;vgrad(fr,[(0,'#15233f'),(1,'#2a4170')])
    d0=p.get('d0',3);d1=p.get('d1',16);k=ease(u);day=int(round(lerp(d0,d1,k)))
    cam=cam_at(t,d,(0,0,1.0),(0,0,1.1))
    cv=Cv(700,720,ss=1);cv.Rr(0,0,700,720,rgba('#f4f1e6'),r=24);cv.Rr(0,0,700,170,rgba('#c0392b'),r=24);cv.Rr(0,120,700,170,rgba('#c0392b'))
    cv.T(350,30,p.get('month','DECEMBER'),90,rgba('#ffffff'),anchor='ma');cv.T(350,200,str(day),360,rgba('#26262c'),anchor='ma');cv.T(350,640,p.get('year','1971'),60,rgba('#7a7468'),anchor='ma')
    put(fr,cv.out(),0,0,1.0,cam,1.0,math.sin(t*3)*1.5)
    return fr
# ---------- sky transition: lightning wall etc ----------
@kit
def storm_city(t,d,p):
    fr=np.zeros((H,W,3),np.float32);r=R(p['seed']);u=t/d
    cam=cam_at(t,d,(-300,0,1.0),(300,-20,1.1))
    outdoor(fr,t,cam,tod='storm',seed=p['seed']%9,houses_=True,trees_=True,ridges=True,clouds_=True,horizon=150)
    rect(fr,0,H/2+300,W,H,(30,34,40))
    rain(fr,t,1.0,seed=p['seed']);rain(fr,t,.7,seed=p['seed'],layer=2,ang=.3)
    lightning(fr,t,p['seed']%5,period=1.6,flash=.5)
    return fr
@kit
def sil_door(t,d,p):
    fr=np.zeros((H,W,3),np.float32);u=t/d;vgrad(fr,[(0,'#0a0a10'),(1,'#1a1824')])
    cam=cam_at(t,d,(0,0,1.0),(0,0,1.12))
    k=0.7+0.3*math.sin(t*3)
    rect(fr,W/2-130,H/2-420,W/2+130,H/2+240,(240,214,150),0.9*(0.5+0.5*ease(u)))
    put(fr,glowimg(700,'#ffdca0'),0,-100,1.0,cam,1.0,0,0.5*k,None,True)
    for i in range(3):
        char(fr,[CAST12[i]][0],-500+i*130-ease(u)*300*0,470,cam,1.0,t,s=1.3,walk=u>0.5 and False,flip=False)
    fr*=0.9
    return fr
