from kits1 import *
import functools
def seated(fr,P,x,hipy,s,flip=False,arm=0.0,alpha=1.0):
    f=-1 if flip else 1
    def put_(k,px,py,ox,oy,ang):
        a=P[k];w=a.shape[1];im=cv2.flip(a,1) if flip else a
        blit(fr,im,px,py,s,ang*f,alpha,((w-ox,oy) if flip else (ox,oy)))
    put_('torso',x,hipy-74*s,50,75,0);put_('head',x+f*6*s,hipy-148*s+6*s,58,118,0);put_('arm',x+f*4*s,hipy-148*s+22*s,20,12,arm)
import kits1 as _k1;_k1.seated=seated
@functools.lru_cache(maxsize=None)
def IMG(name,*a):
    return {'bus':bus_side,'tonga':tonga,'train':train,'truck':truck,'jeep':jeep,'jet':jet_side,'jettop':jet_top,'para':parachute,'hand':hand,
            'compass':obj_compass,'needle':compass_needle,'id':obj_idcard,'note':obj_note,'knife':obj_knife,'fork':obj_fork,'scis':obj_scissors,'phone':obj_phone,
            'atlas':obj_atlas,'news':obj_news,'bulb':obj_bulb,'cup':obj_chart_cup,'cap':obj_cap,'bars':obj_bars,'barbed':obj_barbed,'fan':obj_fan,'gate':obj_gate,
            'bed':bed_side,'dummy':lump_dummy,'pole':pole}[name](*a)
@functools.lru_cache(maxsize=None)
def CROWD(seed,n,col='#14121a',w=1800,h=380):return silhouette_crowd(seed,n,w,h,col)
@functools.lru_cache(maxsize=None)
def SMOKE(r=120):return glowimg(r,'#2a2a2e')
FLAME=glowimg(160,'#ff8a2a');FLASH=glowimg(300,'#fff2c0')
def smoke_trail(fr,x0,y0,x1,y1,cam,t,n=14,col='#3a3a40',sz=0.7):
    for i in range(n):
        k=i/(n-1);x=lerp(x0,x1,k);y=lerp(y0,y1,k)+math.sin(t*3+i)*6
        put(fr,SMOKE(120),x,y,1.0,cam,sz*(0.5+k*1.3),0,0.55*(1-k*0.5))
def boom(fr,x,y,cam,k,sz=1.0,d=1.0):
    # k 0..1 progress
    if k<=0 or k>1.2:return
    put(fr,FLASH,x,y,d,cam,sz*(0.4+k*2.2),0,max(0,1-k*1.1),None,True)
    put(fr,FLAME,x,y,d,cam,sz*(0.3+k*1.8),0,max(0,1.1-k),None,True)
    put(fr,SMOKE(120),x,y-k*80,d,cam,sz*(0.6+k*2.0),0,min(0.7,k*1.6)*max(0,1.25-k))
def veh_img(v,col=None):
    return IMG(v)
