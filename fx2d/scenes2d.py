from art import *
R=random.Random(7)
def L(name,svg,w,h):return S(svg,w,h,name)
def sky_img():
    return L('sky',f'''<svg xmlns="http://www.w3.org/2000/svg" width="3200" height="1500"><defs>
<linearGradient id="s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1e2c58"/><stop offset=".38" stop-color="#6d5a8c"/><stop offset=".62" stop-color="#e17f69"/><stop offset=".82" stop-color="#ffb67e"/><stop offset="1" stop-color="#ffd9a0"/></linearGradient>
<radialGradient id="g" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#fff6d0" stop-opacity="1"/><stop offset=".25" stop-color="#ffd08a" stop-opacity=".7"/><stop offset="1" stop-color="#ff9a5a" stop-opacity="0"/></radialGradient></defs>
<rect width="3200" height="1500" fill="url(#s)"/><circle cx="1500" cy="1020" r="620" fill="url(#g)"/><circle cx="1500" cy="1020" r="62" fill="#fff8dc"/>
<g fill="#fff" opacity=".18"><ellipse cx="600" cy="560" rx="260" ry="38"/><ellipse cx="2300" cy="480" rx="340" ry="44"/><ellipse cx="1700" cy="700" rx="300" ry="30"/><ellipse cx="2800" cy="760" rx="220" ry="26"/></g></svg>''',3200,1500)
def mountains(name,col1,col2,seed,h=480,w=4400):
    r=random.Random(seed);pts=[(0,h)];x=0;y=h*0.45
    while x<w:
        x+=r.uniform(120,320);y=max(h*0.12,min(h*0.8,y+r.uniform(-130,130)));pts.append((x,y))
    pts+= [(w,h)]
    d="M"+" L".join(f"{a:.0f} {b:.0f}" for a,b in pts)+"Z"
    return L(name,f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}"><defs><linearGradient id="m" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{col1}"/><stop offset="1" stop-color="{col2}"/></linearGradient></defs><path d="{d}" fill="url(#m)"/></svg>''',w,h)
def terminal():
    win="".join(f'<rect x="{60+i*56}" y="150" width="40" height="70" rx="4" fill="url(#w)"/>' for i in range(28))
    win2="".join(f'<rect x="{60+i*56}" y="270" width="40" height="70" rx="4" fill="url(#w)"/>' for i in range(28))
    return L('terminal',f'''<svg xmlns="http://www.w3.org/2000/svg" width="1700" height="560"><defs>
<linearGradient id="w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffe3a0"/><stop offset="1" stop-color="#ffb35c"/></linearGradient>
<linearGradient id="b" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5a5f86"/><stop offset="1" stop-color="#2f3452"/></linearGradient>
<linearGradient id="r" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#1e2238"/><stop offset="1" stop-color="#3a3f60"/></linearGradient></defs>
<rect x="0" y="110" width="1700" height="450" fill="url(#b)"/><rect x="-10" y="90" width="1720" height="40" fill="url(#r)"/>
<rect x="0" y="86" width="1700" height="8" fill="#ffcf8a" opacity=".7"/>
{win}{win2}<rect x="640" y="380" width="420" height="180" fill="url(#w)" opacity=".95"/><rect x="848" y="380" width="4" height="180" fill="#3a3f60"/>
<rect x="1540" y="-0" width="110" height="130" rx="10" fill="#2a2f4a"/><rect x="1500" y="-60" width="190" height="70" rx="12" fill="#ffcf8a" opacity=".9"/>
<rect x="1565" y="130" width="60" height="430" fill="#3f4468"/>
<text x="850" y="62" font-family="Inter" font-weight="700" font-size="34" letter-spacing="8" fill="#ffe9b8" text-anchor="middle">PORTLAND AIRPORT</text></svg>''',1700,560)
def apron():
    return L('apron','''<svg xmlns="http://www.w3.org/2000/svg" width="4400" height="520"><defs>
