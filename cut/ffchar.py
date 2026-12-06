# FaithvsFact-style full-body jointed characters (solid angular flat shapes, FK skeleton, auto-grounded)
import cairo,math
def hx(h,a=1):
    h=h.lstrip('#');return (int(h[0:2],16)/255,int(h[2:4],16)/255,int(h[4:6],16)/255,a)
def dk(c,k=0.74):return (c[0]*k,c[1]*k,c[2]*k,c[3] if len(c)>3 else 1)
def lt(c,k=1.18):return (min(1,c[0]*k+0.03),min(1,c[1]*k+0.03),min(1,c[2]*k+0.03),c[3] if len(c)>3 else 1)
SKIN={'a':hx('c99a72'),'b':hx('a9724b'),'c':hx('8a5a3a'),'d':hx('d3a883')}
COST={
 'flight':dict(top=hx('6f7a4a'),pant=hx('5d6840'),shoe=hx('2a2220')),
 'green':dict(top=hx('3f6a4a'),pant=hx('3f6a4a'),shoe=hx('2a2220')),
 'brown':dict(top=hx('b69a6a'),pant=hx('2f4f86'),shoe=hx('2a2220')),
 'teal':dict(top=hx('2f7f86'),pant=hx('7a5a3a'),shoe=hx('2a2220')),
 'khaki':dict(top=hx('a08a5a'),pant=hx('8a7a50'),shoe=hx('2a2220')),
 'white':dict(top=hx('e8e2d2'),pant=hx('d8d0bc'),shoe=hx('6a4a2a')),
 'officer':dict(top=hx('7a7a44'),pant=hx('4a4a34'),shoe=hx('1a1616')),
 'clerk':dict(top=hx('e8e4da'),pant=hx('3a3a44'),shoe=hx('1a1616')),
}
# cast: skin, costume, hair colour, extras
CASTF={
 'parulkar':dict(skin='b',cost='flight',hair=hx('1e1715'),stache=True),
 'grewal':dict(skin='b',cost='flight',hair=hx('1e1715'),stache=True,turban=hx('2a3a6a'),beard=True),
 'harish':dict(skin='a',cost='flight',hair=hx('2a1d18'),glasses=True,curly=True),
 'parulkar_p':dict(skin='b',cost='green',hair=hx('1e1715'),stache=True),
 'grewal_p':dict(skin='b',cost='brown',hair=hx('1e1715'),stache=True,turban=hx('2a3a6a'),beard=True),
 'harish_p':dict(skin='a',cost='teal',hair=hx('2a1d18'),glasses=True,curly=True),
 'guard':dict(skin='b',cost='khaki',hair=hx('1e1715'),stache=True,cap=hx('6a5a3a')),
 'officer':dict(skin='d',cost='officer',hair=hx('2a2a2a'),stache=True,beret=hx('3a4a3a')),
 'clerk':dict(skin='b',cost='clerk',hair=hx('1e1a1a'),stache=True,glasses=True),
 'villager':dict(skin='c',cost='white',hair=hx('2a2220'),stache=True,turban=hx('b8a888')),
 'indian':dict(skin='b',cost='white',hair=hx('1e1715'),stache=True),
}
L=dict(thigh=96,shin=92,foot=34,torso=122,neck=12,head=36,ua=70,fa=64,hand=17)
def lim(c,p0,p1,w0,w1,col,rim=None):
    dx,dy=p1[0]-p0[0],p1[1]-p0[1];d=math.hypot(dx,dy) or 1;nx,ny=-dy/d,dx/d
    c.move_to(p0[0]+nx*w0/2,p0[1]+ny*w0/2);c.line_to(p1[0]+nx*w1/2,p1[1]+ny*w1/2);c.line_to(p1[0]-nx*w1/2,p1[1]-ny*w1/2);c.line_to(p0[0]-nx*w0/2,p0[1]-ny*w0/2);c.close_path();c.set_source_rgba(*col);c.fill()
    c.arc(p1[0],p1[1],w1/2,0,6.3);c.set_source_rgba(*col);c.fill()
    if rim:
        c.move_to(p0[0]+nx*w0/2,p0[1]+ny*w0/2);c.line_to(p1[0]+nx*w1/2,p1[1]+ny*w1/2);c.set_source_rgba(*rim);c.set_line_width(3);c.stroke()
