from lib import *
import random
R=random.Random(11)
def plane727(loc=(0,0,0),rot=(0,0,0),lit=True):
    root=empty(loc,'plane');root.rotation_euler=rot
    wh=mat('pl_w',(0.82,0.83,0.85),0.25,0.6);red=mat('pl_r',(0.75,0.04,0.04),0.35,0.3);dk=mat('pl_d',(0.03,0.03,0.04),0.4,0.8)
    win=mat('pl_win',(1,0.85,0.55),0.4,emit=(1,0.8,0.5),es=3.5 if lit else 0.2)
    cyl((0,0,0),1.9,36,wh,rot=(math.pi/2,0,0),parent=root)
    cone((0,19.6,0),1.9,0.35,3.6,wh,rot=(-math.pi/2,0,0),parent=root)     # nose
    sph((0,20.9,0.3),(0.4,0.2,0.35),dk,parent=root)
    cone((0,-20.6,0.45),1.9,0.45,6.5,wh,rot=(math.pi/2,0,0),parent=root)   # tail cone
    cube((0,-21.5,5.1),(0.12,2.6,3.5),wh,rot=(math.radians(-18),0,0),parent=root)  # fin
    cube((0,-23.2,8.0),(3.5,1.1,0.1),wh,parent=root)                       # T-tail stab
    cube((0,-22.0,2.4),(0.02,2.2,0.35),red,parent=root)
    for s in(-1,1):
        w=cube((s*9,-1.5,-0.9),(8.5,2.4,0.14),wh,rot=(0,math.radians(-s*3),math.radians(-s*22)),parent=root)  # wing
        cyl((s*3.3,-17.5,1.4),0.75,3.4,dk,rot=(math.pi/2,0,0),parent=root)  # rear engines
        cyl((s*3.3,-15.8,1.4),0.82,0.4,wh,rot=(math.pi/2,0,0),parent=root)
        for k in range(26): cube((s*1.88,16-k*1.2,0.45),(0.02,0.14,0.18),win,bevel=0.01,parent=root)
    cyl((0,-22.5,4.2),0.8,3.2,dk,rot=(math.pi/2,0,0),parent=root)           # centre engine
    cube((0,-3,-0.3),(1.7,14,0.04),red,parent=root)
    cube((0,12.5,0.85),(1.88,0.7,0.2),dk,parent=root)                      # cockpit windows
    for y in (0,):
        stair=empty((0,-18.6,-0.9),'airstair');stair.parent=root
        cube((0,-1.2,0),(0.6,1.2,0.05),dk,parent=stair)
    # nav lights
    for s,c in((-1,(1,0.05,0.05)),(1,(0.05,1,0.1))):
        sph((s*17.2,-6,-1.0),(0.12,0.12,0.12),mat('nav%d'%s,c,0.3,emit=c,es=30),parent=root)
    return root,stair
def terminal_ext(ox=0):
    gnd=mat('gnd',(0.22,0.22,0.23),0.9);grass=mat('gr',(0.18,0.32,0.12),0.95);bld=mat('trm',(0.62,0.6,0.55),0.7);glass=mat('trg',(0.95,0.8,0.5),0.3,emit=(1,0.78,0.45),es=2.0)
    cube((ox,0,-0.1),(120,80,0.1),grass)
    cube((ox,-8,-0.04),(70,16,0.05),gnd)
    cube((ox,16,6),(32,7,6),bld)
    cube((ox,8.6,5.5),(31,0.15,3),glass)
    cube((ox,8,11.2),(34,10,0.4),mat('trm2',(0.3,0.3,0.32),0.6))
    cube((ox+20,4,2.5),(0.6,0.6,2.5),mat('pl',(0.7,0.7,0.7),0.5))
    t=text('PORTLAND  AIRPORT',(ox,8.0,12.4),1.3,(1,0.9,0.7),es=1.2,name='ap')
    cols=[(0.6,0.12,0.1),(0.12,0.3,0.45),(0.9,0.85,0.7),(0.25,0.4,0.2),(0.55,0.4,0.15)]
    for i in range(14):
        x=ox-28+i*4.4+R.uniform(-.6,.6);c=R.choice(cols);y=R.choice([-3,-6,-9])
        cube((x,y,0.55),(1.0,2.4,0.5),mat('c%s'%str(c),c,0.35,0.5),bevel=0.15)
        cube((x,y-0.2,1.15),(0.85,1.2,0.35),mat('cg',(0.05,0.07,0.1),0.1,0.6),bevel=0.12)
    for i in range(8):
        x=ox-30+i*8.5;cyl((x,-14,3.5),0.08,7,mat('lamp',(0.05,0.05,0.05),0.5,0.7));sph((x,-14,7.1),(0.28,0.28,0.18),mat('lampL',(1,0.75,0.4),0.3,emit=(1,0.7,0.35),es=14))
    # people dots near entrance
    for i in range(16):
        p=person((ox-14+R.uniform(0,28),R.uniform(1,7),0),R.choice([(0.5,0.1,0.1),(0.1,0.25,0.45),(0.4,0.35,0.2),(0.15,0.4,0.2),(0.5,0.45,0.4)]),h=R.uniform(1.6,1.85),rot=R.uniform(0,6.3),suitcase=R.random()<0.5)
    area((ox,-15,40),(0,0,0),30000,60,(1,0.9,0.78))
    area((ox-30,-30,16),(math.radians(60),0,math.radians(-30)),8000,30,(1,0.75,0.5))