<linearGradient id="a" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6a5a74"/><stop offset=".12" stop-color="#3a3a50"/><stop offset="1" stop-color="#1c1f2e"/></linearGradient></defs>
<rect width="4400" height="520" fill="url(#a)"/><rect y="150" width="4400" height="7" fill="#f4c04a" opacity=".85"/>
'''+"".join(f'<rect x="{i*220}" y="330" width="120" height="10" fill="#e8e8ee" opacity=".5"/>' for i in range(20))+'</svg>',4400,520)
def plane():
    win="".join(f'<ellipse cx="{200+i*34}" cy="105" rx="9" ry="12" fill="#243050"/>' for i in range(20))
    return L('plane',f'''<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="330"><defs>
<linearGradient id="f" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fbfbfd"/><stop offset=".55" stop-color="#d4d8e6"/><stop offset="1" stop-color="#8d93ab"/></linearGradient></defs>
<path d="M360 118 L640 190 L560 215 L330 140Z" fill="#9aa0b8"/>
<path d="M860 20 L930 20 L905 150 L800 150Z" fill="#c8281e"/><path d="M780 128 L950 118 L955 138 L790 150Z" fill="#aab0c4"/>
<path d="M60 150 Q60 80 200 78 L760 80 Q880 86 960 128 L965 150 Q800 168 520 170 L200 170 Q60 170 60 150Z" fill="url(#f)"/>
<rect x="60" y="136" width="900" height="8" fill="#c8281e"/>{win}
<path d="M70 120 Q76 98 110 96 L150 98 L150 122Z" fill="#1d2640"/>
<rect x="760" y="84" width="150" height="60" rx="28" fill="#aeb4c8"/><rect x="798" y="48" width="130" height="38" rx="16" fill="#9aa0b8"/>
<g fill="#202538"><rect x="404" y="206" width="130" height="38" rx="16"/></g>
<circle cx="250" cy="196" r="22" fill="#14171f"/><circle cx="470" cy="190" r="22" fill="#14171f"/><circle cx="250" cy="196" r="9" fill="#777"/><circle cx="470" cy="190" r="9" fill="#777"/></svg>''',1000,330)
def lamp():
    return L('lamp','''<svg xmlns="http://www.w3.org/2000/svg" width="260" height="1100"><defs><radialGradient id="l" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#ffe2a0"/><stop offset="1" stop-color="#ffb35c" stop-opacity="0"/></radialGradient></defs>
<circle cx="130" cy="120" r="120" fill="url(#l)" opacity=".7"/><rect x="118" y="100" width="24" height="1000" fill="#151826"/><rect x="60" y="94" width="150" height="20" rx="8" fill="#151826"/><rect x="64" y="112" width="80" height="14" rx="6" fill="#ffe9b0"/></svg>''',260,1100)
def car(col,name):
    return L(name,f'''<svg xmlns="http://www.w3.org/2000/svg" width="480" height="190"><defs><linearGradient id="c" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{col}"/><stop offset="1" stop-color="#000" stop-opacity=".45"/></linearGradient></defs>
