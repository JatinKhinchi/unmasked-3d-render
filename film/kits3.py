from kits2 import *
K=1.4
_char0=char;_seat0=seat
def char(fr,P,wx,gy,cam,d,t,s=1.0,**kw):return _char0(fr,P,wx,gy,cam,d,t,s*K,**kw)
def seat(fr,P,wx,gy,cam,d,s=1.0,flip=False,arm=0.0):return _seat0(fr,P,wx,gy,cam,d,s*K,flip,arm)
# ---------- cast helpers ----------
def mkcast(n):
    out=[]
    for i in range(n):out.append(outfit(['pilot','pilot2'][i%2],i))
    return out
CAST12=mkcast(12)
def bubble(fr,x,y,t,t0,kind='dots',s=1.0,cross=False):
    if t<t0:return
    k=backout((t-t0)/0.3)
    cv=Cv(240,170);cv.E(10,10,230,120,rgba('#f6f4ee'));cv.P([(60,110),(40,160),(100,115)],rgba('#f6f4ee'))
    if kind=='dots':
        for i in range(3):cv.E(60+i*52,56,86+i*52,82,rgba('#3a3a42'))
    elif kind=='home':
        cv.P([(70,90),(120,40),(170,90)],rgba('#b3322a'));cv.Rr(84,88,156,112,rgba('#8a6a4a'))
    elif kind=='plane':
        cv.P([(50,70),(190,60),(200,70),(190,80),(50,78)],rgba('#5a6a7a'));cv.P([(100,68),(130,30),(145,32),(135,68)],rgba('#5a6a7a'))
    elif kind=='?':cv.T(120,22,'?',90,rgba('#3a3a42'),anchor='ma')
    elif kind=='wall':
        for j in range(3):
            for i in range(4):cv.Rr(52+i*34+(17 if j%2 else 0),38+j*22,80+i*34+(17 if j%2 else 0),56+j*22,rgba('#a0624a'))
    elif kind=='map':
        cv.P([(60,40),(100,30),(140,45),(180,35),(180,95),(140,105),(100,92),(60,102)],rgba('#d8c898'));cv.Ln([(75,80),(110,60),(150,78),(170,50)],rgba('#c0392b'),4)
    elif kind=='bus':
        cv.Rr(54,46,186,92,rgba('#c0392b'),r=8);cv.Rr(54,64,186,74,rgba('#f1c40f'));cv.E(78,84,100,106,rgba('#222'));cv.E(140,84,162,106,rgba('#222'))
    elif kind=='gun':
        cv.P([(60,60),(150,60),(150,80),(110,80),(100,106),(84,106),(90,80),(60,80)],rgba('#3a3a42'))
    im=cv.out();x=W/2+x;y=H/2+y;blit(fr,im,x,y,s*k,0,min(1,k*1.4),(120,150))
    if cross and t>t0+0.9:
        kk=min(1,(t-t0-0.9)/0.25);line(fr,(x-70*s,y-110*s),(x-70*s+140*s*kk,y-110*s+100*s*kk),(210,40,40),int(14*s),1);line(fr,(x+70*s,y-110*s),(x+70*s-140*s*kk,y-110*s+100*s*kk),(210,40,40),int(14*s),1)
def cell_bg(fr,cam,seed=1,lamp=True,t=0,tint_=(1,1,1),floor=(60,52,46)):
    vgrad(fr,[(0,'#1d1a18'),(1,'#2a2420')])
    B=getattr(cell_bg,'b',None)
    if B is None:cell_bg.b=B=brickwall(2800,1100,base='#6e5646',mortar='#3a322c',bw=200,bh=84,seed=2)
    put(fr,B,0,-60,1.0,cam)
    gy=int(H/2+(300-cam.y)*cam.z);rect(fr,0,gy,W,H,floor);rect(fr,0,gy,W,gy+6,(0,0,0),0.35)
    if lamp:
        fl=0.92+0.08*math.sin(t*23+seed)
        put(fr,glowimg(700,'#ffd58a'),0,-250,1.0,cam,1.3,0,0.55*fl,None,True)
        put(fr,IMG('bulb'),0,-480,1.0,cam,1.0)
    return gy
