from engine import *
import random
FEET=1035
def R(s):return random.Random(s)
def ground(c,col,y=800,dark=None):
    g=cairo.LinearGradient(0,y,0,H);g.add_color_stop_rgba(0,*hexc(col));g.add_color_stop_rgba(1,*darker(hexc(col),0.6))
    c.rectangle(-400,y,W+800,H);c.set_source(g);c.fill();c.move_to(-400,y);c.line_to(W+400,y);stroke(c,3)
def ridge(c,base,col,amp,seed,sc=0,per=420):
    r=R(seed);pts=[];x=-300
    while x<W+400:pts.append((x,base-r.uniform(amp*0.3,amp)));x+=r.uniform(per*0.6,per)
    c.move_to(-300,base+400)
    for x,y in pts:c.line_to(x-sc,y)
    c.line_to(W+400,base+400);c.close_path();fs(c,hexc(col))
def hills(c,t,m,seed=1,base=780):
    sky(c,m);
    if m is MOODS['night']:stars(c);sun(c,300+seed*180%1200,170,50,m,True)
    else:sun(c,300+(seed*337)%1300,300+(seed*61)%180,70,m)
    cloud(c,200+t*8+seed*90,150,1.1,(*hexc(m['near'])[:3],0.45));cloud(c,1300+t*5,100+seed*10%60,1.3,(*hexc(m['near'])[:3],0.4))
    ridge(c,base-60,m['far'],260,seed,t*3);ridge(c,base,m['near'],180,seed+9,t*7,320)
def rain(c,t,n=170,a=0.5):
    r=R(5);c.set_source_rgba(0.8,0.88,1,a);c.set_line_width(2)
    for i in range(n):
        x=r.uniform(-100,W);y=(r.uniform(0,H)+t*r.uniform(900,1300))%(H+100)-50;sl=14
        c.move_to(x+(y*0.25)%60,y);c.line_to(x-sl*0.4+(y*0.25)%60,y+sl*2);c.stroke()
def flash(c,t,seed=1):
    k=(t*0.6+seed*0.37)%1.0
    if k<0.06:c.set_source_rgba(1,1,1,0.65*(1-k/0.06));c.paint()
def jet(c,x,y,s=1.0,flip=False,col='8a96a8',tilt=0.0):
    c.save();c.translate(x,y);c.scale(-s if flip else s,s);c.rotate(tilt)
    shade(c,lambda:(c.move_to(-130,0),c.curve_to(-60,-22,80,-24,170,0),c.curve_to(80,22,-60,22,-130,0),c.close_path()),lambda:c.rectangle(-140,4,320,30),hexc(col),darker(hexc(col)))
    shade(c,lambda:(c.move_to(20,6),c.line_to(-70,70),c.line_to(-40,70),c.line_to(70,8),c.close_path()),lambda:c.rectangle(-100,40,200,40),hexc(col),darker(hexc(col)))
    shade(c,lambda:(c.move_to(-110,-6),c.line_to(-150,-60),c.line_to(-124,-60),c.line_to(-76,-10),c.close_path()),lambda:c.rectangle(-160,-30,100,40),hexc(col),darker(hexc(col)))
    c.move_to(60,-14);c.curve_to(80,-34,110,-24,120,-8);c.close_path();fs(c,hexc('7ab8e0'))
    c.arc(-20,2,7,0,6.3);fs(c,hexc('e87a2a'),2);c.restore()
def exhaust(c,x,y,t,flip=False,s=1.0):
    sg=-1 if flip else 1
    for i in range(8):
        k=(t*2+i/8)%1;c.arc(x-sg*(150+k*260)*s,y+math.sin(i+t*3)*6,(6+k*26)*s,0,6.3);c.set_source_rgba(0.95,0.95,0.95,0.55*(1-k));c.fill()
def puff(c,x,y,t,t0,r=60):
    if t<t0:return
    k=(t-t0)/1.2
    if k>1:return
    for dx,dy,rr in((0,0,1),(26,-10,0.8),(-24,-6,0.7),(4,-30,0.7)):
        c.arc(x+dx*(0.5+k),y+dy*(0.5+k),r*rr*(0.4+k*0.8),0,6.3);c.set_source_rgba(0.25,0.22,0.22,0.8*(1-k));c.fill()
def parachute(c,x,y,s=1.0,col='e8e0c8'):
    c.save();c.translate(x,y);c.scale(s,s)
    for dx in(-70,-30,30,70):c.move_to(dx,-130);c.line_to(0,0);stroke(c,2,hexc('4a4034'))
    shade(c,lambda:(c.move_to(-110,-130),c.curve_to(-110,-260,110,-260,110,-130),c.curve_to(60,-150,-60,-150,-110,-130),c.close_path()),lambda:c.rectangle(10,-270,120,150),hexc(col),darker(hexc(col)))
    c.restore()
