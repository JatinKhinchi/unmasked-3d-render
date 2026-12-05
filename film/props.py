from art2 import *
# ---------- characters ----------
def outfit(kind,var=0):
    sk=['#e6b48c','#cf9a72','#b98258','#d9a77c'][var%4]
    if kind=='pilot':return char_parts(jacket='#5d6b46',pants='#5d6b46',skin=sk,hair='#1c1612',shirt='#5d6b46',tie='#5d6b46',shoe='#2a2018')
    if kind=='pilot2':return char_parts(jacket='#6b7a52',pants='#6b7a52',skin=sk,hair='#241a14',shirt='#6b7a52',tie='#6b7a52',shoe='#2a2018')
    if kind=='guard':return char_parts(jacket='#a58b5b',pants='#8d774c',skin=sk,hair='#1a1410',shirt='#a58b5b',tie='#a58b5b',shoe='#17120d',hat=True)
    if kind=='officer':return char_parts(jacket='#3d5a73',pants='#2e4458',skin=sk,hair='#1a1410',shirt='#e8e8ee',tie='#222',shoe='#111',hat=True)
    if kind=='civ':return char_parts(jacket=['#e8e4d6','#d8d2c0','#c9d4cf'][var%3],pants=['#e8e4d6','#cfc6ae','#bfc9c4'][var%3],skin=sk,hair='#1a1410',shirt='#e8e4d6',tie='#e8e4d6',shoe='#3a2a1c')
    if kind=='civ2':return char_parts(jacket=['#6a4a3a','#4a5a6a','#7a6a3a'][var%3],pants='#e0d8c4',skin=sk,hair='#14100c',shirt='#e8e4d6',tie='#e8e4d6',shoe='#3a2a1c',hat=True)
    if kind=='clerk':return char_parts(jacket='#6b6f78',pants='#3b3d44',skin=sk,hair='#14100c',shirt='#e8e8ee',tie='#555',shoe='#111',glasses=True)
    if kind=='mil':return char_parts(jacket='#4f5a3c',pants='#4f5a3c',skin=sk,hair='#14100c',shirt='#4f5a3c',tie='#4f5a3c',shoe='#17120d',hat=True)
    return char_parts()
PL=[outfit('pilot',0),outfit('pilot2',1),outfit('pilot',2)]
GUARD=[outfit('guard',0),outfit('guard',1)];CIV=[outfit('civ',i) for i in range(3)]+[outfit('civ2',i) for i in range(3)]
OFFICER=outfit('officer',0);CLERK=outfit('clerk',1);MIL=outfit('mil',0)
def silhouette_crowd(seed,n,w=1800,h=380,col='#14121a'):
    r=R(seed);cv=Cv(w,h);x=20
    for i in range(n):
        s=r.uniform(.8,1.2);hh=int(h*.8*s*0.9);cx=x+30;gy=h
        cv.Rr(cx-16,gy-hh*0.6,cx+16,gy,rgba(col),r=8)
        cv.Rr(cx-24,gy-hh*0.95,cx+24,gy-hh*0.45,rgba(col),r=14)
        cv.E(cx-18,gy-hh*1.15,cx+18,gy-hh*0.88,rgba(col))
        if r.random()<.4:cv.Ln([(cx+24,gy-hh*0.85),(cx+r.uniform(30,60),gy-hh*1.3)],rgba(col),8)
        if r.random()<.35:cv.E(cx-20,gy-hh*1.22,cx+20,gy-hh*1.05,rgba(col))
        x+=w/n*r.uniform(.8,1.2)
    return cv.out()
# ---------- vehicles / aircraft ----------
def jet_side(col='#8d98a8',acc='#c9d1dc',w=900,h=300):
    cv=Cv(w,h);dk=mix(col,'#000000',.35)
    cv.P([(40,150),(160,132),(420,122),(700,110),(820,120),(880,140),(820,160),(700,170),(420,176),(160,166)],rgba(col))
    cv.P([(40,150),(160,132),(300,128),(260,150)],rgba(acc))
    cv.P([(430,128),(640,60),(700,60),(640,140)],rgba(dk))   # wing sweep
    cv.P([(430,168),(640,230),(700,232),(640,160)],rgba(dk))
    cv.P([(760,110),(850,40),(880,44),(850,120)],rgba(mix(col,'#000000',.2)))  # fin
    cv.E(210,120,340,152,rgba('#243a52'));cv.E(222,124,320,142,rgba('#4f78a0',200))
    cv.P([(840,128),(900,138),(840,152)],rgba('#e8a050',200))
    cv.E(60,142,160,160,rgba(mix(col,'#ffffff',.2)))
    cv.Rr(520,150,580,164,rgba('#2a2f38'),r=4)
    return cv.out()