<path d="M20 120 L60 80 Q80 40 150 36 L290 36 Q350 40 390 84 L450 100 Q470 108 468 140 L20 140Z" fill="{col}"/><path d="M20 120 L60 80 Q80 40 150 36 L290 36 Q350 40 390 84 L450 100 Q470 108 468 140 L20 140Z" fill="url(#c)"/>
<path d="M92 82 Q108 54 150 52 L196 52 L196 86Z" fill="#1d2640"/><path d="M212 52 L290 52 Q326 58 352 86 L212 86Z" fill="#1d2640"/>
<circle cx="110" cy="146" r="34" fill="#12141c"/><circle cx="380" cy="146" r="34" fill="#12141c"/><circle cx="110" cy="146" r="14" fill="#8a8fa4"/><circle cx="380" cy="146" r="14" fill="#8a8fa4"/>
<rect x="446" y="104" width="22" height="14" rx="5" fill="#ffe9a0"/></svg>''',480,190)
def bird(p):
    return L('bird%d'%p,f'''<svg xmlns="http://www.w3.org/2000/svg" width="60" height="30"><path d="M2 {8 if p==0 else 22} Q16 {22 if p==0 else 2} 30 14 Q44 {22 if p==0 else 2} 58 {8 if p==0 else 22}" stroke="#1b1730" stroke-width="3.5" fill="none" stroke-linecap="round"/></svg>''',60,30)
def glow(r,col,name):
    c=col
    return L(name,f'<svg xmlns="http://www.w3.org/2000/svg" width="{2*r}" height="{2*r}"><defs><radialGradient id="g"><stop offset="0" stop-color="{c}" stop-opacity="1"/><stop offset="1" stop-color="{c}" stop-opacity="0"/></radialGradient></defs><circle cx="{r}" cy="{r}" r="{r}" fill="url(#g)"/></svg>',2*r,2*r)
def rays():
    polys="".join(f'<path d="M1000 1000 L{1000+2400*math.cos(a-0.045):.0f} {1000+2400*math.sin(a-0.045):.0f} L{1000+2400*math.cos(a+0.045):.0f} {1000+2400*math.sin(a+0.045):.0f}Z" fill="#ffe3a8" opacity="{o}"/>' for a,o in [(-0.5,.10),(-0.9,.07),(-1.25,.09),(-1.6,.06),(-0.15,.06),(-1.95,.05)])
    return L('rays',f'<svg xmlns="http://www.w3.org/2000/svg" width="2000" height="2000"><defs><radialGradient id="f" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#fff" stop-opacity="1"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient><mask id="m"><rect width="2000" height="2000" fill="url(#f)"/></mask></defs><g mask="url(#m)">{polys}</g></svg>',2000,2000)

# ---------- compositing helpers ----------
class Cam:
    def __init__(s,x,y,z):s.x,s.y,s.z=x,y,z
def place(fr,img,wx,wy,d,cam,extra=1.0,alpha=1.0,add=False,dy=0.35):
    SC=W/1920.0;z=cam.z*extra*SC
    sx=W/2+(wx-cam.x*d)*cam.z*SC; sy=H/2+(wy-cam.y*(d*dy+(1-dy)))*cam.z*SC
    h,w=img.shape[:2]
    if sx>W or sy>H or sx+w*z<0 or sy+h*z<0:return
    if add:
        tmp=np.zeros_like(fr);blit(tmp,img,sx,sy,z,0,alpha,(0,0));fr+=tmp
    else:blit(fr,img,sx,sy,z,0,alpha,(0,0))
from PIL import ImageFilter
def pop_text(fr,txt,t,t0,t1,x,y,sz=58,col=(255,255,255),accent=(240,176,64)):
    if t<t0 or t>t1:return
    k=min(1,(t-t0)/0.35);k2=min(1,(t1-t)/0.3)
    a=min(ease(k),ease(k2));sc=0.88+0.12*(1-(1-k)**3)
    f=font(sz);d=ImageDraw.Draw(Image.new('RGBA',(8,8)));bb=d.textbbox((0,0),txt,font=f)
    w,h=bb[2]-bb[0]+40,bb[3]-bb[1]+34
    im=Image.new('RGBA',(w+40,h+40),(0,0,0,0));sh=Image.new('RGBA',im.size,(0,0,0,0));ds=ImageDraw.Draw(sh);ds.text((20+24-bb[0],20+10-bb[1]),txt,font=f,fill=(0,0,0,200))
    sh=sh.filter(ImageFilter.GaussianBlur(9));im=Image.alpha_composite(im,sh);dd=ImageDraw.Draw(im)
    dd.rectangle((20,26,27,20+h-6),fill=accent+(255,));dd.text((20+24-bb[0],20+8-bb[1]),txt,font=f,fill=col+(255,))
    blit(fr,np.array(im),x,y,sc,0,a,(20,20+h//2))
SKY=sky_img();MT1=mountains('m1','#4a4f78','#8a7a98',3);MT2=mountains('m2','#2c3454','#4a4666',5,h=420)
TERM=terminal();APRON=apron();PLANE=plane();LAMP=lamp();CAR1=car('#a83a2e','car1');CAR2=car('#2f5f8a','car2')
BIRD=[bird(0),bird(1)];RAYS=rays();glow_w=glow(400,'#ffc878','glw')
def shotA(t,dur):
    u=t/dur;e=ease(u)
    cam=Cam(1700+lerp(-170,170,e),540-lerp(0,40,e),lerp(1.0,1.16,e))
    fr=np.zeros((H,W,3),np.float32)
    place(fr,SKY,1700*0.05-1855,-480,0.05,cam)
    place(fr,MT1,1700*0.15-2200,250,0.15,cam);place(fr,MT2,1700*0.3-2200,330,0.3,cam)
    place(fr,glow_w,1700*0.15-1100,300,0.15,cam,add=True,alpha=0.30,extra=2.0)
    place(fr,TERM,1700*0.9-300+120,298,0.9,cam,extra=0.7)
    place(fr,APRON,1700-2200,690,1.0,cam)
    px=lerp(2500,700,ease(u*0.95+0.025))
    place(fr,PLANE,px-500,505,1.0,cam,extra=0.85)
    place(fr,CAR1,2300,770,1.45,cam,extra=0.9);place(fr,CAR2,3050,790,1.45,cam,extra=0.9)
    place(fr,LAMP,900,-60,1.9,cam)
    for i,(bx,by,sp) in enumerate([(300,230,70),(380,200,64),(470,262,58),(1900,170,50),(1980,140,46)]):
        place(fr,BIRD[int(t*6+i)%2],bx+t*sp,by+math.sin(t*2+i)*14,0.12,cam)
    place(fr,RAYS,1700*0.05-1000-380,-60,0.05,cam,add=True,alpha=0.45+0.1*math.sin(t*1.3),extra=1.3)
    return fr

def place_char(fr,P,wx,gy,d,cam,base,t,**kw):
    SC=W/1920.0;x=W/2+(wx-cam.x*d)*cam.z*SC;y=H/2+(gy-cam.y*(d*0.35+0.65))*cam.z*SC
    if x<-300 or x>W+300:return
    draw_char(fr,P,x,y,t,scale=base*cam.z*SC,**kw)
def backwall():
    wins="".join(f'<rect x="{150+i*520}" y="70" width="440" height="430" rx="10" fill="url(#sk)"/><path d="M{150+i*520} 420 L{150+i*520+150} 360 L{150+i*520+300} 400 L{150+i*520+440} 340 L{150+i*520+440} 500 L{150+i*520} 500Z" fill="#3a3a5c" opacity=".8"/>' for i in range(7))
    return L('bw',f'''<svg xmlns="http://www.w3.org/2000/svg" width="3900" height="760"><defs>