@kit
def cell_in(t,d,p):
    r=R(p['seed']);fr=np.zeros((H,W,3),np.float32);mode=p.get('mode','group');u=t/d
    cam=cam_at(t,d,(-120+r.uniform(-80,80),0,1.0),(120+r.uniform(-80,80),-10,1.08+r.uniform(0,.06)))
    cell_bg(fr,cam,p['seed'],True,t)
    n=p.get('n',3);cast=p.get('cast') or [PL[i%3] for i in range(n)]
    if mode=='group':
        for i,Pc in enumerate(cast):
            bx=-760+i*(1500/max(1,len(cast)-1 if len(cast)>1 else 1))
            if i%3==0:seat(fr,Pc,bx,420,cam,1.0,0.9,flip=i%2==0,arm=-25+math.sin(t*2+i)*14)
            elif i%3==1:char(fr,Pc,bx,470,cam,1.0,t,s=0.9,walk=False,flip=i%2==0)
            else:char(fr,Pc,bx+math.sin(t*0.8+i)*60,470,cam,1.0,t,s=0.9,speed=4,walk=True,flip=math.cos(t*0.8+i)<0)
    elif mode=='whisper':
        xs=[-300,0,300][:n]
        for i,Pc in enumerate(cast[:n]):
            seat(fr,Pc,xs[i],420,cam,1.0,1.0,flip=(i==2),arm=-20)
        bubble(fr,0,-250,t,0.4,p.get('icon','dots'),1.0,cross=p.get('cross',False))
    elif mode=='lie':
        for i,Pc in enumerate(cast):
            put(fr,IMG('bed',620,260,'#6a5a4a'),-500+i*520,420,1.0,cam,1.0)
            put(fr,IMG('dummy'),-420+i*520,330,1.0,cam,1.0)
    elif mode=='paced':
        char(fr,cast[0],-300+(t*150)%800,470,cam,1.0,t,s=1.1,speed=5,flip=False)
    if p.get('icon') and mode=='group':bubble(fr,r.uniform(-300,300),-250,t,0.5,p['icon'],0.9,cross=p.get('cross',False))
    if p.get('bars'):put(fr,IMG('bars',1920,1080,14),0,0,0.0,C0,1.0,0,0.92)
    return fr
@kit
def interrog(t,d,p):
    r=R(p['seed']);fr=np.zeros((H,W,3),np.float32);mode=p.get('mode','desk');u=t/d
    cam=cam_at(t,d,(-60,0,1.0),(60,-6,1.1))
    vgrad(fr,[(0,'#14110f'),(1,'#241d18')])
    # window with light shaft
    rect(fr,W*0.62,120,W*0.62+360,520,(40,56,80));rect(fr,W*0.62+170,120,W*0.62+180,520,(18,18,22));rect(fr,W*0.62,310,W*0.62+360,320,(18,18,22))
    put(fr,glowimg(900,'#ffe0a0'),-420,-150,1.0,cam,1.2,0,0.4,None,True)
    gy=int(H/2+(300-cam.y)*cam.z);rect(fr,0,gy,W,H,(52,44,38))
    desk=Cv(900,260);desk.Rr(0,40,900,90,rgba('#6a4a30'),r=8);desk.Rr(40,90,80,260,rgba('#4a3220'));desk.Rr(820,90,860,260,rgba('#4a3220'))
    put(fr,desk.out(),200,300,1.0,cam)
    seat(fr,OFFICER,330,360,cam,1.0,1.05,flip=True,arm=-40+math.sin(t*3)*6)
    put(fr,glowimg(300,'#ffd890'),300,150,1.0,cam,1.0,0,0.6+0.1*math.sin(t*20),None,True)
    if mode=='corner':
        char(fr,PL[p.get('who',1)%3],-560,470,cam,1.0,t,s=1.05,walk=False,flip=False)
        char(fr,GUARD[0],-300,470,cam,1.0,t,s=0.95,walk=False,flip=False)
        if 0.55<u<0.8:bubble(fr,-300,-200,t,0.55*d,'dots',0.7)
    elif mode=='sketch':
        pc=IMG('atlas');put(fr,pc,230,262,1.0,cam,0.7,-6)
        pts=[(0.0,0.0),(0.3,0.5),(0.6,0.2),(0.9,0.7)];
        for i in range(int(min(1,u*1.4)*14)):
            xx=130+i*14;yy=240+math.sin(i*1.3)*20;line(fr,(W/2+(xx-cam.x)*cam.z,H/2+(yy-cam.y)*cam.z),(W/2+(xx+10-cam.x)*cam.z,H/2+(yy+8-cam.y)*cam.z),(30,30,40),5,0.9)
        char(fr,PL[p.get('who',0)%3],-200,470,cam,1.0,t,s=1.05,walk=False,flip=False,arm_front=-40)
    elif mode=='press':
        for i,Pc in enumerate(PL):char(fr,Pc,-640+i*160,470,cam,1.0,t,s=1.0,walk=False)
        for k in range(8):
            tt=(t*5+k*0.37)%2.0
            if tt<0.14:fr+=255*(1-tt/0.14)*0.55*(0.5+0.5*((k*7)%3)/2)
    else:
        char(fr,PL[p.get('who',0)%3],-300,470,cam,1.0,t,s=1.05,walk=False,flip=False,arm_front=-20+math.sin(t*2)*10)
        char(fr,GUARD[1],-720,470,cam,1.0,t,s=0.95,walk=False,flip=False)
    if mode=='tea':
        c=IMG('cup');put(fr,c,40+u*0,255,1.0,cam,1.0)
        for k in range(4):
            tt=(t*0.9+k*.25)%1;put(fr,SMOKE(60),50+k*4,200-tt*100,1.0,cam,0.4+tt*0.7,0,0.5*(1-tt))
        if u>0.55:blit(fr,textimg('X',160,(220,50,50)),W/2+(40-cam.x)*cam.z,H/2-120,backout((u-0.55)/0.2),0,1)
    return fr
