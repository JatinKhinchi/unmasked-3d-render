import sys,os,re,math
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
from assets import *
import bpy
PREVIEW=len(sys.argv)>sys.argv.index('--')+1 and sys.argv[sys.argv.index('--')+1]=='preview' if '--' in sys.argv else False
# ---------- timing ----------
tt=[0, 2.7, 5.4, 10.5, 18.2, 20.8, 23.9, 28.6, 35.9, 38.8, 43.4, 46.8, 54.9]  # estimated sentence times (s)
F=lambda s:int(round(s*FPS))+1
print('timing',tt)
import time;T0=time.time()
bpy.ops.wm.read_factory_settings(use_empty=True)
world((0.012,0.02,0.045),0.6)
cam=camera()
OX={'A':0,'B':300,'C':600,'D':900,'E':1200,'F':1500,'G':1800}
terminal_ext(OX['A']);terminal_int(OX['B']);agent=counter_set(OX['C'])
print('A done',time.time()-T0,flush=True)
# ---- people in terminal B ----
cols=[(0.5,0.1,0.1),(0.1,0.25,0.45),(0.4,0.35,0.2),(0.15,0.4,0.2),(0.5,0.45,0.4),(0.35,0.1,0.3),(0.1,0.1,0.1)]
tB0,tB1=F(tt[2]),F(tt[3]);
for i in range(34):
    x=OX['B']+R.uniform(-9,9);y0=R.uniform(26,36);y1=y0-R.uniform(20,32)
    pt=person((x,y0,0),R.choice(cols),h=R.uniform(1.6,1.86),rot=math.pi,suitcase=R.random()<0.55)
    walk(pt,tB0,tB1,(x,y0,0),(x+R.uniform(-2,2),y1,0))
for i in range(10):
    x=OX['B']+R.uniform(-9,9);y0=R.uniform(9,14);y1=y0+R.uniform(14,20)
    pt=person((x,y0,0),R.choice(cols),h=R.uniform(1.6,1.86),rot=0,suitcase=R.random()<0.5)
    walk(pt,tB0,tB1,(x,y0,0),(x,y1,0))
# ---- Cooper walking to counter (C) ----
cp=cooper((OX['C']-4,-2,0),rot=0)
tC0,tC1=F(tt[3]),F(tt[4])
walk(cp[:5],tC0,tC1,(OX['C']-1.5,-3,0),(OX['C']-0.2,6.4,0))
print('people done',time.time()-T0,flush=True)
# ---- plane D (tarmac) ----
gnd=mat('tar',(0.1,0.1,0.11),0.8);cube((OX['D'],0,-0.1),(220,180,0.1),gnd,bevel=0)
pl,stairD=plane727((OX['D'],0,2.1),(0,0,math.radians(8)))
for i in range(6):
    x=OX['D']+R.uniform(-90,90);y=R.uniform(-70,-35);cyl((x,y,5),0.12,10,mat('lamp',(0.05,0.05,0.05),0.5,0.7));sph((x,y,10.2),(0.5,0.5,0.3),mat('lampL',(1,0.75,0.4),0.3,emit=(1,0.7,0.35),es=16));point((x,y,9.8),9000,(1,0.7,0.4),0.5)
area((OX['D']-40,-60,28),(math.radians(55),0,math.radians(-30)),30000,50,(1,0.6,0.35));area((OX['D']+50,50,25),(math.radians(120),0,math.radians(140)),18000,40,(0.55,0.7,1))
# ---- E flight: night, clouds ----
plE,stE=plane727((OX['E'],0,0),(0,0,0))
cl=mat('cloud',(0.1,0.13,0.2),0.9)
cl_objs=[]
for i in range(70):
    o=sph((OX['E']+R.uniform(-130,130),R.uniform(-60,200),R.uniform(-60,-30)),(R.uniform(14,30),R.uniform(14,30),R.uniform(10,20)),cl);cl_objs.append(o)
area((OX['E']-20,0,60),(0,0,0),160000,80,(0.5,0.65,1.0))
spot((OX['E']+9,-60,14),(math.radians(80),0,math.radians(-20)),12000,math.radians(55),(1,0.6,0.4))
# jumper
jp=cooper((OX['E'],-18.0,-0.6),rot=0)
jroot=jp[0];
print('E done',time.time()-T0,flush=True)
# ---- F forest + search beams ----
forest(OX['F'])
beams=[]
for k in range(3):
    s=spot((OX['F']-30+k*30,-20,3),(math.radians(70),0,0),4e5,math.radians(12),(1,0.95,0.8),0.2);beams.append(s)
area((OX['F'],0,80),(0,0,0),120000,200,(0.35,0.5,0.9))
# ---- G river ----
river(OX['G'])
area((OX['G']+30,-60,25),(math.radians(70),0,math.radians(30)),50000,50,(1,0.62,0.35));area((OX['G'],0,60),(0,0,0),12000,200,(0.5,0.6,0.8))
boy=person((OX['G']+4,-8,0),(0.7,0.2,0.1),h=1.25,rot=math.radians(200))
for i in range(3):
    cube((OX['G']+4.6+0.35*i,-9.3+0.1*i,0.12),(0.17,0.08,0.05),mat('cash',(0.25,0.5,0.28),0.55,emit=(0.2,0.6,0.25),es=0.35),rot=(0,0,0.5*i))
