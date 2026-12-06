import json
st=json.load(open('/tmp/st.json'))
def C(n,x0,x1,act,sc=1.0,y=900,**k):return dict(n=n,x0=x0,x1=x1,act=act,sc=sc,y=y,**k)
PIL=['grewal','parulkar','harish'];PC=['grewal_p','parulkar_p','harish_p']
def trio(names,x,gap,act,sc,x1=None,y=900,**k):
    x1=x if x1 is None else x1;return [C(n,x+i*gap,x1+i*gap,act,sc,y,ph=i*0.31,**k) for i,n in enumerate(names)]
S=[]
def sh(t0,t1,bg,**k):S.append(dict(t0=t0,t1=t1,bg=bg,**k))
sh(0,2.3,'city',args={'lights':1},zoom=[1.0,1.12],cam=[0,150])
sh(2.3,4.2,'city',args={'lights':1},zoom=[1.1,1.0],cam=[400,600],fseed=2,ffreq=0.7)
sh(4.2,5.7,'city',args={'lights':1},zoom=[1.25,1.4],focus=[700,560],cam=[900,1000],fseed=3,ffreq=0.8)
sh(5.7,8.7,'city',args={'lights':0.12},zoom=[1.05,1.0],cam=[200,500],fseed=4,ffreq=0.9)
sh(8.7,11.7,'prison',args={'lights':0,'hx':1000},zoom=[1.0,1.18],focus=[1000,760],cam=[0,60],fseed=5)
hole=1000
sh(11.7,14.7,'prison',args={'hx':hole},zoom=[1.2,1.35],focus=[1150,800],cam=[0,0],cast=[C('grewal',hole-60,hole+420,'crawl',0.9,830,clip=[hole-30])],fseed=6)
sh(14.7,18.3,'prison',args={'hx':hole},zoom=[1.1,1.0],focus=[1150,800],cam=[0,0],cast=[C('grewal',hole+420,hole+760,'crawl',0.9,830),C('parulkar',hole-60-140,hole+420,'crawl',0.9,830,clip=[hole-30],ph=0.5),C('harish',hole-200,hole+120,'crawl',0.9,830,clip=[hole-30],ph=1.0)],fseed=7)
sh(18.3,19.7,'road',args={'tod':0},zoom=[1.0,1.15],focus=[960,500],cam=[0,0],cast=trio(PIL,620,330,'stand',1.35,y=1010))
sh(19.7,22.2,'prison',args={'hx':-900},zoom=[1.0,1.08],cam=[0,500],cast=trio(PIL,300,230,'sneak',0.95,x1=1100,y=900))
sh(22.2,24.8,'road',args={'tod':0},zoom=[1.4,1.6],focus=[960,350],cast=[C('parulkar',960,960,'stand',1.7,1050)])
sh(24.8,27.8,'wall',args={'hole':1,'x':1250,'y':520,'lx':400},zoom=[1.0,1.12],focus=[1250,520],rain=0,flash=0,cast=[C('grewal',620,640,'crouch',1.45,1040,prop='knife')])
sh(27.8,29.6,'wall',args={'lx':1400},rain=0,flash=0,zoom=[1.0,1.15],focus=[800,500],cast=[C('harish',900,900,'hold',1.9,1090,prop='compass')])
sh(29.6,30.9,'wall',args={'lx':900},rain=0,flash=0,zoom=[1.2,1.5],focus=[960,380],cast=[C('parulkar',960,960,'stand',2.4,1200)])
sh(30.9,34.9,'road',args={'tod':0},zoom=[1.0,1.0],cam=[0,950],cast=trio(PC,500,260,'walk',1.15))
sh(34.9,38.4,'road',args={'tod':0,'bus':[2400,-600]},zoom=[1.0,1.08],cam=[950,1900],cast=trio(PC,560,240,'walk',1.0))
sh(38.4,42.3,'road',args={'tod':1},zoom=[1.0,1.0],cam=[1900,3000],fseed=9,ffreq=0.2,cast=trio(PC,700,220,'walk',0.95),rain=0)
sh(42.3,45.3,'road',args={'tod':2},rain=0,flash=0,zoom=[1.0,1.0],cam=[3000,3600],cast=trio(PC,500,150,'walk',0.62,x1=900,y=870))
sh(45.3,47.5,'road',args={'tod':2},rain=0,flash=0,zoom=[1.15,1.0],cam=[3600,3900],cast=trio(PC,1200,150,'walk',0.42,x1=1400,y=840))
sh(47.5,50.4,'road',args={'tod':3},rain=0,flash=0,zoom=[1.0,1.12],focus=[900,500],cast=[C('harish_p',860,880,'hold',1.7,1060,prop='map'),C('parulkar_p',380,380,'stand',1.55,1060),C('grewal_p',1400,1400,'stand',1.55,1060,flip=True)])
sh(50.4,53.1,'road',args={'tod':3},rain=0,flash=0,zoom=[1.3,1.7],focus=[950,430],cast=[C('harish_p',860,880,'hold',1.7,1060,prop='map')])
sh(53.1,54.8,'city',args={'lights':0.0},zoom=[1.0,1.2],fseed=1,ffreq=2.0,cam=[500,520],cast=trio(PC,700,260,'stand',1.0,y=980))
sh(54.8,58.8,'road',args={'tod':3},rain=0,flash=0,zoom=[1.0,1.1],cam=[0,0],cast=trio(PIL,620,330,'stand',1.2,y=1020))
sh(58.8,62.8,'road',args={'tod':3},rain=0,flash=0,zoom=[1.1,1.0],cam=[0,700],cast=trio(PIL,700,230,'walk',0.8,x1=1500,y=900))
json.dump(dict(shots=S,T=62.8),open('../timeline_ff.json','w'))
