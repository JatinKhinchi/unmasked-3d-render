# clean vector map kit (replaces map_route): crisp country polygons at any zoom, smooth camera, dashed route, pins
import json,os
from kits4 import *
import geomap as GM
_C=None
def load():
    global _C
    if _C: return _C
    C=json.load(open(os.path.join(GM.GD,'countries.json')));A=json.load(open(os.path.join(GM.GD,'admin1.json')))
    cs=[];a1=[]
    for f in C['features']:
        nm=f['properties'].get('NAME') or f['properties'].get('ADMIN','')
        for r in GM.rings(f['geometry']):
            r=np.array(r,np.float64)
            if r[:,0].max()<55 or r[:,0].min()>85 or r[:,1].max()<18 or r[:,1].min()>42:continue
            cs.append((nm,r,r[:,0].min(),r[:,0].max(),r[:,1].min(),r[:,1].max()))
    for f in A['features']:
        if f['properties'].get('adm0_a3') not in('PAK','IND','AFG'):continue
        for r in GM.rings(f['geometry']):
            r=np.array(r,np.float64);a1.append((r,r[:,0].min(),r[:,0].max(),r[:,1].min(),r[:,1].max()))
    _C=(cs,a1);return _C
LAND={'Pakistan':(52,86,128),'India':(38,56,84),'Afghanistan':(44,60,86),'China':(34,46,66),'Iran':(32,44,62)}
LABELS=[('PAKISTAN',69.6,29.6,1.0),('INDIA',77.5,26.5,1.0),('AFGHANISTAN',66.2,33.8,0.9),('CHINA',80,36,0.8),('IRAN',58.5,31,0.8)]
def clean_view(fr,clon,clat,ppd):
    cs,a1=load();k=math.cos(math.radians(31))
    sx=ppd*k;sy=ppd
    vx=W/2/sx;vy=H/2/sy;x0,x1,y0,y1=clon-vx,clon+vx,clat-vy,clat+vy
    fr[:]=np.array([14,26,44],np.float32)
    vgrad(fr,[(0,'#0c1c33'),(1,'#16304f')])
    def P(r):return np.stack([(r[:,0]-clon)*sx+W/2,(clat-r[:,1])*sy+H/2],1)
    for nm,r,a,b,c,d in cs:
        if b<x0 or a>x1 or d<y0 or c>y1:continue
        col=LAND.get(nm,(30,42,60));cv2.fillPoly(fr,[P(r).astype(np.int32)],col,cv2.LINE_AA)
    wa=max(1,int(min(2,ppd/180)))
    for r,a,b,c,d in a1:
        if b<x0 or a>x1 or d<y0 or c>y1:continue
        cv2.polylines(fr,[P(r).astype(np.int32)],True,(78,104,142),wa,cv2.LINE_AA)
    for nm,r,a,b,c,d in cs:
        if b<x0 or a>x1 or d<y0 or c>y1:continue
        cv2.polylines(fr,[P(r).astype(np.int32)],True,(200,222,250),max(2,int(ppd/220)+2),cv2.LINE_AA)
    # country names (only when wide)
    if ppd<260:
        for nm,lo,la,s in LABELS:
            x=(lo-clon)*sx+W/2;y=(clat-la)*sy+H/2
            if -200<x<W+200 and -100<y<H+100:
                im=textimg(nm,int(max(30,min(80,ppd*0.55))*s),(190,215,245));blit(fr,im,x,y,1,0,0.55)
    return sx,sy