# ---------- labels (parented to camera) ----------
def label(txt,pos,f0,f1,size=0.2,col=(1,1,1),es=4.0):
    size=min(size,0.17)
    pos=(0,max(min(pos[1],-0.3),-0.62),-4.0)
    t=text(txt,pos,size,col,rot=(0,0,0),es=es,name='L%d'%f0);t.parent=cam;t.rotation_euler=(0,0,0)
    bpy.context.view_layer.update();w=max(t.dimensions.x,0.3)
    bpy.ops.mesh.primitive_plane_add(location=(pos[0],pos[1]+size*0.12,pos[2]-0.02));p=bpy.context.object
    p.scale=((w+0.16)/2,size*0.78,1);p.parent=cam;p.rotation_euler=(0,0,0);p.data.materials.append(mat('pill',(0.01,0.012,0.02),0.9))
    for o in (t,p):
        full=tuple(o.scale)
        kf(o,'scale',f0-1,(0,0,0));kf(o,'scale',f0+6,full);kf(o,'scale',f1-6,full);kf(o,'scale',f1,(0,0,0))
    return t
bg=bpy.context.scene.world.node_tree.nodes['Background']
def sky(f,col,st):
    bg.inputs[0].default_value=(*col,1);bg.inputs[1].default_value=st
    bg.inputs[0].keyframe_insert('default_value',frame=f);bg.inputs[1].keyframe_insert('default_value',frame=f)
sky(1,(0.45,0.62,0.9),1.3);sky(F(tt[3])-1,(0.45,0.62,0.9),1.3);sky(F(tt[6]),(0.5,0.22,0.16),0.5);sky(F(tt[7]),(0.015,0.025,0.06),0.8);sky(F(tt[10]),(0.55,0.42,0.38),0.9)
# ---------- camera moves per shot ----------
def cut(f):  # make previous camera keys constant (hard cut)
    pass
A0,A1=1,F(tt[2])
# Shot A: crane down at airport
aim(cam,(OX['A']-50,-55,20),(OX['A'],8,3),30,A0)
aim(cam,(OX['A']-22,-26,3.4),(OX['A']+2,8,3.2),34,A1-1,fs=3.5)
label('24 NOVEMBER 1971',(0,-0.30,-1.6),F(1.2),F(tt[2]-0.3),0.12,(1,0.9,0.7))
label('2:50 PM  |  PORTLAND, USA',(0,-0.47,-1.6),F(2.0),F(tt[2]-0.3),0.1,(1,0.55,0.3))
# Shot B: terminal dolly through crowd
aim(cam,(OX['B']+0.5,-10,1.6),(OX['B'],30,1.7),28,tB0)
aim(cam,(OX['B']+1.2,5,1.7),(OX['B']-1,30,1.7),30,tB1-1)
# Shot C: counter
C1=F(tt[3]);C2=F(tt[4]);C3=F(tt[5]);C4=F(tt[6])
aim(cam,(OX['C']-3.2,-1.5,1.9),(OX['C']+0.2,8,1.4),30,C1)
aim(cam,(OX['C']-1.2,3.6,1.7),(OX['C'],8,1.3),30,C2-1)
# close-up on counter: money slides, ticket
cash=[cube((OX['C']-0.9+0.12*i,7.35,1.18),(0.17,0.38,0.012),mat('bill',(0.3,0.58,0.32),0.55),rot=(0,0,0.02*i)) for i in range(4)]
ticket=cube((OX['C']+0.3,7.5,1.15),(0.2,0.45,0.01),mat('tix',(0.92,0.9,0.85),0.6))
for i,o in enumerate(cash):
    kf(o,'location',C2,(OX['C']-2.4+0.1*i,7.35,1.18),'LINEAR');kf(o,'location',C2+14,(OX['C']-0.4+0.07*i,7.35,1.18+0.01*i))
kf(ticket,'location',C2,(OX['C']+3,7.5,1.15));kf(ticket,'location',C3,(OX['C']+3,7.5,1.15));kf(ticket,'location',C3+16,(OX['C']+0.3,7.5,1.15))
aim(cam,(OX['C']+2.6,2.4,1.9),(OX['C']-0.3,7.0,1.2),32,C2,fs=11)
aim(cam,(OX['C']+1.8,4.2,1.75),(OX['C']+0.1,7.3,1.15),40,C4-1,fs=11)
label('$20',(0,-0.3,-1.6),C2+4,C3,0.22,(0.5,1,0.55))
label('DAN COOPER',(0.0,-0.3,-1.6),C3+8,C4,0.17,(1,1,1))
# Shot D: plane tarmac orbit
D0=F(tt[6]);D1=F(tt[7])
aim(cam,(OX['D']-55,-40,6),(OX['D'],0,4),30,D0)
aim(cam,(OX['D']+48,-34,5),(OX['D'],0,5),34,D1-1)
label('NORTHWEST ORIENT',(0,-0.34,-1.6),D0+8,D1,0.13,(1,0.45,0.35))
label('FLIGHT 305',(0,-0.5,-1.6),D0+16,D1,0.1,(1,1,1))
# Shot E: night flight, airstair opens, jump
E0=F(tt[7]);E1=F(tt[8])
for i,o in enumerate(cl_objs):
    p=Vector(o.location);kf(o,'location',E0,tuple(p),'LINEAR');kf(o,'location',E1,(p.x,p.y-140,p.z),'LINEAR')
