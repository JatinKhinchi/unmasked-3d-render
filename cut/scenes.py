from props import *
POSE_L=['idle','hips','cross','think','shrug','hold','present','sad']
def C(n,x,s=1.25,pose='idle',expr='neutral',flip=False,g=(),e=(),talk=(),y=FEET,sil=False):
    return dict(n=n,x=x,s=s,pose=pose,expr=expr,flip=flip,g=list(g),e=list(e),talk=list(talk),y=y,sil=sil,dx=0)
def pose_at(ch,lt):
    cur=ch['pose']
    for tt,p in ch['g']:
        if lt>=tt:
            kk=ease((lt-tt)/0.45)
            if kk<1:return cur,p,kk
            cur=p
    return cur,None,0
def expr_at(ch,lt):
    ex=ch['expr']
    for tt,x in ch['e']:
        if lt>=tt:ex=x
    return ex
def draw_char(c,ch,t,lt,seed):
    c.save();c.translate(ch['x']+ch.get('dx',0)*lt,ch['y']+ch.get('dy',0));c.scale(ch['s'],ch['s'])
    c.save();c.scale(1,0.16);c.arc(0,0,110,0,6.3);c.set_source_rgba(0,0,0,0.22);c.fill();c.restore()
    p1,p2,k=pose_at(ch,lt);ex=expr_at(ch,lt);blink=((t+seed*1.37)%3.6)<0.13
    if ch.get('walk'):c.translate(0,-abs(math.sin(t*5+seed))*10);c.rotate(math.sin(t*5+seed)*0.025)
    if int(lt*8)%2==0 and ch.get('talk'):
        EXPR['_talk']=dict(EXPR[ex]);EXPR['_talk']['mouth_o']=True;ex='_talk'
    character(c,ch['n'],t,p1,ex,blink,ch['flip'],p2,k,seed);c.restore()
# ---------------- backgrounds: fn(c,t,lt,v)
def mood_of(v,tods=('dusk','day','gold','night')):return MOODS[tods[v%len(tods)]]
def bg_storm(c,t,lt,v):
    m=MOODS['night'];sky(c,m);
    g=cairo.LinearGradient(0,0,0,700);g.add_color_stop_rgba(0,0.05,0.06,0.12,0.8);g.add_color_stop_rgba(1,0,0,0,0);c.set_source(g);c.paint()
    skyline(c,780,m,t,True);skyline(c,820,m,t)
    for x in range(-100,W,330):house(c,x+(v*47)%200,640,170,170,'2a2a40','1a1a2a')
    ground(c,'2a2e3a',830);rain(c,t,220);flash(c,t,v)
def bg_camp(c,t,lt,v):
    m=MOODS['night'];sky(c,m);stars(c,0.5);sun(c,1500-(v*130)%900,180,46,m,True)
    ridge(c,700,'1c2448',200,v+3,t*2);ground(c,'2a2e34',820)
    brick(c,-40,560,W+80,260,'5a4a44',v+2);rrect(c,-40,540,W+80,26,0);fs(c,hexc('3a2e26'))
    barbed(c,-40,W+40,520,t);barbed(c,-40,W+40,498,t)
    tower(c,300+(v*500)%1300,t)
    for x in range(0,W,300):rrect(c,x,520,14,50,3);fs(c,hexc('2a2a30'),2)
def bg_cell(c,t,lt,v):
    wall(c,hexc('7a6a58') if v%2 else hexc('6a7058'),hexc('4a3e34'),820)
    brick(c,0,0,W,820,['7a5a48','6a6a58','806a56'][v%3],v)
    ground(c,'4a4038',820)
    bars(c,740+(v%3)*80,170,300,260,6)
    glow(c,890+(v%3)*80,300,90,(0.7,0.8,1),0.35,4)
    # bunk
    for xb in(120,1500):
        rrect(c,xb,640,300,18,4);fs(c,hexc('5a4a3a'));rrect(c,xb,740,300,18,4);fs(c,hexc('5a4a3a'))
        for dx in(0,276):rrect(c,xb+dx,640,12,180,3);fs(c,hexc('4a3a2a'),2)
        rrect(c,xb+10,620,120,24,10);fs(c,hexc('c8c0a8'))
    glow(c,960,40,40,(1,0.85,0.5),0.4,6);rrect(c,945,0,30,40,4);fs(c,hexc('ffe9a0'))
