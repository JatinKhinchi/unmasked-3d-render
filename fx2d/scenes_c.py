from geomap import *
def shake(fr,a,t,hz=17):
    dx,dy=a*math.sin(t*hz),a*math.cos(t*hz*1.3);M=np.float32([[1,0,dx],[0,1,dy]]);return cv2.warpAffine(fr,M,(W,H),borderMode=cv2.BORDER_REPLICATE)
def px(v):return v*W/1920.0
def PAPERI(name='paper',w=260,h=340,lines=8,red=False):
    g="".join(f'<rect x="28" y="{40+i*34}" width="{w-56-(i%3)*34}" height="9" rx="4" fill="{"#c0392b" if red and i<2 else "#555"}"/>' for i in range(lines))
    return L(name,f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}"><rect width="{w}" height="{h}" rx="6" fill="#f4f0e2"/>{g}</svg>',w,h)
PAPER=PAPERI();PAPER_R=PAPERI('paperr',red=True)
def cu_bg(fr,t,z=1.7,dx=0.0):
    s=W/1920.0;blit(fr,CABINBG,-(300+dx+t*14)*s*z*0.5,-120*s,z*s,0,1.0,(0,0))
def put_char(fr,P,x,gy,s,flip=False,arm=0.0,lean=0,t=0,walk=False,speed=5.0):
    draw_char(fr,P,px(x),px(gy),t,walk=walk,flip=flip,scale=s*W/1920.0,speed=speed,arm_front=None if walk else arm,bob=False,lean=lean)
# ---- cabin close-ups
def cu_cabin(t,dur,v=0,mode='note'):
    u=t/dur;fr=np.zeros((H,W,3),np.float32);cu_bg(fr,t,1.8)
    z=1+0.08*u
    if mode=='note':
        seated(fr,COOPS,px(520),px(980),2.5*W/1920.0*z,False,arm=lerp(-70,-20,ease(min(1,u*2))))
        put_char(fr,ATT3,1380,1010,2.5,flip=True,arm=lerp(5,-40,ease(u)),t=t)
        k=ease(min(1,u/0.45))
        if u<0.5:blit(fr,PAPER,px(lerp(640,1130,k)),px(lerp(700,640,k)),W/1920*0.38,lerp(-8,6,k),1.0)
        else:
            k2=ease((u-0.5)/0.4);blit(fr,PAPER,px(lerp(1130,1100,k2)),px(lerp(640,520,k2)),W/1920*lerp(0.38,0.95,k2),0,1.0)
    elif mode=='seat':
        # Cooper at rear seat, drink + smoke
        seated(fr,COOPS,px(960),px(1000),2.6*W/1920.0,False,arm=-15)
        rect(fr,px(1200),px(860),px(1700),px(900),(70,76,110),1.0)
        for i in range(14):
            a=(t*0.8+i*0.9)%4;x=px(1010+math.sin(a*2+i)*30+a*40);y=px(560-a*90);cv2.circle(fr,(int(x),int(y)),int(px(14+a*8)),(210,210,220),-1);
        cv2.circle(fr,(int(px(1230)),int(px(800))),int(px(5)),(255,120,40),-1)
        cv2.rectangle(fr,(int(px(1060)),int(px(790))),(int(px(1110)),int(px(850))),(200,150,70),-1)   # bourbon glass
    elif mode=='tina':
        seated(fr,COOPS,px(720),px(1000),2.6*W/1920.0,False,arm=-10)
        seated(fr,ATT1,px(1240),px(1000),2.6*W/1920.0,True,arm=8)
    return fr
COOPS=char_parts(jacket='#1c2230',pants='#161a26',skin='#e1ab84',hair='#1a1410',glasses=True,briefcase=False,shoe='#0d0d0d')
def briefcase(t,dur,v=0):
    u=t/dur;fr=np.zeros((H,W,3),np.float32);full(fr,grad('bcbg',[(0,'#3a4160'),(1,'#1d2238')]));s=W/1920.0
    rect(fr,0,px(780),W,H,(70,48,32))
    cx,cy=px(960),px(640)
    return briefcase2(fr,t,u,cx,cy)
    cv2.rectangle(fr,(int(cx-px(420)),int(cy-px(120))),(int(cx+px(420)),int(cy+px(150))),(36,26,22),-1)
    cv2.rectangle(fr,(int(cx-px(400)),int(cy-px(100))),(int(cx+px(400)),int(cy+px(130))),(18,16,16),-1)
    k=ease(min(1,u/0.35))
    lid_h=px(260)*(1-k)+px(20)
    cv2.rectangle(fr,(int(cx-px(420)),int(cy-px(120)-lid_h)),(int(cx+px(420)),int(cy-px(120))),(54,38,30),-1)
    if k>0.6:
        # battery
        cv2.rectangle(fr,(int(cx-px(330)),int(cy-px(60))),(int(cx-px(160)),int(cy+px(90))),(60,120,200),-1);cv2.rectangle(fr,(int(cx-px(330)),int(cy-px(60))),(int(cx-px(160)),int(cy-px(30))),(220,220,230),-1)
        for i in range(4):cv2.rectangle(fr,(int(cx+px(-60+i*90)),int(cy-px(70))),(int(cx+px(-10+i*90)),int(cy+px(100))),(200,40,40),-1);cv2.ellipse(fr,(int(cx+px(-35+i*90)),int(cy-px(70))),(int(px(25)),int(px(10))),0,0,360,(235,90,80),-1)
        for i,(x0,y0,x1,y1,col) in enumerate([(-160,10,-60,-20,(240,200,40)),(-160,40,-60,60,(60,200,90)),(-35,-30,55,-90,(60,120,220)),(55,-90,150,-20,(240,200,40))]):
            cv2.line(fr,(int(cx+px(x0)),int(cy+px(y0))),(int(cx+px(x1)),int(cy+px(y1))),col,max(3,int(px(7))),cv2.LINE_AA)
        if int(t*3)%2==0:cv2.circle(fr,(int(cx+px(330)),int(cy+px(20))),int(px(11)),(255,60,60),-1)
    fr=shake(fr,px(1.2),t,9) if u>0.4 else fr
    return fr

