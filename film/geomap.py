from sets import *
import json
GD=os.path.join(FH,'geo')
LON0,LON1,LAT0,LAT1=60.0,78.0,24.0,38.0
PPD=360;KX=PPD*math.cos(math.radians(31));KY=PPD
BW_,BH_=int((LON1-LON0)*KX),int((LAT1-LAT0)*KY)
def proj(lon,lat):return ((lon-LON0)*KX,(LAT1-lat)*KY)
def rings(g):
    if g['type']=='Polygon':return g['coordinates']
    if g['type']=='MultiPolygon':return [r for p in g['coordinates'] for r in p]
    return []
def lines(g):
    if g['type']=='LineString':return [g['coordinates']]
    if g['type']=='MultiLineString':return g['coordinates']
    return []
CITIES={'RAWALPINDI':(73.06,33.60),'ATTOCK':(72.25,33.77),'PESHAWAR':(71.58,34.01),'JAMRUD':(71.37,33.99),'LANDI KOTAL':(71.14,34.10),'TORKHAM':(71.09,34.11),
'LAHORE':(74.35,31.55),'AMRITSAR':(74.87,31.63),'WAGAH':(74.57,31.60),'ZAFARWAL':(74.88,32.34),'ADAMPUR':(75.76,31.43),'SIRSA':(75.02,29.53),'MONTGOMERY':(73.11,30.66),
'LYALLPUR':(73.07,31.42),'MURREE':(73.39,33.91),'URI':(74.03,34.08),'POONCH':(74.09,33.77),'KABUL':(69.17,34.53),'ISLAMABAD':(73.05,33.69),'SHORKOT ROAD':(72.1,30.83),'SULEMANKE':(73.90,30.45),'DELHI':(77.21,28.61)}
_BASE=None
def base():
    global _BASE
    if _BASE is not None:return _BASE
    cache=os.path.join(FH,'cache','geobase.png')
    if os.path.exists(cache):_BASE=cv2.cvtColor(cv2.imread(cache),cv2.COLOR_BGR2RGB);return _BASE
    img=np.zeros((BH_,BW_,3),np.uint8);img[:]=hx('#0d1522')
    C=json.load(open(os.path.join(GD,'countries.json')))
    fills={'Pakistan':'#35557a','India':'#223149','Afghanistan':'#27374f','Iran':'#1c2738','China':'#1f2b3c','Tajikistan':'#202e44','Uzbekistan':'#1e2a3d','Turkmenistan':'#1e2a3d','Nepal':'#223149'}
    def ring_pts(r):return np.array([proj(x,y) for x,y in r],np.float32)
    for f in C['features']:
        nm=f['properties']['NAME'];col=hx(fills.get(nm,'#1b2536'))
        for r in rings(f['geometry']):
            p=ring_pts(r)
            if p[:,0].max()<0 or p[:,0].min()>BW_ or p[:,1].max()<0 or p[:,1].min()>BH_:continue
            cv2.fillPoly(img,[p.astype(np.int32)],col,cv2.LINE_AA)
    A=json.load(open(os.path.join(GD,'admin1.json')))
    for f in A['features']:
        if f['properties'].get('adm0_a3') not in('PAK','IND','AFG'):continue
        for r in rings(f['geometry']):
            p=ring_pts(r)
            if p[:,0].max()<0 or p[:,0].min()>BW_ or p[:,1].max()<0 or p[:,1].min()>BH_:continue
            cv2.polylines(img,[p.astype(np.int32)],True,hx('#41587a'),2,cv2.LINE_AA)
    for f in C['features']:
        for r in rings(f['geometry']):
            p=ring_pts(r)
            if p[:,0].max()<0 or p[:,0].min()>BW_ or p[:,1].max()<0 or p[:,1].min()>BH_:continue
            cv2.polylines(img,[p.astype(np.int32)],True,hx('#9bbbe0'),4,cv2.LINE_AA)
    Rv=json.load(open(os.path.join(GD,'rivers.json')))
    for f in Rv['features']:
        for ln in lines(f['geometry']):
            p=ring_pts(ln)
            if p[:,0].max()<0 or p[:,0].min()>BW_ or p[:,1].max()<0 or p[:,1].min()>BH_:continue
            cv2.polylines(img,[p.astype(np.int32)],False,hx('#3f86c4'),3,cv2.LINE_AA)
    os.makedirs(os.path.dirname(cache),exist_ok=True);cv2.imwrite(cache,cv2.cvtColor(img,cv2.COLOR_RGB2BGR));_BASE=img;return img
def view(fr,c_lon,c_lat,ppd):
    B=base();z=ppd/PPD;cx,cy=proj(c_lon,c_lat)
    M=np.array([[z,0,W/2-cx*z],[0,z,H/2-cy*z]],np.float32)
    out=cv2.warpAffine(B,M,(W,H),flags=cv2.INTER_AREA if z<0.7 else cv2.INTER_LINEAR,borderValue=hx('#0d1522'))
    fr[:]=out.astype(np.float32)
def s2(lon,lat,c_lon,c_lat,ppd):
    x,y=proj(lon,lat);cx,cy=proj(c_lon,c_lat);z=ppd/PPD;return W/2+(x-cx)*z,H/2+(y-cy)*z
def pin(fr,x,y,name,t,t0,sz=44,col=(255,214,60),show=True):
    if t<t0:return
    k=backout((t-t0)/0.3)
    blit(fr,PINIMG,x,y,0.8*k+0.2,0,1.0,(PINIMG.shape[1]/2,PINIMG.shape[0]))
    if show:blit(fr,textimg(name,sz,(255,255,255)),x+30,y-70,min(1,k),0,min(1,k*1.5),(0,textimg(name,sz).shape[0]/2))
PINIMG=None
def _pin():
    global PINIMG
    cv=Cv(70,100);cv.P([(35,98),(6,44),(14,18),(35,4),(56,18),(64,44)],rgba('#e8382c'));cv.E(20,20,50,50,rgba('#ffffff'));PINIMG=cv.out()
_pin()
def route_draw(fr,pts,prog,c_lon,c_lat,ppd,col=(255,214,60),w=10,dash=False):
    sp=[s2(lo,la,c_lon,c_lat,ppd) for lo,la in pts]
    seglen=[math.hypot(sp[i+1][0]-sp[i][0],sp[i+1][1]-sp[i][1]) for i in range(len(sp)-1)];tot=sum(seglen) or 1;goal=tot*prog;acc=0
    last=sp[0]
    for i,L_ in enumerate(seglen):
        if acc+L_<=goal:
            line(fr,sp[i],sp[i+1],col,w,0.95);last=sp[i+1];acc+=L_
        else:
            k=(goal-acc)/max(L_,1e-6);e=(sp[i][0]+(sp[i+1][0]-sp[i][0])*k,sp[i][1]+(sp[i+1][1]-sp[i][1])*k);line(fr,sp[i],e,col,w,0.95);last=e;break
    circle(fr,last[0],last[1],w*1.6,col,1.0);circle(fr,last[0],last[1],w*.7,(255,255,255),1.0)
    return last