def bg_solitary(c,t,lt,v):
    c.set_source_rgba(*hexc('1c1a1e'));c.paint();brick(c,300,100,1320,720,'4a4040',v+7);ground(c,'2a2428',820)
    glow(c,960,120,60,(1,0.85,0.5),0.5,7);rrect(c,945,60,30,50,4);fs(c,hexc('ffe9a0'))
    bars(c,1400,260,150,190,3)
def bg_road(c,t,lt,v,veh='bus',tod=0):
    m=mood_of(v+tod);hills(c,t,m,v+1,700)
    ground(c,'6a5a48' if m is not MOODS['night'] else '2a2a34',760)
    c.rectangle(-300,820,W+600,H);c.set_source_rgba(*hexc('4a4a50') if m is not MOODS['night'] else hexc('26262e'));c.fill();c.move_to(-300,820);c.line_to(W+300,820);stroke(c,3)
    for i in range(-2,14):rrect(c,(i*220-t*400)%(W+440)-220,940,110,12,4);c.set_source_rgba(0.95,0.85,0.5,0.8);c.fill()
    x=700+math.sin(t*0.5)*40
    {'bus':bus,'truck':truck,'jeep':jeep,'tonga':tonga}[veh](c,x if veh!='tonga' else 820,940,t,1.35 if veh!='tonga' else 1.2)
    if m is MOODS['night'] or v%2:
        g=cairo.LinearGradient(x+260,900,x+900,900);g.add_color_stop_rgba(0,1,0.95,0.7,0.5);g.add_color_stop_rgba(1,1,0.95,0.7,0);c.move_to(x+260,880);c.line_to(x+1000,800);c.line_to(x+1000,980);c.close_path();c.set_source(g);c.fill()
def bg_trail(c,t,lt,v):
    m=mood_of(v+1);hills(c,t,m,v+4,740);ground(c,['6a7048','8a7a50','50603e'][v%3],760)
    for x in range(-200,W+300,260):
        xx=(x-t*30)%(W+500)-200;c.move_to(xx,780);c.line_to(xx+4,740);stroke(c,3,hexc('3a3a24'))
    if v%2:
        for x in range(0,W,110):rrect(c,(x-t*60)%(W+200)-100,830,80,10,3);fs(c,hexc('7a7a80'),2.2)
def bg_jets(c,t,lt,v,n=2,flak=False):
    m=mood_of(v);sky(c,m);sun(c,500+(v*370)%1000,300,80,m)
    for k in range(3):cloud(c,(k*700-t*(40+k*20))%(W+500)-250,160+k*180+(v*37)%90,1.2+k*0.4,(1,1,1,0.5))
    ridge(c,980,m['far'],200,v+5,t*5);
    fl=(v%2==1)
    for i in range(n):
        x=((t*(260+i*40)+i*340)%(W+700))-300;x=W-x if fl else x
        y=300+i*170+math.sin(t*1.2+i)*18;exhaust(c,x,y,t+i,fl);jet(c,x,y,0.8,fl,col=['8a96a8','a0a8b0','7a8690'][i%3])
    if flak:
        for k in range(10):puff(c,300+k*160+(v*53)%90,260+(k*97)%420,t,(k*0.37)%2.6+0.2,50)
def bg_air_hit(c,t,lt,v):
    bg_jets(c,t,lt,v,1,True)
    x=300+lt*180;y=500+lt*60
    # smoking jet
    jet(c,x,y,0.9,False,tilt=0.35)
    for i in range(10):
        k=(t*1.5+i/10)%1;c.arc(x-100-k*300,y-k*60+40+i*3,16+k*40,0,6.3);c.set_source_rgba(0.12,0.1,0.1,0.8*(1-k));c.fill()