# ---------- macro table-top props ----------
def table_bg(fr,cam,col1='#3a2c20',col2='#5a4430',t=0):
    vgrad(fr,[(0,col1),(1,col2)])
    for i in range(14):
        y=80+i*80;rect(fr,0,y,W,y+3,(0,0,0),0.12)
    put(fr,glowimg(900,'#ffd890'),-200,-120,1.0,cam,1.3,0,0.4,None,True)
def HND():return IMG('hand')
@kit
def props_demo(t,d,p):
    r=R(p['seed']);fr=np.zeros((H,W,3),np.float32);mode=p.get('mode','compass');u=t/d
    cam=cam_at(t,d,(0,0,1.0),(r.uniform(-60,60),r.uniform(-30,30),1.12))
    table_bg(fr,cam,t=t)
    if mode=='compass':
        put(fr,IMG('compass',420),0,0,1.0,cam,1.5)
        ang=lerp(720,-8,ease(min(1,u*1.2)))+math.sin(t*9)*2*(1-min(1,u*1.4));put(fr,IMG('needle',420),0,0,1.0,cam,1.5,ang)
        for k in range(3):
            put(fr,IMG('note',200,70,'#7a4a2a'),-600+k*40,200+k*30,1.0,cam,0.8,-10+k*10)
        put(fr,HND(),lerp(-900,-400,min(1,u*2)),-260,1.0,cam,1.4,-10)
        line(fr,(W/2-600,H/2+230),(W/2-380,H/2+120),(210,170,70),6,1)
    elif mode=='sew':
        cloth=Cv(900,520);cloth.P([(20,40),(880,20),(900,480),(10,500)],rgba('#e8e2c8'))
        for i in range(8):cloth.Ln([(20+i*110,30),(10+i*110,500)],rgba('#cfc8aa'),3)
        put(fr,cloth.out(),0,40,1.0,cam,1.2,-3)
        k=min(1,u*1.2)
        for i in range(int(k*16)):
            xx=-560+i*70;line(fr,(W/2+xx*1.2,H/2+10),(W/2+xx*1.2+36,H/2+10),(40,36,30),5,1)
        nx=-560+k*16*70;put(fr,IMG('knife',360,70) if False else IMG('fork',360,90),nx*1.2+0,-30+math.sin(t*14)*8,1.0,cam,0.5,-20)
        put(fr,HND(),nx*1.2+210,-60,1.0,cam,1.2,-8)
    elif mode=='pack':
        bag=Cv(700,620);bag.P([(100,120),(600,120),(660,560),(40,560)],rgba('#d8d0b0'));bag.Rr(80,90,620,150,rgba('#bdb48f'),r=10)
        put(fr,bag.out(),240,60,1.0,cam,1.2)
        items=[('#8a5a2a',(0,0)),('#c8c8d8',(1,0)),('#6a3a1a',(2,0)),('#d8a050',(3,0)),('#e8e8e8',(4,0))]
        for i,(col,_) in enumerate(items):
            k=min(1,max(0,u*2.6-i*0.4))
            if k<=0:continue
            sx=-700+i*10;sy=-260;ex=240;ey=-40
            x=lerp(sx+i*60,ex,ease(k));y=lerp(sy,ey,ease(k))-math.sin(k*3.14)*160
            it=Cv(120,120)
            if i%3==0:it.E(10,10,110,110,rgba(col))
            elif i%3==1:it.Rr(20,6,100,114,rgba(col),r=10);it.Rr(20,40,100,70,rgba('#c0392b'))
            else:it.P([(10,30),(110,30),(100,110),(20,110)],rgba(col))
            put(fr,it.out(),x,y,1.0,cam,1.0,k*360*(1 if i%2 else -1),1.0-0.0*k)
        put(fr,HND(),lerp(-900,-300,min(1,u*2)),-310,1.0,cam,1.2,10)
    elif mode=='tailor':
        sh=Cv(700,620);sh.P([(120,60),(280,30),(350,90),(420,30),(580,60),(640,200),(520,230),(520,580),(180,580),(180,230),(60,200)],rgba(p.get('col','#4a7a5a')))
        put(fr,sh.out(),-100,0,1.0,cam,1.0,math.sin(t*1.3)*2)
        sc=IMG('scis');ang=math.sin(t*10)*14;put(fr,sc,lerp(-400,260,min(1,u*1.2)),lerp(-100,140,min(1,u*1.2)),1.0,cam,1.0,ang)
        cut=int(min(1,u*1.2)*10)
        for i in range(cut):line(fr,(W/2-170+i*30,H/2-200+i*28),(W/2-150+i*30,H/2-180+i*28),(255,255,255),4,.6)
    elif mode=='idcard':
        k=ease(min(1,u*1.4));put(fr,IMG('id',520,330,'POW'),lerp(-1000,-100,k),0,1.0,cam,1.5,lerp(-18,2,k))
        for kk in range(3):put(fr,IMG('id',520,330,'POW'),lerp(1100,520,k)+kk*40,-120+kk*130,1.0,cam,0.7,6-kk*6,0.7)
        if u>0.55:
            sk=ease((u-0.55)/0.2);blit(fr,textimg('LAHORE',120,(200,50,50)),W/2+120,H/2+190,0.8+0.3*sk,-12,sk)
    elif mode=='atlas':
        put(fr,IMG('atlas'),0,0,1.0,cam,1.8,0)
        pts=[(-300,120),(-140,40),(60,90),(220,-20),(380,-120)];k=min(1,u*1.3);seg=int(k*4);
        for i in range(seg):line(fr,(W/2+pts[i][0]*1.0*1.8*0.55+0,H/2+pts[i][1]*1.0*1.8*0.55),(W/2+pts[i+1][0]*1.8*0.55,H/2+pts[i+1][1]*1.8*0.55),(210,50,40),10,1)
        put(fr,HND(),lerp(-800,-120,min(1,u*1.5)),180,1.0,cam,1.2,-12)
    elif mode=='cash':
        for k in range(7):
            tt=min(1,max(0,u*2-k*0.1));put(fr,IMG('note',360,130,'#6aa84f'),lerp(-900,-60+k*30,ease(tt)),lerp(-300,-110+k*26,ease(tt)),1.0,cam,1.0,lerp(-40,r.uniform(-10,10),ease(tt)))
    elif mode=='water':
        b=Cv(400,520);b.P([(80,60),(320,60),(380,500),(20,500)],rgba('#bfb89a'));b.Rr(160,10,240,70,rgba('#5a5a5a'),r=6)
        put(fr,b.out(),0,40,1.0,cam,1.4)
        fl=min(1,u*1.3);rect(fr,W/2-220,H/2+300-fl*440,W/2+220,H/2+300,(70,130,190),0.55)
        for k in range(6):
            tt=(t*1.2+k*.17)%1;circle(fr,W/2+math.sin(k)*14,H/2-220+tt*300,6,(120,170,230),0.8*(1-tt) if tt<.7 else 0)
    elif mode=='phone':
        put(fr,IMG('phone'),0,0,1.0,cam,2.0,math.sin(t*28)*3)
        for k in range(3):
            tt=(t*1.8+k/3)%1;cv2.circle(fr,(int(W/2+200),int(H/2-200)),int(40+tt*260),(255,230,120),3,cv2.LINE_AA) if tt<0.9 else None
    elif mode=='news':
        for k in range(5):
            tt=min(1,max(0,u*2-k*0.25));put(fr,IMG('news'),lerp(-1100,(k-2)*180,ease(tt)),lerp(300,(k-2)*30,ease(tt)),1.0,cam,1.2,lerp(-30,(k-2)*7,ease(tt)))
    elif mode=='bulb':
        put(fr,IMG('bulb'),0,-100+math.sin(t*2)*0,1.0,cam,2.2,math.sin(t*2.4)*5,1.0,(100,0))
    return fr