def flag(c,x,y,t,kind='in',s=1.0,pole=True):
    c.save();c.translate(x,y);c.scale(s,s)
    if pole:rrect(c,-4,-20,8,340,3);fs(c,hexc('5a4a3a'),2)
    wv=lambda xx:math.sin(t*3+xx*0.05)*7
    cols=[hexc('ff9933'),hexc('f6f2ea'),hexc('138808')] if kind=='in' else None
    if kind=='in':
        for i,col in enumerate(cols):
            c.move_to(0,i*34);
            for xx in range(0,181,15):c.line_to(xx,i*34+wv(xx))
            for xx in range(180,-1,-15):c.line_to(xx,i*34+34+wv(xx))
            c.close_path();fs(c,col,2)
        c.arc(90,51+wv(90),12,0,6.3);stroke(c,2,hexc('1a2a8a'))
    else:
        c.move_to(0,0)
        for xx in range(0,181,15):c.line_to(xx,wv(xx))
        for xx in range(180,-1,-15):c.line_to(xx,102+wv(xx))
        c.close_path();fs(c,hexc('0f6a3a'),2)
        c.rectangle(0,0,45,100);c.set_source_rgba(1,1,1,1);c.fill()
        c.arc(112,51,22,0,6.3);c.set_source_rgba(1,1,1,1);c.fill()
    c.restore()
def barbed(c,x0,x1,y,t=0):
    c.move_to(x0,y);c.line_to(x1,y);stroke(c,3,hexc('3a3a3e'))
    for x in range(int(x0),int(x1),34):c.move_to(x,y-8);c.line_to(x+12,y+8);c.move_to(x+12,y-8);c.line_to(x,y+8);stroke(c,2,hexc('3a3a3e'))