def jet_top(col='#8d98a8',w=800,h=500):
    cv=Cv(w,h);dk=mix(col,'#000000',.3)
    cv.P([(30,250),(160,236),(700,232),(780,250),(700,268),(160,264)],rgba(col))
    cv.P([(300,240),(560,60),(620,60),(540,244)],rgba(dk));cv.P([(300,260),(560,440),(620,440),(540,256)],rgba(dk))
    cv.P([(700,244),(780,170),(790,174),(752,248)],rgba(dk));cv.P([(700,256),(780,330),(790,326),(752,252)],rgba(dk))
    cv.E(150,243,260,257,rgba('#35516e'));cv.P([(780,246),(800,250),(780,254)],rgba('#e8a050'))
    return cv.out()
def parachute(col='#d8d0b8',w=520,h=700):
    cv=Cv(w,h);
    cv.P([(30,230),(60,110),(160,40),(260,20),(360,40),(460,110),(490,230),(380,190),(260,210),(140,190)],rgba(col))
    for i,x in enumerate([60,140,260,380,470]):cv.Ln([(x,225 if i in(0,4) else 205),(260,520)],rgba('#e8e4d8',200),2.5)
    for k,(a,b) in enumerate([(60,110),(160,40),(260,20),(360,40),(460,110)]):pass
    cv.Ln([(160,40),(150,200)],rgba(mix(col,'#000000',.2)),3);cv.Ln([(360,40),(370,200)],rgba(mix(col,'#000000',.2)),3)
    cv.Rr(236,520,284,600,rgba('#5d6b46'),r=14);cv.E(238,490,282,534,rgba('#d9a77c'))
    cv.Ln([(240,600),(228,660)],rgba('#5d6b46'),14);cv.Ln([(280,600),(292,660)],rgba('#5d6b46'),14)
    cv.Ln([(240,540),(210,490)],rgba('#5d6b46'),12);cv.Ln([(280,540),(310,490)],rgba('#5d6b46'),12)
    return cv.out()
def bus_side(col='#c0392b',col2='#f1c40f',w=900,h=330):
    cv=Cv(w,h);cv.Rr(20,40,880,260,rgba(col),r=22);cv.Rr(20,150,880,190,rgba(col2));cv.Rr(20,196,880,206,rgba('#1c8f5b'))
    cv.Rr(20,236,880,262,rgba('#2b2b30'),r=6)
    for i in range(8):cv.Rr(60+i*95,66,140+i*95,140,rgba('#2a3c52'),r=8);cv.E(80+i*95,86,108+i*95,130,rgba('#16202e'))
    cv.Rr(780,60,872,150,rgba('#3d566e'),r=10)
    for x in (170,700):cv.E(x-48,222,x+48,318,rgba('#14141a'));cv.E(x-20,250,x+20,290,rgba('#8a8f9a'))
    cv.E(850,170,880,196,rgba('#ffe9a0'));
    for i in range(6):cv.T(60+i*60,152,'*',26,rgba('#c0392b'))
    return cv.out()