# ---------- wall digging ----------
@kit
def dig_side(t,d,p):
    r=R(p['seed']);fr=np.zeros((H,W,3),np.float32);u=t/d;stage=p.get('stage',0.5);mode=p.get('mode','dig')
    cam=cam_at(t,d,(-160,0,1.0),(80,-10,1.14))
    cell_bg(fr,cam,p['seed'],True,t,floor=(54,46,40))
    # thick wall segment (big cross-section)
    wall=Cv(1100,900);wall.Rr(0,0,1100,900,rgba('#6a4a3a'))
    for j in range(9):
        for i in range(8):wall.Rr(10+i*138+(69 if j%2 else 0),10+j*98,138+i*138+(69 if j%2 else 0),98+j*98,rgba(['#7a5444','#6c4838','#82584a'][(i+j)%3]),r=4)
    put(fr,wall.out(),420,-40,1.0,cam)
    hx_=420-40+0;hy_=60
    prog=stage+0.2*u
    if mode=='bat':
        sw=math.sin(min(1,u*3)*3.14)*70;bat=Cv(700,120);bat.Rr(0,40,500,80,rgba('#b88a50'),r=18);bat.Rr(480,48,700,72,rgba('#8a6a40'),r=12);put(fr,bat.out(),-240+sw*2,60,1.0,cam,1.0,-20+sw*0.7,1.0,(660,60))
        if 0.28<u:
            k=min(1,(u-0.28)*4);cx_,cy_=W/2+(420-cam.x)*cam.z,H/2+(60-cam.y)*cam.z
            for a in range(10):
                ang=a*0.63+0.2;ln=(90+(a%3)*60)*k;line(fr,(cx_,cy_),(cx_+ln*math.cos(ang),cy_+ln*math.sin(ang)),(20,14,12),5,1)
            for q in range(18):
                ang=q*0.7;dd=k*260*(0.4+(q%5)/5);circle(fr,cx_+dd*math.cos(ang),cy_+dd*math.sin(ang)+k*k*180,5+(q%3)*2,(220,210,190),max(0,1-k))
            if u<0.4:fr+=255*0.25*(1-(u-0.28)/0.12)
    else:
        sz=60+prog*260;cv2.ellipse(fr,(int(W/2+(hx_+60-cam.x)*cam.z),int(H/2+(hy_-cam.y)*cam.z)),(int(sz*cam.z),int(sz*0.8*cam.z)),0,0,360,(8,8,12),-1,cv2.LINE_AA)
        tool=IMG(['knife','fork','scis'][p['seed']%3]);swing=math.sin(t*20)*10
        put(fr,tool,-80+swing,60,1.0,cam,0.9,-4+swing*0.2);put(fr,HND(),100+swing,70,1.0,cam,1.2,-4)
        dust(fr,t,seed=p['seed'],n=60,col=(200,180,150),a=.55,speed=70,size=4)
    # lookout friend
    char(fr,PL[(p['seed']+1)%3],-620,470,cam,1.0,t,s=1.0,walk=False,flip=False)
    if p.get('who2'):char(fr,PL[(p['seed']+2)%3],-380,470,cam,1.0,t,s=1.0,walk=False,flip=False)
    return fr