def pt(o,ang,ln):  # ang degrees from straight down, positive = forward(+x)
    a=math.radians(ang);return (o[0]+math.sin(a)*ln,o[1]+math.cos(a)*ln)
def ptup(o,ang,ln):  # from straight up
    a=math.radians(ang);return (o[0]+math.sin(a)*ln,o[1]-math.cos(a)*ln)
# pose: pelvis (px,py), torso angle from up (+ forward lean), head tilt, legs [(hip,knee)], arms [(sh,el)] angles from down; hold prop in front hand
def P(**k):
    d=dict(px=0,py=0,lean=0,head=0,fl=(0,0),bl=(0,0),fa=(0,0),ba=(0,0),face=0);d.update(k);return d
def mix(a,b,k):
    o={}
    for kk in a:
        if isinstance(a[kk],tuple):o[kk]=tuple(a[kk][i]+(b[kk][i]-a[kk][i])*k for i in range(len(a[kk])))
        else:o[kk]=a[kk]+(b[kk]-a[kk])*k
    return o
STAND=P(fa=(8,10),ba=(-6,6))
def anim(act,t,x=0,speed=1.0):
    s=math.sin
    if act=='stand' or act=='talk':
        b=s(t*1.8)*1.2;return P(py=b,fa=(6+s(t*1.5)*2,12),ba=(-6,8),head=s(t*0.9)*1.5)
    if act in('walk','sneak','run'):
        per=(1.15 if act=='sneak' else 0.9 if act=='walk' else 0.55)/speed;ph=(t/per)*6.283
        A={'walk':30,'sneak':22,'run':44}[act];lean={'walk':3,'sneak':20,'run':16}[act];kb={'walk':34,'sneak':46,'run':70}[act]
        s1=s(ph);s2=s(ph+3.1416)
        def leg(sv,cs):
            hip=sv*A;knee=max(0,-cs)*kb+6 if sv*0+cs<0 else 6;return (hip,knee)
        c1=math.cos(ph);c2=math.cos(ph+3.1416)
        fl=(s1*A,(max(0,-c1)*kb)+5);bl=(s2*A,(max(0,-c2)*kb)+5)
        ar=A*0.8
        return P(py=-abs(s(ph))*(5 if act!='run' else 10)*-1,lean=lean,fl=fl,bl=bl,fa=(s2*ar+4,16+(20 if act=='run' else 0)),ba=(s1*ar-4,16+(20 if act=='run' else 0)),head=-lean*0.5)
    if act=='crouch':return P(lean=38,py=0,fl=(70,100),bl=(52,92),fa=(30,40),ba=(15,50),head=-20)
    if act=='crawl':
        ph=(t/1.3)*6.283
        return P(lean=82,py=0,fl=(8+s(ph)*40,30+max(0,s(ph+1))*45),bl=(-6+s(ph+3.14)*40,20+max(0,s(ph+4))*45),fa=(60+s(ph+3.14)*42,22),ba=(55+s(ph)*42,22),head=-62)
    if act=='hold':return P(fa=(88,70),ba=(-6,10),head=6)
    if act=='point':return P(fa=(95,6),ba=(-6,10),lean=3)
    if act=='handsup':return P(fa=(160,10),ba=(155,10),head=-4)
    if act=='sad':return P(lean=10,fa=(5,10),ba=(-8,8),head=22,py=2)
    if act=='think':return P(fa=(150,125),ba=(-6,10),head=8)
    if act=='guard':return P(fa=(15,70),ba=(10,70),lean=-2)
    if act=='slump':return P(lean=22,fa=(10,20),ba=(5,20),head=28,fl=(8,10),bl=(-4,10))
    if act=='angry':return P(fa=(30,100),ba=(-30,100),lean=6,head=4+s(t*9)*1.5)
    return P()
