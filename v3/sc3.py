from sc2 import *
def surrender(t,d,v=0):
    u=t/d;fr=np.zeros((H,W,3),np.float32);vgrad(fr,[(0,'#2a2018'),(1,'#4a3826')]);cam=smoothcam(u,(-60,0,1.0),(60,-20,1.25))
    put(fr,glow(900,'#ffe0a8','sg'),0,-250,0.9,cam,1.0,0,0.4,None,True)
    cv2.rectangle(fr,(0,int(H*0.62)),(W,H),(74,52,34),-1)
    tb=L('table','<svg xmlns="http://www.w3.org/2000/svg" width="1400" height="260"><rect x="0" y="0" width="1400" height="60" rx="10" fill="#8a6038"/><rect x="60" y="60" width="40" height="200" fill="#5a3c22"/><rect x="1300" y="60" width="40" height="200" fill="#5a3c22"/></svg>',1400,260)
    A=char_parts(jacket='#5a6a3a',pants='#4a5a30',skin='#cf9a72',hair='#14100c',shirt='#d8d0a8',tie='#5a6a3a',hat=True)
    B=char_parts(jacket='#3a4a2a',pants='#2a3a20',skin='#e0b088',hair='#14100c',shirt='#d8d0a8',tie='#3a4a2a')
    put_char(fr,A,-520,330,1.0,cam,1.5,t,walk=False,bob=False);put_char(fr,B,520,330,1.0,cam,1.5,t,walk=False,bob=False,flip=True)
    put(fr,tb,0,240,1.0,cam,1.0)
    doc=np.zeros((320,240,4),np.uint8);doc[...,:3]=(240,236,222);doc[...,3]=255
    for yy in range(40,300,22):cv2.line(doc,(20,yy),(220,yy),(90,84,70),3)
    put(fr,doc,0,200,1.0,cam,1.0,-4)
    pk=min(1,max(0,(u-0.25)/0.5));px=-80+pk*80;cv2.line(fr,(int(W/2+(px-cam.x)*cam.z),int(H/2+(160-cam.y)*cam.z)),(int(W/2+(px+90-cam.x)*cam.z),int(H/2+(110-cam.y)*cam.z)),(20,20,40),8,cv2.LINE_AA)
    cv2.rectangle(fr,(int(W/2+(-60-cam.x)*cam.z),int(H/2+(260-cam.y)*cam.z)),(int(W/2+(-60+120*pk-cam.x)*cam.z),int(H/2+(268-cam.y)*cam.z)),(30,30,60),-1)
    return fr
def pow_column(t,d,v=0):
    u=t/d;fr=np.zeros((H,W,3),np.float32);cam=smoothcam(u,(0,0,1.0),(0,-10,1.1));sky_scene(fr,t,cam,'dusk',50)
    put(fr,HIL2,0,250,0.5,cam,1.0);fr[int(H*0.58):]=(120,100,78)
    r=random.Random(8)
    for row,(sc,y,dd,n,sp) in enumerate([(0.55,90,0.8,40,60),(0.8,200,0.95,30,110),(1.1,350,1.1,22,170)]):
        for i in range(n):
            x=((-1500+i*(3200/n)+t*sp)%3200)-1500;put(fr,person('#4a5238',False,None),x,y+abs(math.sin(t*5+i))*-10*sc,dd,cam,sc,math.sin(t*4+i)*2)
    cnt=int(93000*ease(min(1,u*1.2)));blit(fr,textimg(f'{cnt:,}',230,(255,255,255)),W/2,H*0.22,1.0,0,1)
    return fr