@kit
def debris_box(t,d,p):
    r=R(p['seed']);fr=np.zeros((H,W,3),np.float32);u=t/d
    cam=cam_at(t,d,(0,0,1.0),(40,-10,1.12))
    cell_bg(fr,cam,p['seed'],True,t)
    bx=Cv(560,380);bx.Rr(0,40,560,380,rgba('#b79a68'));bx.Rr(0,40,560,80,rgba('#a08550'));bx.P([(230,150),(330,150),(330,200),(380,200),(380,260),(330,260),(330,310),(230,310),(230,260),(180,260),(180,200),(230,200)],rgba('#d8392c'))
    put(fr,bx.out(),-300,230,1.0,cam,1.0);put(fr,bx.out(),300,260,1.0,cam,0.8)
    for k in range(14):
        tt=min(1,max(0,u*1.6-k*0.07))
        if 0<tt<1:circle(fr,W/2+lerp(240,-200,tt)*cam.z,H/2+(lerp(-120,40,tt)-math.sin(tt*3.14)*100)*cam.z,8+k%3*3,(200,185,160))
    put(fr,HND(),lerp(380,-80,min(1,u*2)),-120,1.0,cam,1.1,200)
    dust(fr,t,seed=p['seed'],n=40,col=(200,180,150),a=.5,speed=-40)
    char(fr,PL[p['seed']%3],640,470,cam,1.0,t,s=1.0,walk=False,flip=True)
    return fr
