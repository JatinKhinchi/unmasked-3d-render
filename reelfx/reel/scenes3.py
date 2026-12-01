from scenes2 import *
LOGO=None
def logo_img():
    global LOGO
    if LOGO is None:
        p=os.path.join(RH_,'unmasked_logo.png')
        if not os.path.exists(p):p=os.path.join(RH_,'..','..','assets','unmasked_logo.png')
        im=cv2.cvtColor(cv2.imread(p,cv2.IMREAD_UNCHANGED),cv2.COLOR_BGRA2RGBA);LOGO=cv2.resize(im,(900,900),interpolation=cv2.INTER_AREA)
    return LOGO
# ---------- Reno: flashing lights, agents run ----------
def reno(t,d,P=None):
    fr=np.zeros((H,W,3),np.float32);u=U(t,d);cam=Cam(lerp(-250,250,u),0,1.1)
    night_sky(fr,t,cam,speed=10)
    put(fr,L('rap4','<svg xmlns="http://www.w3.org/2000/svg" width="3000" height="900"><rect width="3000" height="900" fill="#171b2c"/><rect y="40" width="3000" height="8" fill="#f4c04a" opacity=".7"/></svg>',3000,900),0,700,1.0,cam)
    # plane with tail stairs open
    put(fr,PLANE,-60,430,1.0,cam,1.15)
    put(fr,L('rstair','<svg xmlns="http://www.w3.org/2000/svg" width="140" height="220"><path d="M20 10 L120 10 L60 200 L10 200Z" fill="#9aa0b8"/><path d="M30 40 L100 40 M26 80 L92 80 M22 120 L84 120 M18 160 L76 160" stroke="#555a70" stroke-width="6"/></svg>',140,220),-560,570,1.0,cam,1.25,12)
    flash=(int(t*8)%2)
    for i,(x,c) in enumerate(((-300,'#ff2a2a'),(300,'#2a5aff'),(0,'#ff2a2a' if flash else '#2a5aff'))):
        a=0.9 if (int(t*8)+i)%2 else 0.25;put(fr,glow(380,c,'rfl'+c[1:]),x+(i-1)*200,640,1.0,cam,1.4,0,a,add=True)
    ag=[AGT,AGT2,AGT]
    for i in range(3):
        x=lerp(1000+i*140,-420+i*80,ease(min(1,u*1.2)));draw_char(fr,ag[i],W/2+(x-cam.x)*cam.z,H/2+760*cam.z,t,walk=True,flip=True,scale=2.6*cam.z,speed=12)
    return fr
# ---------- empty cabin w/ flashlight ----------
def emptycabin(t,d,P=None):
    fr=aisle(t,d);u=U(t,d)
    ov=np.zeros((H,W,3),np.float32)
    dark=fr*0.22
    cx=W/2+math.sin(t*3.4)*380;cy=H*0.55+math.sin(t*2.1)*90
    yy,xx=np.mgrid[0:H,0:W];m=np.exp(-(((xx-cx)/340)**2+((yy-cy)/300)**2))[...,None].astype(np.float32)
    return dark*(1-m)+fr*m*1.1+np.array([40,38,20],np.float32)*m