def bg_eject(c,t,lt,v):
    m=mood_of(v+1);sky(c,m);sun(c,1300,260,80,m)
    for k in range(3):cloud(c,(k*700-t*30)%(W+500)-250,160+k*200,1.3,(1,1,1,0.5))
    ridge(c,960,m['far'],200,v+3,t*3);ground(c,'7a7a4a',900)
    yy=220+ease(lt/6.0)*340;xx=900+math.sin(t*1.3)*60
    parachute(c,xx,yy,1.0);c.save();c.translate(xx,yy+90);c.scale(0.55,0.55);c.rotate(math.sin(t*1.3)*0.1)
    character(c,'parulkar' if v%3==0 else 'grewal' if v%3==1 else 'harish',t,'up','shock',False,False,None,0,v);c.restore()
def bg_airfield(c,t,lt,v):
    m=mood_of(v+1);hills(c,t,m,v+6,700);ground(c,'5a5a60',780)
    rrect(c,150,520,360,260,6);fs(c,hexc('6a7a6a'));poly(c,[(130,520),(330,430),(530,520)]);fs(c,hexc('55645a'))
    for i,xx in enumerate((700,1100,1500)):jet(c,xx+math.sin(t*0.4+i)*6,740,0.75,v%2==1,'96a0ae')
    for x in range(0,W,160):rrect(c,x,900,90,10,3);c.set_source_rgba(1,1,1,0.6);c.fill()
def bg_village(c,t,lt,v):
    m=mood_of(v+2);hills(c,t,m,v+8,700);ground(c,'8a7a54',770)
    for i,x in enumerate((60,520,1020,1500)):house(c,x,560+(i%2)*20,260,210-(i%2)*20,['b89a6a','a88a5a','c8aa7a','98805a'][i],['6a4a2c','5a3a24'][i%2],True,i%2==0)
    for x in(420,940,1400,1800):
        rrect(c,x,520,18,250,4);fs(c,hexc('5a4a30'),2.2);c.arc(x+9,500,70,0,6.3);fs(c,hexc('4a7a3a'),2.6)
def bg_office(c,t,lt,v):
    wall(c,hexc('b8b098'),hexc('6a5a48'),820);ground(c,'6a5a48',820)
    rrect(c,120,150,200,260,0);fs(c,hexc('c8c0a8'),2.5)
    c.save();c.translate(1500,300);c.rotate(0.04*math.sin(t*0.5));rrect(c,-160,-120,320,190,6);fs(c,hexc('e8e0c8'));c.restore()
    for i in range(5):rrect(c,1360,200+i*28,280-(i%2)*70,8,3);c.set_source_rgba(0.5,0.45,0.4,1);c.fill()
    desk2(c,700,800,600);papers(c,800,796)
    rrect(c,1100,740,70,56,6);fs(c,hexc('2e3240'));c.arc(1135,720,22,0,6.3);fs(c,hexc('4a4a50'))
def bg_interrog(c,t,lt,v):
    c.set_source_rgba(*hexc('14121a'));c.paint();glow(c,960,100,80,(1,0.88,0.55),0.7,8)
    c.move_to(960,0);c.line_to(960,110);stroke(c,3);poly(c,[(900,140),(1020,140),(1000,100),(920,100)]);fs(c,hexc('4a5a4a'))
    g=cairo.LinearGradient(0,150,0,900);g.add_color_stop_rgba(0,1,0.9,0.6,0.28);g.add_color_stop_rgba(1,1,0.9,0.6,0);c.move_to(910,140);c.line_to(1010,140);c.line_to(1400,900);c.line_to(520,900);c.close_path();c.set_source(g);c.fill()
    ground(c,'2a2428',840);desk2(c,660,780,600);papers(c,760,776)
def bg_court(c,t,lt,v):
    wall(c,hexc('8a6a4a'),hexc('4a3a2a'),840);ground(c,'4a3a2a',840)
    rrect(c,500,420,920,360,8);fs(c,hexc('6a4228'));rrect(c,460,400,1000,34,8);fs(c,hexc('8a5a3a'))
    flag(c,200,360,t,'pk',1.0);flag(c,1700,360,t,'pk',1.0)
    icon(c,99,0,960,260,'scale',1.4)