def terminal_int(ox):
    fl=mat('fl',(0.55,0.5,0.42),0.35,0.1);wl=mat('wl',(0.75,0.72,0.65),0.8);cl=mat('cl',(0.9,0.9,0.85),0.8)
    cube((ox,10,-0.1),(24,28,0.1),fl);cube((ox,10,6.2),(24,28,0.1),cl);cube((ox,38,3),(24,0.2,3),wl);cube((ox-12,10,3),(0.2,28,3),wl)
    glass=mat('ig',(0.7,0.85,1),0.2,emit=(0.7,0.88,1),es=4.0)
    cube((ox+12,10,3),(0.15,28,2.2),glass)
    for i in range(7):
        y=-2+i*7;cube((ox,y,6.0),(5,0.5,0.06),mat('lt',(1,0.95,0.8),0.3,emit=(1,0.92,0.75),es=6))
    for i in range(10):
        y=-2+i*3.5;cube((ox-10.6,y,0.4),(0.5,1.4,0.4),mat('seat',(0.12,0.28,0.4),0.6),bevel=0.1);cube((ox-10.9,y,0.9),(0.15,1.4,0.5),mat('seat',(0.12,0.28,0.4),0.6),bevel=0.1)
    area((ox,12,5.4),(0,0,0),5000,18,(1,0.9,0.75));area((ox+11.5,10,3),(0,math.radians(-90),0),2500,12,(0.75,0.88,1))
def counter_set(ox):
    fl=mat('fl2',(0.4,0.38,0.34),0.35);wl=mat('wl2',(0.78,0.74,0.62),0.8)
    cube((ox,6,-0.1),(10,10,0.1),fl);cube((ox,12,3),(10,0.2,3),wl);cube((ox-10,6,3),(0.2,10,3),wl);cube((ox+10,6,3),(0.2,10,3),wl);cube((ox,6,6),(10,10,0.1),mat('c2',(0.88,0.88,0.84),0.8))
    cube((ox,8,0.55),(4.5,0.7,0.55),mat('cnt',(0.28,0.16,0.08),0.4),bevel=0.04)
    cube((ox,7.75,1.12),(4.5,0.75,0.04),mat('cnt2',(0.35,0.33,0.3),0.4))
    text('NORTHWEST ORIENT',(ox,11.6,4.2),0.6,(0.9,0.12,0.1),es=2.0,name='no')
    cube((ox,11.8,3.0),(2.6,0.05,0.12),mat('rr',(0.85,0.1,0.08),0.4,emit=(0.9,0.1,0.08),es=1.5))
    agent=person((ox+0.8,8.9,0),(0.1,0.2,0.35),rot=math.pi,h=1.7,skin=(0.7,0.5,0.4),hair=(0.45,0.3,0.1))
    area((ox,6,5.4),(0,0,0),3200,10,(1,0.92,0.78));area((ox-6,0,3.2),(math.radians(80),0,math.radians(-40)),1800,6,(1,0.9,0.8))
    return agent