def ground_y(p):return p.get('gy',300)
def pole_line(fr,cam,t,gy,d=1.0,gap=520):
    P_=IMG('pole',700,36,'#2a2622')
    x0=int(cam.x*d//gap)*gap-gap*2
    for i in range(7):
        x=x0+i*gap;put(fr,P_,x,gy-300,d,cam,1.0)
# ---------------- road ride ----------------
@kit
def road_ride(t,d,p):
    r=R(p['seed']);tod=p.get('tod','day');fr=np.zeros((H,W,3),np.float32)
    v=p.get('veh','bus');hills=p.get('hills',False);sp_=p.get('speed',380)
    cam=Cam(t*sp_+r.uniform(0,5000),r.uniform(-20,20)+(-t*8 if hills else 0),1.0+0.04*(t/d)*p.get('push',1))
    outdoor(fr,t,cam,tod=tod,seed=p['seed']%9,houses_=p.get('houses',not hills),trees_=not hills,field_=p.get('field',False),ridges=True,clouds_=tod not in('night','storm'),gcol=p.get('gcol'))
    if hills:
        Lh=layers('o',p['seed']%9,tod);tile(fr,Lh['rn'],-20,0.5,cam,s=1.5);tile(fr,Lh['rf'],-100,0.35,cam,s=1.8)
    road(fr,cam,y=300,col=p.get('road','#2b2d34' if tod in('night','storm') else '#4a4a52'),t=t,band=240)
    pole_line(fr,cam,t,300,1.0,p.get('pg',560))
    im=IMG(v);w=im.shape[1];gy=360+p.get('lane',0)
    vx=cam.x+p.get('vx',-80)+math.sin(t*0.7)*14;vy=gy-im.shape[0]/2+34+math.sin(t*17)*3
    if v=='tonga':
        vy+=math.sin(t*9)*4
    # headlights at night
    if tod in('night','storm','dusk') and v in('bus','truck','jeep'):
        put(fr,glowimg(300,'#ffeab0'),vx+im.shape[1]*0.46,vy+30,1.0,cam,1.6,0,0.7,None,True)
        pts=np.array([[W/2+(vx+w*0.48-cam.x)*cam.z,H/2+(vy+40-cam.y)*cam.z],[W,H/2+(vy-120-cam.y)*cam.z],[W,H/2+(vy+260-cam.y)*cam.z]],np.int32)
        m=np.zeros((H,W),np.uint8);cv2.fillConvexPoly(m,pts,255);m=cv2.GaussianBlur(m,(0,0),30)[...,None].astype(np.float32)/255;fr+=m*np.array((70,64,40),np.float32)
    put(fr,im,vx,vy,1.0,cam,1.0,0,1.0,None,False)
    for i,Pc in enumerate(p.get('riders',[])):
        seat_x=(i-len(p['riders'])/2)*90 if v in('truck','jeep') else (i-len(p['riders'])/2)*120-40
        if v in('truck','jeep'):seated(fr,Pc,W/2+(vx+seat_x-cam.x)*cam.z+60,H/2+(vy+20-cam.y)*cam.z,0.6*cam.z)
    if v=='bus' and p.get('roof'):
        for i,Pc in enumerate(PL):
            seated(fr,Pc,W/2+(vx+260+i*130-cam.x)*cam.z,H/2+(vy-10-cam.y)*cam.z,0.55*cam.z)
    # oncoming traffic
    for k,(tt,vv) in enumerate(p.get('onc',[])):
        k_=(t-tt)/1.6
        if 0<=k_<=1:
            I2=IMG(vv);ox=cam.x+W/2/cam.z+400-(k_*(W/cam.z+900+sp_*1.6*0.0));put(fr,I2,ox+(W/2/cam.z)*0,gy+130-I2.shape[0]/2+50,1.0,cam,0.9,0,1.0,None,False,flip=True)
    if tod=='storm':rain(fr,t,1.0,seed=p['seed']);lightning(fr,t,p['seed']%5,period=2.4,flash=.35)
    if p.get('rain'):rain(fr,t,.8,seed=p['seed'])
    if p.get('dust'):dust(fr,t,seed=p['seed'],n=40,col=(220,200,160),a=.4,speed=-220,size=4)
    return fr
# ---------------- walk on path / rail ----------------
@kit
def walk_trail(t,d,p):
    r=R(p['seed']);tod=p.get('tod','day');fr=np.zeros((H,W,3),np.float32);mode=p.get('mode','rail')
    sp_=p.get('speed',150)
    cam=Cam(t*sp_,r.uniform(-15,15),1.0+0.06*(t/d))
    outdoor(fr,t,cam,tod=tod,seed=p['seed']%9,houses_=p.get('houses',True),trees_=True,field_=True,ridges=True,clouds_=tod not in('night','storm'),gcol=p.get('gcol'))
    gy=int(H/2+(300-cam.y)*cam.z)
    if mode=='rail':
        for i in range(-3,40):
            sx=(i*110-cam.x*1.0)%(W+330)-110
            rect(fr,sx,H/2+(330-cam.y)*cam.z,sx+30,H/2+(380-cam.y)*cam.z,(46,36,28))
        line(fr,(0,H/2+(340-cam.y)*cam.z),(W,H/2+(340-cam.y)*cam.z),(170,175,185),6);line(fr,(0,H/2+(372-cam.y)*cam.z),(W,H/2+(372-cam.y)*cam.z),(120,126,136),5)
    elif mode=='culvert':
        rect(fr,0,H/2+(300-cam.y)*cam.z,W,H,(66,54,42));put(fr,IMG('bars',1920,400,6),W/2+cam.x*0,H/2+120,1.0,C0,1.0,0,0.0)
    else:
        rect(fr,0,H/2+(330-cam.y)*cam.z,W,H/2+(420-cam.y)*cam.z,(120,98,70),0.8)
    n=p.get('n',3);
    for i in range(n):
        char(fr,PL[i%3],cam.x+W*0.18+i*140+(-30 if i==1 else 0),430+p.get('dy',0),cam,1.0,t,s=0.9,speed=6.5,phase=i*1.3,walk=not p.get('still'),flip=p.get('flip',False))
    if tod=='storm':rain(fr,t,1.0,seed=p['seed'])
    if p.get('dust'):dust(fr,t,seed=p['seed'],n=35,col=(220,200,160),a=.35,speed=-120)
    return fr
# ---------------- jets in the sky ----------------
@kit
def sky_jets(t,d,p):
    r=R(p['seed']);tod=p.get('tod','dusk');fr=np.zeros((H,W,3),np.float32);mode=p.get('mode','fly')
    cam=cam_at(t,d,(-60,0,1.0),(80,r.uniform(-30,30),1.06))
    outdoor(fr,t,cam,tod=tod,seed=p['seed']%9,houses_=False,trees_=False,ridges=True,clouds_=True,horizon=260,gcol=p.get('gcol'))
    u=t/d;n=p.get('n',2);J=IMG('jet')
    for i in range(n):
        yy=-250+i*130+r.uniform(-30,30)+math.sin(t*1.7+i)*10;x=lerp(-1000,1000,(u*1.0+i*0.04)%1.2/1.2) if mode=='fly' else lerp(-900,300,u)
        x+=i*-170
        if mode=='hit' and i==0:
            hk=max(0,(u-0.35)/0.65);x=lerp(-700,500,u);yy=-250+hk*hk*700;rot=-8*hk if False else 10+60*hk
            smoke_trail(fr,x-80,yy,x-600,yy-90*hk-20,cam,t,n=16)
            put(fr,J,x,yy,1.0,cam,0.55,rot,1.0,None,False)
            if hk>0.9:boom(fr,x,yy,cam,(hk-0.9)*8,1.2)
            continue
        put(fr,J,x,yy,1.0,cam,0.5-i*0.04,-3+math.sin(t+i)*2,1.0,None,False)
        for k in range(16):
            put(fr,glowimg(60,'#ffffff'),x-380-k*38,yy+16,1.0,cam,0.6+k*0.02,0,0.28*(1-k/16))
    if p.get('flak'):
        for k in range(p['flak']):
            tt=(t*1.6+k*0.37)%1.6;fx=-800+k*190+r.uniform(-60,60);fy=-60+r.uniform(-260,60)
            if tt<0.9:put(fr,SMOKE(120),fx,fy,1.0,cam,0.5+tt*1.1,0,min(0.8,tt*3)*(1-tt/0.9)); put(fr,FLASH,fx,fy,1.0,cam,0.5,0,max(0,1-tt*7),None,True)
    return fr
# ---------------- eject & parachute ----------------
@kit
def eject_fall(t,d,p):
    r=R(p['seed']);tod=p.get('tod','day');fr=np.zeros((H,W,3),np.float32);u=t/d
    cam=Cam(0,lerp(-260,160,ease(u)),1.0+0.1*u)
    outdoor(fr,t,cam,tod=tod,seed=p['seed']%9,houses_=True,trees_=True,field_=True,ridges=True,clouds_=True,horizon=lerp(260,60,ease(u)) if False else 200)
    PA=IMG('para');x=lerp(-300,220,u)*r.choice([-1,1]);y=lerp(-420,260,ease(u)*0.95)
    put(fr,PA,x,y,1.0,cam,lerp(0.5,1.0,u),math.sin(t*2.2)*7,1.0,(PA.shape[1]/2,40))
    # falling jet remnants
    for k in range(5):
        yy=-400+((t*300+k*140)%900);put(fr,SMOKE(120),-500+k*60,yy-200,0.7,cam,0.6,0,0.3)
    if u>0.55:
        n=int((u-0.55)*40)
        for k in range(min(n,14)):
            hx_=-700+k*110+r.uniform(-40,40);run=(u-0.55)*480
            put(fr,CROWD(5+k%3,3,'#14121a',300,200),hx_+run*(1 if k%2 else -1)*0.5,420,1.0,cam,0.6,0,0.9)
    if p.get('flak'):
        for k in range(p['flak']):
            tt=(t*1.8+k*0.4)%1.8
            if tt<1.0:put(fr,SMOKE(120),-700+k*230,-120-k*30,1.0,cam,0.5+tt,0,min(.7,tt*3)*(1-tt))
    return fr
# ---------------- mob rush ----------------
@kit
def mob_rush(t,d,p):
    r=R(p['seed']);tod=p.get('tod','dusk');fr=np.zeros((H,W,3),np.float32);u=t/d
    cam=cam_at(t,d,(0,0,1.0),(0,-10,1.12))
    outdoor(fr,t,cam,tod=tod,seed=p['seed']%9,houses_=True,trees_=True,field_=True,ridges=True,clouds_=True,horizon=150)
    rect(fr,0,H/2+330,W,H,(88,70,50),0.5)
    for side in (-1,1):
        for k,(sc,dy,al) in enumerate([(0.9,420,0.9),(1.1,480,1.0)]):
            C_=CROWD(p['seed']+k+(3 if side>0 else 0),14,'#12101a')
            x=side*lerp(1700,520+k*70,min(1,u*1.3)**0.6)
            put(fr,C_,x,dy,1.0,cam,sc,0,al,flip=side>0)
    # lone pilot
    Pc=PL[p.get('who',0)%3]
    char(fr,Pc,0,470,cam,1.0,t,s=1.15,walk=False,arm_front=-170 if u>0.3 else 0)
    # sticks / raised arms flicker
    for k in range(10):
        a=math.sin(t*9+k*1.7)*0.4;xx=-900+k*190;rect(fr,W/2+xx,H/2+90-abs(a)*60,W/2+xx+6,H/2+260,(20,14,10),0.9)
    return fr
# ---------------- camp night exterior ----------------
@kit
def camp_night(t,d,p):
    r=R(p['seed']);fr=np.zeros((H,W,3),np.float32);tod=p.get('tod','night')
    cam=cam_at(t,d,(-260,0,1.0),(220,-20,1.08))
    vgrad(fr,[(0,'#04060c'),(.5,'#0c1226'),(1,'#1a2440')])
    for i in range(70):
        x=(i*263)%W;y=(i*97)%(H//2);rect(fr,x,y,x+2,y+2,(255,255,255),0.4+0.5*math.sin(t*2+i))
    Lh=layers('o',p['seed']%9,'night');tile(fr,Lh['rn'],40,0.3,cam);tile(fr,Lh['h'],110,0.6,cam)
    BW=getattr(camp_night,'bw',None)
    if BW is None:camp_night.bw=BW=brickwall(2400,360,base='#4a3830',mortar='#1c1814',bw=120,bh=44)
    tile(fr,BW,260,1.0,cam)
    tile(fr,IMG('barbed',2400,120),160,1.0,cam)
    # tower + searchlight
    tx=lerp(-300,500,0.5)+p.get('tx',0);twr=Cv(220,520);twr.Rr(90,180,130,520,rgba('#14161c'));twr.Rr(30,100,190,200,rgba('#1c1f27'),r=8);twr.P([(20,100),(110,40),(200,100)],rgba('#14161c'));twr.Rr(54,126,166,170,rgba('#ffd890'))
    put(fr,twr.out(),tx,60,1.0,cam)
    ang=math.sin(t*0.9+p['seed'])*0.6+0.2
    cx_,cy_=W/2+(tx-cam.x)*cam.z,H/2+(60+30-cam.y)*cam.z
    m=np.zeros((H,W),np.uint8);L_=1700
    pts=np.array([[cx_,cy_],[cx_+L_*math.cos(math.pi/2-ang-0.16),cy_+L_*math.sin(math.pi/2-ang-0.16)],[cx_+L_*math.cos(math.pi/2-ang+0.16),cy_+L_*math.sin(math.pi/2-ang+0.16)]],np.int32)
    cv2.fillConvexPoly(m,pts,255);m=cv2.GaussianBlur(m,(0,0),22)[...,None].astype(np.float32)/255;fr+=m*np.array((90,84,56),np.float32)
    # patrolling guard on ground
    char(fr,GUARD[p['seed']%2],cam.x-500+((t*60)%1400),500,cam,1.0,t,s=0.9,speed=5,walk=True)
    if tod=='storm' or p.get('rain'):rain(fr,t,.9,seed=p['seed']);lightning(fr,t,p['seed']%4,period=2.0,flash=.3)
    fr*=0.92
    return fr
# ---------------- bomb run top view ----------------
@kit
def air_top(t,d,p):
    r=R(p['seed']);fr=np.zeros((H,W,3),np.float32);u=t/d
    vgrad(fr,[(0,'#6a8a50'),(1,'#8aa060')])
    cam=Cam(t*p.get('speed',700),0,1.0)
    F=layers('o',p['seed']%9,'day')['fl']
    for k,yy in enumerate((-400,-100,200,500)):tile(fr,F,yy,1.0,cam,s=1.4+0.2*k)
    # river
    ry=H/2+math.sin(cam.x*0.002)*60
    pts=np.array([[x,ry+math.sin((x+cam.x)*0.004)*90] for x in range(0,W+40,40)],np.int32);cv2.polylines(fr,[pts],False,(70,120,170),46,cv2.LINE_AA)
    JT=IMG('jettop')
    for i in range(p.get('n',3)):
        put(fr,JT,-400+i*-210+W*0.1,-150+i*190+math.sin(t*1.4+i)*10,1.0,C0,0.42,0,1.0,None,False)
    if p.get('bombs'):
        for k in range(6):
            tt=(t*1.5+k*0.31)%1.9;bx=200+k*260;by=-100+k*70
            if tt<0.8:circle(fr,bx,by+tt*500,6,(20,20,20))
            else:boom(fr,bx,by+400,C0,(tt-0.8)/0.9,0.9)
    if p.get('flak'):
        for k in range(10):
            tt=(t*2+k*.3)%1.6
            if tt<.9:put(fr,SMOKE(120),100+k*190,200+(k*77)%500,1.0,C0,0.5+tt,0,min(.7,tt*3)*(1-tt/.9))
    return fr
# ---------------- town / bazaar walk ----------------
@kit
def town_walk(t,d,p):
    r=R(p['seed']);tod=p.get('tod','day');fr=np.zeros((H,W,3),np.float32)
    cam=cam_at(t,d,(-200,0,1.0),(180,-10,1.08))
    outdoor(fr,t,cam,tod=tod,seed=p['seed']%9,houses_=True,trees_=True,ridges=True,clouds_=tod not in('night',),horizon=120)
    Lh=layers('o',p['seed']%9,tod);tile(fr,Lh['mud'],210,0.85,cam)
    # awnings
    for i in range(10):
        ax=-1000+i*300+r.uniform(-30,30);col=['#c0392b','#e0a030','#2b7a6a','#3a5a9a'][i%4]
        put(fr,AWN(col),ax,160,0.95,cam,1.0)
    rect(fr,0,H/2+(340-cam.y)*cam.z,W,H,(110,92,68),0.9)
    for k in range(p.get('crowd',2)):
        C_=CROWD(p['seed']+k,16,'#2a2024',1800,360);put(fr,C_,((t*(60+k*30))%2600)-1500+cam.x*0.0,380+k*40,0.9+0.1*k,cam,0.9+0.1*k,0,0.95,None,False,flip=bool(k%2))
    for i in range(3):
        char(fr,PL[i%3] if not p.get('civ') else CIV[(i+p['seed'])%6],cam.x-420+i*130+t*(60 if not p.get('still') else 0),470,cam,1.0,t,s=0.95,speed=6,phase=i)
    if p.get('dust'):dust(fr,t,seed=p['seed'],n=40,col=(230,210,170),a=.35)
    return fr
@functools.lru_cache(maxsize=None)
def AWN(col):
    cv=Cv(300,220);cv.P([(10,20),(290,20),(270,90),(30,90)],rgba(col));cv.P([(10,20),(70,20),(50,90),(30,90)],rgba('#ffffff',60));cv.Rr(24,90,34,220,rgba('#3a2a20'));cv.Rr(266,90,276,220,rgba('#3a2a20'));cv.Rr(40,150,260,210,rgba('#6a4a30'),r=4)
    for i in range(6):cv.E(60+i*34,128,90+i*34,150,rgba(['#e0a030','#c0392b','#7a9a3a'][i%3]))
    return cv.out()
# ---------------- checkpost ----------------
@kit
def checkpost(t,d,p):
    r=R(p['seed']);tod=p.get('tod','day');fr=np.zeros((H,W,3),np.float32);u=t/d
    cam=Cam(0,0,1.0+0.05*u)
    outdoor(fr,t,cam,tod=tod,seed=p['seed']%9,houses_=False,trees_=False,ridges=True,clouds_=True,horizon=150,gcol=p.get('gcol'))
    road(fr,cam,y=300,col='#46464e',t=0,dash=True,band=240)
    cv=Cv(300,420);cv.Rr(60,120,240,420,rgba('#8a7a5a'));cv.P([(40,120),(150,40),(260,120)],rgba('#5a4a3a'));cv.Rr(90,170,210,260,rgba('#2a3a4a'),r=4)
    put(fr,cv.out(),-420,150,1.0,cam)
    bar=Cv(900,40);[bar.Rr(i*100,0,i*100+50,40,rgba('#e8e8e8')) for i in range(9)];[bar.Rr(i*100+50,0,i*100+100,40,rgba('#c0392b')) for i in range(9)];B=bar.out()
    lift=ease(min(1,max(0,(u-0.45)/0.3)))
    put(fr,B,-60+450*math.cos(lift*1.45)*0+0,200-lift*0,1.0,cam,1.0,-lift*72,1.0,(0,20))
    veh=p.get('veh','bus');im=IMG(veh);x=lerp(-1500,1500,ease(u)*0.9+u*0.1) if True else 0
    stop=min(1,u/0.4);xx=lerp(-1400,-380,ease(stop)) if u<0.45 else lerp(-380,1500,ease((u-0.45)/0.55))
    put(fr,im,xx,360-im.shape[0]/2+34,1.0,cam,1.0)
    char(fr,GUARD[p['seed']%2],-300,470,cam,1.0,t,s=0.95,walk=False,flip=True,arm_front=-60 if 0.2<u<0.45 else 0)
    return fr
# ---------------- tea stall ----------------
@kit
def chai_stall(t,d,p):
    r=R(p['seed']);tod=p.get('tod','dawn');fr=np.zeros((H,W,3),np.float32)
    cam=cam_at(t,d,(-40,0,1.0),(40,0,1.08))
    outdoor(fr,t,cam,tod=tod,seed=p['seed']%9,houses_=True,trees_=True,ridges=True,clouds_=True,horizon=130)
    rect(fr,0,H/2+330,W,H,(100,84,62),0.9)
    st=Cv(700,520);st.Rr(60,140,640,520,rgba('#7a5a3a'));st.P([(30,140),(120,40),(580,40),(670,140)],rgba('#b3322a'));st.Rr(110,220,590,300,rgba('#3a2a1c'),r=6);st.E(430,170,520,230,rgba('#c8ced6'));st.Rr(180,310,260,420,rgba('#2a2a30'),r=8);S_=st.out()
    put(fr,S_,150,170,1.0,cam)
    for k in range(5):
        tt=(t*0.8+k*0.2)%1;put(fr,SMOKE(60),170+k*6+math.sin(t*3+k)*14,-20-tt*150,1.0,cam,0.5+tt*0.9,0,0.4*(1-tt))
    for i in range(3):
        seat(fr,PL[i%3],-560+i*150,430,cam,1.0,0.95,flip=False,arm=-30+math.sin(t*2+i)*12)
    char(fr,CIV[p['seed']%6],700,470,cam,1.0,t,s=0.95,walk=False,flip=True)
    return fr
# ---------------- tonga + coins ----------------
@kit
def tonga_pay(t,d,p):
    r=R(p['seed']);tod=p.get('tod','dawn');fr=np.zeros((H,W,3),np.float32);u=t/d
    cam=Cam(t*120,0,1.0+0.04*u)
    outdoor(fr,t,cam,tod=tod,seed=p['seed']%9,houses_=True,trees_=True,ridges=True,clouds_=True,horizon=130)
    road(fr,cam,y=300,col='#4a4a52',t=t,band=240)
    T=IMG('tonga');x=cam.x-60;put(fr,T,x,370-T.shape[0]/2+30+math.sin(t*9)*3,1.0,cam,1.0)
    for i in range(3):seated(fr,PL[i%3],W/2+(x-80+i*70-cam.x)*cam.z,H/2+(300-cam.y)*cam.z,0.5*cam.z)
    if u>0.45:
        k=(u-0.45)/0.3
        for c in range(6):
            kk=min(1,max(0,k-c*0.07));
            if 0<kk<1:circle(fr,W/2+(x+330+kk*160-cam.x)*cam.z,H/2+(150-math.sin(kk*3.14)*120-cam.y)*cam.z,11,(240,200,60))
        if u>0.7:blit(fr,textimg('?',150,(255,214,60)),W/2+(x+360-cam.x)*cam.z,H/2-240,backout((u-0.7)/0.15),0,1)
    return fr
