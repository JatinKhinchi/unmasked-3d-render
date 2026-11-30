import json,math,bisect,os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from scenes_b import *
TIM=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'timing.json')))
# merge para 37 parts
P={}
for pid,a,b,f in TIM:
    if pid in P:P[pid]=(P[pid][0],b)
    else:P[pid]=(a,b)
TOTAL=TIM[-1][2]
def A_(t,d,v=0):return shotA(t,d)
def B_(t,d,v=0):return shotB(t,d)
def C_(t,d,v=0):return shotC(t,d)
def crowd(t,d,v=0):return shotB(t+v*3,d)
F=dict(A=A_,B=B_,C=C_,crowd=crowd,fly=lambda t,d,v=0:plane_fly(t,d,v,'night'),flyd=lambda t,d,v=0:plane_fly(t,d,v,'dusk'),
 cabin=lambda t,d,v=0:cabin(t,d,v,'cooper'),cabin2=lambda t,d,v=0:cabin(t,d,v,'note'),cockpit=cockpit,
 deplane=lambda t,d,v=0:ground(t,d,v,'deplane'),money=lambda t,d,v=0:ground(t,d,v,'money'),office=office,
 forest=lambda t,d,v=0:forest(t,d,v,'night',False),search=lambda t,d,v=0:forest(t,d,v,'night',True),heli=lambda t,d,v=0:forest(t,d,v,'night',True,True),
 forestd=lambda t,d,v=0:forest(t,d,v,'day',True),river=lambda t,d,v=0:river(t,d,v),jump=jump,
 tie=lambda t,d,v=0:evidence(t,d,v,'tie'),bills=lambda t,d,v=0:evidence(t,d,v,'bills'),paper=lambda t,d,v=0:evidence(t,d,v,'paper'),sketch=lambda t,d,v=0:evidence(t,d,v,'sketch'),
 card=card,card2=lambda t,d,v=0:card(t,d,v,('#1d3a44','#2a2a58')))
PORT=(740,470);SEA=(760,230);RENO=(900,860);MER=(795,420)
def mp(**k):
    return lambda t,d,v=0:mapscene(t,d,v,**k)