def cooper(loc,rot=0,name='cooper'):
    root=empty(loc,name);root.rotation_euler=(0,0,rot)
    su=mat('csuit',(0.012,0.012,0.016),0.55);sk=mat('csk',(0.62,0.4,0.3),0.5);hr=mat('chr',(0.02,0.015,0.012),0.7);gl=mat('cgl',(0.004,0.004,0.006),0.08);sh=mat('csh',(0.82,0.82,0.8),0.6)
    parts={}
    legL=cyl((0.1,0,0.46),0.085,0.92,su,parent=root);legR=cyl((-0.1,0,0.46),0.085,0.92,su,parent=root)
    cube((0.1,-0.07,0.05),(0.07,0.17,0.05),mat('shoe',(0.02,0.015,0.012),0.25),parent=root);cube((-0.1,-0.07,0.05),(0.07,0.17,0.05),mat('shoe',(0.02,0.015,0.012),0.25),parent=root)
    sph((0,0,1.02),(0.2,0.14,0.14),su,parent=root);sph((0,0,1.34),(0.25,0.15,0.34),su,parent=root);sph((0,0,1.6),(0.34,0.14,0.085),su,parent=root)
    cube((0,-0.145,1.46),(0.085,0.012,0.17),sh,parent=root);cube((0,-0.158,1.42),(0.026,0.01,0.16),mat('ctie',(0.01,0.01,0.012),0.35),parent=root)
    cyl((0,0,1.66),0.05,0.06,sk,parent=root)
    HZ=1.81
    sph((0,0,HZ),(0.105,0.12,0.14),sk,parent=root);sph((0,-0.025,HZ-0.07),(0.095,0.105,0.09),sk,parent=root);sph((0,-0.108,HZ-0.02),(0.02,0.03,0.04),sk,parent=root)
    sph((0,0.01,HZ+0.055),(0.108,0.123,0.095),hr,parent=root);sph((0,0.055,HZ+0.015),(0.105,0.085,0.11),hr,parent=root)
    for s in(-1,1):
        cube((s*0.05,-0.108,HZ+0.005),(0.045,0.01,0.033),gl,bevel=0.01,parent=root)
    aL=cyl((0.31,0,1.28),0.05,0.62,su,parent=root);aR=cyl((-0.31,0,1.28),0.05,0.62,su,parent=root)
    case=cube((-0.4,-0.05,0.78),(0.17,0.05,0.12),mat('case',(0.12,0.07,0.04),0.4),parent=root)
    return root,legL,legR,aL,aR,case
def forest(ox,n=200,size=140):
    ground=mat('fg',(0.07,0.12,0.07),0.95);trunk=mat('tr',(0.12,0.08,0.05),0.9);leaf=mat('lf',(0.05,0.22,0.09),0.9)
    cube((ox,0,-0.2),(size,size,0.2),ground,bevel=0)
    for i in range(n):
        x=ox+R.uniform(-size*0.95,size*0.95);y=R.uniform(-size*0.95,size*0.95);h=R.uniform(10,22)
        cyl((x,y,h*0.15),0.4,h*0.3,trunk,v=8)
        for k in range(3):
            cone((x,y,h*(0.35+0.22*k)),h*(0.28-0.05*k),0.2,h*0.4,leaf,v=10)
def river(ox):
    sand=mat('sand',(0.55,0.47,0.34),0.95);water=mat('wat',(0.05,0.1,0.14),0.05,0.2)
    cube((ox,-20,-0.3),(60,40,0.3),sand,bevel=0);cube((ox,25,-0.25),(60,40,0.15),water,bevel=0)
    for i in range(60): sph((ox+R.uniform(-40,40),R.uniform(-30,0),0.08),(R.uniform(.2,.6),)*2+(0.25,),mat('rock%d'%(i%4),(0.25+0.05*(i%4),)*3,0.9))
    for i in range(60):
        x=ox+R.uniform(-55,55);y=R.uniform(40,100);cone((x,y,12),9,0.5,24,mat('lf',(0.03,0.13,0.05),0.9),v=8)