def solve(p):
    pel=(p['px'],p['py'])
    th=p['lean'];
    ne=ptup(pel,th,L['torso']);hd=ptup(ne,th+p['head'],L['neck']+L['head']*0.9)
    sh=ptup(pel,th,L['torso']-14)
    def legp(h,k):
        hip=pt(pel,h,L['thigh']);kn=pt(hip,h-k,L['shin']);ft=pt(kn,h-k+ (k*0.0)+0,0);return hip,kn
    def leg(hk):
        h,k=hk;kn=pt(pel,h,L['thigh']);an=pt(kn,h-k,L['shin']);toe=(an[0]+L['foot'],an[1]+4);return kn,an,toe
    def arm(sa):
        a1,a2=sa;el=pt(sh,a1,L['ua']);wr=pt(el,a1+a2,L['fa']);hd_=pt(wr,a1+a2,L['hand']);return el,wr,hd_
    return dict(pel=pel,ne=ne,hd=hd,sh=sh,fl=leg(p['fl']),bl=leg(p['bl']),fa=arm(p['fa']),ba=arm(p['ba']),p=p)
def ground_off(S):
    ys=[S['fl'][2][1],S['bl'][2][1],S['fl'][1][1],S['bl'][1][1]]
    ys+= [S['hd'][1]+40, S['fa'][2][1],S['ba'][2][1]] if S['p']['lean']>60 else []
    return max(ys)