def celebration(t,d,v=0):
    u=t/d;fr=np.zeros((H,W,3),np.float32);cam=smoothcam(u,(-100,0,1.0),(100,-20,1.12));sky_scene(fr,t,cam,'night')
    r=random.Random(11)
    for i in range(8):
        T=0.2+i*0.38+(i%3)*0.1;k=(t-T)/1.2
        if 0<k<1:
            x=-600+i*180;y=-250+(i%3)*80;cols=[(255,180,60),(255,90,90),(120,230,255)]
            for j in range(26):
                a=j/26*6.28;rr=k*260;cv2.circle(fr,(int(W/2+(x-cam.x)*cam.z+rr*math.cos(a)),int(H/2+(y-cam.y)*cam.z+rr*math.sin(a)+k*k*90)),max(1,int(6*(1-k))),cols[i%3],-1,cv2.LINE_AA)
    fr[int(H*0.6):]=(30,28,36)
    for row,(sc,y,dd,n) in enumerate([(0.9,180,0.9,32),(1.3,330,1.05,24)]):
        for i in range(n):
            x=-1400+i*(2800/n)+r.uniform(-30,30);fl=r.choice(['#ff9933','#138808','#ffffff',None])
            put(fr,person(r.choice(['#14161e','#2a1c1c','#1c2a3a']),False,fl),x,y+abs(math.sin(t*6+i))*-26*sc,dd,cam,sc,math.sin(t*5+i)*4)
    return fr
def lone_window(t,d,v=0):
    u=t/d;fr=np.zeros((H,W,3),np.float32);cam=smoothcam(u,(0,0,2.2),(0,0,0.85)) if False else Cam(lerp(0,0,u),lerp(0,-40,ease(u)),lerp(2.6,0.82,ease(u)))
    vgrad(fr,STORM)
    B=brick('lw',3200,1800,(50,40,42),9,(26,22,24),bw=120,bh=50)
    put(fr,B,0,0,1.0,cam,1.0)
    for i in range(-5,6):
        for j in range(-3,3):
            if i==0 and j==0:continue
            cv2.rectangle(fr,(int(W/2+(i*190-50-cam.x)*cam.z),int(H/2+(j*170-60-cam.y)*cam.z)),(int(W/2+(i*190+50-cam.x)*cam.z),int(H/2+(j*170+60-cam.y)*cam.z)),(8,10,14),-1)
    put(fr,glow(500,'#ffd890','lwg'),0,0,1.0,cam,1.0,0,0.8,None,True)
    cv2.rectangle(fr,(int(W/2+(-50-cam.x)*cam.z),int(H/2+(-60-cam.y)*cam.z)),(int(W/2+(50-cam.x)*cam.z),int(H/2+(60-cam.y)*cam.z)),(250,206,120),-1)
    for k in (-20,20):cv2.line(fr,(int(W/2+(k-cam.x)*cam.z),int(H/2+(-60-cam.y)*cam.z)),(int(W/2+(k-cam.x)*cam.z),int(H/2+(60-cam.y)*cam.z)),(30,24,20),max(2,int(5*cam.z)))
    sil=person('#1a1410',False,None,200);put(fr,sil,0,15,1.0,cam,0.32)
    rain(fr,t,n=200,alpha=0.2,seed=21);return fr
def pows_guarded(t,d,v=0):
    u=t/d;fr=np.zeros((H,W,3),np.float32);cam=smoothcam(u,(-150,0,1.0),(150,-10,1.12)) if v==0 else smoothcam(u,(150,0,1.15),(-150,-10,1.0));sky_scene(fr,t,cam,'dusk' if v==0 else 'night',30)
    put(fr,HIL1,0,300,0.6,cam,1.0);fr[int(H*0.72):]=(104,92,70)
    PW=[char_parts(jacket='#6a6a48',pants='#4a4a38',skin='#d9a67e',hair='#1c1510',shirt='#ccc',tie='#6a6a48'),pilot(),char_parts(jacket='#55613f',pants='#3a4a30',skin='#c99870',hair='#14100c',shirt='#ccc',tie='#55613f')]
    GD=char_parts(jacket='#2a3a2a',pants='#2a3a2a',skin='#cf9a72',hair='#14100c',shirt='#bbb',tie='#2a3a2a',hat=True)
    for i,P in enumerate(PW):put_char(fr,P,-500+i*320,450,1.0,cam,1.25,t+i*0.5,walk=True,speed=5.0,arm_front=-150)
    put_char(fr,GD,-700,450,1.0,cam,1.3,t,walk=True,speed=5.0);put_char(fr,GD,520,450,1.0,cam,1.3,t+0.3,walk=True,speed=5.0,flip=True)
    return fr

