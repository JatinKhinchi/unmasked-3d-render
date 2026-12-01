from eng import *
import hashlib
def S(svg,w,h,name):return svg2np(svg,w,h,name)
def hexrgb(c):return c
# ---------- characters ----------
def char_parts(skin='#e8b48a',hair='#2a1d16',jacket='#2c3342',pants='#1d2230',shirt='#f1f1ee',tie='#7a1f2b',shoe='#111',glasses=False,briefcase=False,hat=False,tag='c',dress=False):
    key=hashlib.md5(repr((skin,hair,jacket,pants,shirt,tie,shoe,glasses,briefcase,hat,dress)).encode()).hexdigest()[:8]
    P={}
    P['head']=S(f'''<svg xmlns="http://www.w3.org/2000/svg" width="120" height="130" viewBox="0 0 120 130"><defs>
<linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{skin}"/><stop offset="1" stop-color="#c58d68"/></linearGradient></defs>
<rect x="46" y="96" width="26" height="30" rx="8" fill="#c58d68"/>
<circle cx="58" cy="62" r="40" fill="url(#g)"/>
<ellipse cx="38" cy="66" rx="7" ry="10" fill="#c58d68"/>
<path d="M18 58 C16 20 52 8 80 20 C98 28 100 48 94 58 C86 40 60 34 40 40 C30 44 24 50 18 58Z" fill="{hair}"/>
{'<rect x="56" y="54" width="46" height="13" rx="6" fill="#0b0b0e"/><rect x="40" y="58" width="20" height="3" fill="#0b0b0e"/>' if glasses else '<circle cx="82" cy="60" r="3.2" fill="#2a1d16"/>'}
<path d="M98 70 L108 78 L98 80Z" fill="#c58d68"/><path d="M76 88 Q86 92 94 86" stroke="#8a4a3a" stroke-width="3" fill="none" stroke-linecap="round"/>
{'<path d="M10 40 Q58 -6 106 38 L100 46 Q58 14 16 46Z" fill="#1b1b22"/>' if hat else ''}</svg>''',120,130,'head'+key)
    P['torso']=S(f'''<svg xmlns="http://www.w3.org/2000/svg" width="100" height="150" viewBox="0 0 100 150"><defs>
<linearGradient id="j" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{jacket}"/><stop offset="1" stop-color="#000" stop-opacity=".35"/></linearGradient></defs>
<path d="M12 10 Q50 -4 88 10 L94 148 L6 148Z" fill="{jacket}"/><path d="M12 10 Q50 -4 88 10 L94 148 L6 148Z" fill="url(#j)"/>
{'<path d="M12 148 L6 148 L22 60 L78 60 L94 148Z" fill="'+jacket+'"/>' if dress else ''}
<path d="M38 6 L50 60 L62 6Z" fill="{shirt}"/><path d="M47 22 L53 22 L56 70 L50 78 L44 70Z" fill="{tie}"/>
<path d="M38 6 L50 40 L30 28Z" fill="#000" opacity=".25"/></svg>''',100,150,'torso'+key)
    P['arm']=S(f'''<svg xmlns="http://www.w3.org/2000/svg" width="40" height="140" viewBox="0 0 40 140"><defs>
<linearGradient id="a" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{jacket}"/><stop offset="1" stop-color="#000" stop-opacity=".4"/></linearGradient></defs>
<rect x="8" y="4" width="24" height="96" rx="11" fill="{jacket}"/><rect x="8" y="4" width="24" height="96" rx="11" fill="url(#a)"/>
<rect x="9" y="92" width="22" height="9" rx="3" fill="{shirt}"/><circle cx="20" cy="112" r="11" fill="{skin}"/>
{'<rect x="6" y="116" width="62" height="42" rx="5" fill="#3a2a1c"/><rect x="26" y="108" width="22" height="10" rx="4" fill="none" stroke="#222" stroke-width="3"/>' if briefcase else ''}</svg>''',72 if briefcase else 40,160 if briefcase else 140,'arm'+key)
    P['leg']=S(f'''<svg xmlns="http://www.w3.org/2000/svg" width="64" height="156" viewBox="0 0 64 156"><defs>
<linearGradient id="l" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{pants}"/><stop offset="1" stop-color="#000" stop-opacity=".4"/></linearGradient></defs>
<rect x="8" y="2" width="26" height="128" rx="11" fill="{pants}"/><rect x="8" y="2" width="26" height="128" rx="11" fill="url(#l)"/>
<path d="M6 128 L34 128 Q58 130 60 146 L60 152 L6 152Z" fill="{shoe}"/></svg>''',64,156,'leg'+key)
    P['arm0']=S(f'''<svg xmlns="http://www.w3.org/2000/svg" width="40" height="140" viewBox="0 0 40 140"><defs><linearGradient id="a" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{jacket}"/><stop offset="1" stop-color="#000" stop-opacity=".4"/></linearGradient></defs><rect x="8" y="4" width="24" height="96" rx="11" fill="{jacket}"/><rect x="8" y="4" width="24" height="96" rx="11" fill="url(#a)"/><rect x="9" y="92" width="22" height="9" rx="3" fill="{shirt}"/><circle cx="20" cy="112" r="11" fill="{skin}"/></svg>''',40,140,'arm0'+key)
    return P
def draw_char(fr,P,x,gy,t,walk=True,flip=False,scale=1.0,speed=6.0,phase=0.0,hold_case=False,bob=True,arm_front=None,lean=0.0,alpha=1.0,shadow=True):
    """x = world->screen x center, gy = screen ground y"""
    s=scale;ph=t*speed+phase
    sw=math.sin(ph) if walk else 0.0
    legA=34*sw;armA=-30*sw
    if arm_front is not None:armA=arm_front
    hb=abs(math.cos(ph))*6*s if (walk and bob) else 0
    f=-1 if flip else 1
    hipx=x;hipy=gy-146*s-hb
    def img(k):
        a=P[k]
        return cv2.flip(a,1) if flip else a
    def put(k,px,py,ox,oy,ang):  # ox,oy pivot within sprite (unflipped)
        a=P[k];w=a.shape[1]
        pv=(w-ox,oy) if flip else (ox,oy)
        blit(fr,img(k),px,py,s,ang*f,alpha,pv)
    if shadow:
        sh=np.zeros((40,220,4),np.uint8);cv2.ellipse(sh,(110,20),(100,14),0,0,360,(0,0,0,90),-1);sh=cv2.GaussianBlur(sh,(0,0),6)
        blit(fr,sh,x,gy,s,0,alpha)
    put('arm0',hipx-f*4*s,hipy-148*s+22*s,20,12,-armA)
    put('leg',hipx-f*2*s,hipy,21,6,-legA)
    put('torso',hipx,hipy-74*s,50,75,lean)
    put('leg',hipx+f*2*s,hipy,21,6,legA)
    put('head',hipx+f*6*s,hipy-148*s+6*s,58,118,lean*0.5)
    put('arm',hipx+f*4*s,hipy-148*s+22*s,20,12,armA)