@kit
def bed_cover(t,d,p):
    r=R(p['seed']);fr=np.zeros((H,W,3),np.float32);u=t/d
    cam=cam_at(t,d,(60,0,1.0),(-40,-10,1.1))
    cell_bg(fr,cam,p['seed'],True,t)
    cv2.ellipse(fr,(int(W/2+300*cam.z),int(H/2+130*cam.z)),(int(100*cam.z),int(86*cam.z)),0,0,360,(6,6,10),-1,cv2.LINE_AA)
    k=ease(min(1,u*1.3));put(fr,IMG('bed',620,260,'#6a5a4a'),lerp(-700,300,k),330,1.0,cam,1.2)
    char(fr,PL[p['seed']%3],lerp(-950,0,k)+130,470,cam,1.0,t,s=1.05,walk=False,flip=False,arm_front=-50)
    return fr
@kit
def clock_fast(t,d,p):
    fr=np.zeros((H,W,3),np.float32);u=t/d;vgrad(fr,[(0,'#12100e'),(1,'#241d18')])
    cam=cam_at(t,d,(0,0,1.0),(0,0,1.12))
    put(fr,glowimg(800,'#ffb866'),0,0,1.0,cam,1.0,0,0.35,None,True)
    S_=380;face=Cv(S_*2+40,S_*2+40,1);c=(S_+20,S_+20)
    face.E(10,10,S_*2+30,S_*2+30,rgba('#1e1814'));face.E(30,30,S_*2+10,S_*2+10,rgba('#e8e0cc'))
    im=face.out()
    t0=p.get('h0',10);t1=p.get('h1',14);hr=lerp(t0,t1,ease(u))
    for i in range(12):
        a=i*math.pi/6-math.pi/2;cv2.line(im,(int(c[0]+(S_-50)*math.cos(a)),int(c[1]+(S_-50)*math.sin(a))),(int(c[0]+(S_-14)*math.cos(a)),int(c[1]+(S_-14)*math.sin(a))),(40,32,28,255),8,cv2.LINE_AA)
    ha=(hr%12)/12*2*math.pi-math.pi/2;ma=(hr*12)*2*math.pi*0.0833*0-math.pi/2+(hr%1)*2*math.pi
    cv2.line(im,c,(int(c[0]+S_*0.5*math.cos(ha)),int(c[1]+S_*0.5*math.sin(ha))),(30,24,20,255),18,cv2.LINE_AA)
    cv2.line(im,c,(int(c[0]+S_*0.78*math.cos(ma)),int(c[1]+S_*0.78*math.sin(ma))),(30,24,20,255),11,cv2.LINE_AA);cv2.circle(im,c,16,(180,40,30,255),-1,cv2.LINE_AA)
    put(fr,im,0,0,1.0,cam,1.0)
    for k in range(6):
        tt=(t*0.5+k/6)%1;put(fr,glowimg(40,'#ffffff'),-900+tt*1800,-300-math.sin(tt*6)*50,1.0,cam,1.0,0,0.25)
    return fr