def brick(c,x,y,w,h,col='8a5a44',seed=3):
    rrect(c,x,y,w,h,0);fs(c,hexc(col),2.5);r=R(seed)
    for j in range(int(h//38)+1):
        for i in range(int(w//90)+2):
            xx=x+i*90-(45 if j%2 else 0);
            if x<xx+88 and xx<x+w and y+j*38<y+h:
                c.rectangle(max(x,xx),y+j*38,min(88,x+w-max(x,xx)),min(36,y+h-j*38));k=r.uniform(0.86,1.1);c.set_source_rgba(*(min(1,hexc(col)[0]*k),min(1,hexc(col)[1]*k),min(1,hexc(col)[2]*k),1));c.fill()
    rrect(c,x,y,w,h,0);stroke(c,3)
def bars(c,x,y,w,h,n=6,col='2a2a30'):
    rrect(c,x,y,w,h,6);c.set_source_rgba(0.05,0.07,0.14,1);c.fill();
    for i in range(n+1):rrect(c,x+i*(w-12)/n,y-6,12,h+12,4);fs(c,hexc(col),2.5)
    rrect(c,x-8,y-8,w+16,h+16,8);stroke(c,5,hexc('3a3a40'))
def tower(c,x,t,beam=True):
    rrect(c,x-60,300,120,60,4);fs(c,hexc('5a4a3a'));rrect(c,x-70,290,140,18,4);fs(c,hexc('3a2e26'))
    for dx in(-50,50):c.move_to(x+dx,360);c.line_to(x+dx*0.8,800);stroke(c,10,hexc('3a2e26'))
    if beam:
        a=math.sin(t*0.9)*0.35+0.15;c.save();c.translate(x,330);c.rotate(a+1.4)
        g=cairo.LinearGradient(0,0,900,0);g.add_color_stop_rgba(0,1,0.95,0.7,0.55);g.add_color_stop_rgba(1,1,0.95,0.7,0)
        c.move_to(0,0);c.line_to(1000,-120);c.line_to(1000,160);c.close_path();c.set_source(g);c.fill();c.restore()
def house(c,x,y,w,h,col,roof,win=True,flat=True):
    rrect(c,x,y,w,h,0);fs(c,hexc(col))
    if flat:c.rectangle(x-8,y-14,w+16,16);fs(c,hexc(roof))
    else:poly(c,[(x-10,y),(x+w/2,y-70),(x+w+10,y)]);fs(c,hexc(roof))
    if win:
        for i in range(max(1,int(w//90))):rrect(c,x+20+i*80,y+30,34,46,4);fs(c,hexc('f6d26a'),2.4)
    rrect(c,x+w/2-20,y+h-70,40,70,4);fs(c,hexc('6a4a2c'),2.4)
def bus(c,x,y,t,s=1.0,col='c8452a'):
    c.save();c.translate(x,y+math.sin(t*14)*2);c.scale(s,s)
    rrect(c,-230,-210,460,190,22);fs(c,hexc(col))
    for i in range(5):rrect(c,-200+i*80,-180,64,60,8);fs(c,hexc('bfe0f0'),2.5)
    rrect(c,-230,-60,460,16,0);c.set_source_rgba(0.95,0.8,0.3,1);c.fill()
    for wx in(-140,140):
        c.save();c.translate(wx,0);c.arc(0,0,40,0,6.3);fs(c,hexc('2a2a2e'));c.rotate(t*10);c.arc(0,0,18,0,6.3);fs(c,hexc('9a9aa4'),2);c.move_to(-18,0);c.line_to(18,0);stroke(c,2);c.restore()
    c.restore()
def truck(c,x,y,t,s=1.0,col='3a6a8a'):
    c.save();c.translate(x,y+math.sin(t*15)*2);c.scale(s,s)
    rrect(c,-260,-200,330,160,10);fs(c,hexc('b09a6a'));rrect(c,80,-170,150,130,16);fs(c,hexc(col));rrect(c,120,-150,80,50,8);fs(c,hexc('bfe0f0'),2.4)
    for wx in(-170,-70,150):
        c.save();c.translate(wx,-10);c.arc(0,0,38,0,6.3);fs(c,hexc('2a2a2e'));c.rotate(t*10);c.arc(0,0,16,0,6.3);fs(c,hexc('9a9aa4'),2);c.move_to(-16,0);c.line_to(16,0);stroke(c,2);c.restore()
    c.restore()
def jeep(c,x,y,t,s=1.0,col='5a6a3a'):
    c.save();c.translate(x,y+math.sin(t*16)*2);c.scale(s,s)
    rrect(c,-170,-130,340,100,18);fs(c,hexc(col));rrect(c,-40,-190,150,64,10);fs(c,hexc('bfe0f0'),2.4);rrect(c,-60,-130,10,60,3);fs(c,hexc(col))
    for wx in(-100,100):
        c.save();c.translate(wx,-24);c.arc(0,0,38,0,6.3);fs(c,hexc('2a2a2e'));c.rotate(t*10);c.arc(0,0,16,0,6.3);fs(c,hexc('9a9aa4'),2);c.move_to(-16,0);c.line_to(16,0);stroke(c,2);c.restore()
    c.restore()
def tonga(c,x,y,t,s=1.0):
    c.save();c.translate(x,y);c.scale(s,s)
    bob=math.sin(t*9)*3;c.translate(0,bob)
    rrect(c,-120,-130,240,70,10);fs(c,hexc('b8443a'));rrect(c,-100,-190,200,60,6);fs(c,hexc('d8c070'));
    c.arc(-60,-20,56,0,6.3);fs(c,hexc('6a4a2a'));c.rotate(0);
    for k in range(8):c.move_to(-60,-20);c.line_to(-60+56*math.cos(k*0.785+t*3),-20+56*math.sin(k*0.785+t*3));stroke(c,2)
    # horse
    shade(c,lambda:(c.move_to(150,-110),c.curve_to(230,-130,290,-100,290,-60),c.curve_to(290,-10,250,10,170,-10),c.close_path()),lambda:c.rectangle(140,-70,160,80),hexc('7a4a2a'),hexc('5e3820'))
    for lx in(180,260):
        c.move_to(lx,-10);c.line_to(lx+math.sin(t*9+lx)*16,50);stroke(c,10,hexc('5e3820'))
    shade(c,lambda:(c.move_to(270,-90),c.line_to(330,-150),c.line_to(350,-120),c.line_to(300,-60),c.close_path()),lambda:c.rectangle(280,-150,80,60),hexc('7a4a2a'),hexc('5e3820'))
    c.restore()
def train(c,x,y,t,s=1.0):
    c.save();c.translate(x,y);c.scale(s,s)
    for i in range(4):
        xx=-i*340;rrect(c,xx-150,-180,320,140,12);fs(c,hexc('4a6a8a') if i else hexc('3a4a5a'))
        for k in range(4):rrect(c,xx-120+k*70,-150,48,50,6);fs(c,hexc('f6d26a'),2.4)
    rrect(c,-170,-210,60,40,6);fs(c,hexc('3a3a40'))
    for i in range(16):c.arc(-i*85+60,-20,18,0,6.3);fs(c,hexc('2a2a2e'),2)
    c.restore()
def desk2(c,x,y,w=520):
    rrect(c,x,y,w,28,6);fs(c,hexc('8a5a3a'));rrect(c,x+30,y+28,28,160,4);fs(c,hexc('6a4228'));rrect(c,x+w-58,y+28,28,160,4);fs(c,hexc('6a4228'))
def papers(c,x,y):
    for i in range(3):c.save();c.translate(x+i*18,y-i*5);c.rotate(-0.08+i*0.08);rrect(c,0,-6,90,10,2);fs(c,hexc('f4efe0'),2);c.restore()