def bg_border(c,t,lt,v):
    m=mood_of(v+1);hills(c,t,m,v+2,720);ground(c,'7a7a6a',760)
    c.rectangle(-300,780,W+600,60);c.set_source_rgba(*hexc('8a8a90'));c.fill()
    for xx,side in((520,0),(1400,1)):
        rrect(c,xx-70,420,140,400,6);fs(c,hexc('c8b890') if side==0 else hexc('d8c8a0'))
    c.move_to(520,420);c.curve_to(700,300,1220,300,1400,420);stroke(c,16,hexc('b8a880'))
    rrect(c,952,640,16,200,2);fs(c,hexc('c8c8cc'));rrect(c,600,670,360,16,3);fs(c,hexc('c83a2a'));rrect(c,960,670,360,16,3);fs(c,hexc('f0f0f0'))
    flag(c,260,380,t,'pk',1.1);flag(c,1560,380,t,'in',1.1)
def bg_train(c,t,lt,v):
    m=mood_of(v+1);hills(c,t,m,v+11,700);ground(c,'6a5a48',780)
    for i in range(-2,14):rrect(c,(i*120-t*500)%(W+240)-120,890,70,12,3);fs(c,hexc('4a3a2a'),2)
    c.rectangle(-300,860,W+600,10);c.set_source_rgba(0.3,0.3,0.34,1);c.fill()
    train(c,(t*140)%(W+1800)-200 if False else 1500+math.sin(t)*20,860,t,0.85)
def bg_bazaar(c,t,lt,v):
    m=mood_of(v);hills(c,t,m,v+14,640);ground(c,'8a7a5a',800)
    for i,x in enumerate((100,560,1020,1480)):
        rrect(c,x,520,330,250,6);fs(c,hexc('b09a6a'));cols=['c83a2a','2a7ac8','e8b82a','2a9a6a']
        for k in range(6):poly(c,[(x+k*55,430),(x+k*55+55,430),(x+k*55+55,520),(x+k*55,520)]);fs(c,hexc(cols[(k+i)%4]),2.2)
        for k in range(6):c.arc(x+30+k*50,700,16,0,6.3);fs(c,hexc(['d83a2a','e8a82a','6aa83a'][(k+i)%3]),2)
def bg_dig(c,t,lt,v):
    c.set_source_rgba(*hexc('201a18'));c.paint();brick(c,100,60,1720,900,'7a5440',v+4)
    r=min(1,lt/4.0);cx,cy=1000,520
    c.save();c.translate(cx,cy);c.scale(1,0.8);c.arc(0,0,40+r*120,0,6.3);c.restore();c.set_source_rgba(0.04,0.03,0.05,1);c.fill_preserve();stroke(c,5)
    for i in range(14):
        k=(t*0.8+i/14)%1;c.rectangle(cx-20+i*9+k*30,cy+120+k*140,8,8);c.set_source_rgba(0.7,0.6,0.5,1-k);c.fill()
    # tool
    c.save();c.translate(cx+160,cy-20);c.rotate(-0.5+math.sin(t*6)*0.08);rrect(c,0,-6,300,12,4);fs(c,hexc('b8bcc4'),2.4);c.restore()
def bg_plain(c,t,lt,v):
    from look import halo,rays,clouds
    m=MOODS[('dusk','gold','night','dusk','gold')[v%5]];hills(c,t,m,v+2,820);clouds(c,t,v);rays(c,t,W/2,H*0.45,10,0.07);halo(c,W/2,H*0.45,520,t,0.35);return
    pal=[('2e3a5a','0c1020'),('4a2028','12080a'),('2a4a3a','0a1810'),('3a2a4a','140c18'),('4a3a1e','120c06')][v%5];plain(c,*pal)
    for i in range(10):
        a=t*0.1+i*0.63;c.save();c.translate(W/2,H/2);c.rotate(a);c.rectangle(300,-4,900,8);c.set_source_rgba(1,1,1,0.04);c.fill();c.restore()
def bg_celeb(c,t,lt,v):
    m=MOODS['gold'];hills(c,t,m,v+3,720);ground(c,'7a7a5a',780)
    for i in range(6):flag(c,120+i*300+((v*40)%60),460+(i%2)*40,t+i,'in',0.9)
def bg_night_cell(c,t,lt,v):
    bg_cell(c,t,lt,v);c.set_source_rgba(0.02,0.03,0.08,0.45);c.paint()
