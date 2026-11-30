from scenes_b import *
import json
GD=os.path.join(HERE,'geo')
_C=None
def _load():
    global _C
    if _C is None:
        _C=dict(c=json.load(open(GD+'/countries.json'))['features'],a=json.load(open(GD+'/admin1.json'))['features'],r=json.load(open(GD+'/rivers.json'))['features'])
    return _C
COSM=0.74
REG={'NA':(-140,-60,10,56,40),'PNW':(-128,-114,37,50,170),'LOC':(-124.5,-120.5,45,47.2,900)}
def _rings(g):
    if g['type']=='Polygon':return g['coordinates']
    if g['type']=='MultiPolygon':return [r for p in g['coordinates'] for r in p]
    return []
def _lines(g):
    if g['type']=='LineString':return [g['coordinates']]
    if g['type']=='MultiLineString':return g['coordinates']
    return []
_IMG={}
def region(name):
    if name in _IMG:return _IMG[name]
    lon0,lon1,lat0,lat1,ppd=REG[name];C=_load()
    w=int((lon1-lon0)*COSM*ppd);h=int((lat1-lat0)*ppd)
    P=lambda lo,la:(int((lo-lon0)*COSM*ppd),int((lat1-la)*ppd))
    im=np.zeros((h,w,3),np.uint8)
    yy=np.linspace(0,1,h)[:,None,None];im[:]=(np.array([26,92,140])*(1-yy)+np.array([14,52,96])*yy).astype(np.uint8)
    for f in C['c']:
        for ring in _rings(f['geometry']):
            a=np.array([P(x,y) for x,y in ring],np.int32)
            if a[:,0].max()<-50 or a[:,0].min()>w+50 or a[:,1].max()<-50 or a[:,1].min()>h+50:continue
            cv2.fillPoly(im,[a],(226,216,186))
    # state borders
    for f in C['a']:
        for ring in _rings(f['geometry']):
            a=np.array([P(x,y) for x,y in ring],np.int32)
            if a[:,0].max()<-50 or a[:,0].min()>w+50 or a[:,1].max()<-50 or a[:,1].min()>h+50:continue
            cv2.polylines(im,[a],True,(196,182,150),max(1,int(ppd/300)+1),cv2.LINE_AA)
    for f in C['c']:
        for ring in _rings(f['geometry']):
            a=np.array([P(x,y) for x,y in ring],np.int32)
            cv2.polylines(im,[a],True,(120,110,90),max(1,int(ppd/220)+1),cv2.LINE_AA)
    for f in C['r']:
        for ln in _lines(f['geometry']):
            a=np.array([P(x,y) for x,y in ln],np.int32)
            if len(a) and a[:,0].max()>0 and a[:,0].min()<w and a[:,1].max()>0 and a[:,1].min()<h:
                nm=f['properties'].get('name') or '';big=nm in('Columbia','Snake','Willamette','Colorado')
                cv2.polylines(im,[a],False,(90,150,200),max(1,int(ppd/(120 if big else 400))+1),cv2.LINE_AA)
    # graticule
    step=5 if ppd<100 else 1 if ppd<400 else 0.5
    g=np.arange(math.ceil(lon0/step)*step,lon1,step)
    for lo in g:cv2.line(im,P(lo,lat0),P(lo,lat1),(200,190,160),1,cv2.LINE_AA)
    for la in np.arange(math.ceil(lat0/step)*step,lat1,step):cv2.line(im,P(lon0,la),P(lon1,la),(200,190,160),1,cv2.LINE_AA)
    _IMG[name]=im;return im
PLANE_TOP=L('plane_top','<svg xmlns="http://www.w3.org/2000/svg" width="200" height="160"><path d="M10 80 L60 70 L120 12 L146 12 L120 70 L186 72 L196 80 L186 88 L120 90 L146 148 L120 148 L60 90Z" fill="#fff" stroke="#c0392b" stroke-width="6"/></svg>',200,160)
JET=L('jet_top','<svg xmlns="http://www.w3.org/2000/svg" width="120" height="100"><path d="M6 50 L70 44 L110 8 L116 50 L110 92 L70 56Z" fill="#9fc0ff" stroke="#1d3a78" stroke-width="5"/></svg>',120,100)
def xy(lon,lat):return lon*COSM,-lat
def ptsfrac(pts,f):
    segs=[(a,b,math.dist(xy(*a),xy(*b))) for a,b in zip(pts,pts[1:])];tot=sum(s[2] for s in segs);cur=f*tot;acc=0
    for a,b,l in segs:
        if cur<=acc+l or (a,b,l)==segs[-1]:
            k=min(1,max(0,(cur-acc)/max(l,1e-9)));return (a[0]+(b[0]-a[0])*k,a[1]+(b[1]-a[1])*k),math.degrees(math.atan2(-(b[1]-a[1]),(b[0]-a[0])*COSM))
        acc+=l