def dash_route(fr,sp,prog,col,w):
    seg=[math.hypot(sp[i+1][0]-sp[i][0],sp[i+1][1]-sp[i][1]) for i in range(len(sp)-1)];tot=sum(seg) or 1;goal=tot*prog;acc=0;last=sp[0]
    for i,L_ in enumerate(seg):
        a=sp[i];b=sp[i+1];n=max(1,int(L_/26))
        for j in range(n):
            f0=j/n;f1=(j+0.62)/n
            if acc+L_*f0>goal:return a if False else last
            e=min(goal-acc,L_*f1)/max(L_,1e-6)
            p0=(a[0]+(b[0]-a[0])*f0,a[1]+(b[1]-a[1])*f0);p1=(a[0]+(b[0]-a[0])*e,a[1]+(b[1]-a[1])*e)
            cv2.line(fr,(int(p0[0]),int(p0[1])),(int(p1[0]),int(p1[1])),col,w,cv2.LINE_AA);last=p1
        acc+=L_
    return last
@kit
def map_route(t,d,p):
    fr=np.zeros((H,W,3),np.float32);u=min(1,t/d)
    c0=p.get('c0',(72.0,33.0,40));c1=p.get('c1')
    if c1 is None:c1=(c0[0],c0[1],min(c0[2],26));st=(lerp(c0[0],69.5,0.55),lerp(c0[1],31.5,0.55),10.6)
    else:st=c0
    k=ease(min(1,u*1.05));lon=lerp(st[0],c1[0],k);lat=lerp(st[1],c1[1],k);ppd=math.exp(lerp(math.log(st[2]),math.log(c1[2]),k))*10
    sx,sy=clean_view(fr,lon,lat,ppd)
    s=lambda lo,la:(W/2+(lo-lon)*sx,H/2+(lat-la)*sy)
    if ppd>=140:
        pn=[q[0].upper() for q in p.get('pins',[])]
        taken=[s(q[1],q[2]) for q in p.get('pins',[])]
        for cn,(lo,la) in GM.CITIES.items():
            if cn in pn:continue
            x,y=s(lo,la)
            if 60<x<W-200 and 60<y<H-60 and all(abs(x-a)>150 or abs(y-b)>46 for a,b in taken):
                taken.append((x,y))
                cv2.circle(fr,(int(x),int(y)),6,(235,240,250),-1,cv2.LINE_AA);blit(fr,textimg(cn.title(),30,(200,215,235)),x+14,y,1,0,0.8,(0,0))
    pts=p.get('pts')
    if pts:
        pr=lerp(*p.get('prog',(0.05,0.95)),ease(min(1,u*1.1)));sp=[s(*q) for q in pts]
        last=dash_route(fr,sp,pr,(255,205,60),8);cv2.circle(fr,(int(last[0]),int(last[1])),14,(255,255,255),-1,cv2.LINE_AA);cv2.circle(fr,(int(last[0]),int(last[1])),9,(255,170,30),-1,cv2.LINE_AA)
    for (nm,lo,la,t0) in p.get('pins',[]):
        x,y=s(lo,la);tt=t-t0*d-0.25
        if tt>0:
            rr=((tt*0.9)%1);cv2.circle(fr,(int(x),int(y)),int(14+rr*70),(255,120,90),3,cv2.LINE_AA)
        GM.pin(fr,x,y,nm,t,t0*d+0.2,sz=p.get('psz',46))
    for (lo,la,lo2,la2,t0) in p.get('arrows',[]):
        if t<t0*d:continue
        x,y=s(lo,la);x2,y2=s(lo2,la2);kk=min(1,(t-t0*d)/0.9);ex,ey=lerp(x,x2,kk),lerp(y,y2,kk)
        cv2.line(fr,(int(x),int(y)),(int(ex),int(ey)),(235,70,55),9,cv2.LINE_AA);ang=math.atan2(ey-y,ex-x)
        cv2.fillConvexPoly(fr,np.array([(ex+28*math.cos(ang),ey+28*math.sin(ang)),(ex+20*math.cos(ang+2.5),ey+20*math.sin(ang+2.5)),(ex+20*math.cos(ang-2.5),ey+20*math.sin(ang-2.5))],np.int32),(235,70,55),cv2.LINE_AA)
    return fr