<linearGradient id="w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4b5078"/><stop offset="1" stop-color="#2a2e4c"/></linearGradient>
<linearGradient id="sk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#53467c"/><stop offset=".6" stop-color="#e58a6c"/><stop offset="1" stop-color="#ffc58a"/></linearGradient></defs>
<rect width="3900" height="760" fill="url(#w)"/>{wins}
<rect y="0" width="3900" height="46" fill="#202440"/>{"".join(f'<rect x="{80+i*420}" y="14" width="300" height="14" rx="7" fill="#fff0c8"/>' for i in range(10))}
<rect y="560" width="3900" height="200" fill="#2a2f4e"/></svg>''',3900,760)
def floor():
    return L('floor','''<svg xmlns="http://www.w3.org/2000/svg" width="4400" height="560"><defs><linearGradient id="f" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5a5670"/><stop offset=".25" stop-color="#3d3d58"/><stop offset="1" stop-color="#1b1e30"/></linearGradient>
<radialGradient id="p"><stop offset="0" stop-color="#ffd08a" stop-opacity=".5"/><stop offset="1" stop-color="#ffd08a" stop-opacity="0"/></radialGradient></defs>
<rect width="4400" height="560" fill="url(#f)"/>'''+"".join(f'<ellipse cx="{200+i*480}" cy="140" rx="260" ry="46" fill="url(#p)"/>' for i in range(9))+'</svg>',4400,560)
def bench():
    return L('bench','''<svg xmlns="http://www.w3.org/2000/svg" width="480" height="150"><rect x="10" y="30" width="460" height="46" rx="14" fill="#2f5e8c"/><rect x="20" y="0" width="440" height="40" rx="14" fill="#3a74a8"/><rect x="30" y="76" width="14" height="60" fill="#14161f"/><rect x="436" y="76" width="14" height="60" fill="#14161f"/></svg>''',480,150)
def pillar():
    return L('pillar','''<svg xmlns="http://www.w3.org/2000/svg" width="180" height="1200"><defs><linearGradient id="p" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#202440"/><stop offset=".6" stop-color="#3b4064"/><stop offset="1" stop-color="#141728"/></linearGradient></defs><rect width="180" height="1200" fill="url(#p)"/></svg>''',180,1200)