# ---------- dummies in beds ----------
@kit
def dummies(t,d,p):
    r=R(p['seed']);fr=np.zeros((H,W,3),np.float32);u=t/d
    cam=cam_at(t,d,(-100,0,1.0),(100,-10,1.1))
    cell_bg(fr,cam,p['seed'],False,t)
    rect(fr,W*0.5,120,W*0.5+340,500,(24,32,52));fl=max(0,math.sin(t*2.3+p['seed'])**24)
    rect(fr,W*0.5,120,W*0.5+340,500,(210,220,255),fl);rect(fr,W*0.5+160,120,W*0.5+172,500,(10,10,14))
    for i in range(3):
        put(fr,IMG('bed',620,260,'#6a5a4a'),-560+i*480,420,1.0,cam,1.0);put(fr,IMG('dummy'),-500+i*480,330,1.0,cam,1.0)
    seat(fr,PL[2],720,400,cam,1.0,1.0,flip=True,arm=-20+math.sin(t*3)*8)
    gx=W/2+(lerp(1500,-1500,u)-cam.x)*cam.z;char(fr,GUARD[0],lerp(1500,-1500,u),470,cam,0.8,t,s=0.8,speed=5,flip=True)
    if fl>0.5:fr+=60*fl
    fr*=0.8
    return fr
# ---------- office / phone / search ----------
@kit
def office_call(t,d,p):
    r=R(p['seed']);fr=np.zeros((H,W,3),np.float32);mode=p.get('mode','desk');u=t/d
    cam=cam_at(t,d,(-40,0,1.0),(60,-6,1.1))
    vgrad(fr,[(0,'#2b2622'),(1,'#3a322b')]);gy=int(H/2+(300-cam.y)*cam.z);rect(fr,0,gy,W,H,(70,58,48))
    rect(fr,W*0.08,100,W*0.08+260,380,(60,80,110));rect(fr,W*0.08+120,100,W*0.08+130,380,(30,30,34))
    fan=IMG('fan',500);put(fr,fan,280,-400,1.0,cam,0.6,t*400)
    desk=Cv(1000,260);desk.Rr(0,40,1000,100,rgba('#7a5638'),r=8);desk.Rr(40,100,90,260,rgba('#58402a'));desk.Rr(910,100,960,260,rgba('#58402a'))
    put(fr,desk.out(),120,300,1.0,cam)
    seat(fr,CLERK if p.get('who')=='clerk' else OFFICER,220,360,cam,1.0,1.05,flip=True,arm=-35)
    if mode=='search':
        items=[('cloth',-60),('id',120),('id',200)]
        k=min(1,u*2)
        for i,(nm,xo) in enumerate(items):
            tt=min(1,max(0,u*2.4-i*0.3))
            if nm=='cloth':
                c=Cv(260,160);c.P([(10,20),(250,10),(240,150),(20,140)],rgba('#e8e2c8'));c.E(100,50,150,90,rgba('#a3281e',210));put(fr,c.out(),lerp(-400,120,ease(tt)),lerp(-200,230,ease(tt)),1.0,cam,1.0,lerp(-30,-6,ease(tt)))
            else:put(fr,IMG('id',520,330,'POW'),lerp(-500,xo+260,ease(tt)),lerp(-250,240-i*14,ease(tt)),1.0,cam,0.38,lerp(-40,6*i-4,ease(tt)))
        for i in range(3):char(fr,PL[i],-640+i*150,470,cam,1.0,t,s=1.0,walk=False)
    elif mode=='call':
        put(fr,IMG('phone'),120,200,1.0,cam,0.6,math.sin(t*28)*(2 if u<0.3 else 0))
        line(fr,(W/2+160,H/2+240),(W/2+700,H/2+400),(20,20,20),6,1)
        for i in range(3):char(fr,PL[i],-640+i*150,470,cam,1.0,t,s=1.0,walk=False)
        if u<0.3:
            for k in range(3):
                tt=(t*2+k/3)%1;cv2.circle(fr,(int(W/2+180),int(H/2+120)),int(30+tt*150),(255,230,120),3,cv2.LINE_AA)
    elif mode=='angry':
        for i in range(3):char(fr,PL[i],-640+i*150,470,cam,1.0,t,s=1.0,walk=False)
        blit(fr,textimg('!',220,(230,60,50)),W/2+260,H/2-320,backout(min(1,u*3)),0,1)
    else:
        for i in range(3):char(fr,PL[i],-640+i*150,470,cam,1.0,t,s=1.0,walk=False)
    return fr