def briefcase2(fr,t,u,cx,cy,Z=1.7):
    cx,cy=int(cx),int(cy)
    k=ease(min(1,u/0.3));S_=lambda v:int(px(v*Z))
    cv2.rectangle(fr,(cx-S_(420),cy-S_(120)),(cx+S_(420),cy+S_(150)),(36,26,22),-1)
    cv2.rectangle(fr,(cx-S_(400),cy-S_(100)),(cx+S_(400),cy+S_(130)),(18,16,16),-1)
    lid=int(px(Z*230)*(1-k))+S_(20)
    cv2.rectangle(fr,(cx-S_(420),cy-S_(120)-lid),(cx+S_(420),cy-S_(120)),(54,38,30),-1)
    if k>0.6:
        cv2.rectangle(fr,(cx-S_(330),cy-S_(60)),(cx-S_(160),cy+S_(90)),(60,120,200),-1);cv2.rectangle(fr,(cx-S_(330),cy-S_(60)),(cx-S_(160),cy-S_(30)),(220,220,230),-1)
        for i in range(4):
            cv2.rectangle(fr,(cx+S_(-60+i*90),cy-S_(70)),(cx+S_(-10+i*90),cy+S_(100)),(200,40,40),-1);cv2.ellipse(fr,(cx+S_(-35+i*90),cy-S_(70)),(S_(25),S_(10)),0,0,360,(235,90,80),-1)
        for x0,y0,x1,y1,col in [(-160,10,-60,-20,(240,200,40)),(-160,40,-60,60,(60,200,90)),(-35,-30,55,-90,(60,120,220)),(55,-90,150,-20,(240,200,40))]:
            cv2.line(fr,(cx+S_(x0),cy+S_(y0)),(cx+S_(x1),cy+S_(y1)),col,max(3,S_(7)),cv2.LINE_AA)
        if int(t*3)%2==0:cv2.circle(fr,(cx+S_(330),cy+S_(20)),S_(11),(255,60,60),-1)
    return shake(fr,px(1.2),t,9) if u>0.35 else fr
# ================= planes =================
JETSIDE=L('jetside','<svg xmlns="http://www.w3.org/2000/svg" width="320" height="90"><path d="M10 50 Q80 36 200 40 L310 20 L300 46 L316 80 L200 62 Q80 66 10 50Z" fill="#a8b8d8" stroke="#394a78" stroke-width="4"/><path d="M290 22 L316 4 L316 40Z" fill="#c8281e"/></svg>',320,90)
def air(t,dur,v=0,mode='takeoff'):
    u=t/dur;fr=np.zeros((H,W,3),np.float32);full(fr,SKYN);cam=cam_v(v,u,cx=1500,cy=540,dx=200,dz=0.1)
    bg(fr,STARS,cam,0.02,1500,-100,alpha=0.8)
    if mode in('takeoff','land','orbit'):place(fr,CITY,1500*0.3-1800,380,0.3,cam)
    if mode=='takeoff':
        place(fr,RUNWAY,1500-2200,640,1.0,cam)
        k=ease(u);x=lerp(2500,500,k**1.2);y=lerp(500,500-0.0,0) - (max(0,u-0.55)/0.45)**1.6*260
        for i in range(8):place(fr,glow(40,'#ffd27a','rl'),(i*260-(t*900)%260)+300,650,1.0,cam,add=True,alpha=0.5)
        place(fr,PLANE,x-500,y,1.0,cam,extra=1.0)
    elif mode=='escort':
        for i,(im,d,y) in enumerate([(CL3,0.25,220),(CL2,0.5,560),(CL1,0.9,700)]):
            for k in range(2):place(fr,im,-t*[40,90,200][i]-300+k*im.shape[1],y,d,cam,alpha=0.8)
        place(fr,PLANE,1000,430+math.sin(t)*10,1.0,cam,extra=0.8)
        for j,(dx,dy,e) in enumerate([(850,-150,0.45),(900,230,0.45),(1150,80,0.4)]):
            place(fr,cv2.flip(JETSIDE,1) if False else JETSIDE,1000+dx+math.sin(t*1.7+j)*18,430+dy+math.sin(t*1.3+j*2)*12,1.0,cam,extra=e*1.2)
    elif mode=='orbit':
        ph=(t*0.35)%2
        x=lerp(2800,200,ph) if ph<1 else lerp(200,2800,ph-1);fl=ph>=1
        im=cv2.flip(PLANE,1) if fl else PLANE
        place(fr,im,x-400,300+60*math.sin(t*0.9),1.0,cam,extra=0.7)
        for i in range(5):place(fr,glow(300,'#ffe7b0','fl'),500+i*500,500,0.5,cam,add=True,alpha=0.2)
    elif mode=='land':
        place(fr,RUNWAY,1500-2200,640,1.0,cam)
        k=ease(u*1.15) if u<0.86 else 1;x=lerp(2600,900,k);y=lerp(180,520,min(1,k*1.25)**1.4)
        if u>0.55:
            sm=np.zeros((120,300,4),np.uint8);cv2.ellipse(sm,(150,60),(140,40),0,0,360,(220,220,230,150),-1);sm=cv2.GaussianBlur(sm,(0,0),14)
            place(fr,sm,x-100+ (u-0.55)*700,620,1.0,cam,alpha=min(1,(u-0.5)*3))
        place(fr,PLANE,x-500,y,1.0,cam,extra=1.0)
        if u>0.7:
            for i in range(3):
                fx=lerp(-200,500+i*320,ease((u-0.7)/0.3));on=int(t*6+i)%2
                place(fr,CAR1 if i%2==0 else CAR2,fx,800+(i%2)*40,1.3,cam,extra=0.7)
                place(fr,glow(120,'#ff3040' if on else '#3060ff','sir%d'%on),fx+200,790+(i%2)*40,1.3,cam,add=True,alpha=0.8)
    elif mode=='ramp':
        z=2.4
        place(fr,CL1,-t*200,700,1.0,cam,alpha=0.5)
        place(fr,PLANE,1100-1500,420-math.sin(t*3)*3,1.0,cam,extra=z)
        # airstair: hinged at tail underside
        sx=int(W*0.75);sy=int(H*0.60);ang=min(1,u/0.35)
        pts=np.array([[sx,sy],[sx+int(W*0.02),sy],[sx+int(W*0.02+ang*W*0.11),sy+int(ang*H*0.30)],[sx+int(ang*W*0.11),sy+int(ang*H*0.30)]],np.int32)
        cv2.fillPoly(fr,[pts],(150,156,176))
        on=int(t*4)%2;place(fr,glow(100,'#ffb040','rl2'),1500+520,300,1.0,cam,add=True,alpha=0.8*on)
        for i in range(24):
            y=(i*47+t*900)%H;x=(i*131)%W;cv2.line(fr,(x,int(y)),(x-int(W*0.08),int(y)),(200,210,240),1)
        fr=shake(fr,px(3),t,23)
    return fr