F['map_route']=mp(pts=[('Portland',PORT),('Seattle',SEA)],route=[PORT,SEA])
F['map_reno']=mp(pts=[('Seattle',SEA),('Reno',RENO)],route=[SEA,(800,520),RENO])
F['map_mex']=mp(pts=[('Seattle',SEA),('Mexico City',(1150,1000))],route=[SEA,(900,600),(1150,1000)])
F['map_mer']=mp(pts=[('Lake Merwin',MER),('Portland',PORT)],ring=(MER,260),route=None)
F['map_sf']=mp(pts=[('San Francisco',(640,760)),('Denver',(1500,560))],route=[(1500,560),(1100,700),(640,760)])
F['map_tena']=mp(pts=[('Tena Bar',(800,455)),('Washougal River',(850,330))],ring=((800,455),180))
F['susW']=lambda t,d,v=0:suspects(t,d,v,('Duane Weber',))
F['susK']=lambda t,d,v=0:suspects(t,d,v,('Kenneth Christiansen','Sheridan Peterson'))
F['susL']=lambda t,d,v=0:suspects(t,d,v,('L. D. Cooper',))
# story: pid -> list of scene names ; texts: (text, start_frac, line)
ST={
3:(['A','B','C','paper','cabin','flyd'],[]),
4:(['flyd','cabin','cockpit','cabin2','fly'],[('FLIGHT 305',.05,0),('BOEING 727',.18,1),('William Scott',.42,0),('Harold Anderson',.55,1),('Tina Mucklow',.75,0)]),
5:(['crowd','flyd','deplane','card','crowd'],[('1960s',.1,0),('1970s',.45,0)]),
6:(['cabin2','paper','cabin','cockpit','cabin2'],[('Florence Schaffner',.1,0),('23',.4,1)]),
7:(['bills','cabin','cockpit','bills','fly'],[('$200,000',.05,0),('10,000 NOTES',.25,1),('4 PARACHUTES',.55,0)]),
8:(['office','bills','cockpit','fly'],[('8-9 KG',.5,0)]),
9:(['office','bills','money','map_sf'],[('San Francisco',.45,0)]),
10:(['fly','flyd'],[]),
11:(['deplane','money','cabin','fly'],[('SEATTLE',.05,0),('36 PASSENGERS',.3,1),('Tina Mucklow',.7,0)]),
12:(['cockpit','map_mex','fly','cabin'],[('MEXICO CITY',.15,0),('10,000 FT',.45,1),('15 DEGREES',.7,0)]),
13:(['fly','cockpit','cabin','fly'],[('7:40 PM',.05,0),('F-106',.5,0)]),
14:(['cockpit','cabin','jump','fly'],[('8:13 PM',.05,0)]),
15:(['fly','cockpit','fly','deplane'],[('RENO',.6,0),('11:02 PM',.75,1)]),
16:(['fly','map_reno','fly'],[]),
17:(['forest','fly','card'],[]),
18:(['office','map_mer','heli','search'],[('LAKE MERWIN',.3,0),('WASHOUGAL RIVER',.65,0)]),
19:(['sketch','office','paper'],[('6 FT 1 IN',.15,0),('170-175 LB',.4,1)]),
20:(['paper','card','paper','sketch'],[('Dan Cooper',.08,0),('D. B. Cooper',.35,0),('James Long',.6,1)]),
21:(['tie','office','tie','paper'],[('JCPenney',.1,0),('1968',.35,1),('2001',.8,0)]),
22:(['tie','card2','tie'],[('2009',.15,0),('2024',.6,0)]),
23:(['forest','fly'],[]),
24:(['flyd','map_sf','cabin','jump'],[('7 APRIL 1972',.05,0),('Richard McCoy Jr.',.25,1),('$500,000',.5,0)]),
25:(['cabin','fly','office'],[('COOPER VANE',.3,0)]),
26:(['forestd','river'],[]),
27:(['forestd','forestd','paper','map_tena'],[('1978',.05,0),('CASTLE ROCK',.2,1)]),
28:(['river','bills','forestd'],[('BRIAN INGRAM',.08,0),('1986',.45,1),('2008',.7,0)]),
29:(['bills','office','paper'],[('1971',.1,0),('John Mitchell',.5,0)]),
30:(['susW','search','forestd'],[('1995',.1,1),('1998',.7,0)]),
31:(['susK','paper','susK'],[('2003',.35,1)]),
32:(['susL','card2'],[('2011',.1,1),('Marla Cooper',.4,0)]),
33:(['jump','forest','fly','jump'],[('10,000 FT',.15,0),('196 MPH',.4,1)]),
34:(['forest','river','map_tena','jump'],[('TENA BAR',.55,0)]),
35:(['card','fly'],[]),
36:(['office','card2','paper'],[('8 JULY 2016',.05,0),('45 YEARS',.35,1)]),
37:(['cabin','deplane','cockpit','flyd'],[('Tina Mucklow',.3,0)]),
38:(['crowd','deplane','office'],[('1970s',.3,0)]),
39:(['office','forest','tie'],[]),
40:(['cabin','cockpit','deplane'],[('36',.15,0)]),
41:(['forest','fly','card'],[]),
}
CTAP={10:(0,1),17:(.62,1),23:(0,1),26:(0,1),35:(0,1),41:(.65,1)}
TL=[];TXT=[];CT=[]
for pid,(sc,tx) in ST.items():
    a,b=P[pid];dur=b-a
    n=len(sc)
    if dur/n>8.5 and pid!=3:
        k=max(n,int(round(dur/7.0)));sc=[sc[i%n] for i in range(k)];n=k
    if dur/n<3.5:sc=sc[:max(1,int(dur//3.5))];n=len(sc)
    if pid==3:
        cuts=[a,a+5.4,a+10.5,a+20.8];rest=(b-cuts[-1]);m=n-3;cuts+= [cuts[-1]+rest*(i+1)/m for i in range(m)]
    else:cuts=[a+dur*i/n for i in range(n)]+[b]
    for i,nm in enumerate(sc):TL.append((cuts[i],cuts[i+1],nm,i))
    for text,f,line in tx:TXT.append((a+dur*f,min(b,a+dur*f+5.2),text,line))
    if pid in CTAP:CT.append((a+dur*CTAP[pid][0]+0.5,b-0.3))
TL.sort();TXT.sort()
STARTS=[x[0] for x in TL]
NF=int(TOTAL*FPS)
def frame(i):
    t=i/FPS;k=max(0,bisect.bisect_right(STARS,t)-1) if False else max(0,bisect.bisect_right(STARTS,t)-1)
    t0,t1,nm,v=TL[k];fr=F[nm](t-t0,t1-t0,v)
    fr=np.clip(fr,0,255).astype(np.uint8) if fr.dtype!=np.uint8 else fr
    if nm=='A':
        pass
    for a,b,text,line in TXT:
        if a<=t<=b:pop_text(fr,text,t,a,b,int(W*0.04),int(H*(0.13+0.1*line)),int(52*W/1920))
    for a,b in CT:cta(fr,t,a,b)
    fr=finish(fr,t)
    if t1-t<3.2/FPS and k<len(TL)-1:fr=cv2.blur(fr,(int(W*0.07),1))
    return fr