def geomap(t,dur,v=0,cam=None,pins=(),routes=(),rings=(),icons=(),zones=(),tint=None,**kw):
    u=min(1,t/dur);s=W/1920.0
    ks=[(k[0],k[1:]) for k in cam]
    def ck(u):
        if u<=ks[0][0]:return ks[0][1]
        for (t0,a),(t1,b) in zip(ks,ks[1:]):
            if u<=t1:e=ease((u-t0)/max(t1-t0,1e-9));return tuple(lerp(x,y,e) for x,y in zip(a,b))
        return ks[-1][1]
    clon,clat,zs=ck(u);zs=zs*s   # screen px per degree lat
    cX,cY=xy(clon,clat)
    best=None
    for n,(a,b,c,d,ppd) in REG.items():
        if ppd>=zs*0.9 and (best is None or ppd<REG[best][4]):best=n
    if best is None:best='LOC'
    # prefer region that covers the view
    lon0,lon1,lat0,lat1,ppd=REG[best]
    fr=np.zeros((H,W,3),np.float32);fr[:]=(14,52,96)
    img=region(best);k=zs/ppd
    X0,Y0=lon0*COSM,-lat1
    tx=W/2+(X0-cX)*zs;ty=H/2+(Y0-cY)*zs
    blit(fr,np.dstack([img,np.full(img.shape[:2],255,np.uint8)]),tx,ty,k,0,1.0,(0,0))
    def P(lo,la):X,Y=xy(lo,la);return (int(W/2+(X-cX)*zs),int(H/2+(Y-cY)*zs))
    for z in zones:
        lo,la,r,a0,col=z[:5]
        if u<a0:continue
        c=P(lo,la);rr=int(r*zs);ov=fr.copy();cv2.circle(ov,c,rr,col,-1,cv2.LINE_AA);fr[:]=fr*0.78+ov*0.22
        for q in range(36):
            if q%2==0:cv2.ellipse(fr,c,(rr,rr),0,q*10,q*10+6,col,max(2,int(4*s)),cv2.LINE_AA)
    for rg in routes:
        a0,a1=rg['a'],rg['b'];col=rg.get('col',(255,200,60));pts=rg['pts']
        if u<a0:continue
        f=min(1,(u-a0)/max(a1-a0,1e-6));f=ease(f)
        n=int(80*f)+1
        poly=[P(*ptsfrac(pts,i/80)[0]) for i in range(n+1)]
        for i in range(0,len(poly)-1):
            if i%2==0:cv2.line(fr,poly[i],poly[i+1],col,max(2,int(5*s)),cv2.LINE_AA)
        if rg.get('plane',True):
            (lo,la),ang=ptsfrac(pts,f);px,py=P(lo,la)
            sz=rg.get('size',0.55)*s*(0.8+0.6*min(1,zs/(300*s)))
            blit(fr,PLANE_TOP,px,py,sz,-ang,1.0)
        if rg.get('jets') and f>0.05:
            for j,(dx,dy) in enumerate([(-70,-46),(-70,46),(-130,0)]):
                (lo,la),ang=ptsfrac(pts,max(0,f-0.02));px,py=P(lo,la);ca,sa=math.cos(math.radians(ang)),math.sin(math.radians(ang))
                blit(fr,JET,px+(dx*ca+dy*sa)*s,py+(-dx*sa+dy*ca)*s,0.4*s,-ang,1.0)
    for rg in rings:
        lo,la,rmax,a0=rg[:4]
        if u<a0:continue
        c=P(lo,la)
        for q in range(3):
            ph=((t*0.7)+q/3)%1;r=int(rmax*zs*ph);ov=fr.copy();cv2.circle(ov,c,max(1,r),(255,90,70),max(2,int(5*s)),cv2.LINE_AA);fr[:]=fr*(1-0.85*(1-ph))+ov*0.85*(1-ph)
    for ic in icons:
        kind,lo,la,a0=ic[:4]
        if u<a0:continue
        c=P(lo,la);k2=ease((u-a0)/0.05)
        if kind=='x':
            r=int(16*s);cv2.line(fr,(c[0]-r,c[1]-r),(c[0]+r,c[1]+r),(230,40,50),max(4,int(8*s)),cv2.LINE_AA);cv2.line(fr,(c[0]-r,c[1]+r),(c[0]+r,c[1]-r),(230,40,50),max(4,int(8*s)),cv2.LINE_AA)
        elif kind=='q':
            im8=np.clip(fr,0,255).astype(np.uint8);cv2.putText(im8,'?',(c[0]-int(18*s),c[1]+int(20*s)),cv2.FONT_HERSHEY_DUPLEX,2.2*s,(255,255,255),max(3,int(5*s)),cv2.LINE_AA);fr[:]=im8
        elif kind=='sub':
            cv2.ellipse(fr,c,(int(40*s),int(14*s)),0,0,360,(40,48,70),-1,cv2.LINE_AA);cv2.rectangle(fr,(c[0]-int(8*s),c[1]-int(26*s)),(c[0]+int(8*s),c[1]-int(8*s)),(40,48,70),-1)
    for i,(name,lo,la,a0) in enumerate(pins):
        if u<a0:continue
        k2=ease((u-a0)/0.06);c=P(lo,la);r=int(12*s*(0.4+0.6*k2))
        cv2.circle(fr,c,r+int(5*s),(255,255,255),-1,cv2.LINE_AA);cv2.circle(fr,c,r,(214,40,60),-1,cv2.LINE_AA)
        if name:
            im=label_img(name,int(34*W/1920));blit(fr,im,c[0]+int(24*s),c[1]-int(8*s),1.0,0,k2,(0,im.shape[0]//2))
    if tint is not None:fr*=np.array(tint,np.float32)
    return fr