def draw_head(c,S,cf,cs,flip=False):
    hx_,hy=S['hd'];r=L['head'];skin=SKIN[cf['skin']];ang=math.radians(S['p']['lean']+S['p']['head'])
    c.save();c.translate(hx_,hy);c.rotate(ang)
    # neck
    c.rectangle(-8,r*0.5,16,24);c.set_source_rgba(*dk(skin,0.8));c.fill()
    # head shape (angular jaw)
    c.move_to(-r*0.86,-r*0.2);c.curve_to(-r*0.86,-r*1.0,r*0.86,-r*1.0,r*0.9,-r*0.2);c.line_to(r*0.7,r*0.55);c.line_to(r*0.2,r*0.98);c.line_to(-r*0.45,r*0.85);c.line_to(-r*0.85,r*0.3);c.close_path();c.set_source_rgba(*skin);c.fill()
    # shade back half
    c.move_to(-r*0.86,-r*0.2);c.curve_to(-r*0.86,-r*1.0,-r*0.2,-r*1.0,-r*0.2,-r*0.9);c.line_to(-r*0.1,r*0.9);c.line_to(-r*0.45,r*0.85);c.line_to(-r*0.85,r*0.3);c.close_path();c.set_source_rgba(*dk(skin,0.84));c.fill()
    # ear
    c.arc(-r*0.1,r*0.05,r*0.17,0,6.3);c.set_source_rgba(*dk(skin,0.8));c.fill()
    # hair / headwear
    if cf.get('turban'):
        tc=cf['turban'];c.move_to(-r*1.0,-r*0.1);c.curve_to(-r*1.1,-r*1.5,r*1.0,-r*1.7,r*1.0,-r*0.25);c.curve_to(r*0.7,-r*0.5,-r*0.5,-r*0.5,-r*1.0,-r*0.1);c.set_source_rgba(*tc);c.fill()
        c.move_to(-r*0.9,-r*0.55);c.curve_to(-r*0.2,-r*0.95,r*0.5,-r*0.9,r*0.95,-r*0.5);c.set_source_rgba(*lt(tc,1.5));c.set_line_width(3);c.stroke()
    elif cf.get('cap'):
        tc=cf['cap'];c.move_to(-r*0.95,-r*0.2);c.curve_to(-r*0.95,-r*1.2,r*0.95,-r*1.2,r*0.95,-r*0.2);c.close_path();c.set_source_rgba(*tc);c.fill();c.rectangle(-r*0.1,-r*0.3,r*1.25,r*0.14);c.set_source_rgba(*dk(tc,0.8));c.fill()
    elif cf.get('beret'):
        tc=cf['beret'];c.move_to(-r*1.0,-r*0.25);c.curve_to(-r*0.9,-r*1.3,r*1.1,-r*1.3,r*1.0,-r*0.3);c.close_path();c.set_source_rgba(*tc);c.fill()
    else:
        hc=cf['hair']
        if cf.get('curly'):
            for i in range(7):
                a=-3.0+i*0.5;c.arc(math.cos(a)*r*0.8,math.sin(a)*r*0.85-r*0.15,r*0.33,0,6.3)
            c.set_source_rgba(*hc);c.fill()
        else:
            c.move_to(-r*0.92,r*0.0);c.curve_to(-r*1.0,-r*1.25,r*0.95,-r*1.2,r*0.95,-r*0.35);c.line_to(r*0.5,-r*0.5);c.curve_to(r*0.1,-r*0.7,-r*0.4,-r*0.5,-r*0.55,-r*0.2);c.line_to(-r*0.7,r*0.3);c.close_path();c.set_source_rgba(*hc);c.fill()
    # face features (facing right)
    ex=r*0.42;ey=-r*0.06
    c.arc(ex,ey,r*0.12,0,6.3);c.set_source_rgba(0.96,0.94,0.9,1);c.fill();c.arc(ex+r*0.04,ey,r*0.065,0,6.3);c.set_source_rgba(0.08,0.06,0.05,1);c.fill()
    c.move_to(ex-r*0.2,ey-r*0.22);c.line_to(ex+r*0.2,ey-r*0.2);c.set_source_rgba(*cf['hair']);c.set_line_width(4);c.stroke()
    if cf.get('glasses'):
        c.arc(ex,ey,r*0.2,0,6.3);c.set_source_rgba(0.1,0.08,0.06,1);c.set_line_width(3);c.stroke()
    if cf.get('stache'):
        c.move_to(r*0.05,r*0.3);c.curve_to(r*0.4,r*0.18,r*0.75,r*0.3,r*0.86,r*0.4);c.curve_to(r*0.6,r*0.5,r*0.3,r*0.44,r*0.05,r*0.3);c.set_source_rgba(*cf['hair']);c.fill()
    if cf.get('beard'):
        c.move_to(-r*0.4,r*0.45);c.curve_to(-r*0.2,r*1.25,r*0.5,r*1.25,r*0.75,r*0.5);c.curve_to(r*0.4,r*0.75,0,r*0.7,-r*0.4,r*0.45);c.set_source_rgba(*cf['hair']);c.fill()
    c.restore()