BG=dict(storm=bg_storm,camp=bg_camp,cell=bg_cell,solitary=bg_solitary,road=bg_road,trail=bg_trail,jets=bg_jets,airhit=bg_air_hit,eject=bg_eject,airfield=bg_airfield,village=bg_village,office=bg_office,interrog=bg_interrog,court=bg_court,border=bg_border,train=bg_train,bazaar=bg_bazaar,dig=bg_dig,plain=bg_plain,celeb=bg_celeb,nightcell=bg_night_cell)
# ---------------- map (flat vector, cairo)
import json
GD=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','film','geo')
_G=None
def geo():
    global _G
    if _G:return _G
    C_=json.load(open(GD+'/countries.json'));A=json.load(open(GD+'/admin1.json'))
    def rings(g):
        if g['type']=='Polygon':return g['coordinates']
        if g['type']=='MultiPolygon':return [r for p in g['coordinates'] for r in p]
        return []
    cs=[];a1=[]
    for f in C_['features']:
        nm=f['properties'].get('NAME') or f['properties'].get('ADMIN','')
        for r in rings(f['geometry']):
            xs=[p[0] for p in r];ys=[p[1] for p in r]
            if max(xs)<55 or min(xs)>85 or max(ys)<18 or min(ys)>42:continue
            cs.append((nm,r,min(xs),max(xs),min(ys),max(ys)))
    for f in A['features']:
        if f['properties'].get('adm0_a3') not in('PAK','IND','AFG'):continue
        for r in rings(f['geometry']):
            xs=[p[0] for p in r];ys=[p[1] for p in r];a1.append((r,min(xs),max(xs),min(ys),max(ys)))
    _G=(cs,a1);return _G