@kit
def court_room(t,d,p):
    r=R(p['seed']);fr=np.zeros((H,W,3),np.float32);u=t/d
    cam=cam_at(t,d,(0,0,1.0),(0,-10,1.1))
    vgrad(fr,[(0,'#1c1a20'),(1,'#2a2530')]);gy=int(H/2+(300-cam.y)*cam.z);rect(fr,0,gy,W,H,(58,50,44))
    for k in range(2):
        pole=Cv(90,700);pole.Rr(40,0,50,700,rgba('#3a2a1c'));fl=Cv(300,170);fl.P([(0,0),(300,10),(280,160),(0,150)],rgba(['#2e7a40','#e8e0d0'][k]));
        put(fr,pole.out(),-700+k*1400,0,1.0,cam)
        put(fr,fl.out(),-560+k*1400+(0 if k else 0),-240+math.sin(t*3+k)*6,1.0,cam,1.0)
    tb=Cv(1200,260);tb.Rr(0,30,1200,100,rgba('#6a4a30'),r=8);tb.Rr(60,100,110,260,rgba('#4a3220'));tb.Rr(1090,100,1140,260,rgba('#4a3220'))
    put(fr,tb.out(),0,300,1.0,cam)
    for i in range(3):seat(fr,OFFICER,-330+i*330,350,cam,1.0,1.0,arm=-35)
    for i in range(3):char(fr,PL[i],-440+i*220,500,cam,1.0,t,s=0.95,walk=False)
    if 0.3<u<0.5:
        k=(u-0.3)/0.2;put(fr,IMG('knife',360,70) if False else IMG('cup'),0,200-math.sin(k*3.14)*80,1.0,cam,0.6,0)
        fr+=255*0.2*max(0,1-(u-0.4)*20) if 0.4<u<0.45 else 0
    return fr
@kit
def solitary(t,d,p):
    r=R(p['seed']);fr=np.zeros((H,W,3),np.float32);u=t/d;mode=p.get('mode','pace')
    cam=cam_at(t,d,(0,0,1.0),(-40,-10,1.12))
    cell_bg(fr,cam,p['seed'],True,t,floor=(44,38,34))
    k=u
    for i in range(int(k*18)):
        gx=-520+(i//5)*86;rect(fr,W/2+gx*cam.z+(i%5)*10,H/2-60*cam.z,W/2+gx*cam.z+(i%5)*10+4,H/2+90*cam.z,(210,200,180),0.8) if i%5<4 else line(fr,(W/2+gx*cam.z-6,H/2+80),(W/2+gx*cam.z+46,H/2-50),(210,200,180),4,0.8)
    if mode=='pace':char(fr,PL[p['seed']%3],-300+abs(((t*140)%1200)-600),470,cam,1.0,t,s=1.1,speed=5,flip=(t*140)%1200>600)
    elif mode=='sit':seat(fr,PL[p['seed']%3],-100,420,cam,1.0,1.15,arm=-20)
    elif mode=='fan':
        put(fr,IMG('fan',500),0,-220,1.0,cam,1.0,t*(720 if u>0.45 else 0)+0);seat(fr,PL[p['seed']%3],-500,420,cam,1.0,1.1,arm=-10)
        pl=Cv(260,60);pl.E(0,0,260,60,rgba('#cfc8b4'));put(fr,pl.out(),400,450,1.0,cam,1.0)
    elif mode=='hunger':
        pl=Cv(300,80);pl.E(0,10,300,80,rgba('#cfc8b4'));pl.E(30,20,270,60,rgba('#8a7a5a'));put(fr,pl.out(),300,440,1.0,cam,1.0)
        seat(fr,PL[0],-200,420,cam,1.0,1.1,flip=False,arm=-5)
        for kk in range(3):
            tt=(t*0.7+kk/3)%1;put(fr,SMOKE(60),300+kk*20,380-tt*120,1.0,cam,0.5,0,0.3*(1-tt))
    put(fr,IMG('bars',1920,1080,12),0,0,0.0,C0,1.0,0,0.0)
    return fr