def tonga(w=600,h=380):
    cv=Cv(w,h);
    cv.Rr(150,170,470,240,rgba('#7a4a2a'),r=10);cv.P([(170,170),(250,90),(430,90),(460,170)],rgba('#b3322a'))
    cv.Rr(250,100,430,170,rgba('#2a1a14'),r=6)
    cv.E(180,230,300,350,rgba('#2a2018'));cv.E(205,255,275,325,rgba('#8a7a60'))
    for a in range(0,360,45):
        cv.Ln([(240,290),(240+35*math.cos(math.radians(a)),290+35*math.sin(math.radians(a)))],rgba('#2a2018'),3)
    cv.Ln([(460,200),(530,215)],rgba('#3a2a1c'),8)
    # horse
    cv.Rr(520,150,590,220,rgba('#5a3a28'),r=16);cv.P([(580,150),(615,110),(640,120),(618,170)],rgba('#5a3a28'));cv.E(600,102,650,130,rgba('#5a3a28'))
    for x in (530,570):cv.Rr(x,210,x+12,290,rgba('#5a3a28'),r=4)
    return cv.out()
def train(w=2600,h=300,col='#4a5a6a'):
    cv=Cv(w,h);x=40
    cv.Rr(x,60,x+520,250,rgba('#2a2e36'),r=14);cv.Rr(x+380,30,x+470,70,rgba('#1c1f26'),r=6);cv.Rr(x+40,100,x+160,170,rgba('#e8c060'),r=6);x+=540
    for k in range(4):
        cv.Rr(x,70,x+520,250,rgba(col),r=10);
        for i in range(5):cv.Rr(x+30+i*95,100,x+105+i*95,170,rgba('#e8d9a0'),r=6)
        cv.Rr(x,176,x+520,186,rgba('#c0392b'));x+=530
    for xx in range(40,w,150):cv.E(xx,236,xx+44,286,rgba('#111'))
    return cv.out()
def truck(col='#6b7a52',w=700,h=320):
    cv=Cv(w,h);cv.Rr(40,70,470,250,rgba(col),r=10);cv.Rr(40,70,470,98,rgba(mix(col,'#000000',.3)),r=6)
    cv.Rr(470,110,660,250,rgba(mix(col,'#ffffff',.1)),r=16);cv.Rr(540,128,640,190,rgba('#1c2a3a'),r=8)
    for x in (130,330,560):cv.E(x-44,214,x+44,302,rgba('#14141a'));cv.E(x-18,240,x+18,276,rgba('#7a7f8a'))
    return cv.out()
def jeep(col='#5d6b46',w=520,h=260):
    cv=Cv(w,h);cv.Rr(30,90,490,190,rgba(col),r=12);cv.Rr(150,40,420,92,rgba(mix(col,'#000000',.25)),r=8);cv.Rr(170,52,400,92,rgba('#243246'),r=4)
    for x in (120,400):cv.E(x-40,150,x+40,230,rgba('#14141a'));cv.E(x-16,174,x+16,206,rgba('#7a7f8a'))
    cv.E(470,120,495,146,rgba('#ffe9a0'));return cv.out()
# ---------- objects ----------
def obj_compass(w=420):
    cv=Cv(w,w);c=w/2;cv.E(10,10,w-10,w-10,rgba('#2a2f38'));cv.E(34,34,w-34,w-34,rgba('#e8e2cf'))
    for a in range(0,360,15):
        x0=c+(c-44)*math.cos(math.radians(a));y0=c+(c-44)*math.sin(math.radians(a));x1=c+(c-62)*math.cos(math.radians(a));y1=c+(c-62)*math.sin(math.radians(a));cv.Ln([(x0,y0),(x1,y1)],rgba('#333'),2)
    cv.T(c,50,'N',34,rgba('#a8281e'),anchor='ma')
    return cv.out()
def compass_needle(w=420):
    cv=Cv(w,w);c=w/2;cv.P([(c,60),(c+16,c),(c-16,c)],rgba('#c0392b'));cv.P([(c,w-60),(c+16,c),(c-16,c)],rgba('#e8e8e8'));cv.E(c-10,c-10,c+10,c+10,rgba('#222'));return cv.out()
def obj_idcard(w=520,h=330,txt='POW'):
    cv=Cv(w,h);cv.Rr(0,0,w,h,rgba('#d8d2b8'),r=18);cv.Rr(0,0,w,70,rgba('#3a5a3a'),r=18);cv.Rr(0,40,w,70,rgba('#3a5a3a'))
    cv.T(24,14,'PRISONER OF WAR',34,rgba('#f5f0dc'));cv.Rr(26,100,170,260,rgba('#9a9a9a'),r=8);cv.E(60,120,136,196,rgba('#6a6a6a'));cv.Rr(40,200,156,260,rgba('#6a6a6a'),r=16)
    for i in range(5):cv.Rr(200,110+i*30,480-i*30,124+i*30,rgba('#6a6258'),r=4)
    return cv.out()