LAND={'Pakistan':'3d6a9a','India':'2a3f60','Afghanistan':'30466a','China':'26344c','Iran':'24324a'}
CITY={'Rawalpindi':(73.06,33.6),'Peshawar':(71.57,34.01),'Lahore':(74.35,31.55),'Amritsar':(74.87,31.63),'Kabul':(69.17,34.53),'Islamabad':(73.05,33.69),'Attock':(72.26,33.9),'Murree':(73.39,33.91),'Wagah':(74.57,31.6),'Delhi':(77.2,28.6),'Torkham':(71.09,34.11)}
def bg_map(c,t,lt,v,dur=3.0,c0=(69.5,31.5,10.6),pins=(),pts=None,c1=None):
    cs,a1=geo();u=min(1,lt/max(dur,0.1))
    tgt=c1 or (c0[0],c0[1],min(c0[2],26));st=(lerp(c0[0],69.5,0.55),lerp(c0[1],31.5,0.55),10.6) if c1 is None else c0
    k=ease(min(1,u*1.05));lon=lerp(st[0],tgt[0],k);lat=lerp(st[1],tgt[1],k);ppd=math.exp(lerp(math.log(st[2]),math.log(tgt[2]),k))*10
    sx=ppd*math.cos(math.radians(31));sy=ppd
    g=cairo.LinearGradient(0,0,0,H);g.add_color_stop_rgba(0,*hexc('0c1c33'));g.add_color_stop_rgba(1,*hexc('16304f'));c.set_source(g);c.paint()
    P=lambda lo,la:((lo-lon)*sx+W/2,(lat-la)*sy+H/2)
    vx=W/2/sx;vy=H/2/sy
    def path(r):
        c.move_to(*P(*r[0]))
        for q in r[1:]:c.line_to(*P(*q))
        c.close_path()
    for nm,r,a,b,cc,d in cs:
        if b<lon-vx or a>lon+vx or d<lat-vy or cc>lat+vy:continue
        path(r);c.set_source_rgba(*hexc(LAND.get(nm,'1e2a3c')));c.fill()
    c.set_line_width(max(1,min(2,ppd/180)))
    for r,a,b,cc,d in a1:
        if b<lon-vx or a>lon+vx or d<lat-vy or cc>lat+vy:continue
        path(r);c.set_source_rgba(*hexc('4e688e'));c.stroke()
    for nm,r,a,b,cc,d in cs:
        if b<lon-vx or a>lon+vx or d<lat-vy or cc>lat+vy:continue
        path(r);c.set_source_rgba(*hexc('c8def8'));c.set_line_width(max(2,ppd/220+2));c.stroke()
    if ppd<260:
        for nm,lo,la,s in(('PAKISTAN',69.6,29.6,1),('INDIA',77.5,26.5,1),('AFGHANISTAN',66.2,33.8,.9),('CHINA',80,36,.8)):
            x,y=P(lo,la);text_c(c,nm,x,y,int(max(26,min(70,ppd*0.5))*s),(0.75,0.85,0.97,0.55))
    if ppd>=140:
        pn=[q[0] for q in pins];taken=[P(*CITY[q[0]]) for q in pins if q[0] in CITY] if False else [P(q[1],q[2]) for q in pins]
        for cn,(lo,la) in CITY.items():
            if cn in pn:continue
            x,y=P(lo,la)
            if 60<x<W-220 and 60<y<H-60 and all(abs(x-a)>150 or abs(y-b)>46 for a,b in taken):
                taken.append((x,y));c.arc(x,y,6,0,6.3);c.set_source_rgba(0.92,0.94,0.98,1);c.fill();font(c,28);c.move_to(x+14,y+8);c.set_source_rgba(0.8,0.85,0.92,1);c.show_text(cn)
    if pts:
        sp=[P(*q) for q in pts];seg=[math.hypot(sp[i+1][0]-sp[i][0],sp[i+1][1]-sp[i][1]) for i in range(len(sp)-1)];tot=sum(seg) or 1;goal=tot*ease(min(1,u*1.1));acc=0;last=sp[0]
        for i,Ls in enumerate(seg):
            n=max(1,int(Ls/26))
            for j in range(n):
                f0=j/n;f1=(j+0.62)/n
                if acc+Ls*f0>goal:break
                e=min(goal-acc,Ls*f1)/max(Ls,1e-6);a_=sp[i];b_=sp[i+1]
                c.move_to(a_[0]+(b_[0]-a_[0])*f0,a_[1]+(b_[1]-a_[1])*f0);last=(a_[0]+(b_[0]-a_[0])*e,a_[1]+(b_[1]-a_[1])*e);c.line_to(*last);c.set_source_rgba(1,0.8,0.24,1);c.set_line_width(8);c.stroke()
            acc+=Ls
        c.arc(last[0],last[1],13,0,6.3);fs(c,hexc('ffaa1e'),3)
    for nm,lo,la in pins:
        x,y=P(lo,la);k=back_out((lt-0.3)/0.3) if lt>0.3 else 0
        if k>0:
            rr=((lt-0.5)*0.9)%1;c.arc(x,y,14+rr*70,0,6.3);c.set_source_rgba(1,0.45,0.35,1-rr);c.set_line_width(3);c.stroke()
            c.save();c.translate(x,y);c.scale(S(k),S(k));poly(c,[(0,0),(-18,-44),(18,-44)]);fs(c,hexc('e8382c'));c.arc(0,-50,22,0,6.3);fs(c,hexc('e8382c'));c.arc(0,-50,8,0,6.3);fs(c,hexc('ffffff'),2);c.restore()
            c.save();c.translate(x+30,y-92);c.scale(S(k),S(k));rrect(c,-10,-22,len(nm)*20+30,44,12);fs(c,(1,1,1,1),3);text_c(c,nm,len(nm)*10+5,10,30,LINE);c.restore()
BG['map']=bg_map

def bg_hole(c,t,lt,v):
    bg_camp(c,t,lt,v);rain(c,t,160,0.4)
    c.save();c.translate(1050,700);c.scale(1,0.7);c.arc(0,0,48,0,6.3);c.restore();c.set_source_rgba(0.02,0.02,0.04,1);c.fill_preserve();stroke(c,4)
def bg_refugees(c,t,lt,v):
    bg_trail(c,t,lt,v+2)
BG['hole']=bg_hole;BG['refugees']=bg_refugees
GRADE=True
def bg_portrait(c,t,lt,v):
    m=MOODS[['dusk','gold','night'][v%3]];sky(c,m);sun(c,1300-(v*210)%700,380,110,m,v%3==2)
    ridge(c,880,m['far'],300,v+21,t*2);ridge(c,960,m['near'],200,v+23,t*4);ground(c,'4a3a3a',960)
BG['portrait']=bg_portrait