kf(plE,'rotation_euler',E0,(0,0,0));kf(plE,'rotation_euler',E1,(math.radians(-1),0,math.radians(1.5)))
stair=stE
kf(stair,'rotation_euler',E0,(0,0,0));kf(stair,'rotation_euler',E0+int((E1-E0)*0.45),(0,0,0));kf(stair,'rotation_euler',E0+int((E1-E0)*0.6),(math.radians(-62),0,0))
jr=jroot;jf0=E0+int((E1-E0)*0.7)
kf(jr,'location',E0,(OX['E'],-17.0,0.2));kf(jr,'location',jf0,(OX['E'],-17.0,0.2));kf(jr,'location',jf0+14,(OX['E'],-23,-0.8),'LINEAR');kf(jr,'location',E1,(OX['E'],-80,-60),'LINEAR')
kf(jr,'rotation_euler',jf0,(0,0,0));kf(jr,'rotation_euler',E1,(math.radians(180),0,math.radians(40)),'LINEAR')
kf(jr,'scale',E0,(1,1,1));kf(jr,'scale',E1,(1,1,1))
aim(cam,(OX['E']+10,-30,5),(OX['E'],-8,1),32,E0,fs=3.2)
aim(cam,(OX['E']+6,-36,2.5),(OX['E'],-22,-1),42,jf0,fs=2.5)
aim(cam,(OX['E']+4,-40,-4),(OX['E'],-40,-22),36,E1-1,fs=2.5)
label('$200,000',(0,-0.3,-1.6),E0+10,E0+int((E1-E0)*0.5),0.18,(0.5,1,0.55))
label('10,000 FT',(0,-0.48,-1.6),E0+30,E0+int((E1-E0)*0.7),0.14,(0.8,0.9,1))
# Shot F: forest, beams sweeping
F0=F(tt[8]);F1=F(tt[10])
aim(cam,(OX['F']-40,-80,50),(OX['F'],0,0),30,F0)
aim(cam,(OX['F']+30,-30,22),(OX['F'],0,1),34,F1-1)
for k,b in enumerate(beams):
    kf(b,'rotation_euler',F0,(math.radians(70),0,math.radians(-25+k*10)));kf(b,'rotation_euler',(F0+F1)//2,(math.radians(76),0,math.radians(25-k*8)));kf(b,'rotation_euler',F1,(math.radians(70),0,math.radians(-15+k*12)))
label('800+',(0.0,-0.3,-1.6),F0+int((F1-F0)*0.45),F1-8,0.35,(1,0.35,0.3))
label('SUSPECTS',(0.0,-0.5,-1.6),F0+int((F1-F0)*0.5),F1-8,0.13,(1,1,1))
# Shot G: river, 1980
G0=F(tt[10]);G1=F(tt[12])
aim(cam,(OX['G']-14,-26,3.5),(OX['G']+3,-8,0.5),35,G0)
aim(cam,(OX['G']+3.2,-12.2,0.8),(OX['G']+4.6,-9.2,0.15),55,G1-1,fs=2.0)
label('1980',(0.0,-0.3,-1.6),G0+10,G1-4,0.3,(1,0.85,0.5))
label('?',(0.0,-0.3,-1.6),G1-40,G1,0.7,(1,1,1))
# constant interpolation for camera cuts: set keyframes for cam location/rotation constant between shot boundaries
CUTS={A1-1,tB1-1,C2-1,C4-1,D1-1,E1-1,F1-1}
def _fcs(a):
    if hasattr(a,'fcurves'):return a.fcurves
    out=[]
    for l in a.layers:
        for st in l.strips:
            for cb in st.channelbags:out+=list(cb.fcurves)
    return out
for ad in (cam.animation_data,cam.data.animation_data):
    if ad and ad.action:
        for fc in _fcs(ad.action):
            for kp in fc.keyframe_points:
                if int(round(kp.co[0])) in CUTS: kp.interpolation='CONSTANT'
import bpy as _b
def _look():
    v=_b.context.scene.view_settings
    for l in ('AgX - High Contrast','High Contrast'):
        try: v.look=l;break
        except Exception: pass
setup_render(res=(960,540) if PREVIEW else (1920,1080),samples=16 if PREVIEW else 64,engine='EEVEE',frames=(1,F(tt[12])))
bpy.context.scene.render.filepath='/tmp/f_'
_look()
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(os.path.dirname(os.path.abspath(__file__)),'part01.blend'))
print('SAVED frames',F(tt[12]))