def draw_char(c,name,x,y,t,act='stand',sc=1.0,flip=False,prop=None,speed=1.0,act2=None,k=0.0,lt_=0.0,alpha=1.0,tint=None):
    cf=CASTF[name];co=COST[cf['cost']];p=anim(act,t,x,speed)
    if act2:p=mix(p,anim(act2,t,x,speed),max(0,min(1,k)))
    S=solve(p);go=ground_off(S)
    c.save();c.translate(x,y);c.scale(-sc if flip else sc,sc);c.translate(0,-go)
    skin=SKIN[cf['skin']];top=co['top'];pant=co['pant'];shoe=co['shoe']
    # contact shadow
    c.save();c.translate(0,go);c.scale(1,0.14);c.arc(0,0,95 if p['lean']<60 else 190,0,6.3);c.set_source_rgba(0,0,0,0.28);c.fill();c.restore()
    def leg(Lg,shade_k):
        kn,an,toe=Lg;pel=S['pel']
        lim(c,pel,kn,34,26,dk(pant,shade_k));lim(c,kn,an,26,20,dk(pant,shade_k*0.96))
        c.move_to(an[0]-8,an[1]-6);c.line_to(toe[0]+6,toe[1]-2);c.line_to(toe[0]+6,toe[1]+8);c.line_to(an[0]-12,an[1]+8);c.close_path();c.set_source_rgba(*dk(shoe,shade_k+0.15));c.fill()
    def arm(A,shade_k,front):
        el,wr,hd=A;sh=S['sh']
        lim(c,sh,el,26,22,dk(top,shade_k));lim(c,el,wr,22,17,dk(top,shade_k*0.97));
        c.arc(hd[0],hd[1],11,0,6.3);c.set_source_rgba(*dk(skin,shade_k+0.1));c.fill()
    # back limbs
    arm(S['ba'],0.72,False);leg(S['bl'],0.72)
    # torso (tunic) angular
    pel=S['pel'];ne=S['ne'];th=math.radians(S['p']['lean']);nx,ny=math.cos(th),math.sin(th)
    def tp(u,v):return (pel[0]+nx*u+math.sin(th)*v*-1+0,pel[1]+ny*0+0)
    c.save();c.translate(*pel);c.rotate(th)
    c.move_to(-32,10);c.line_to(-40,-L['torso']*0.55);c.line_to(-30,-L['torso']+4);c.line_to(30,-L['torso']+4);c.line_to(40,-L['torso']*0.55);c.line_to(34,10);c.line_to(38,60);c.line_to(-36,62);c.close_path()
    c.set_source_rgba(*top);c.fill()
    c.move_to(-32,10);c.line_to(-40,-L['torso']*0.55);c.line_to(-30,-L['torso']+4);c.line_to(-4,-L['torso']+4);c.line_to(-8,62);c.line_to(-36,62);c.close_path();c.set_source_rgba(*dk(top,0.8));c.fill()
    c.move_to(6,-L['torso']+6);c.line_to(10,52);c.set_source_rgba(*dk(top,0.62));c.set_line_width(2.5);c.stroke()
    c.rectangle(-34,4,70,10);c.set_source_rgba(*dk(top,0.6));c.fill()
    c.restore()
    draw_head(c,S,cf,co,flip)
    leg(S['fl'],1.0);arm(S['fa'],1.0,True)
    if prop:
        hd=S['fa'][2]
        if prop=='compass':
            c.save();c.translate(hd[0]+14,hd[1]-6);c.arc(0,0,22,0,6.3);c.set_source_rgba(*hx('b08a3a'));c.fill();c.arc(0,0,17,0,6.3);c.set_source_rgba(*hx('f1e6c8'));c.fill();c.rotate(math.sin(t*1.7)*0.4);c.move_to(0,-15);c.line_to(4,0);c.line_to(-4,0);c.close_path();c.set_source_rgba(*hx('c83a2a'));c.fill();c.restore()
        elif prop=='map':
            c.save();c.translate(hd[0]+22,hd[1]-30);c.rectangle(-26,-34,52,70);c.set_source_rgba(*hx('e6dba8'));c.fill();c.move_to(-18,22);c.line_to(-6,4);c.line_to(8,-6);c.line_to(18,-24);c.set_source_rgba(0.1,0.08,0.05,1);c.set_line_width(3);c.stroke();c.arc(8,-6,5,0,6.3);c.set_source_rgba(*hx('c8321e'));c.stroke();c.restore()
        elif prop=='knife':
            c.save();c.translate(hd[0],hd[1]);c.rotate(0.6);c.rectangle(0,-3,38,6);c.set_source_rgba(*hx('c9ccd2'));c.fill();c.restore()
    c.restore()