def cockpit_m(t,dur,v=0,mode='calm'):
    fr=cockpit(t,dur,v);u=t/dur
    if mode=='radio':
        for q in range(3):
            ph=(t*1.2+q/3)%1;cv2.ellipse(fr,(int(W*0.27),int(H*0.38)),(int(px(60+ph*260)),int(px(60+ph*260))),0,-40,40,(255,220,120),max(2,int(px(5))),cv2.LINE_AA)
    if mode=='warn':
        on=(int(t*3)%2);a=0.18*on;fr=fr*(1-a)+np.array([255,150,40],np.float32)*a;fr=shake(fr,px(5*max(0,1-u*2)),t,25)
        cv2.rectangle(fr,(int(W*0.46),int(H*0.72)),(int(W*0.54),int(H*0.78)),(255,170,40) if on else (70,60,40),-1)
    return fr
# ================= batch 3 =================
def txt8(fr,text,org,font,sc,col,th,lt=cv2.LINE_AA):
    im=np.clip(fr,0,255).astype(np.uint8);cv2.putText(im,text,org,font,sc,col,th,lt);fr[:]=im
def table_bg(fr,top='#3a4160',bot='#1d2238'):
    full(fr,grad('tb'+top[1:]+bot[1:],[(0,top),(1,bot)]));rect(fr,0,H*.7,W,H,(86,60,40));rect(fr,0,H*.7,W,H*.715,(150,110,70))
def BIGBILL(txt):
    return L('bb'+txt.replace(' ',''),f'<svg xmlns="http://www.w3.org/2000/svg" width="720" height="320"><rect width="720" height="320" rx="14" fill="#8fc98a"/><rect x="18" y="18" width="684" height="284" rx="8" fill="none" stroke="#2f6a3a" stroke-width="6"/><circle cx="360" cy="160" r="86" fill="#2f6a3a" opacity=".55"/><text x="46" y="70" font-family="Inter" font-weight="800" font-size="44" fill="#1f4a2a">{txt}</text><text x="470" y="290" font-family="Inter" font-weight="800" font-size="44" fill="#1f4a2a">{txt}</text><text x="600" y="76" font-family="Inter" font-weight="800" font-size="60" fill="#1f4a2a">20</text></svg>',720,320)
def serial(t,dur,v=0,letter='L'):
    u=t/dur;fr=np.zeros((H,W,3),np.float32);table_bg(fr);s=W/1920.0
    b=BIGBILL(letter+' 07482913 A');blit(fr,b,W/2,H*0.48,1.9*s*(1+0.05*u),math.sin(t)*2,1.0)
    mx=W*(0.3+0.4*ease(u));my=H*0.35;r=int(150*s);cv2.circle(fr,(int(mx),int(my)),r,(240,240,250),int(10*s),cv2.LINE_AA);cv2.line(fr,(int(mx+r*.7),int(my+r*.7)),(int(mx+r*1.6),int(my+r*1.6)),(240,240,250),int(16*s),cv2.LINE_AA)
    return fr