def suitcase(col,name):
    return L(name,f'<svg xmlns="http://www.w3.org/2000/svg" width="90" height="70"><rect x="4" y="12" width="82" height="56" rx="10" fill="{col}"/><rect x="30" y="2" width="30" height="14" rx="6" fill="none" stroke="#222" stroke-width="5"/></svg>',90,70)
BW=backwall();FLOOR=floor();BENCH=bench();PILLAR=pillar()
PAL=[dict(jacket='#7a2e3a',pants='#2b2b3a',skin='#e8b48a',hair='#3b2a1c'),dict(jacket='#2f5f8a',pants='#1d2230',skin='#c68863',hair='#14100c'),dict(jacket='#4b7a4e',pants='#3a3226',skin='#f0c8a0',hair='#8a5a2a'),dict(jacket='#c8893a',pants='#2a2a38',skin='#d9a074',hair='#2a1d16'),dict(jacket='#6a4a8a',pants='#222',skin='#b47a56',hair='#0d0b0a'),dict(jacket='#d0d0d8',pants='#3a3f58',skin='#f2c9a4',hair='#6a5a4a'),dict(jacket='#a8442e',pants='#26262e',skin='#8a5a3c',hair='#0a0a0a')]
CROWD=[]
_r=random.Random(11)
for i in range(22):
    row=_r.choice([0,1,1,2]);pal=_r.choice(PAL)
    CROWD.append(dict(P=char_parts(**pal,tag='x'),row=row,x=_r.uniform(300,3600),dir=_r.choice([-1,1]),spd=_r.uniform(60,140),ph=_r.uniform(0,6),brief=False))
ROWS={0:(0.50,0.62,600),1:(0.72,0.85,730),2:(1.0,1.25,930)}
def shotB(t,dur):
    u=t/dur;e=ease(u);SCz=lerp(1.0,1.1,e)
    cam=Cam(lerp(1500,1950,e),540,SCz);fr=np.zeros((H,W,3),np.float32)
    place(fr,BW,1500*0.5-1950,-150,0.5,cam)
    place(fr,FLOOR,1500-2200,640,1.0,cam)
    for bx in (900,1700,2500,3300):place(fr,BENCH,bx,560,0.7,cam,extra=0.8)
    for row in (0,1,2):
        base,d,gy=ROWS[row]
        for c in sorted([c for c in CROWD if c['row']==row],key=lambda c:c['x']):
            wx=c['x']+c['dir']*c['spd']*t*(1.0)
            place_char(fr,c['P'],wx,gy,d,cam,base,t,walk=True,flip=(c['dir']<0),speed=5.0+c['spd']/40,phase=c['ph'])
    place(fr,PILLAR,1100,-100,1.9,cam);place(fr,PILLAR,3000,-100,1.9,cam)
    return fr