def obj_note(w=360,h=130,col='#6aa84f'):
    cv=Cv(w,h);cv.Rr(0,0,w,h,rgba(col),r=8);cv.Rr(8,8,w-8,h-8,rgba(mix(col,'#000000',.25)),r=4);cv.Rr(10,10,w-10,h-10,rgba(col),r=4);cv.E(w/2-34,h/2-34,w/2+34,h/2+34,rgba(mix(col,'#000000',.2)));cv.T(24,22,'5',44,rgba(mix(col,'#000000',.45)));cv.T(w-24,h-60,'5',44,rgba(mix(col,'#000000',.45)),anchor='ra');return cv.out()
def obj_knife(w=360,h=70):
    cv=Cv(w,h);cv.Rr(0,22,130,48,rgba('#3a2a1c'),r=10);cv.P([(130,18),(350,30),(350,40),(130,52)],rgba('#c8ced6'));cv.P([(130,18),(350,30),(130,32)],rgba('#e8edf2'));return cv.out()
def obj_fork(w=360,h=90):
    cv=Cv(w,h);cv.Rr(0,34,200,56,rgba('#aab2bc'),r=10);cv.Rr(190,18,230,72,rgba('#aab2bc'),r=8)
    for i in range(4):cv.Rr(220,18+i*16,350,26+i*16,rgba('#aab2bc'),r=4)
    return cv.out()
def obj_scissors(w=300,h=240):
    cv=Cv(w,h);cv.Ln([(60,190),(240,30)],rgba('#c8ced6'),14);cv.Ln([(60,50),(240,200)],rgba('#aab2bc'),14);cv.E(10,160,80,230,rgba('#c0392b'));cv.E(10,20,80,90,rgba('#c0392b'));cv.E(28,178,62,212,rgba('#00000000'));return cv.out()
def obj_phone(w=380,h=320):
    cv=Cv(w,h);cv.Rr(20,150,360,300,rgba('#1c1c22'),r=26);cv.E(110,176,270,288,rgba('#34343e'));cv.E(150,206,230,262,rgba('#1c1c22'))
    cv.Rr(0,70,380,130,rgba('#101014'),r=28);cv.E(-10,60,80,160,rgba('#101014'));cv.E(300,60,390,160,rgba('#101014'));return cv.out()
def obj_atlas(w=520,h=380):
    cv=Cv(w,h);cv.Rr(0,0,w,h,rgba('#e8dcb8'),r=6);cv.Rr(w/2-3,0,w/2+3,h,rgba('#b8a878'))
    r=R(5)
    for k in range(2):
        ox=24+k*w/2
        cv.P([(ox+10,60),(ox+120,30),(ox+210,70),(ox+190,160),(ox+230,250),(ox+110,330),(ox+30,230)],rgba(['#a9c98a','#c9b98a'][k]))
        cv.Ln([(ox+40,80),(ox+80,150),(ox+60,220)],rgba('#4a7aa8'),4)
    return cv.out()
def obj_news(w=520,h=380):
    cv=Cv(w,h);cv.Rr(0,0,w,h,rgba('#e8e2d0'),r=4);cv.Rr(20,20,w-20,80,rgba('#2a2a2a'));cv.T(w/2,28,'DAILY NEWS',40,rgba('#e8e2d0'),anchor='ma')
    for i in range(10):cv.Rr(24,110+i*24,w/2-12 if i<7 else w-24,120+i*24,rgba('#7a756a'))
    cv.Rr(w/2+12,110,w-24,200,rgba('#8a8a8a'));return cv.out()
def obj_bulb(w=200,h=300):
    cv=Cv(w,h);cv.Ln([(100,0),(100,120)],rgba('#222'),4);cv.Rr(84,110,116,150,rgba('#4a4a4a'),r=4);cv.E(60,140,140,230,rgba('#ffe9a0'));return cv.out()