def bank(t,dur,v=0):
    u=t/dur;fr=np.zeros((H,W,3),np.float32);full(fr,grad('bkbg',[(0,'#4a5a74'),(1,'#2a3348')]));s=W/1920.0
    rect(fr,0,H*.74,W,H,(52,44,58))
    for r_ in range(3):
        for c in range(9):rect(fr,px(120+c*190),px(180+r_*190),px(280+c*190),px(330+r_*190),(36,44,62),1.0)
    rect(fr,px(0),px(730),W,px(790),(110,80,50))
    n=int(min(1,u*1.4)*40)
    for i in range(n):
        x=px(200+(i%10)*130);y=px(690-(i//10)*52)
        k=ease(min(1,(u*1.4*40-i)/3));cv2.rectangle(fr,(int(x),int(y-(1-k)*px(120))),(int(x+px(112)),int(y+px(44)-(1-k)*px(120))),(110,176,104),-1);cv2.rectangle(fr,(int(x+px(48)),int(y-(1-k)*px(120))),(int(x+px(64)),int(y+px(44)-(1-k)*px(120))),(220,200,140),-1)
    put_char(fr,AGT,1560,1010,1.5,flip=True,arm=lerp(0,-70,(math.sin(t*5)+1)/2),t=t)
    put_char(fr,AGT2,1760,1010,1.5,flip=True,arm=10,t=t)
    return fr
def chutes(t,dur,v=0):
    u=t/dur;fr=np.zeros((H,W,3),np.float32);table_bg(fr);s=W/1920.0
    for i in range(4):
        k=ease((u*4.4-i)/0.8)
        if k<=0:continue
        x=W*(0.2+i*0.2);y=H*0.52-(1-k)*H*0.5
        pk=np.zeros((420,320,4),np.uint8);cv2.rectangle(pk,(30,40),(290,400),(200,60,40,255),-1);cv2.rectangle(pk,(30,40),(290,400),(120,30,20,255),8);cv2.rectangle(pk,(120,160),(200,230),(240,220,200,255),-1);cv2.line(pk,(70,40),(70,10),(240,240,240,255),10);cv2.line(pk,(250,40),(250,10),(240,240,240,255),10)
        blit(fr,pk,x,y,1.0*s,math.sin(i+t)*3,1.0)
    return fr
def profile(t,dur,v=0,mode='height'):
    u=t/dur;fr=np.zeros((H,W,3),np.float32);full(fr,grad('pfbg',[(0,'#2a3350'),(1,'#161a2a')]));s=W/1920.0
    if mode=='height':
        rect(fr,px(1400),px(100),px(1420),px(960),(220,220,230))
        for i in range(13):cv2.line(fr,(int(px(1380)),int(px(960-i*66))),(int(px(1440 if i%2==0 else 1420)),int(px(960-i*66))),(220,220,230),3)
        h=ease(min(1,u/0.6))
        cx=px(1100);sil=np.zeros((900,300,4),np.uint8);cv2.circle(sil,(150,70),58,(18,20,30,255),-1);cv2.rectangle(sil,(60,130),(240,560),(18,20,30,255),-1);cv2.rectangle(sil,(80,560),(140,890),(18,20,30,255),-1);cv2.rectangle(sil,(160,560),(220,890),(18,20,30,255),-1)
        blit(fr,sil,cx,px(960),0.93*s*(0.3+0.7*h),0,1.0,(150,890))
        cv2.line(fr,(int(px(900)),int(px(960)-px(840)*h)),(int(px(1440)),int(px(960)-px(840)*h)),(240,176,64),4)
    elif mode=='eyes':
        for i,x in enumerate((0.33,0.67)):
            c=(int(W*x),int(H*0.5));cv2.ellipse(fr,c,(int(px(210)),int(px(110))),0,0,360,(245,240,235),-1,cv2.LINE_AA)
            dx=int(px(math.sin(t*1.5)*40));cv2.circle(fr,(c[0]+dx,c[1]),int(px(95)),(80,48,24),-1,cv2.LINE_AA);cv2.circle(fr,(c[0]+dx,c[1]),int(px(42)),(10,10,12),-1);cv2.circle(fr,(c[0]+dx-int(px(26)),c[1]-int(px(30))),int(px(16)),(255,255,255),-1)
            lid=int(px(110)*max(0,1-abs((t*0.6)%2-1)*8))
            cv2.rectangle(fr,(c[0]-int(px(230)),c[1]-int(px(120))),(c[0]+int(px(230)),c[1]-int(px(120))+lid*2),(42,52,80),-1)
    elif mode=='weight':
        cx,cy=int(W*0.5),int(H*0.62);cv2.rectangle(fr,(cx-int(px(260)),cy),(cx+int(px(260)),cy+int(px(60))),(120,126,150),-1);cv2.ellipse(fr,(cx,cy),(int(px(260)),int(px(40))),0,180,360,(170,176,200),-1)
        ang=math.radians(-60+ease(u)*120*0.65);cv2.line(fr,(cx,cy),(cx+int(px(190)*math.cos(ang-math.pi/2)*-1),cy+int(px(190)*math.sin(ang-math.pi/2))),(240,176,64),int(px(10)),cv2.LINE_AA)
    return fr
def newspaper(t,dur,v=0,head='D. B. COOPER'):
    u=t/dur;fr=np.zeros((H,W,3),np.float32);table_bg(fr,'#2b3250','#12162a');s=W/1920.0
    for i in range(5):
        k=ease((u*3-i*0.45)/0.6)
        if k<=0:continue
        pg=np.zeros((620,470,4),np.uint8);pg[...,:3]=(240,236,222);pg[...,3]=255
        cv2.rectangle(pg,(20,20),(450,76),(30,30,40,255),-1);cv2.putText(pg,head if i==4 else 'NEWS',(34,62),cv2.FONT_HERSHEY_DUPLEX,1.2,(240,240,240,255),2,cv2.LINE_AA)
        cv2.rectangle(pg,(30,100),(240,320),(70,78,108,255),-1);cv2.circle(pg,(135,190),44,(30,34,50,255),-1);cv2.ellipse(pg,(135,300),(80,60),0,180,360,(30,34,50,255),-1)
        for j in range(10):cv2.rectangle(pg,(260,104+j*22),(440,114+j*22),(90,90,100,255),-1)
        for j in range(8):cv2.rectangle(pg,(30,350+j*30),(440-(j%3)*40,362+j*30),(90,90,100,255),-1)
        x=W*(0.2+i*0.15);y=H*0.5+math.sin(i*2.1)*H*0.06
        blit(fr,pg,lerp(-300,x,k),y,0.95*s,lerp(-30,(i-2)*6,k),1.0)
    return fr
def typewriter(t,dur,v=0,text='D. B. Cooper'):
    u=t/dur;fr=np.zeros((H,W,3),np.float32);table_bg(fr,'#2d3452','#161a2c');s=W/1920.0
    pg=np.zeros((520,640,4),np.uint8);pg[...,:3]=(244,240,226);pg[...,3]=255;n=int(len(text)*min(1,u/0.8)+0.99)
    cv2.putText(pg,text[:n],(40,300),cv2.FONT_HERSHEY_DUPLEX,1.9,(30,30,40,255),3,cv2.LINE_AA)
    blit(fr,pg,W*0.5,H*0.3,1.0*s,0,1.0)
    cv2.rectangle(fr,(int(W*0.25),int(H*0.55)),(int(W*0.75),int(H*0.86)),(40,46,60),-1);cv2.rectangle(fr,(int(W*0.25),int(H*0.55)),(int(W*0.75),int(H*0.6)),(70,78,100),-1)
    for r_ in range(3):
        for c in range(11):
            on=(int(t*9)%11==c) and r_==1;cv2.circle(fr,(int(W*(0.3+c*0.04)),int(H*(0.65+r_*0.06))),int(px(16)),(250,230,160) if on else (190,196,210),-1)
    return fr
def tv(t,dur,v=0,text='D. A. Cooper'):
    u=t/dur;fr=np.zeros((H,W,3),np.float32);full(fr,grad('tvbg',[(0,'#3a2f50'),(1,'#1a1428')]));s=W/1920.0
    cv2.rectangle(fr,(int(W*0.2),int(H*0.12)),(int(W*0.8),int(H*0.88)),(30,24,20),-1);scr=(int(W*0.23),int(H*0.17),int(W*0.57),int(H*0.66))
    sub=fr[scr[1]:scr[1]+scr[3],scr[0]:scr[0]+scr[2]];sub[:]=(60,90,140)
    put_char(fr,AGT2,1000,900,1.9,arm=0,t=t)
    cv2.rectangle(fr,(scr[0],scr[1]+int(scr[3]*0.78)),(scr[0]+scr[2],scr[1]+int(scr[3]*0.92)),(200,30,40),-1)
    txt8(fr,text,(scr[0]+int(px(30)),scr[1]+int(scr[3]*0.89)),cv2.FONT_HERSHEY_DUPLEX,1.3*s,(255,255,255),2,cv2.LINE_AA)
    for y in range(scr[1],scr[1]+scr[3],6):fr[y:y+1,scr[0]:scr[0]+scr[2]]*=0.88
    return fr
ELEM={'Ti':(200,200,220),'Bi':(230,160,200),'Sb':(160,220,200),'Ce':(240,220,120),'Sr':(240,150,120),'Al':(190,200,230),'Au':(250,210,70),'Pd':(190,190,200),'U':(130,240,130)}
def lab(t,dur,v=0,tiles=('Ti','Bi','Sb','Ce'),dna=False):
    u=t/dur;fr=np.zeros((H,W,3),np.float32);full(fr,grad('labbg',[(0,'#24304a'),(1,'#10162a')]));s=W/1920.0
    r=random.Random(3)
    for i in range(70):
        a=t*0.6+i;x=W*0.30+math.cos(a*1.1+i)*W*0.16*(i%5+1)/5;y=H*0.5+math.sin(a*0.8+i*2)*H*0.3*(i%4+1)/4;cv2.circle(fr,(int(x),int(y)),int(px(3+i%5)),[(255,215,90),(190,230,255),(255,150,120),(160,255,190)][i%4],-1,cv2.LINE_AA)
    n=len(tiles)
    for i,e in enumerate(tiles):
        k=ease((u*(n+0.6)-i)/0.6)
        if k<=0:continue
        x=W*(0.62+(i%2)*0.14);y=H*(0.22+(i//2)*0.26)+(1-k)*80
        cv2.rectangle(fr,(int(x),int(y)),(int(x+px(200)),int(y+px(200))),ELEM[e],-1);cv2.rectangle(fr,(int(x),int(y)),(int(x+px(200)),int(y+px(200))),(255,255,255),4)
        txt8(fr,e,(int(x+px(36)),int(y+px(140))),cv2.FONT_HERSHEY_DUPLEX,3.2*s,(20,24,40),5,cv2.LINE_AA)
    if dna:
        for i in range(48):
            x=W*0.1+i*W*0.014;a=i*0.4+t*2;y1=H*0.5+math.sin(a)*H*0.2;y2=H*0.5-math.sin(a)*H*0.2
            cv2.line(fr,(int(x),int(y1)),(int(x),int(y2)),(120,160,230),2,cv2.LINE_AA);cv2.circle(fr,(int(x),int(y1)),int(px(8)),(240,120,120),-1);cv2.circle(fr,(int(x),int(y2)),int(px(8)),(120,230,160),-1)
    return fr
def vane(t,dur,v=0):
    u=t/dur;fr=np.zeros((H,W,3),np.float32);full(fr,SKYN);s=W/1920.0
    cam=Cam(1500,540,1.0);place(fr,PLANE,1100-1500,420,1.0,cam,extra=2.4)
    sx,sy=int(W*0.75),int(H*0.60);k=min(1,(u%0.5)/0.25) if u<0.5 else 0
    ang=0.35*ease(min(1,u/0.25)) if u<0.5 else 0.35
    pts=np.array([[sx,sy],[sx+int(W*0.02),sy],[sx+int(W*0.02+ang*W*0.11),sy+int(ang*H*0.30)],[sx+int(ang*W*0.11),sy+int(ang*H*0.30)]],np.int32)
    cv2.fillPoly(fr,[pts],(150,156,176))
    if u>0.25:
        k=ease((u-0.25)/0.2);bx=sx-int(W*0.01);by=sy+int(H*0.34)
        cv2.line(fr,(sx+int(W*0.012),sy+int(H*0.03)),(sx+int(W*0.012)+int(W*0.06*k),sy+int(H*0.03)+int(H*0.2*(1-k*0.1))),(255,200,60),int(px(14)),cv2.LINE_AA)
    if u>0.5:
        k=ease((u-0.5)/0.2);c=(int(W*0.82),int(H*0.78));r=int(px(60*k));cv2.line(fr,(c[0]-r,c[1]-r),(c[0]+r,c[1]+r),(230,50,60),int(px(14)),cv2.LINE_AA);cv2.line(fr,(c[0]-r,c[1]+r),(c[0]+r,c[1]-r),(230,50,60),int(px(14)),cv2.LINE_AA)
    for i in range(20):
        y=(i*53+t*600)%H;x=(i*137)%W;cv2.line(fr,(x,int(y)),(x-int(W*0.05),int(y)),(190,200,230),1)
    return fr
def conditions(t,dur,v=0,items=('night','alt','cold','speed','shoes','suit','forest','river')):
    u=t/dur;fr=np.zeros((H,W,3),np.float32);full(fr,grad('cdbg',[(0,'#1a2040'),(1,'#0c1024')]));s=W/1920.0
    n=len(items);cols=min(n,4);rows=(n+cols-1)//cols
    for i,it in enumerate(items):
        k=ease((u*(n+0.5)-i)/0.5)
        if k<=0:continue
        cx=W*(0.5+((i%cols)-(cols-1)/2)*0.22);cy=H*(0.5+((i//cols)-(rows-1)/2)*0.34)+(1-k)*60;r=int(px(120))
        cv2.circle(fr,(int(cx),int(cy)),r,(34,42,78),-1,cv2.LINE_AA);cv2.circle(fr,(int(cx),int(cy)),r,(240,176,64),int(px(6)),cv2.LINE_AA)
        c=(int(cx),int(cy));a=int(px(60))
        if it=='night':cv2.circle(fr,c,a,(240,240,200),-1,cv2.LINE_AA);cv2.circle(fr,(c[0]+int(a*0.4),c[1]-int(a*0.2)),int(a*0.85),(34,42,78),-1,cv2.LINE_AA)
        elif it=='alt':
            cv2.fillPoly(fr,[np.array([[c[0],c[1]-a],[c[0]-a,c[1]+a],[c[0]+a,c[1]+a]])],(200,210,240));cv2.line(fr,(c[0],c[1]-a),(c[0],c[1]-int(a*1.6)),(255,255,255),4)
        elif it=='cold':
            for q in range(6):ang=q*math.pi/3;cv2.line(fr,c,(c[0]+int(a*math.cos(ang)),c[1]+int(a*math.sin(ang))),(160,220,255),int(px(8)),cv2.LINE_AA)
        elif it=='speed':
            cv2.ellipse(fr,c,(a,a),0,180,360,(230,230,240),int(px(8)),cv2.LINE_AA);ang=math.radians(200+ease(min(1,(u*(n+0.5)-i)))*130);cv2.line(fr,c,(c[0]+int(a*0.9*math.cos(ang)),c[1]+int(a*0.9*math.sin(ang))),(240,90,70),int(px(8)),cv2.LINE_AA)
        elif it=='shoes':cv2.ellipse(fr,(c[0],c[1]+int(a*0.3)),(a,int(a*0.45)),0,0,360,(120,80,50),-1,cv2.LINE_AA);cv2.rectangle(fr,(c[0]-a,c[1]+int(a*0.55)),(c[0]+a,c[1]+int(a*0.7)),(40,30,24),-1)
        elif it=='suit':cv2.fillPoly(fr,[np.array([[c[0]-a,c[1]-a],[c[0]+a,c[1]-a],[c[0]+int(a*0.7),c[1]+a],[c[0]-int(a*0.7),c[1]+a]])],(60,70,100));cv2.fillPoly(fr,[np.array([[c[0]-int(a*0.3),c[1]-a],[c[0]+int(a*0.3),c[1]-a],[c[0],c[1]+int(a*0.3)]])],(240,240,240))
        elif it=='forest':
            for q in (-1,0,1):cv2.fillPoly(fr,[np.array([[c[0]+q*a*0.7,c[1]-a*0.9+abs(q)*a*0.3],[c[0]+q*a*0.7-a*0.5,c[1]+a*0.7],[c[0]+q*a*0.7+a*0.5,c[1]+a*0.7]],np.int32)],(70,160,100))
        elif it=='flaps':
            cv2.line(fr,(c[0]-a,c[1]),(c[0]+a//2,c[1]),(230,230,240),int(px(10)),cv2.LINE_AA);cv2.line(fr,(c[0]+a//2,c[1]),(c[0]+a,c[1]+int(a*0.5)),(240,90,70),int(px(10)),cv2.LINE_AA)
        elif it=='press':
            cv2.circle(fr,c,a,(230,230,240),int(px(8)),cv2.LINE_AA);cv2.line(fr,(c[0]-int(a*.7),c[1]+int(a*.7)),(c[0]+int(a*.7),c[1]-int(a*.7)),(240,90,70),int(px(8)),cv2.LINE_AA)
        elif it=='river':
            for q in range(3):
                pts=np.array([[c[0]-a+j*a//3,c[1]-a//2+q*a//2+int(math.sin(j+t*3)*a*0.15)] for j in range(7)],np.int32);cv2.polylines(fr,[pts],False,(120,190,240),int(px(9)),cv2.LINE_AA)
    return fr
def suspect(t,dur,v=0,name='',year='',status='',props=()):
    u=t/dur;fr=np.zeros((H,W,3),np.float32);full(fr,grad('spbg',[(0,'#262c48'),(1,'#141829')]));s=W/1920.0
    k=ease(min(1,u/0.15));card=np.zeros((620,400,4),np.uint8);cv2.rectangle(card,(0,0),(399,619),(240,236,222,255),-1);cv2.rectangle(card,(24,24),(375,470),(70,78,108,255),-1)
    cv2.circle(card,(200,200),82,(30,34,50,255),-1);cv2.ellipse(card,(200,420),(150,120),0,180,360,(30,34,50,255),-1);cv2.putText(card,'?',(150,260),cv2.FONT_HERSHEY_SIMPLEX,3.0,(240,176,64,255),8)
    blit(fr,card,W*0.3,H*0.5+(1-k)*100,1.25*s,math.sin(t*0.7)*3,k)
    im=label_img(name,int(54*W/1920));blit(fr,im,W*0.3,H*0.88,1.0,0,k)
    for i,pr in enumerate(props):
        kk=ease((u*(len(props)+1)-i-0.5)/0.5)
        if kk<=0:continue
        x=W*0.62;y=H*(0.25+i*0.22)+(1-kk)*40;c=(int(x),int(y))
        if pr=='bourbon':cv2.rectangle(fr,(c[0],c[1]),(c[0]+int(px(120)),c[1]+int(px(160))),(210,150,70),-1);cv2.rectangle(fr,(c[0],c[1]),(c[0]+int(px(120)),c[1]+int(px(40))),(240,240,250),-1)
        elif pr=='cigarette':
            cv2.rectangle(fr,(c[0],c[1]+int(px(60))),(c[0]+int(px(220)),c[1]+int(px(84))),(240,240,240),-1);cv2.rectangle(fr,(c[0],c[1]+int(px(60))),(c[0]+int(px(50)),c[1]+int(px(84))),(230,150,60),-1);cv2.circle(fr,(c[0]+int(px(224)),c[1]+int(px(72))),int(px(10)),(255,100,40),-1)
        elif pr=='river':
            for q in range(3):cv2.polylines(fr,[np.array([[c[0]+j*int(px(36)),c[1]+q*int(px(40))+int(math.sin(j+t*3)*px(10))] for j in range(7)],np.int32)],False,(120,190,240),int(px(8)),cv2.LINE_AA)
        elif pr=='plane':blit(fr,PLANE,c[0]+px(120),c[1]+px(60),0.3*s,0,1.0)
        elif pr=='house':cv2.rectangle(fr,(c[0],c[1]+int(px(60))),(c[0]+int(px(160)),c[1]+int(px(160))),(220,200,160),-1);cv2.fillPoly(fr,[np.array([[c[0]-int(px(20)),c[1]+int(px(60))],[c[0]+int(px(80)),c[1]],[c[0]+int(px(180)),c[1]+int(px(60))]])],(180,70,60))
        elif pr=='cash':blit(fr,BILL,c[0]+px(100),c[1]+px(50),1.6*s,6,1.0)
        elif pr=='book':cv2.rectangle(fr,(c[0],c[1]),(c[0]+int(px(140)),c[1]+int(px(180))),(200,70,70),-1);cv2.rectangle(fr,(c[0]+int(px(14)),c[1]+int(px(20))),(c[0]+int(px(126)),c[1]+int(px(60))),(240,230,200),-1)
    if status and u>0.55:
        a=ease((u-0.55)/0.12);st=np.zeros((160,520,4),np.uint8);cv2.rectangle(st,(4,4),(515,155),(60,60,230,255) if status!='CLAIMED' else (60,190,240,255),8);cv2.putText(st,status,(30,110),cv2.FONT_HERSHEY_DUPLEX,2.4,(60,60,230,255) if status!='CLAIMED' else (60,190,240,255),6,cv2.LINE_AA)
        blit(fr,st,W*0.68,H*0.82,s*(1.3-0.3*a),-8,a)
    if year:
        im=label_img(year,int(70*W/1920));blit(fr,im,W*0.68,H*0.12,1.0,0,k)
    return fr

# ================= batch 4 =================
PLATE=L('plate','<svg xmlns="http://www.w3.org/2000/svg" width="260" height="170"><rect width="260" height="170" rx="10" fill="#b9bcc6" stroke="#6a6e7c" stroke-width="8"/><g fill="#40444f"><rect x="26" y="30" width="208" height="12"/><rect x="26" y="62" width="170" height="12"/><rect x="26" y="94" width="190" height="12"/><rect x="26" y="126" width="120" height="12"/></g></svg>',260,170)
def hunter(t,dur,v=0):
    fr=forest(t,dur,v,'day',False);u=t/dur;cam=cam_v(v,u,cx=1500,cy=540,dx=320,dz=0.1)
    x=lerp(500,1750,ease(min(1,u/0.6)));place_char(fr,SRCH,x,900,1.0,cam,1.15,t,walk=u<0.6,flip=False,speed=5.0)
    if u>0.55:
        k=ease((u-0.55)/0.2);place(fr,glow(260,'#fff2a0','pg'),1950,860,1.0,cam,add=True,alpha=0.7*k,extra=1.2);place(fr,PLATE,1860,860,1.0,cam,extra=0.7*(0.6+0.4*k),alpha=k)
    return fr
def ingram(t,dur,v=0):
    u=t/dur;fr=np.zeros((H,W,3),np.float32);full(fr,SKYD);cam=cam_v(v,u,cx=1500,cy=540,dx=200,dz=0.1)
    bg(fr,TRD3,cam,0.3,1500,250);bg(fr,TRD2,cam,0.55,1500,330);place(fr,WATER,1500-2200,520,1.0,cam)
    place(fr,BANK,1500-2200,770,1.0,cam)
    place(fr,suitcase('#c8402a','blanket'),1000,900,1.0,cam,extra=2.2)
    pm=char_parts(jacket='#2f6aa0',pants='#3a3f4a',skin='#efc29c',hair='#4a2a18',shirt='#fff',tie='#2f6aa0');pf=char_parts(jacket='#8a4a6a',pants='#3a3f4a',skin='#efc29c',hair='#2a1a10',shirt='#f6f0e6',tie='#8a4a6a',dress=True)
    place_char(fr,pm,820,930,1.0,cam,1.15,t,walk=False,flip=False,arm_front=-20,bob=False);place_char(fr,pf,1160,930,1.0,cam,1.1,t,walk=False,flip=True,arm_front=-20,bob=False)
    kx=1560;place_char(fr,KID,kx,980,1.0,cam,0.8,t,walk=False,flip=False,arm_front=lerp(-10,-80,(math.sin(t*5)+1)/2) if u<0.5 else -150,bob=False,lean=lerp(0,22,min(1,u*2)))
    sand=np.zeros((60,260,4),np.uint8);cv2.ellipse(sand,(130,30),(110,24),0,0,360,(186,160,110,255),-1);place(fr,sand,kx+40,950,1.0,cam)
    if u>0.5:
        for i in range(3):
            k=ease((u-0.5-i*0.08)/0.15);place(fr,BUNDLE,kx+120+i*60,930-k*120-i*10,1.0,cam,extra=0.6+k*0.5,alpha=min(1,k*2))
        place(fr,glow(300,'#bfffc0','gg'),kx+200,820,1.0,cam,add=True,alpha=0.6*ease((u-0.5)/0.2),extra=1.3)
    bg(fr,TRD1,cam,1.0,1500,640,extra=1.1)
    return fr
def dig(t,dur,v=0):
    u=t/dur;fr=np.zeros((H,W,3),np.float32);full(fr,SKYD);s=W/1920.0
    rect(fr,0,H*0.42,W,H,(120,90,60));rect(fr,0,H*0.42,W,H*0.46,(80,150,70))
    for i,c in enumerate([(130,98,66),(108,80,54),(92,66,44)]):rect(fr,0,H*(0.46+i*0.18),W,H*(0.46+(i+1)*0.18),c)
    for i in range(60):cv2.circle(fr,(int((i*97)%W),int(H*0.5+(i*53)%(H*0.5))),int(px(4+i%5)),(70,52,36),-1)
    # ruler 3ft
    rx=int(W*0.62);cv2.rectangle(fr,(rx,int(H*0.46)),(rx+int(px(26)),int(H*0.90)),(240,200,80),-1)
    for i in range(4):cv2.line(fr,(rx-8,int(H*0.46+i*H*0.44/3)),(rx+int(px(26))+8,int(H*0.46+i*H*0.44/3)),(40,40,40),3)
    k=ease(min(1,u/0.5));by=H*0.46+H*0.44*k*0.98
    blit(fr,BUNDLE,W*0.40,by,1.0*s*1.6,0,1.0);place_char(fr,AGT,0,0,0,Cam(0,0,1),0,0) if False else None
    cv2.line(fr,(int(W*0.40),int(H*0.42)),(int(W*0.40),int(by-px(70))),(255,255,255),2)
    return fr
def auction(t,dur,v=0):
    u=t/dur;fr=np.zeros((H,W,3),np.float32);full(fr,grad('aubg',[(0,'#4a2a3a'),(1,'#241420')]));s=W/1920.0
    rect(fr,0,H*0.74,W,H,(60,36,40))
    for i in range(15):
        k=ease((u*16-i)/1.5)
        if k<=0:continue
        blit(fr,BILL,W*(0.18+(i%5)*0.16),H*(0.3+(i//5)*0.18)-(1-k)*200,1.6*s,(i%3-1)*6,k)
    gx=W*0.82;ang=-40+60*max(0,math.sin(t*4))
    g=np.zeros((120,260,4),np.uint8);cv2.rectangle(g,(0,10),(120,110),(150,100,60,255),-1);cv2.rectangle(g,(120,50),(260,70),(180,130,80,255),-1)
    blit(fr,g,gx,H*0.55,1.4*s,ang,1.0,(200,60))
    return fr
def files(t,dur,v=0):
    u=t/dur;fr=np.zeros((H,W,3),np.float32);full(fr,grad('flbg',[(0,'#3a4560'),(1,'#1e2438')]));s=W/1920.0
    n=int(66*min(1,u*1.3));r=random.Random(9)
    for i in range(n):
        c=i%22;rw=i//22;x=px(90+c*80);y=px(260+rw*250);col=[(190,70,60),(60,110,190),(70,150,100),(220,170,60)][i%4]
        cv2.rectangle(fr,(int(x),int(y)),(int(x+px(66)),int(y+px(220))),col,-1);cv2.rectangle(fr,(int(x+px(8)),int(y+px(30))),(int(x+px(58)),int(y+px(60))),(240,240,230),-1)
    return fr
def security(t,dur,v=0):
    u=t/dur;fr=np.zeros((H,W,3),np.float32);full(fr,grad('secbg',[(0,'#4a5878'),(1,'#2a3250')]));s=W/1920.0;cam=cam_v(v,u,cx=1500,cy=540,dx=200,dz=0.08)
    rect(fr,0,H*0.78,W,H,(60,64,84))
    cv2.rectangle(fr,(int(W*0.45),int(H*0.28)),(int(W*0.47),int(H*0.82)),(170,176,196),-1);cv2.rectangle(fr,(int(W*0.60),int(H*0.28)),(int(W*0.62),int(H*0.82)),(170,176,196),-1);cv2.rectangle(fr,(int(W*0.45),int(H*0.26)),(int(W*0.62),int(H*0.31)),(170,176,196),-1)
    on=int(t*3)%2;cv2.circle(fr,(int(W*0.535),int(H*0.285)),int(px(14)),(80,230,120) if on else (40,90,50),-1)
    cv2.rectangle(fr,(int(W*0.12),int(H*0.66)),(int(W*0.40),int(H*0.74)),(40,44,58),-1);cv2.rectangle(fr,(int(W*0.12),int(H*0.55)),(int(W*0.40),int(H*0.66)),(110,116,140),-1)
    for i in range(5):
        k=(t*0.35-i*0.22)
        if k<0 or k>1.4:continue
        x=lerp(-200,2300,k/1.4);place_char(fr,PAS[i%len(PAS)],x,990,1.0,Cam(960,540,1.0),1.2,t,walk=True,flip=False,speed=5.0,phase=i)
        bx=px(lerp(-200,2300,k/1.4)-20);cv2.rectangle(fr,(int(px(260)),int(H*0.6)),(int(px(300)),int(H*0.64)),(150,100,60),-1) if False else None
    return fr
def quad(t,dur,v=0,hi=0):
    u=t/dur;fr=np.zeros((H,W,3),np.float32);fr[:]=(14,18,34)
    subs=[forest(t,dur,0,'night',False),forest(t+3,dur,1,'night',True),river(t,dur,2,True),geomap(t,dur,0,cam=[(0,-122.6,45.8,1300)],pins=[('Tena Bar',-122.76,45.69,0)],rings=[(-122.76,45.69,0.1,0)])]
    h2,w2=H//2,W//2;g=int(px(8))
    for i,sf in enumerate(subs):
        sm=cv2.resize(np.clip(sf,0,255).astype(np.uint8),(w2-g,h2-g)).astype(np.float32)
        dim=1.0 if (hi==0 or hi-1==i) else 0.35
        x=(i%2)*w2+g//2;y=(i//2)*h2+g//2;fr[y:y+h2-g,x:x+w2-g]=sm*dim
        cv2.circle(fr,(x+int(px(60)),y+int(px(60))),int(px(42)),(240,176,64),-1);txt8(fr,str(i+1),(x+int(px(42)),y+int(px(80))),cv2.FONT_HERSHEY_DUPLEX,2.0*W/1920.0,(20,24,40),4)
    return fr
