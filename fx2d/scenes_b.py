from scenes2d import *
import numpy as np
def cam_v(v,u,cx=960,cy=540,dx=240,z0=1.0,dz=0.14):
    e=ease(u);k=v%4
    if k==0:return Cam(cx,cy-lerp(0,24,e),lerp(z0,z0+dz,e))
    if k==1:return Cam(lerp(cx-dx,cx+dx,e),cy,z0+dz*0.5)
    if k==2:return Cam(cx,cy,lerp(z0+dz,z0,e))
    return Cam(lerp(cx+dx,cx-dx,e),cy-lerp(0,16,e),z0+dz*0.5)
def bg(fr,img,cam,d,cx,wy,extra=1.0,alpha=1.0,add=False,wx=None):
    w=img.shape[1]
    place(fr,img,(cx*d-w*extra/2) if wx is None else wx,wy,d,cam,extra=extra,alpha=alpha,add=add)
_GC={}
def grad(name,stops,w=64,h=1080,vertical=True):
    if name in _GC:return _GC[name]
    _GC[name]=_grad(name,stops,w,h,vertical);return _GC[name]
def _grad(name,stops,w=64,h=1080,vertical=True):
    s="".join(f'<stop offset="{o}" stop-color="{c}"/>' for o,c in stops)
    return L(name,f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}"><defs><linearGradient id="g" x1="0" y1="0" x2="{0 if vertical else 1}" y2="{1 if vertical else 0}">{s}</linearGradient></defs><rect width="{w}" height="{h}" fill="url(#g)"/></svg>',w,h)
def full(fr,img):
    fr[:]=cv2.resize(img[...,:3],(W,H),interpolation=cv2.INTER_LINEAR).astype(np.float32)
def stars(n,seed,w=3200,h=1200,name='stars'):
    r=random.Random(seed);g="".join(f'<circle cx="{r.uniform(0,w):.0f}" cy="{r.uniform(0,h):.0f}" r="{r.choice([1.4,1.8,2.4,3.2]):.1f}" fill="#fff" opacity="{r.uniform(.4,1):.2f}"/>' for _ in range(n))
    return L(name,f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}">{g}</svg>',w,h)
def clouds(name,col,seed,w=3600,h=420,n=14,op=0.5):
    r=random.Random(seed);g=""
    for _ in range(n):
        cx,cy=r.uniform(0,w),r.uniform(80,h-80);rx=r.uniform(160,380)
        for k in range(4):g+=f'<ellipse cx="{cx+r.uniform(-rx*.6,rx*.6):.0f}" cy="{cy+r.uniform(-24,24):.0f}" rx="{rx*r.uniform(.4,.8):.0f}" ry="{rx*r.uniform(.12,.2):.0f}" fill="{col}"/>'
    return L(name,f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}"><defs><filter id="b"><feGaussianBlur stdDeviation="14"/></filter></defs><g filter="url(#b)" opacity="{op}">{g}</g></svg>',w,h)
def trees(name,col,seed,w=4200,h=700,hmin=260,hmax=560,n=70):
    r=random.Random(seed);g=""
    for _ in range(n):
        x=r.uniform(-40,w);th=r.uniform(hmin,hmax);tw=th*r.uniform(.28,.36);y0=h
        for k in range(4):
            yy=y0-th*0.12-k*th*0.2;ww=tw*(1-k*0.18)
            g+=f'<path d="M{x-ww:.0f} {yy:.0f} L{x:.0f} {yy-th*0.42:.0f} L{x+ww:.0f} {yy:.0f}Z" fill="{col}"/>'
        g+=f'<rect x="{x-6:.0f}" y="{h-th*0.14:.0f}" width="12" height="{th*0.14:.0f}" fill="{col}"/>'
    return L(name,f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}">{g}<rect y="{h-30}" width="{w}" height="30" fill="{col}"/></svg>',w,h)
def seated(fr,P,x,hipy,s,flip=False,arm=0.0,alpha=1.0):
    f=-1 if flip else 1
    def put(k,px,py,ox,oy,ang):
        a=P[k];w=a.shape[1];im=cv2.flip(a,1) if flip else a
        blit(fr,im,px,py,s,ang*f,alpha,((w-ox,oy) if flip else (ox,oy)))
    put('torso',x,hipy-74*s,50,75,0);put('head',x+f*6*s,hipy-148*s+6*s,58,118,0);put('arm',x+f*4*s,hipy-148*s+22*s,20,12,arm)
def rect(fr,x0,y0,x1,y1,col,a=1.0):
    x0,y0,x1,y1=[int(v) for v in (x0,y0,x1,y1)];x0,y0=max(x0,0),max(y0,0);x1,y1=min(x1,W),min(y1,H)
    if x1>x0 and y1>y0:fr[y0:y1,x0:x1]=fr[y0:y1,x0:x1]*(1-a)+np.array(col,np.float32)*a
def S_(v):return W/1920.0
# ---- palettes / chars
PILOT=char_parts(jacket='#1f2b4a',pants='#1a2238',skin='#e4b08a',hair='#3a2a1c',shirt='#fff',tie='#222',hat=True)
FEM=lambda j,h:char_parts(jacket=j,pants=j,skin='#efc29c',hair=h,shirt='#f6f0e6',tie=j,dress=True)
ATT1=FEM('#2f6aa0','#4a2a18');ATT2=FEM('#2f6aa0','#1a1410');ATT3=FEM('#2f6aa0','#c9a050')
AGT=char_parts(jacket='#20242e',pants='#20242e',skin='#e6b48c',hair='#2a2018',shirt='#fff',tie='#9a1d2a')
AGT2=char_parts(jacket='#3a3f4a',pants='#2a2d36',skin='#cf9a72',hair='#12100e',shirt='#e8e8ee',tie='#1d3b6a')
SRCH=char_parts(jacket='#6a6a3a',pants='#3a3a2a',skin='#e6b48c',hair='#3a2a1c',shirt='#c8b878',tie='#6a6a3a',hat=True)
SRCH2=char_parts(jacket='#8a5a2a',pants='#3a3a2a',skin='#c68863',hair='#14100c',shirt='#c8b878',tie='#8a5a2a')
KID=char_parts(jacket='#c8402a',pants='#2f5f8a',skin='#efc29c',hair='#6a3a1a',shirt='#fff',tie='#c8402a')
PAS=[char_parts(**p,tag='p') for p in PAL]
SKYN=grad('skyn',[(0,'#070b22'),(.45,'#141d4a'),(.8,'#2c3470'),(1,'#4a4f8a')])
STARS=stars(160,5);CL1=clouds('cl1','#c9d0f0',1);CL2=clouds('cl2','#8f98c8',2,op=.55);CL3=clouds('cl3','#e8ecff',3,op=.4)
MOON=glow(260,'#dfe6ff','moon')
TR1=trees('tr1','#0b1220',21);TR2=trees('tr2','#121a2e',22,hmin=200,hmax=420);TR3=trees('tr3','#1b2540',23,hmin=140,hmax=300)
TRD1=trees('trd1','#1c3a2c',31);TRD2=trees('trd2','#2b5a40',32,hmin=200,hmax=420);TRD3=trees('trd3','#4a7a58',33,hmin=140,hmax=300)
SKYD=grad('skyd',[(0,'#6fa8d8'),(.6,'#bfe0f0'),(1,'#f2ecd0')])
SKYDUSK=grad('skydusk',[(0,'#27305a'),(.5,'#8a5a86'),(.8,'#f08a6a'),(1,'#ffc98a')])
WARM=glow(500,'#ffcf8a','warm')
# ================= plane in flight (side) =================
def plane_fly(t,dur,v=0,mode='night'):
    u=t/dur;fr=np.zeros((H,W,3),np.float32);full(fr,SKYN if mode=='night' else SKYDUSK)
    cam=cam_v(v,u,cx=1500,cy=540,dx=120,dz=0.10)
    bg(fr,STARS,cam,0.02,1500,-120,alpha=0.9 if mode=='night' else 0.2)
    bg(fr,MOON,cam,0.03,2100,-60,add=True,alpha=0.35,extra=1.2)
    for i,(im,d,y) in enumerate([(CL3,0.25,220),(CL2,0.5,560),(CL1,0.9,700)]):
        sp=[30,70,150][i];place(fr,im,-t*sp-300+1500*d*0+ (0),y,d,cam,alpha=0.8)
        place(fr,im,-t*sp-300+im.shape[1],y,d,cam,alpha=0.8)
    py=500+math.sin(t*1.3)*14
    place(fr,PLANE,1500-480+math.sin(t*0.5+v)*30,py,1.0,cam,extra=1.0)
    for k in range(3):place(fr,CL1,-t*320-300+k*2100,820+k*40,1.4,cam,alpha=0.5)
    return fr
# ================= cabin =================
SEATSIDE=L('seatside','<svg xmlns="http://www.w3.org/2000/svg" width="210" height="300"><rect x="30" y="0" width="150" height="190" rx="40" fill="#2f6aa0"/><rect x="30" y="0" width="60" height="190" rx="30" fill="#000" opacity=".18"/><rect x="0" y="170" width="190" height="42" rx="18" fill="#3b7fb8"/><rect x="86" y="206" width="16" height="94" fill="#14161f"/></svg>',210,300)
CABINBG=L('cabinbg','<svg xmlns="http://www.w3.org/2000/svg" width="4200" height="1080"><defs><linearGradient id="w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#cfcfd8"/><stop offset=".7" stop-color="#a9a9bd"/><stop offset="1" stop-color="#7c7c95"/></linearGradient><linearGradient id="s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0c1230"/><stop offset="1" stop-color="#4a4f8a"/></linearGradient></defs><rect width="4200" height="1080" fill="url(#w)"/><rect width="4200" height="130" fill="#e8e8ef"/><rect y="124" width="4200" height="14" fill="#8a8aa4"/>'+"".join(f'<rect x="{80+i*300}" y="300" width="140" height="200" rx="70" fill="#fff"/><rect x="{92+i*300}" y="312" width="116" height="176" rx="58" fill="url(#s)"/>' for i in range(14))+'<rect y="820" width="4200" height="260" fill="#3a4160"/><rect y="816" width="4200" height="10" fill="#5a6288"/></svg>',4200,1080)
def cabin(t,dur,v=0,focus='cooper'):
    u=t/dur;fr=np.zeros((H,W,3),np.float32);cam=cam_v(v,u,cx=1500,cy=540,dx=420,dz=0.10)
    place(fr,CABINBG,1500*0.8-2100,0,0.8,cam)
    place(fr,WARM,300+t*20,-60,0.8,cam,add=True,alpha=0.18,extra=1.6)
    seats=[(300+i*360) for i in range(11)]
    order=[0,2,1,3,4,5,6,2,1,3,0]
    for i,sx in enumerate(seats):
        if i==9 and focus in('cooper','note'):P=COOP;fl=False
        else:P=PAS[order[i]]
        if i in (3,6) :continue
        SCc=W/1920.0*cam.z;x=W/2+(sx+60-cam.x*0.95)*SCc;y=H/2+(760-cam.y*(0.95*0.35+0.65))*SCc
        seated(fr,P,x,y-70*SCc,1.0*SCc,False)
        place(fr,SEATSIDE,sx,520,0.95,cam,extra=1.0)
    # attendant walks the aisle
    ax=lerp(150,2900,min(1,u*1.05)) if focus!='note' else lerp(500,3050,ease(min(1,u*1.2)))
    place_char(fr,ATT1,ax,990,1.0,cam,1.2,t,walk=u<0.95,speed=5.5,flip=False)
    if focus=='cooper':
        draw_blur=0
    place(fr,WARM,3250,260,0.95,cam,add=True,alpha=0.12,extra=1.2)
    return fr
# ================= cockpit =================
def cockpit(t,dur,v=0):
    u=t/dur;fr=np.zeros((H,W,3),np.float32);full(fr,SKYN)
    sh=(math.sin(t*9)*1.5,math.sin(t*7)*1.5)
    # windshield clouds
    for i,(im,sp,y,a) in enumerate([(CL3,60,150,.7),(CL2,140,330,.7),(CL1,300,520,.6)]):
        for k in range(2):
            x=(-t*sp+k*im.shape[1])%(im.shape[1]*2)-im.shape[1]
            blit(fr,im[...,:],x+sh[0],y+sh[1],1.0,0,a,(0,0))
    blit(fr,STARS,0,-80,0.8,0,0.8,(0,0))
    z=1.0+0.08*ease(u)
    cp=np.zeros((H,W,3),np.float32)
    fr2=fr
    # cockpit frame
    pts=np.array([[0,0],[W,0],[W,H],[0,H]],np.int32)
    ov=np.zeros((H,W,4),np.uint8);ov[...,:3]=(14,16,26);ov[...,3]=255
    cv2.fillPoly(ov,[np.array([[int(W*.06),int(H*.07)],[int(W*.94),int(H*.07)],[int(W*.88),int(H*.62)],[int(W*.12),int(H*.62)]])],(0,0,0,0))
    cv2.line(ov,(W//2,int(H*.07)),(W//2,int(H*.62)),(14,16,26,255),int(14*W/1920))
    a=ov[...,3:4].astype(np.float32)/255;fr2[:]=fr2*(1-a)+ov[...,:3]*a
    # panel
    rect(fr2,0,H*.62,W,H,(24,28,44));rect(fr2,0,H*.62,W,H*.635,(70,76,110))
    for i in range(14):
        x=W*(0.1+i*0.058);on=(int(t*2+i*1.7)%3)
        c=[(255,190,70),(90,230,130),(230,80,70)][i%3]
        cv2.circle(fr2,(int(x),int(H*0.7+(i%3)*H*0.05)),int(7*W/1920),c if on else (60,60,70),-1)
    for cx in (0.3,0.7):
        cv2.circle(fr2,(int(W*cx),int(H*0.82)),int(70*W/1920),(34,40,62),-1);cv2.circle(fr2,(int(W*cx),int(H*0.82)),int(70*W/1920),(120,130,170),3)
        ang=t*0.6+cx*5;cv2.line(fr2,(int(W*cx),int(H*0.82)),(int(W*cx+55*W/1920*math.cos(ang)),int(H*0.82+55*W/1920*math.sin(ang))),(255,200,90),3)
    # pilots from behind
    for px,pc,sc in ((0.27,(30,40,70),1.0),(0.73,(34,44,76),1.0)):
        x=W*px;s=W/1920
        cv2.ellipse(fr2,(int(x),int(H*0.56)),(int(150*s),int(240*s)),0,180,360,pc,-1)   # shoulders
        cv2.rectangle(fr2,(int(x-150*s),int(H*0.56)),(int(x+150*s),int(H*1.0)),pc,-1)
        cv2.circle(fr2,(int(x),int(H*0.47)),int(78*s),(224,176,138),-1)
        cv2.ellipse(fr2,(int(x),int(H*0.43)),(int(92*s),int(52*s)),0,180,360,(20,26,48),-1)
        cv2.rectangle(fr2,(int(x-92*s),int(H*0.43)),(int(x+92*s),int(H*0.445)),(20,26,48),-1)
    a=0.2+0.1*math.sin(t*2);rect(fr2,0,0,W,H,(255,140,60),0.0)
    # push-in (zoom whole)
    M=cv2.getRotationMatrix2D((W/2,H/2),0,z);fr2[:]=cv2.warpAffine(fr2,M,(W,H),borderMode=cv2.BORDER_REPLICATE)
    return fr2
# ================= ground night (Seattle) =================
STAIRS=L('stairs','<svg xmlns="http://www.w3.org/2000/svg" width="320" height="300"><path d="M0 300 L300 0 L320 0 L320 300Z" fill="#8a90a8"/><path d="M0 300 L300 0" stroke="#d0d4e4" stroke-width="10"/></svg>',320,300)
RUNWAY=L('runway','<svg xmlns="http://www.w3.org/2000/svg" width="4400" height="460"><defs><linearGradient id="a" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a2f4a"/><stop offset="1" stop-color="#10131f"/></linearGradient></defs><rect width="4400" height="460" fill="url(#a)"/>'+"".join(f'<circle cx="{i*180+30}" cy="16" r="7" fill="#ffd27a"/><circle cx="{i*180+30}" cy="16" r="24" fill="#ffd27a" opacity=".25"/><rect x="{i*180+40}" y="250" width="110" height="9" fill="#e8e8ee" opacity=".5"/>' for i in range(25))+'</svg>',4400,460)
CITY=L('city','<svg xmlns="http://www.w3.org/2000/svg" width="3600" height="330"><g>'+"".join(f'<rect x="{x}" y="{330-h}" width="{w}" height="{h}" fill="#141a34"/>'+"".join(f'<rect x="{x+8+j*14}" y="{330-h+10+k*22}" width="6" height="9" fill="#ffd27a" opacity=".{random.Random(x+j*7+k).randint(3,9)}"/>' for j in range(max(1,int(w//14)-1)) for k in range(int(h//22)-1)) for x,w,h in [(i*118+int(random.Random(i).uniform(0,30)),random.Random(i+1).randint(70,110),random.Random(i+2).randint(90,300)) for i in range(30)])+'</g></svg>',3600,330)
def ground(t,dur,v=0,what='deplane'):
    u=t/dur;fr=np.zeros((H,W,3),np.float32);full(fr,SKYN);cam=cam_v(v,u,cx=1500,cy=540,dx=300,dz=0.10)
    bg(fr,STARS,cam,0.02,1500,-100,alpha=0.7)
    place(fr,CITY,1500*0.3-1800,360,0.3,cam)
    place(fr,RUNWAY,1500-2200,610,1.0,cam)
    place(fr,PLANE,700,380,1.0,cam,extra=1.35)
    place(fr,STAIRS,1230,560,1.0,cam,extra=0.9)
    place(fr,CAR1,2800,800,1.4,cam,extra=0.85)
    for i,(bx,gy) in enumerate([(2100,980),(2300,1010),(2450,960)]):pass
    if what=='deplane':
        for i in range(9):
            k=(t*0.55-i*0.35)
            if k<0:continue
            wx=1330+k*170;gy=min(900+k*30,1010) 
            place_char(fr,PAS[i%len(PAS)],wx,gy+ (i%3)*14,1.2,cam,1.0,t,walk=True,flip=False,speed=5.4+i*0.1,phase=i)
    else:
        for i,(P,off) in enumerate([(AGT,0),(AGT2,180),(AGT,360)]):
            x=lerp(2900+off,1500+off*0.1,ease(min(1,u*1.2)));place_char(fr,P,x,960+(i%2)*40,1.2,cam,1.05,t,walk=u<0.8,flip=True,speed=5.2)
            place(fr,suitcase('#d9b85a','bag%d'%i),x-40,780+(i%2)*40,1.2,cam,extra=1.2)
    for bx in (500,1500,2600):place(fr,glow(300,'#ffe7b0','fl'),bx,60,0.9,cam,add=True,alpha=0.35)
    return fr
# ================= map =================
LAND=L('land','<svg xmlns="http://www.w3.org/2000/svg" width="1920" height="1080"><defs><linearGradient id="o" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#173a63"/><stop offset="1" stop-color="#0f2644"/></linearGradient><linearGradient id="l" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#d8c9a0"/><stop offset="1" stop-color="#b79d70"/></linearGradient></defs><rect width="1920" height="1080" fill="url(#o)"/><path d="M560 -10 C600 120 540 200 580 300 C560 420 520 520 560 640 C600 780 640 900 700 1090 L1940 1090 L1940 -10Z" fill="url(#l)"/><path d="M560 -10 C600 120 540 200 580 300 C560 420 520 520 560 640 C600 780 640 900 700 1090" fill="none" stroke="#ffffff" stroke-width="6" opacity=".5"/><path d="M820 150 C860 260 840 340 880 460" stroke="#6aa0d0" stroke-width="10" fill="none" opacity=".8"/><path d="M700 260 Q760 300 740 380" stroke="#6aa0d0" stroke-width="12" fill="none" opacity=".7"/><g stroke="#8a7a58" stroke-width="2" opacity=".35">'+"".join(f'<path d="M{x} 0 V1080"/>' for x in range(600,1920,120))+"".join(f'<path d="M0 {y} H1920"/>' for y in range(0,1080,120))+'</g></svg>',1920,1080)
def mapscene(t,dur,v=0,pts=(),route=None,ring=None,plane_on=True):
    u=t/dur;fr=np.zeros((H,W,3),np.float32);full(fr,LAND)
    z=lerp(1.0,1.12,ease(u)) if v%2==0 else lerp(1.12,1.0,ease(u));M=cv2.getRotationMatrix2D((W/2,H/2),0,z);fr[:]=cv2.warpAffine(fr,M,(W,H),borderMode=cv2.BORDER_REPLICATE)
    s=W/1920.0
    def P(p):
        x,y=p[0]*s,p[1]*s;return (int((x-W/2)*z+W/2),int((y-H/2)*z+H/2))
    if route:
        pr=min(1,u*1.3);tot=sum(math.dist(a,b) for a,b in zip(route,route[1:]));cur=pr*tot;acc=0
        for a,b in zip(route,route[1:]):
            L_=math.dist(a,b);n=int(L_/22)
            for i in range(n):
                f=i/max(1,n);pa=(a[0]+(b[0]-a[0])*f,a[1]+(b[1]-a[1])*f)
                if acc+L_*f<=cur:cv2.circle(fr,P(pa),int(6*s*z),(255,210,90),-1)
            if cur>acc and cur<acc+L_ and plane_on:
                f=(cur-acc)/L_;pa=(a[0]+(b[0]-a[0])*f,a[1]+(b[1]-a[1])*f);ang=math.degrees(math.atan2(b[1]-a[1],b[0]-a[0]))
                im=cv2.resize(PLANE,(int(150*s*z),int(50*s*z)),interpolation=cv2.INTER_AREA);blit(fr,cv2.flip(im,1),P(pa)[0],P(pa)[1],1.0,-ang+180 if False else -ang,1.0)
            acc+=L_
    if ring:
        c,rmax=ring
        for k in range(3):
            ph=(t*0.6+k/3)%1;r=int(rmax*s*z*ph);ov=fr.copy();cv2.circle(ov,P(c),max(r,1),(255,90,70),int(5*s));fr[:]=fr*(1-0.8*(1-ph))+ov*0.8*(1-ph)
        cv2.circle(fr,P(c),int(10*s),(255,90,70),-1)
    for i,(name,p) in enumerate(pts):
        a=ease((t-0.3-i*0.35)/0.4)
        if a<=0:continue
        cx,cy=P(p);cv2.circle(fr,(cx,cy),int(13*s*z),(255,255,255),-1);cv2.circle(fr,(cx,cy),int(8*s*z),(220,50,60),-1)
        im=label_img(name,int(34*W/1920));blit(fr,im,cx+int(26*s),cy-int(10*s),1.0,0,a,(0,im.shape[0]//2))
    return fr
# ================= fbi office =================
BOARD=L('board','<svg xmlns="http://www.w3.org/2000/svg" width="1300" height="680"><defs><linearGradient id="c" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#b8895a"/><stop offset="1" stop-color="#8f6840"/></linearGradient></defs><rect width="1300" height="680" rx="14" fill="#5a3b22"/><rect x="18" y="18" width="1264" height="644" rx="8" fill="url(#c)"/><rect x="60" y="60" width="420" height="300" fill="#f1ead8"/><path d="M80 300 Q200 120 300 260 T460 200" stroke="#3a6aa0" stroke-width="6" fill="none"/><circle cx="300" cy="210" r="40" fill="none" stroke="#c0392b" stroke-width="5"/><rect x="540" y="70" width="190" height="240" fill="#f4f4f0"/><rect x="560" y="90" width="150" height="130" fill="#6a7088"/><circle cx="635" cy="140" r="30" fill="#2a2d3a"/><rect x="780" y="80" width="210" height="150" fill="#fff8e0"/><rect x="800" y="100" width="170" height="10" fill="#555"/><rect x="800" y="126" width="140" height="10" fill="#555"/><rect x="800" y="152" width="160" height="10" fill="#555"/><rect x="1040" y="60" width="200" height="260" fill="#f4f4f0"/><rect x="1060" y="80" width="160" height="150" fill="#8a7a90"/><rect x="100" y="420" width="260" height="190" fill="#f4f4f0"/><rect x="420" y="400" width="300" height="220" fill="#fff8e0"/><rect x="790" y="420" width="220" height="190" fill="#f4f4f0"/><rect x="1060" y="400" width="180" height="210" fill="#f4f4f0"/><g stroke="#c0392b" stroke-width="3" fill="none"><path d="M300 210 L635 140 L880 160 L1140 190"/><path d="M635 140 L230 515 L570 510"/><path d="M880 160 L900 515 L1150 500"/></g><g fill="#c0392b"><circle cx="300" cy="210" r="9"/><circle cx="635" cy="140" r="9"/><circle cx="880" cy="160" r="9"/><circle cx="1140" cy="190" r="9"/><circle cx="230" cy="515" r="9"/><circle cx="570" cy="510" r="9"/></g></svg>',1300,680)
OFFBG=L('offbg','<svg xmlns="http://www.w3.org/2000/svg" width="3600" height="1080"><defs><linearGradient id="w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5c6a86"/><stop offset="1" stop-color="#394460"/></linearGradient></defs><rect width="3600" height="1080" fill="url(#w)"/><rect y="860" width="3600" height="220" fill="#262c40"/><rect x="2400" y="200" width="500" height="520" fill="#0c1230"/><rect x="2410" y="210" width="480" height="500" fill="#2a3a78"/><g fill="#ffe7a8" opacity=".8">'+"".join(f'<circle cx="{2430+(i*97)%450}" cy="{230+(i*61)%440}" r="3"/>' for i in range(30))+'</g></svg>',3600,1080)
DESKB=L('deskb','<svg xmlns="http://www.w3.org/2000/svg" width="900" height="220"><rect y="30" width="900" height="190" rx="10" fill="#7b5532"/><rect x="-10" y="0" width="920" height="36" rx="8" fill="#b88a5a"/><rect x="620" y="-30" width="14" height="40" fill="#222"/><path d="M590 -30 L720 -30 L690 -70 L620 -70Z" fill="#e8c84a"/></svg>',900,220)
def office(t,dur,v=0):
    u=t/dur;fr=np.zeros((H,W,3),np.float32);cam=cam_v(v,u,cx=1500,cy=540,dx=300,dz=0.12)
    place(fr,OFFBG,1500*0.7-1800,0,0.7,cam)
    place(fr,BOARD,900,150,0.95,cam,extra=1.0)
    place(fr,WARM,1500,200,0.9,cam,add=True,alpha=0.14,extra=2.0)
    place_char(fr,AGT,760,990,1.0,cam,1.25,t,walk=False,flip=False,arm_front=lerp(-20,-100,ease(min(1,(t%4)/1.5))),bob=False)
    place_char(fr,AGT2,1010,1000,1.0,cam,1.2,t,walk=False,flip=False,arm_front=8,bob=False)
    place(fr,DESKB,1700,820,1.05,cam)
    place_char(fr,AGT2,2050,900,1.05,cam,1.2,t,walk=False,flip=True,arm_front=lerp(0,-30,(math.sin(t*3)+1)/2),bob=False)
    return fr
# ================= forest =================
def forest(t,dur,v=0,mode='night',who=True,heli=False):
    u=t/dur;fr=np.zeros((H,W,3),np.float32);full(fr,SKYN if mode=='night' else SKYD);cam=cam_v(v,u,cx=1500,cy=540,dx=320,dz=0.1)
    if mode=='night':bg(fr,STARS,cam,0.02,1500,-80,alpha=0.8)
    T1,T2,T3=(TR1,TR2,TR3) if mode=='night' else (TRD1,TRD2,TRD3)
    bg(fr,T3,cam,0.35,1500,330);bg(fr,T2,cam,0.6,1500,420)
    place(fr,CL2 if mode=='night' else CL3,-t*30,400,0.3,cam,alpha=.4)
    if who:
        for i in range(5):
            wx=lerp(300,2400,ease(u))+i*190;col=SRCH if i%2==0 else SRCH2
            place_char(fr,col,wx,860+(i%2)*40,1.0,cam,1.0,t,walk=True,flip=False,speed=5.0,phase=i*0.8)
            if mode=='night':
                bm=np.zeros((120,520,4),np.uint8);cv2.fillPoly(bm,[np.array([[0,58],[520,0],[520,120]])],(255,240,170,90));bm=cv2.GaussianBlur(bm,(0,0),10)
                place(fr,bm,wx+30,800+(i%2)*40,1.0,cam,add=True,alpha=0.7)
    if heli:
        hx=lerp(2600,300,u);hy=160+math.sin(t*2)*10
        hs=np.zeros((120,300,4),np.uint8);cv2.ellipse(hs,(140,70),(80,34),0,0,360,(14,16,26,255),-1);cv2.rectangle(hs,(200,60),(290,70),(14,16,26,255),-1);cv2.line(hs,(60,30),(230,30),(14,16,26,255),5)
        place(fr,hs,hx,hy,0.5,cam)
        bm=np.zeros((560,420,4),np.uint8);cv2.fillPoly(bm,[np.array([[200,0],[420,560],[0,560]])],(255,245,190,110));bm=cv2.GaussianBlur(bm,(0,0),12)
        place(fr,bm,hx-70,hy+60,0.7,cam,add=True,alpha=0.8)
    bg(fr,T1,cam,1.0,1500,520,extra=1.1)
    fog=np.zeros((300,2000,4),np.uint8);fog[...,:3]=(190,200,230);fog[...,3]=60;fog=cv2.GaussianBlur(fog,(0,0),40)
    place(fr,fog,1500-1000+math.sin(t*0.4)*80,700,1.0,cam,alpha=0.6)
    return fr
# ================= river / money found =================
WATER=L('water','<svg xmlns="http://www.w3.org/2000/svg" width="4400" height="420"><defs><linearGradient id="w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3a6a8a"/><stop offset="1" stop-color="#1d3a58"/></linearGradient></defs><rect width="4400" height="420" fill="url(#w)"/>'+"".join(f'<path d="M{i*130} {40+(i*53)%340} q30 -12 60 0 t60 0" stroke="#bfe6ff" stroke-width="4" fill="none" opacity=".45"/>' for i in range(34))+'</svg>',4400,420)
BANK=L('bank','<svg xmlns="http://www.w3.org/2000/svg" width="4400" height="360"><defs><linearGradient id="b" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8a7050"/><stop offset="1" stop-color="#4a3a2a"/></linearGradient></defs><path d="M0 60 Q600 0 1300 50 T2800 40 T4400 70 L4400 360 L0 360Z" fill="url(#b)"/></svg>',4400,360)
BUNDLE=L('bundle','<svg xmlns="http://www.w3.org/2000/svg" width="200" height="120"><rect x="6" y="20" width="188" height="92" rx="8" fill="#5f8a5a"/><rect x="6" y="20" width="188" height="92" rx="8" fill="none" stroke="#2f5a38" stroke-width="5"/><rect x="86" y="14" width="26" height="104" fill="#b8a070"/><circle cx="100" cy="66" r="22" fill="#2f5a38" opacity=".5"/></svg>',200,120)
def river(t,dur,v=0,found=True):
    u=t/dur;fr=np.zeros((H,W,3),np.float32);full(fr,SKYD);cam=cam_v(v,u,cx=1500,cy=540,dx=260,dz=0.1)
    bg(fr,TRD3,cam,0.3,1500,250);bg(fr,TRD2,cam,0.55,1500,330)
    wx=1500-2200;place(fr,WATER,wx,520,1.0,cam)
    for i in range(10):
        sh=np.zeros((40,300,4),np.uint8);cv2.ellipse(sh,(150,20),(120+((i*37+int(t*40))%60),6),0,0,360,(255,255,255,120),-1)
        place(fr,sh,300+i*420+(t*40)%200,600+(i%4)*60,1.0,cam,alpha=0.5)
    place(fr,BANK,1500-2200,770,1.0,cam)
    kx=1500
    place_char(fr,KID,kx,960,1.0,cam,0.75,t,walk=False,flip=False,arm_front=lerp(-10,-70,(math.sin(t*5)+1)/2) if u<0.5 else -150,bob=False,lean=lerp(0,18,min(1,u*2)))
    if found and u>0.5:
        k=ease((u-0.5)/0.2);place(fr,BUNDLE,kx+80,900-k*70,1.0,cam,extra=0.8+k*0.4)
        place(fr,glow(200,'#bfffc0','gg'),kx+90-60,860-k*70-40,1.0,cam,add=True,alpha=0.6*k,extra=1.2)
    bg(fr,TRD1,cam,1.0,1500,640,extra=1.1,alpha=1.0)
    return fr
# ================= jump =================
FALLER=L('faller','<svg xmlns="http://www.w3.org/2000/svg" width="140" height="200"><g fill="#171c2a"><circle cx="70" cy="30" r="22"/><path d="M40 56 Q70 44 100 56 L104 118 L36 118Z"/><path d="M40 60 L8 108 L22 116 L50 80Z"/><path d="M100 60 L134 96 L122 108 L92 82Z"/><path d="M44 116 L36 190 L56 192 L70 124Z"/><path d="M96 116 L106 186 L86 190 L72 124Z"/></g><rect x="52" y="58" width="12" height="40" fill="#8a2a34"/></svg>',140,200)
def jump(t,dur,v=0):
    u=t/dur;fr=np.zeros((H,W,3),np.float32);full(fr,SKYN);s=W/1920.0
    if u<0.30:
        k=u/0.30;cam=Cam(1500+k*60,540,1.0+0.12*k)
        place(fr,STARS,-400,-80,0.02,cam,alpha=0.9)
        place(fr,CL2,-t*60-200,640,0.6,cam,alpha=0.8);place(fr,CL1,-t*140-200,760,0.9,cam,alpha=0.7)
        place(fr,PLANE,1500-480,300,1.0,cam,extra=1.1)
        # ramp light at tail
        place(fr,glow(120,'#ffd27a','rl'),1500+470,420,1.0,cam,add=True,alpha=0.5+0.4*math.sin(t*10))
        if k>0.6:
            kk=(k-0.6)/0.4;px=W/2+(1500+520-cam.x)*cam.z*s;py=H/2+(430-cam.y)*cam.z*s+kk*kk*600*s
            blit(fr,FALLER,px,py,0.5*s*cam.z,kk*90,1.0)
    else:
        k=(u-0.30)/0.70;ft=t-dur*0.30
        # falling through clouds: layers move upward
        for i,(im,sp,a) in enumerate([(CL3,520,.5),(CL2,820,.55),(CL1,1250,.55)]):
            for j in range(4):
                y=H-((ft*sp+j*620+i*200)%2480)*s+400*s;blit(fr,im,(j*900+i*300)%W-500,y,1.0*s*1.4,0,a,(0,0))
        for j in range(40):
            x=(j*97)%W;y=((j*313)-ft*2400)%(H+200)-100;cv2.line(fr,(int(x),int(y)),(int(x-2),int(y+60*s)),(190,200,240),1)
        blit(fr,FALLER,W/2+math.sin(ft*2)*60*s,H*0.42,1.0*s*(1.0-0.3*k),ft*55+30,1.0)
        if k>0.55:
            kk=ease((k-0.55)/0.45);tr=cv2.resize(TR1[...,:3],(W,int(H*0.6)));a=kk
            y0=int(H*(1-0.55*kk));fr[y0:H]=fr[y0:H]*(1-a)+tr[:H-y0]*a if y0<H else fr[y0:H]
        fr*=1.0-0.75*ease(max(0,(k-0.75)/0.25))
    return fr
# ================= evidence close-ups =================
def evidence(t,dur,v=0,kind='tie'):
    u=t/dur;fr=np.zeros((H,W,3),np.float32);s=W/1920.0
    full(fr,grad('evbg',[(0,'#3a4160'),(1,'#1d2238')]))
    rect(fr,0,H*.7,W,H,(86,60,40));rect(fr,0,H*.7,W,H*.715,(150,110,70))
    cx=W/2+(u-0.5)*-120*s;z=1.0+0.12*u
    blit(fr,WARM,W/2,H*0.35,1.0,0,0.35,None)
    if kind=='tie':
        tie=np.zeros((620,200,4),np.uint8);cv2.fillPoly(tie,[np.array([[60,0],[140,0],[150,70],[110,100],[190,560],[100,620],[10,560],[90,100],[50,70]])],(18,18,24,255));cv2.rectangle(tie,(40,30),(160,150),(40,40,52,255),-1);cv2.rectangle(tie,(70,150),(130,230),(60,60,72,255),-1)
        blit(fr,tie,cx,H*0.5,1.5*s*z,-18,1.0)
        for i in range(26):
            a=t*0.8+i;px=cx+math.cos(a*1.3+i)*230*s;py=H*0.45+math.sin(a*0.9+i*2)*180*s
            cv2.circle(fr,(int(px),int(py)),int((3+i%4)*s),[(255,215,90),(190,230,255),(255,150,120),(160,255,190)][i%4],-1)
        r=int(150*s);mx,my=int(cx+math.sin(t*0.7)*90*s),int(H*0.5+math.cos(t*0.6)*60*s)
        cv2.circle(fr,(mx,my),r,(230,230,240),int(12*s));cv2.line(fr,(mx+int(r*.7),my+int(r*.7)),(mx+int(r*1.7),my+int(r*1.7)),(230,230,240),int(18*s))
    elif kind=='bills':
        for i in range(14):
            bx=W*0.18+(i%5)*W*0.16+math.sin(i)*20;by=H*(0.32+0.14*(i//5))+math.cos(i*2)*14;k=ease((t*1.2-i*0.12))
            if k>0:blit(fr,BILL,bx,by-(1-k)*220*s,2.1*s,math.sin(i)*14,k)
    elif kind=='paper':
        pg=np.zeros((560,420,4),np.uint8);pg[...,:3]=(244,240,226);pg[...,3]=255
        for i in range(14):cv2.rectangle(pg,(30,70+i*30),(390-(i%3)*40,84+i*30),(70,70,80,255),-1)
        cv2.rectangle(pg,(30,24),(390,56),(20,20,28,255),-1)
        blit(fr,pg,cx,H*0.5,1.35*s*z,math.sin(t)*3-4,1.0)
    elif kind=='sketch':
        pg=np.zeros((620,470,4),np.uint8);pg[...,:3]=(244,240,226);pg[...,3]=255;cv2.ellipse(pg,(235,300),(130,170),0,0,360,(60,60,70,255),5);cv2.rectangle(pg,(110,250),(360,300),(20,20,26,255),-1);cv2.ellipse(pg,(235,170),(140,70),0,180,360,(40,40,50,255),-1);cv2.line(pg,(235,320),(250,370),(60,60,70,255),4);cv2.ellipse(pg,(240,420),(50,16),0,0,180,(60,60,70,255),4)
        blit(fr,pg,cx,H*0.5,1.35*s*z,math.sin(t*0.8)*3,1.0)
    return fr
# ================= suspects cards =================
def suspects(t,dur,v=0,names=()):
    u=t/dur;fr=np.zeros((H,W,3),np.float32);full(fr,grad('susbg',[(0,'#262c48'),(1,'#141829')]));s=W/1920.0
    for i in range(12):cv2.line(fr,(0,int(H*i/12)),(W,int(H*i/12)),(255,255,255),1) if False else None
    n=max(1,len(names));gap=W/(n+1)
    for i,nm in enumerate(names):
        k=ease((t-0.3-i*0.5)/0.6)
        if k<=0:continue
        cx=gap*(i+1);cy=H*0.46+(1-k)*140*s;sc=s*(1.0+0.04*math.sin(t+i))
        card=np.zeros((620,400,4),np.uint8);cv2.rectangle(card,(0,0),(399,619),(240,236,222,255),-1);cv2.rectangle(card,(24,24),(375,470),(70,78,108,255),-1)
        cv2.circle(card,(200,200),82,(30,34,50,255),-1);cv2.ellipse(card,(200,420),(150,120),0,180,360,(30,34,50,255),-1)
        cv2.putText(card,'?',(150,260),cv2.FONT_HERSHEY_SIMPLEX,3.0,(240,176,64,255),8)
        blit(fr,card,cx,cy,sc,math.sin(i*2+t*0.6)*3,k)
        im=label_img(nm,int(38*W/1920));blit(fr,im,cx,cy+330*s,1.0,0,k)
    return fr
# ================= abstract timeline card (date) =================
def card(t,dur,v=0,pal=('#1a2144','#3b2a5c')):
    u=t/dur;fr=np.zeros((H,W,3),np.float32);full(fr,grad('card'+pal[0][1:]+pal[1][1:],[(0,pal[0]),(1,pal[1])]));s=W/1920.0
    r=random.Random(5)
    for i in range(18):
        x=(r.uniform(0,W)+t*(10+i*3)*(1 if i%2 else -1))%W;y=r.uniform(0,H);rad=int(r.uniform(20,90)*s)
        o=fr.copy();cv2.circle(o,(int(x),int(y)),rad,(255,220,150),-1);fr[:]=fr*0.9+o*0.1
    return fr
# ================= CTA overlay =================
def cta(fr,t,t0,t1):
    if t<t0 or t>t1:return
    s=W/1920.0;k=ease((t-t0)/0.5)*ease((t1-t)/0.5)
    if k<=0:return
    bounce=1+0.08*math.sin((t-t0)*6)
    th=np.zeros((160,160,4),np.uint8);cv2.rectangle(th,(10,70),(46,150),(255,255,255,255),-1);cv2.fillPoly(th,[np.array([[56,76],[88,20],[104,16],[100,60],[148,60],[140,140],[56,146]])],(255,255,255,255))
    btn=np.zeros((130,330,4),np.uint8);cv2.rectangle(btn,(0,0),(329,129),(220,30,40,255),-1);cv2.fillPoly(btn,[np.array([[40,35],[40,95],[90,65]])],(255,255,255,255));cv2.circle(btn,(240,65),30,(255,255,255,255),-1);cv2.circle(btn,(240,80),14,(220,30,40,255),-1)
    bg_=np.zeros((190,540,4),np.uint8);cv2.rectangle(bg_,(0,0),(539,189),(10,12,20,190),-1)
    ox=W-int(620*s)+int((1-k)*500*s);oy=H-int(260*s)
    blit(fr,bg_,ox,oy,s,0,k,(0,0));blit(fr,th,ox+int(110*s),oy+int(95*s),s*bounce,0,k);blit(fr,btn,ox+int(350*s),oy+int(95*s),s*0.9,math.sin((t-t0)*9)*2,k)