def obj_chart_cup(w=160,h=160):
    cv=Cv(w,h);cv.P([(30,50),(130,50),(118,140),(42,140)],rgba('#e8e4d8'));cv.Rr(30,50,130,62,rgba('#c8a45a'));cv.Ln([(130,70),(160,80),(130,110)],rgba('#e8e4d8'),8);return cv.out()
def obj_sign(txt,w=620,h=240,col='#c8bfa0'):
    cv=Cv(w,h);cv.Rr(0,0,w,h,rgba(col),r=10);cv.Rr(12,12,w-12,h-12,rgba('#2a2a2a'),r=6);cv.Rr(16,16,w-16,h-16,rgba(col),r=4);cv.T(w/2,h/2-34,txt,56,rgba('#1c1c1c'),anchor='ma');return cv.out()
def obj_cap(w=240,h=130):
    cv=Cv(w,h);cv.E(10,20,230,140,rgba('#e8e4d6'));cv.Rr(0,60,w,100,rgba('#b8a888'),r=12);return cv.out()
def obj_bars(w=1920,h=1080,n=14):
    cv=Cv(w,h,ss=1)
    for i in range(n):x=(i+.5)*w/n;cv.Rr(x-8,0,x+8,h,rgba('#101216'))
    cv.Rr(0,100,w,126,rgba('#101216'));cv.Rr(0,h-160,w,h-134,rgba('#101216'));return cv.out()
def obj_barbed(w=2400,h=120):
    cv=Cv(w,h);r=R(3);cv.Ln([(0,40),(w,40)],rgba('#14161a'),4);cv.Ln([(0,80),(w,80)],rgba('#14161a'),4)
    for x in range(30,w,60):
        for y in (40,80):cv.Ln([(x-10,y-10),(x+10,y+10)],rgba('#14161a'),3);cv.Ln([(x-10,y+10),(x+10,y-10)],rgba('#14161a'),3)
    return cv.out()
def obj_fan(w=500):
    cv=Cv(w,w);c=w/2
    for a in (0,120,240):
        ang=math.radians(a);cv.P([(c,c),(c+230*math.cos(ang-.18),c+230*math.sin(ang-.18)),(c+230*math.cos(ang+.18),c+230*math.sin(ang+.18))],rgba('#2a2a30'))
    cv.E(c-26,c-26,c+26,c+26,rgba('#555'));return cv.out()
def obj_gate(w=1200,h=700):
    cv=Cv(w,h);cv.Rr(0,300,160,h,rgba('#6a4a3a'));cv.Rr(w-160,300,w,h,rgba('#6a4a3a'));cv.Rr(0,250,w,310,rgba('#8a5a42'));
    for i in range(14):cv.Rr(170+i*68,320,185+i*68,h,rgba('#2a2a30'))
    cv.Rr(w/2-30,60,w/2+30,250,rgba('#6a4a3a'));return cv.out()
def obj_flagpole(h=600):
    cv=Cv(60,h);cv.Rr(24,0,32,h,rgba('#2a2a2a'));return cv.out()
def hand(col='#d9a77c',w=220,h=120):
    cv=Cv(w,h);cv.Rr(0,34,150,86,rgba(col),r=24);cv.Rr(130,30,210,50,rgba(col),r=10);cv.Rr(136,48,214,66,rgba(col),r=10);cv.Rr(130,66,206,84,rgba(col),r=10);cv.Rr(0,20,40,100,rgba('#5d6b46'),r=6);return cv.out()
def bed_side(w=620,h=260,col='#6a5a4a'):
    cv=Cv(w,h);cv.Rr(10,120,w-10,150,rgba('#3a3228'),r=6);cv.Rr(20,100,w-20,126,rgba(col),r=8);cv.Rr(24,70,150,110,rgba('#d8d2c0'),r=14)
    cv.Rr(14,150,34,h,rgba('#2a241c'));cv.Rr(w-34,150,w-14,h,rgba('#2a241c'));return cv.out()
def lump_dummy(w=420,h=110):
    cv=Cv(w,h);cv.E(0,10,w,h,rgba('#6a6a52'));cv.E(10,0,100,70,rgba('#d9a77c'));return cv.out()
