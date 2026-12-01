from scenes3 import *
import scenes3 as S3
SH=[(0.00,2.32,airport),(2.32,4.84,counter),(4.84,7.16,case_burst),(7.16,9.98,jump),(9.98,12.00,aisle),(12.00,14.06,seat),
(14.06,17.20,route_map),(17.20,19.70,handoff),(19.70,22.12,note),(22.12,24.92,chutes),(24.92,27.30,seattle),(27.30,29.18,takeoff),
(29.18,31.40,clock),(31.40,32.92,cockpit),(32.92,34.88,intercom),(34.88,36.90,lambda t,d,P=None:intercom(t,d,red=True)),(36.90,38.58,corridor),
(38.58,40.00,reno),(40.00,41.66,emptycabin),(41.66,43.96,icons),(43.96,47.10,tie),(47.10,50.16,suspects_f),(50.16,51.88,unsolved),
(51.88,53.96,forest),(53.96,55.70,crowd),(55.70,57.30,comments),(57.30,60.60,likebell),(60.60,63.52,logo)]
TOTAL=63.52;NF=int(round(TOTAL*FPS))
GRN=(124,255,138);YEL=(255,214,40);RED=(255,70,60);BLU=(90,160,255);WHT=(255,255,255)
OV=[('24 NOVEMBER 1971',0.25,2.32,540,330,84,WHT),('PORTLAND',0.9,2.32,540,440,68,YEL),
('$20',3.3,4.84,540,330,170,GRN),('$200,000',6.1,7.16,540,330,140,GRN),('10,000 FT',8.0,9.98,540,330,120,WHT),
('18-E',11.9,14.06,540,330,190,YEL),('NORTHWEST ORIENT',14.7,17.2,540,270,70,WHT),('FLIGHT 305',15.3,17.2,540,380,120,YEL),
('BOMB',21.4,22.12,540,330,190,RED),('$200,000',22.9,24.92,540,300,120,GRN),('4 PARACHUTES',24.0,24.92,540,420,84,WHT),
('SEATTLE',24.95,27.3,540,330,120,BLU),('8:13 PM',29.7,31.4,540,330,160,WHT),('NO.',36.15,37.0,540,420,300,RED),
('FBI',38.7,40.0,540,330,200,BLU),('CLIP-ON TIE',45.3,47.1,540,330,110,YEL),('50+ YEARS',47.2,48.9,540,300,130,WHT),('800+ SUSPECTS',48.9,50.16,540,300,104,RED)]
def shot_of(t):
    for i,(a,b,f) in enumerate(SH):
        if a<=t<b:return i
    return len(SH)-1
def raw(i,t):
    a,b,f=SH[i];return f(min(max(t-a,0),b-a-1e-3),b-a)
def frame(k):
    t=k/FPS;i=shot_of(t);a,b,f=SH[i]
    fr=raw(i,t)
    if i>0 and t-a<0.12:
        w=1-(t-a)/0.12;pa,pb,pf=SH[i-1];fr=fr*(1-w)+raw(i-1,t)*w*0.0+pf(pb-pa-1e-3,pb-pa)*w
    for txt,t0,t1,x,y,sz,col in OV:label(fr,txt,t,t0,t1,x,y,sz,col)
    return eng.finish(fr,t,bloom=0.12)