def counter_bg():
    return L('cbg','''<svg xmlns="http://www.w3.org/2000/svg" width="3400" height="900"><defs>
<linearGradient id="w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6a5a54"/><stop offset="1" stop-color="#3a3036"/></linearGradient>
<radialGradient id="p"><stop offset="0" stop-color="#ffd08a" stop-opacity=".55"/><stop offset="1" stop-color="#ffd08a" stop-opacity="0"/></radialGradient></defs>
<rect width="3400" height="900" fill="url(#w)"/><rect y="0" width="3400" height="50" fill="#241e24"/>
<ellipse cx="1700" cy="60" rx="900" ry="300" fill="url(#p)"/>
<rect x="1180" y="150" width="1000" height="150" rx="12" fill="#b3261e"/>
<text x="1680" y="252" font-family="Inter" font-weight="800" font-size="66" letter-spacing="8" fill="#fff4e6" text-anchor="middle">NORTHWEST ORIENT</text>
<rect x="500" y="170" width="460" height="260" rx="10" fill="#1a1a22"/><g fill="#ffcf6a">'''+"".join(f'<rect x="{530+(i%3)*140}" y="{200+(i//3)*48}" width="110" height="16" rx="4" opacity=".9"/>' for i in range(15))+'''</g>
<rect y="760" width="3400" height="140" fill="#2a2228"/></svg>''',3400,900)
def desk():
    return L('desk','''<svg xmlns="http://www.w3.org/2000/svg" width="640" height="300"><defs><linearGradient id="d" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#9a6a3c"/><stop offset="1" stop-color="#6a4426"/></linearGradient></defs>
<rect x="0" y="40" width="640" height="260" rx="10" fill="url(#d)"/><rect x="-14" y="10" width="668" height="40" rx="10" fill="#f1ede6"/><rect x="40" y="90" width="560" height="170" rx="8" fill="#000" opacity=".12"/></svg>''',640,300)
def bill():
    return L('bill','<svg xmlns="http://www.w3.org/2000/svg" width="120" height="56"><rect width="120" height="56" rx="6" fill="#7fbf7a"/><rect x="8" y="8" width="104" height="40" rx="4" fill="none" stroke="#2f6a3a" stroke-width="3"/><circle cx="60" cy="28" r="12" fill="#2f6a3a" opacity=".6"/></svg>',120,56)
def ticket():
    return L('tkt','<svg xmlns="http://www.w3.org/2000/svg" width="150" height="64"><rect width="150" height="64" rx="6" fill="#f8f6ee"/><rect width="150" height="16" rx="6" fill="#b3261e"/><rect x="12" y="28" width="90" height="8" fill="#9aa"/><rect x="12" y="44" width="60" height="8" fill="#9aa"/></svg>',150,64)
CBG=counter_bg();DESK=desk();BILL=bill();TKT=ticket()
COOP=char_parts(jacket='#1c2230',pants='#161a26',skin='#e1ab84',hair='#1a1410',glasses=True,briefcase=True,shoe='#0d0d0d')
AGENT=char_parts(jacket='#b3261e',pants='#2a2530',skin='#e8b48a',hair='#5a3a22',shirt='#ffffff',tie='#ffffff')
def shotC(t,dur):
    u=t/dur
    camx=lerp(1350,1650,ease(min(1,u*1.1)));z=lerp(1.0,1.42,ease(max(0,(u-0.25)/0.7)))
    cam=Cam(camx,lerp(560,640,ease(u)),z);fr=np.zeros((H,W,3),np.float32)
    place(fr,CBG,1350*0.5-1700-100,-30,0.5,cam)
    # floor strip
    fl=np.zeros((300,3400,4),np.uint8);fl[...,:3]=(36,32,44);fl[...,3]=255
    place(fr,fl,1350-1700,880,1.0,cam)
    cx=lerp(-250,1280,ease(min(1,t/3.4)));moving=t<3.4
    # agent behind desk (right side), facing left
    place_char(fr,AGENT,2120,900,1.0,cam,1.1,t,walk=False,flip=True,arm_front=(10 if t<7 else -10),bob=False)
    place(fr,DESK,1420,700,1.0,cam)
    if t<3.4:
        place_char(fr,COOP,cx,900,1.0,cam,1.1,t,walk=True,flip=False,speed=6.5)
    else:
        arm=lerp(0,-70,ease(min(1,(t-6.0)/0.6))) if t>6.0 else 0
        place_char(fr,COOP,1280,900,1.0,cam,1.1,t,walk=False,flip=False,arm_front=arm,bob=False)
    # money slides to agent, then ticket back
    if 6.9<t<8.2:
        k=ease((t-6.9)/1.0);place(fr,BILL,lerp(1340,1620,k),664,1.0,cam)
    elif 8.2<=t<8.9:
        place(fr,BILL,1620,664,1.0,cam)
    if 8.9<t<10.6:
        k=ease((t-8.9)/1.1);place(fr,TKT,lerp(1700,1380,k),656,1.0,cam)
    return fr