# ---------- 3 icons crossed ----------
def icons(t,d,P=None):
    fr=np.zeros((H,W,3),np.float32);u=U(t,d)
    vgrad(fr,[(0,'#2a2f4a'),(1,'#10131f')])
    bomb=L('ribomb','<svg xmlns="http://www.w3.org/2000/svg" width="320" height="320"><circle cx="150" cy="190" r="110" fill="#1a1d28"/><circle cx="120" cy="160" r="28" fill="#fff" opacity=".18"/><rect x="130" y="50" width="50" height="40" fill="#555a70"/><path d="M165 50 Q200 10 250 30" stroke="#caa66a" stroke-width="12" fill="none"/><circle cx="260" cy="32" r="16" fill="#ff9a3a"/></svg>',320,320)
    cash=L('ricash','<svg xmlns="http://www.w3.org/2000/svg" width="320" height="320"><rect x="20" y="90" width="280" height="150" rx="14" fill="#6fcf7a"/><rect x="36" y="106" width="248" height="118" rx="8" fill="none" stroke="#2f7a3a" stroke-width="6"/><circle cx="160" cy="165" r="40" fill="#2f7a3a"/><text x="150" y="182" font-family="Inter" font-weight="900" font-size="48" fill="#bfeec4">$</text></svg>',320,320)
    chute=L('richute','<svg xmlns="http://www.w3.org/2000/svg" width="320" height="320"><path d="M20 140 Q40 20 160 14 Q280 20 300 140 Q260 110 230 140 Q195 110 160 140 Q125 110 90 140 Q60 110 20 140Z" fill="#e6a822"/><g stroke="#ddd" stroke-width="4"><path d="M20 140 L160 270"/><path d="M160 140 L160 270"/><path d="M300 140 L160 270"/></g><rect x="130" y="262" width="60" height="40" rx="8" fill="#3a3a3a"/></svg>',320,320)
    for i,(im,y) in enumerate(((bomb,-520),(cash,-100),(chute,320))):
        t0=i*0.55;k=backout((t-t0)/0.3) if t>=t0 else 0
        put(fr,im,0,y,1.0,C0,1.2*k,math.sin(t*2+i)*3)
        c=U(t-t0-0.28,0.22)
        if c>0:
            L2=int(300*1.2*ease(c));cx,cy=W//2,int(H/2+y)
            cv2.line(fr,(cx-L2//2,cy-L2//2),(cx+L2//2,cy+L2//2),(30,40,235),26,cv2.LINE_AA);cv2.line(fr,(cx+L2//2,cy-L2//2),(cx-L2//2,cy+L2//2),(30,40,235),26,cv2.LINE_AA) if c>0.5 else None
    return fr
# ---------- tie macro ----------
def tie(t,d,P=None):
    fr=np.zeros((H,W,3),np.float32);u=U(t,d);cam=Cam(0,lerp(-120,80,u),1.0+0.7*ease(u))
    vgrad(fr,[(0,'#3a2c1e'),(1,'#1a120a')])
    seat=L('rseat3','<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="1500"><rect width="1000" height="1500" fill="#2a5fae"/><rect x="60" y="60" width="880" height="1380" rx="90" fill="#3472c8"/></svg>',1000,1500)
    put(fr,seat,0,0,1.0,cam,1.2)
    tieimg=L('rtie','<svg xmlns="http://www.w3.org/2000/svg" width="260" height="900"><path d="M50 0 L210 0 L190 120 L240 780 L130 900 L20 780 L70 120Z" fill="#0b0b10"/><path d="M110 0 L150 0 L160 800 L120 880Z" fill="#ffffff" opacity=".07"/></svg>',260,900)
    put(fr,tieimg,0,60,1.0,cam,1.1,lerp(8,-4,u))
    clip=L('rclip','<svg xmlns="http://www.w3.org/2000/svg" width="300" height="54"><rect width="300" height="54" rx="14" fill="#d8b24a"/><rect x="0" y="22" width="300" height="10" fill="#9a7a2a"/></svg>',300,54)
    put(fr,clip,0,-60,1.0,cam,1.1,lerp(8,-4,u))
    sw=lerp(-700,700,((t*0.9)%1));put(fr,L('rsh','<svg xmlns="http://www.w3.org/2000/svg" width="200" height="700"><defs><linearGradient id="g" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".85"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient></defs><rect width="200" height="700" fill="url(#g)"/></svg>',200,700),sw,-60,1.0,cam,1,25,0.55,add=True)
    put(fr,glow(240,'#fff2b0','rtg'),0,-60,1.0,cam,1,0,0.3+0.2*math.sin(t*8),add=True)
    return fr
# ---------- suspects wall ----------
def suspects(t,d,P=None):
    fr=np.zeros((H,W,3),np.float32);u=U(t,d);cam=Cam(0,lerp(200,-200,u),1.0)
    vgrad(fr,[(0,'#4a3626'),(1,'#241810')])
    card=lambda c:L('rcard'+c,f'<svg xmlns="http://www.w3.org/2000/svg" width="250" height="330"><rect width="250" height="330" rx="10" fill="#efe9d6"/><rect x="20" y="20" width="210" height="190" fill="#8a8a96"/><circle cx="125" cy="90" r="40" fill="#3a3a48"/><path d="M45 210 Q125 120 205 210Z" fill="#3a3a48"/><rect x="26" y="236" width="150" height="14" fill="#555"/><rect x="26" y="264" width="110" height="12" fill="#888"/><rect x="26" y="292" width="170" height="10" fill="#aaa"/><circle cx="214" cy="36" r="12" fill="{c}"/></svg>',250,330)
    for r in range(6):
        for c in range(4):
            idx=r*4+c;t0=0.015*idx;k=backout((t-t0)/0.3) if t>=t0 else 0
            fl=abs(math.cos(min(1,max(0,(t-t0)/0.5))*3.14))
            put(fr,card(['#c8281e','#2a5aff','#e6a822','#3aaa5a'][idx%4]),-420+c*285,-620+r*360,1.0,cam,k,0,1)
    cnt=int(lerp(0,800,ease(min(1,t/(d*0.85)))))
    return fr,cnt
def suspects_f(t,d,P=None):return suspects(t,d)[0]
# ---------- UNSOLVED file ----------
def unsolved(t,d,P=None):
    fr=np.zeros((H,W,3),np.float32);u=U(t,d);cam=Cam(0,0,1.0+0.2*u)
    vgrad(fr,[(0,'#2b3350'),(1,'#10131f')])
    folder=L('rfold','<svg xmlns="http://www.w3.org/2000/svg" width="820" height="1020"><path d="M0 60 Q0 20 40 20 L300 20 L340 70 L780 70 Q820 70 820 110 L820 1000 L0 1000Z" fill="#d8b868"/><rect x="0" y="110" width="820" height="890" rx="12" fill="#e8cc80"/><rect x="70" y="200" width="460" height="22" fill="#8a6a2a"/><rect x="70" y="250" width="340" height="18" fill="#a88a44"/></svg>',820,1020)
    put(fr,folder,0,0,1.0,cam,1.0,math.sin(t*1.5)*4)
    k=backout((t-0.35)/0.28) if t>=0.35 else 0
    put(fr,textimg('UNSOLVED',150,(230,40,40),stroke=0),0,120,1.0,cam,k*1.0,-14)
    for i in range(9):
        a=(t*0.4+i/9)%1;put(fr,textimg('?',150,(255,255,255),stroke=6),((i*211)%900)-450,800-a*1700,0.6,cam,1.0,0,0.25)
    return fr
# ---------- forest night ----------
def forest(t,d,P=None):
    fr=np.zeros((H,W,3),np.float32);u=U(t,d);cam=Cam(lerp(-200,200,u),0,1.0)
    night_sky(fr,t,cam,speed=20)
    put(fr,glow(420,'#dfe8ff','rmoon'),240,-520,0.2,cam,1,0,0.7,add=True);put(fr,L('rmn','<svg xmlns="http://www.w3.org/2000/svg" width="140" height="140"><circle cx="70" cy="70" r="66" fill="#f4f0e0"/></svg>',140,140),240,-520,0.2,cam)
    def trees(name,col,seed,n,hmin,hmax):
        r=random.Random(seed);g=""
        for _ in range(n):
            x=r.uniform(0,2400);th=r.uniform(hmin,hmax);tw=th*0.32
            for k in range(4):
                yy=700-th*0.12-k*th*0.2;ww=tw*(1-k*0.18);g+=f'<path d="M{x-ww:.0f} {yy:.0f} L{x:.0f} {yy-th*0.42:.0f} L{x+ww:.0f} {yy:.0f}Z" fill="{col}"/>'
        return L(name,f'<svg xmlns="http://www.w3.org/2000/svg" width="2400" height="700">{g}<rect y="670" width="2400" height="30" fill="{col}"/></svg>',2400,700)
    put(fr,trees('rtr1','#17304a',1,26,300,520),0,320,0.4,cam,1.2)
    put(fr,trees('rtr2','#0f2236',2,22,420,700),0,420,0.7,cam,1.3)
    scroll(fr,CL3,380,50,t,cam,0.8,1.3,0.45)
    put(fr,trees('rtr3','#06121c',3,16,600,900),0,520,1.0,cam,1.5)
    scroll(fr,CL1,760,90,t,cam,1.0,1.3,0.45)
    for i in range(14):
        a=(t*0.2+i/14)%1;put(fr,glow(20,'#ffffcc','rfly'),((i*173)%1200)-600+math.sin(t*2+i)*80,200+((i*89)%500)+math.cos(t*1.7+i)*40,0.9,cam,1,0,0.5+0.4*math.sin(t*3+i),add=True)
    return fr
# ---------- crowd silhouette ----------
def crowd(t,d,P=None):
    fr=np.zeros((H,W,3),np.float32);u=U(t,d);cam=Cam(0,0,1.0)
    vgrad(fr,[(0,'#1e2748'),(.6,'#3a3f68'),(1,'#10121e')])
    sk=L('rcity2','<svg xmlns="http://www.w3.org/2000/svg" width="2000" height="900">'+"".join(f'<rect x="{x}" y="{900-h}" width="{w}" height="{h}" fill="#0f1426"/>'+"".join(f'<rect x="{x+10+(j%4)*24}" y="{900-h+16+(j//4)*34}" width="12" height="18" fill="#ffd27a" opacity="{0.9 if (j*5+x)%4 else 0.2}"/>' for j in range(int(h/34)*4)) for x,w,h in [(0,160,520),(180,140,700),(340,180,430),(540,120,760),(680,160,560),(860,200,640),(1080,150,500),(1250,170,780),(1440,130,470),(1590,180,650),(1790,160,560)])+'</svg>',2000,900)
    scroll(fr,sk,0,40,t,cam,0.4,1.2)
    scroll(fr,L('rgnd','<svg xmlns="http://www.w3.org/2000/svg" width="1500" height="500"><rect width="1500" height="500" fill="#0a0c16"/><rect y="0" width="1500" height="8" fill="#3a4262"/></svg>',1500,500),700,160,t,cam,1.0,1.0)
    sil=lambda c:char_parts(jacket=c,pants=c,skin='#2a2a38',hair='#0a0a10',shirt=c,tie=c)
    for i in range(5):
        x=((i*420-t*200*(1+i%2*0.5))%2300)-1050+W/2;draw_char(fr,sil('#14182a'),x,H/2+640,t,walk=True,flip=True,scale=2.4+0.4*(i%2),speed=7+i,phase=i)
    mc=char_parts(jacket='#14171f',pants='#14171f',skin='#d3a37d',hair='#1a1410',shirt='#f1f1ee',tie='#05060a',glasses=True)
    draw_char(fr,mc,W/2,H/2+700,t,walk=True,flip=False,scale=3.4,speed=7)
    # name swap flicker
    return fr
# ---------- comment bubbles ----------
def comments(t,d,P=None):
    fr=np.zeros((H,W,3),np.float32);u=U(t,d)
    vgrad(fr,[(0,'#2a2f5a'),(1,'#141830')]);put(fr,glow(700,'#6a7aff','rcg'),0,-100,0.3,C0,2,0,0.35,add=True)
    bub=lambda c:L('rbub'+c[1:],f'<svg xmlns="http://www.w3.org/2000/svg" width="620" height="240"><rect width="620" height="200" rx="60" fill="{c}"/><path d="M80 190 L60 240 L140 195Z" fill="{c}"/><circle cx="110" cy="100" r="46" fill="#ffffff" opacity=".85"/><rect x="190" y="64" width="360" height="26" rx="13" fill="#fff" opacity=".9"/><rect x="190" y="110" width="260" height="22" rx="11" fill="#fff" opacity=".6"/></svg>',620,240)
    cols=['#3a6aff','#ff4a6a','#2fbf7a','#e6a822','#8a4aff']
    for i in range(5):
        t0=i*0.28;k=backout((t-t0)/0.3) if t>=t0 else 0
        put(fr,bub(cols[i]),(-120 if i%2 else 120),-650+i*300+math.sin(t*2+i)*10,1.0,C0,k*1.05,(-3 if i%2 else 3))
    return fr
# ---------- like + bell ----------
def likebell(t,d,P=None):
    fr=np.zeros((H,W,3),np.float32);u=U(t,d)
    vgrad(fr,[(0,'#1b2350'),(1,'#0c1024')])
    for i in range(16):
        a=(t*0.35+i/16)%1;put(fr,glow(40,'#7aa0ff','rlp'),((i*149)%1000)-500,900-a*1900,0.6,C0,1,0,0.35,add=True)
    like=L('rlike','<svg xmlns="http://www.w3.org/2000/svg" width="460" height="460"><rect width="460" height="460" rx="110" fill="#2a6aff"/><path d="M120 420 L120 210 L200 210 L250 80 Q300 70 300 130 L286 210 L380 210 Q410 210 404 250 L376 380 Q370 420 330 420Z" fill="#fff"/><rect x="60" y="210" width="60" height="210" rx="10" fill="#fff"/></svg>',460,460)
    bell=L('rbell','<svg xmlns="http://www.w3.org/2000/svg" width="460" height="460"><rect width="460" height="460" rx="110" fill="#f2b21c"/><path d="M230 90 Q320 90 330 190 L340 270 L380 320 L80 320 L120 270 L130 190 Q140 90 230 90Z" fill="#fff"/><circle cx="230" cy="365" r="34" fill="#fff"/></svg>',460,460)
    if u<0.52:
        k=backout(t/0.3);p=U(t-0.7,0.18);press=1-0.22*math.sin(p*3.14) if p<1 else 1
        put(fr,like,0,-200,1.0,C0,1.5*k*press,math.sin(t*3)*3)
        if p>=1:
            for i in range(10):
                a=U(t-0.88,0.5);ang=i*0.628;put(fr,glow(30,'#9ec0ff','rlk'),math.cos(ang)*420*a,-200+math.sin(ang)*420*a,1.0,C0,1,0,(1-a),add=True)
        put(fr,textimg('LIKE',120,(255,255,255)),0,300,1.0,C0,k)
    else:
        t2=t-d*0.52;k=backout(t2/0.3);rot=math.sin(t2*22)*14*max(0,1-t2/1.0)
        put(fr,bell,0,-200-255*k,1.0,C0,1.5*k,rot,1,(230,60))
        put(fr,textimg('SUBSCRIBE',110,(255,255,255)),0,300,1.0,C0,k)
    return fr
# ---------- animated logo reveal ----------
def logo(t,d,P=None):
    fr=np.zeros((H,W,3),np.float32);u=U(t,d)
    vgrad(fr,[(0,'#f2f5ff'),(1,'#cfd8f5')]) if False else vgrad(fr,[(0,'#0d1330'),(1,'#1b2a6a')])
    for i in range(3):
        a=((t*0.9)+i/3)%1;ring=L('rlr','<svg xmlns="http://www.w3.org/2000/svg" width="900" height="900"><circle cx="450" cy="450" r="440" fill="none" stroke="#5a8aff" stroke-width="12"/></svg>',900,900)
        put(fr,ring,0,-100,1.0,C0,0.7+1.4*a,0,(1-a)*0.7*min(1,t/0.4),add=True)
    put(fr,glow(700,'#5a8aff','rlg2'),0,-100,1.0,C0,1.3+0.1*math.sin(t*4),0,0.6,add=True)
    # sweeping rays
    ray=L('rray','<svg xmlns="http://www.w3.org/2000/svg" width="1800" height="1800"><defs><radialGradient id="f"><stop offset="0" stop-color="#fff" stop-opacity=".9"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient></defs><g fill="#ffffff" opacity=".18">'+"".join(f'<path d="M900 900 L{900+900*math.cos(i*0.5236-0.08):.0f} {900+900*math.sin(i*0.5236-0.08):.0f} L{900+900*math.cos(i*0.5236+0.08):.0f} {900+900*math.sin(i*0.5236+0.08):.0f}Z"/>' for i in range(12))+'</g></svg>',1800,1800)
    put(fr,ray,0,-100,1.0,C0,1.0,t*14,min(1,t/0.5),add=True)
    k=backout(t/0.55);rot=lerp(-35,0,ease(min(1,t/0.55)))
    im=logo_img();put(fr,im,0,-100,1.0,C0,1.0*k*(1+0.03*math.sin(t*3)),rot)
    if t>0.9:
        sw=U(t-0.9,0.7);put(fr,L('rls','<svg xmlns="http://www.w3.org/2000/svg" width="160" height="1000"><defs><linearGradient id="g" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".8"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient></defs><rect width="160" height="1000" fill="url(#g)"/></svg>',160,1000),lerp(-420,420,sw),-100,1.0,C0,1,20,0.5*(1-abs(sw*2-1)),add=True)
    return fr
