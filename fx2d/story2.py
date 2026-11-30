import sys,os,bisect
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from scenes_c import *
import align3
from align3 import SEG,SENT,SCR,seg_sent
TOTAL=SEG[-1]['b']
S=lambda **k:k
SEA=(-122.31,47.45);PDX=(-122.60,45.59);MER=(-122.55,45.95);WAS=(-122.35,45.58);TENA=(-122.76,45.69);CAST=(-122.91,46.28);RENO=(-119.77,39.50);MEX=(-99.13,19.43);DEN=(-104.99,39.74);SF=(-122.38,37.62);UTAH=(-111.9,40.0)
def loop(c,r=0.12,n=40):return [(c[0]+r*1.6*math.cos(a*2*math.pi/n*1.0),c[1]+r*math.sin(a*2*math.pi/n)) for a in range(0,int(n*2.0)+1)]
MAPS={
'M_ticket':S(cam=[(0,-122.5,46.5,260),(1,-122.45,46.5,300)],pins=[('Portland',*PDX,0.05),('Seattle',*SEA,0.3)],routes=[dict(pts=[PDX,(-122.4,46.5),SEA],a=0.3,b=0.95)]),
'M_30':S(cam=[(0,-122.5,46.5,300),(1,-122.45,46.5,360)],pins=[('Portland',*PDX,0.0),('Seattle',*SEA,0.0)],routes=[dict(pts=[PDX,(-122.4,46.5),SEA],a=0.1,b=0.9)]),
'M_hold':S(cam=[(0,-122.3,47.0,500),(1,-122.3,47.45,900)],pins=[('Seattle',*SEA,0.0)],routes=[dict(pts=[(SEA[0]+0.35*math.cos(a/10*math.pi),SEA[1]+0.28*math.sin(a/10*math.pi)) for a in range(0,41)],a=0.05,b=0.98,size=0.5)]),
'M_sea':S(cam=[(0,-122.3,47.45,700),(1,-122.3,47.45,1100)],pins=[('Seattle-Tacoma',*SEA,0.0)],rings=[(SEA[0],SEA[1],0.12,0.1)]),
'M_mexico':S(cam=[(0,-120,40,110),(0.5,-112,32,70),(1,-108,30,60)],pins=[('Seattle',*SEA,0.0),('Mexico City',*MEX,0.55)],routes=[dict(pts=[SEA,(-118,38),(-108,28),MEX],a=0.15,b=0.95,size=0.9)]),
'M_jump':S(cam=[(0,-122.0,46.6,260),(1,-122.5,45.8,640)],pins=[('Seattle',*SEA,0.0),('Portland',*PDX,0.0)],routes=[dict(pts=[SEA,(-122.4,46.4),(-122.5,45.9)],a=0.05,b=0.6,size=0.5)],zones=[(-122.55,45.95,0.3,0.6,(255,90,70))],icons=[('q',-122.55,45.95,0.65)]),
'M_reno':S(cam=[(0,-121.8,45,150),(1,-120.6,42.2,105)],pins=[('Seattle',*SEA,0.0),('Reno',*RENO,0.6)],routes=[dict(pts=[SEA,(-122.4,46.4),(-122.5,45.9),(-121.6,43.6),RENO],a=0.1,b=0.92,size=0.7)]),
'M_S':S(cam=[(0,-122.5,46.0,420),(1,-122.5,45.0,420)],pins=[('Portland',*PDX,0.0)],routes=[dict(pts=[(-122.5+0.25*math.sin(i/3.0),47.0-i*0.05) for i in range(0,40)],a=0.05,b=0.95,jets=True,size=0.5)]),
'M_grid':S(cam=[(0,-122.5,46.0,300),(1,-122.5,45.8,420)],pins=[('Seattle',*SEA,0.0),('Portland',*PDX,0.0)],zones=[(-122.5,45.9,0.5,0.2,(255,200,60)),(-122.2,45.6,0.35,0.5,(255,90,70))],routes=[dict(pts=[SEA,(-122.5,45.9)],a=0.1,b=0.5,size=0.5)]),
'M_merwin':S(cam=[(0,-122.45,45.9,1000),(1,-122.4,45.8,1300)],pins=[('Lake Merwin',*MER,0.05)],rings=[(MER[0],MER[1],0.12,0.05)]),
'M_wash':S(cam=[(0,-122.45,45.75,1000),(1,-122.35,45.6,1400)],pins=[('Lake Merwin',*MER,0.0),('Washougal River',*WAS,0.1)],rings=[(WAS[0],WAS[1],0.1,0.1)]),
'M_county':S(cam=[(0,-122.7,46.1,500),(1,-122.5,45.9,620)],pins=[('Clark County',-122.45,45.75,0.1),('Cowlitz County',-122.9,46.15,0.45)],zones=[(-122.45,45.75,0.25,0.1,(255,200,60)),(-122.9,46.15,0.25,0.45,(255,200,60))]),
'M_sub':S(cam=[(0,-122.55,45.95,2200),(1,-122.55,45.95,2800)],pins=[('Lake Merwin',*MER,0.0)],icons=[('sub',-122.56,45.96,0.2)]),
'M_mccoy':S(cam=[(0,-108,38,60),(1,-110,38,66)],pins=[('Denver',*DEN,0.0),('San Francisco',*SF,0.5),('Utah',*UTAH,0.35)],routes=[dict(pts=[DEN,(-108,40.5),(-118,38.5),SF],a=0.1,b=0.9,size=1.0)],icons=[('x',-111.9,40.0,0.4)]),
'M_mccoy2':S(cam=[(0,-80,39,150),(1,-79,38.5,170)],pins=[('Lewisburg',-76.88,40.96,0.0),('Virginia Beach',-75.98,36.85,0.5)],routes=[dict(pts=[(-76.88,40.96),(-77,38.5),(-75.98,36.85)],a=0.2,b=0.9,size=0.8)]),
'M_castle':S(cam=[(0,-122.7,46.1,650),(1,-122.8,46.2,900)],pins=[('Castle Rock',*CAST,0.1)],rings=[(CAST[0],CAST[1],0.12,0.1)]),
'M_tena':S(cam=[(0,-122.6,45.9,900),(1,-122.7,45.72,1500)],pins=[('Columbia River',-122.45,45.62,0.0),('Tena Bar',*TENA,0.3)],rings=[(TENA[0],TENA[1],0.1,0.3)]),
'M_drift':S(cam=[(0,-122.6,45.85,1100),(1,-122.65,45.82,1300)],pins=[('Lake Merwin',*MER,0.0),('Tena Bar',*TENA,0.7)],routes=[dict(pts=[MER,(-122.75,45.91),(-122.78,45.8),TENA],a=0.15,b=0.7,plane=False,col=(255,80,70))],rings=[(TENA[0],TENA[1],0.1,0.7)]),
'M_weber':S(cam=[(0,-122.2,45.65,900),(1,-122.4,45.62,1100)],pins=[('Columbia River',-122.05,45.57,0.2)],routes=[dict(pts=[(-121.8,45.6),(-122.2,45.6),(-122.6,45.65)],a=0.1,b=0.8,plane=False)]),
}
def mapf(k):return lambda t,d,v=0,**kw:geomap(t,d,v,**MAPS[k])
R={'A':lambda t,d,v=0:shotA(t,d),'B':lambda t,d,v=0:shotB(t,d),'C':lambda t,d,v=0:shotC(t,d),'crowd':lambda t,d,v=0:shotB(t+3*v,d),
'fly':lambda t,d,v=0:plane_fly(t,d,v,'night'),'flyd':lambda t,d,v=0:plane_fly(t,d,v,'dusk'),
'cabin':lambda t,d,v=0:cabin(t,d,v,'cooper'),'cabin2':lambda t,d,v=0:cabin(t,d,v,'note'),
'cab_seat':lambda t,d,v=0:cu_cabin(t,d,v,'seat'),'cab_note':lambda t,d,v=0:cu_cabin(t,d,v,'note'),'cab_tina':lambda t,d,v=0:cu_cabin(t,d,v,'tina'),
'brief':briefcase,'cockpit':cockpit,'cp_radio':lambda t,d,v=0:cockpit_m(t,d,v,'radio'),'cp_warn':lambda t,d,v=0:cockpit_m(t,d,v,'warn'),
'takeoff':lambda t,d,v=0:air(t,d,v,'takeoff'),'escort':lambda t,d,v=0:air(t,d,v,'escort'),'orbit':lambda t,d,v=0:air(t,d,v,'orbit'),'land':lambda t,d,v=0:air(t,d,v,'land'),'ramp':lambda t,d,v=0:air(t,d,v,'ramp'),
'deplane':lambda t,d,v=0:ground(t,d,v,'deplane'),'money':lambda t,d,v=0:ground(t,d,v,'money'),'office':office,
'bank':bank,'chutes':chutes,'serial':serial,'sketch':lambda t,d,v=0:evidence(t,d,v,'sketch'),'paper':lambda t,d,v=0:evidence(t,d,v,'paper'),'tie':lambda t,d,v=0:evidence(t,d,v,'tie'),'bills':lambda t,d,v=0:evidence(t,d,v,'bills'),
'prof_h':lambda t,d,v=0:profile(t,d,v,'height'),'prof_e':lambda t,d,v=0:profile(t,d,v,'eyes'),'prof_w':lambda t,d,v=0:profile(t,d,v,'weight'),
'news':newspaper,'news_s':lambda t,d,v=0:newspaper(t,d,v,'SERIAL NOS.'),'news_h':lambda t,d,v=0:newspaper(t,d,v,'HIJACKED'),'type':typewriter,'tv':tv,'lab':lab,'lab_b':lambda t,d,v=0:lab(t,d,v,('Sr','Al','Ce','Sb')),'lab_c':lambda t,d,v=0:lab(t,d,v,('Au','Pd','U')),'dna':lambda t,d,v=0:lab(t,d,v,('Ti','Bi'),True),'vane':vane,
'hunter':hunter,'ingram':ingram,'dig':dig,'auction':auction,'files':files,'security':security,
'jump':jump,'forest':lambda t,d,v=0:forest(t,d,v,'night',False),'search':lambda t,d,v=0:forest(t,d,v,'night',True),'heli':lambda t,d,v=0:forest(t,d,v,'night',True,True),'forestd':lambda t,d,v=0:forest(t,d,v,'day',True),'river':river,
'card':card,'card2':lambda t,d,v=0:card(t,d,v,('#1d3a44','#2a2a58')),
'cond_a':lambda t,d,v=0:conditions(t,d,v,('alt','speed','flaps','press')),'cond_b':lambda t,d,v=0:conditions(t,d,v,('alt','cold','night','suit')),'cond_all':conditions,'cond_c':lambda t,d,v=0:conditions(t,d,v,('alt','cold','night')),
'quad':lambda t,d,v=0:quad(t,d,v,0),'quad1':lambda t,d,v=0:quad(t,d,v,1),'quad2':lambda t,d,v=0:quad(t,d,v,2),'quad3':lambda t,d,v=0:quad(t,d,v,3),'quad4':lambda t,d,v=0:quad(t,d,v,4),
'susW':lambda t,d,v=0:suspect(t,d,v,'Duane Weber','1995','REJECTED',('bourbon','cigarette','river')),
'susK':lambda t,d,v=0:suspect(t,d,v,'Kenneth Christiansen','2003','UNPROVEN',('plane','house','cash')),
'susS':lambda t,d,v=0:suspect(t,d,v,'Sheridan Peterson','','REJECTED',('plane',)),
'susR':lambda t,d,v=0:suspect(t,d,v,'Robert Rackstraw','2019','REJECTED',('book','plane')),
'susL':lambda t,d,v=0:suspect(t,d,v,'L. D. Cooper','2011','UNPROVEN',('book',)),
'susM':lambda t,d,v=0:suspect(t,d,v,'Richard McCoy Jr.','1972','REJECTED',('plane','cash'))}
for k in MAPS:R[k]=mapf(k)
# ---- storyboard: (first_sid,last_sid, scene|[scenes], opts, overlays[(keyword,text)])
NS={'noSplit':True}
SB=[
('3.0','3.0','A',{},[('24 November','24 NOVEMBER 1971'),('2:50','2:50 PM')]),
('3.1','3.2','B',{},[('Portland','PORTLAND, USA'),('Thanksgiving','THANKSGIVING EVE')]),
('3.3','3.4','C',NS,[('Northwest Orient','NORTHWEST ORIENT AIRLINES'),('Seattle','TICKET TO SEATTLE'),('20 डॉलर','$20 CASH')]),
('3.5','3.5','type',{},[('Dan Cooper','DAN COOPER')]),
('3.6','3.6','flyd',{},[]),
('3.7','3.7',['bills','jump'],{},[('200,000','$200,000'),('10,000','10,000 FT')]),
('3.8','3.8','news',{},[('पचास','50+ YEARS')]),
('3.9','3.9','office',{},[('800','800+ SUSPECTS')]),
('3.10','3.10','sketch',{},[]),
('3.11','3.11','ingram',{},[('1980','1980')]),
('4.0','4.0','flyd',{},[('Flight 305','NORTHWEST ORIENT FLIGHT 305')]),
('4.1','4.1','M_30',{},[('Boeing 727-100','BOEING 727-100'),('आधे घंटे','~30 MINUTES')]),
('4.2','4.2','cockpit',{},[('William Scott','CAPT. WILLIAM SCOTT'),('William Rataczak','F/O WILLIAM RATACZAK'),('Harold Anderson','F/E HAROLD ANDERSON')]),
('4.3','4.4','cabin2',{},[('Alice Hancock','ALICE HANCOCK'),('Tina Mucklow','TINA MUCKLOW'),('Florence Schaffner','FLORENCE SCHAFFNER'),('36 यात्री','36 PASSENGERS')]),
('4.5','4.5','fly',{},[]),
('4.6','4.6','cabin',{},[('सबसे पीछे','LAST ROW')]),
('4.7','4.9','cab_seat',{},[('चालीस से पैंतालीस','AGE 40-45'),('बोरबन','BOURBON & SODA')]),
('5.0','5.1','news_h',{},[('1960','1960s'),('1970','1970s')]),
('5.2','5.3','security',{},[('मेटल डिटेक्टर','NO METAL DETECTORS')]),
('5.4','5.4','bills',{},[]),
('5.5','5.7',['C','cab_seat'],{},[('20 डॉलर','$20 CASH'),('ब्रीफ़केस','BRIEFCASE')]),
('6.0','6.4','cab_note',NS,[('Florence Schaffner','FLORENCE SCHAFFNER'),('23 साल','AGE 23'),('बम','BOMB')]),
('6.5','6.5','cab_tina',{},[('Tina Mucklow','TINA MUCKLOW')]),
('6.6','6.8','brief',NS,[('बैटरी','BATTERY'),('लाल रंग','RED STICKS')]),
('7.0','7.1','bills',{},[('200,000','$200,000'),('20 डॉलर','$20 BILLS'),('10,000','10,000 NOTES')]),
('7.2','7.2','chutes',{},[('चार पैराशूट','4 PARACHUTES')]),
('7.3','7.3','M_sea',{},[('Seattle','SEATTLE')]),
('7.4','7.4','deplane',{},[]),
('7.5','7.5','cp_radio',{},[]),
('7.6','7.7','office',{},[]),
('7.8','7.8','M_hold',{},[('साढ़े तीन घंटे','CIRCLING ~3.5 HOURS')]),
('8.0','8.0','office',{},[]),
('8.1','8.1','bank',{},[('8 से 9 किलो','8-9 KG')]),
('8.2','8.3','bank',{},[]),
('8.4','8.5','office',{},[]),
('9.0','9.1','bank',{},[('200,000','$200,000')]),
('9.2','9.2','serial',{},[('सीरियल नंबर','SERIAL NUMBERS RECORDED')]),
('9.3','9.5','serial',{},[('San Francisco','SAN FRANCISCO FEDERAL RESERVE'),('"L"','SERIAL STARTS WITH "L"')]),
('9.6','9.6','chutes',{},[]),
('9.7','9.7','land',{},[('5:46','5:46 PM'),('Seattle-Tacoma','SEATTLE-TACOMA AIRPORT')]),
('10.0','10.0','fly',{'cta':True},[]),
('11.0','11.0','money',{},[]),
('11.1','11.2','deplane',{},[('36 यात्रियों','36 PASSENGERS OFF')]),
('11.3','11.3','cockpit',{},[('Scott','CAPT. SCOTT'),('Rataczak','F/O RATACZAK'),('Anderson','F/E ANDERSON'),('Tina Mucklow','TINA MUCKLOW')]),
('11.4','11.6','cab_tina',{},[]),
('11.7','11.9','cabin2',{},[]),
('12.0','12.0','M_mexico',{},[('Mexico City','MEXICO CITY')]),
('12.1','12.2','cond_a',NS,[('10,000','MAX 10,000 FT'),('15 डिग्री','FLAPS 15°')]),
('12.3','12.4','office',{},[]),
('12.5','12.6','ramp',{},[('पिछला दरवाज़ा','REAR DOOR OPEN'),('Boeing 727','BOEING 727 AIRSTAIR')]),
('12.7','12.7','office',{},[]),
('13.0','13.0','takeoff',{},[('7:40','7:40 PM'),('Seattle','SEATTLE')]),
('13.1','13.1','cabin',{},[('पाँच','5 PEOPLE ON BOARD')]),
('13.2','13.2','escort',{},[('F-106','2 x F-106'),('T-33','T-33 TRAINER')]),
('13.3','13.3','cab_seat',{},[]),
('13.4','13.4','cp_radio',{},[]),
('13.5','13.5','fly',{},[]),
('14.0','14.0','cp_warn',{},[('8:13','8:13 PM')]),
('14.1','14.1','ramp',{},[]),
('14.2','14.3',['cp_radio','jump'],{},[('नहीं','"NO."')]),
('14.4','14.4','M_jump',{},[('Portland','PORTLAND'),('Washington','WASHINGTON STATE')]),
('14.5','14.6','cond_b',NS,[('10,000','10,000 FT')]),
('15.0','15.1','escort',{},[]),
('15.2','15.2','forest',{},[]),
('15.3','15.3',['M_reno','land'],{},[('Reno','RENO'),('11:02','11:02 PM')]),
('15.4','15.4','land',{},[]),
('15.5','15.6','cabin',{},[]),
('15.7','15.7','tie',{},[('18-E','SEAT 18-E'),('क्लिप-ऑन टाई','CLIP-ON TIE')]),
('16.0','16.1','M_S',{},[('"S"','FIGHTERS FLY "S" PATTERN')]),
('16.2','16.2','escort',{},[]),
('16.3','16.4','search',{},[]),
('16.5','16.5','M_jump',{},[]),
('17.0','17.0','forest',{},[]),
('17.1','17.1','bills',{},[('20 डॉलर','$20 TICKET'),('200,000','$200,000')]),
('17.2','17.2','fly',{'cta':True},[]),
('17.3','17.3','office',{},[]),
('18.0','18.0','office',{},[]),
('18.1','18.1','M_grid',{},[]),
('18.2','18.2','M_merwin',{},[('Lake Merwin','LAKE MERWIN')]),
('18.3','18.3','M_wash',{},[('Washougal','WASHOUGAL RIVER')]),
('18.4','18.4','heli',{},[('1971','1971'),('1972','MARCH-APRIL 1972')]),
('18.5','18.5','M_county',{},[('Clark','CLARK COUNTY'),('Cowlitz','COWLITZ COUNTY')]),
('18.6','18.6','M_sub',{},[('पनडुब्बी','SUBMARINE')]),
('18.7','18.7','fly',{},[('SR-71','SR-71 SPY PLANE'),('पाँच','5 MISSIONS')]),
('19.0','19.0','sketch',{},[]),
('19.1','19.1',['prof_h','prof_w','prof_e'],{},[('6 फ़ीट 1 इंच','6 FT 1 IN'),('170','170-175 LB'),('भूरी आँखें','BROWN EYES')]),
('19.2','19.2','prof_e',{},[]),
('19.3','19.4','news',{},[]),
('19.5','19.5','office',{},[('800','800+ SUSPECTS')]),
('20.0','20.3','type',NS,[('Dan Cooper','DAN COOPER'),('D. B. Cooper','D. B. COOPER')]),
('20.4','20.4','news',{},[('James Long','JAMES LONG'),('Oregon Journal','OREGON JOURNAL')]),
('20.5','20.5','tv',{},[('Walter Cronkite','WALTER CRONKITE')]),
('20.6','20.7','news',{},[]),
('21.0','21.0','tie',{},[('JCPenney','JCPENNEY'),('1968','DISCONTINUED 1968')]),
('21.1','21.2','tie',{},[]),
('21.3','21.3','dna',{},[('2001','2001')]),
('21.4','21.5','lab',{},[('टाइटेनियम','TITANIUM'),('बिस्मथ','BISMUTH'),('एक लाख','100,000+ PARTICLES')]),
('21.6','21.7','office',{},[]),
('22.0','22.0','lab',{},[]),
('22.1','22.1',['lab_b','lab_c'],{},[('2009','2009'),('Lycopodium','LYCOPODIUM'),('2024','2024'),('Kaye','KAYE & RHODES')]),
('22.2','22.5','lab',{},[]),
('23.0','23.0','forest',{'cta':True},[]),
('23.1','23.1','office',{},[]),
('24.0','24.0','flyd',{},[('1972','1972')]),
('24.1','24.3','M_mccoy',{},[('7 अप्रैल','7 APRIL 1972'),('Richard McCoy','RICHARD MCCOY JR.'),('Green Beret','FORMER GREEN BERET'),('United Airlines','UNITED AIRLINES'),('500,000','$500,000')]),
('24.4','24.4','bills',{},[]),
('24.5','24.5','M_mccoy2',{},[('45 साल','45 YEARS')]),
('24.6','24.6','susM',{},[]),
('25.0','25.0','security',{},[]),
('25.1','25.4','vane',NS,[('Cooper vane','COOPER VANE'),('Federal Aviation','FAA')]),
('26.0','26.1','river',{'cta':True},[]),
('27.0','27.2',['M_castle','hunter'],{},[('1978','1978'),('Castle Rock','CASTLE ROCK'),('13 मील','13 MILES EAST')]),
('27.3','27.4','M_tena',{},[('10 फ़रवरी 1980','10 FEBRUARY 1980'),('Tena Bar','TENA BAR'),('Brian Ingram','BRIAN INGRAM')]),
('27.5','27.6','ingram',{},[]),
('27.7','27.8','bills',{},[('5,800','$5,800'),('20 डॉलर','$20 BILLS')]),
('28.0','28.1','serial',{},[('सीरियल','SERIAL MATCH'),('9 साल','9 YEARS LATER')]),
('28.2','28.2','dig',{},[('पाँच फ़ीट','5 FT AWAY'),('तीन फ़ीट','3 FT DEEP')]),
('28.3','28.3','bills',{},[('1986','1986')]),
('28.4','28.5','auction',{},[('2008','2008'),('37,000','$37,000')]),
('28.6','28.6','M_tena',{},[]),
('28.7','28.9','M_drift',{},[]),
('29.0','29.1','news_s',{},[('John Mitchell','JOHN MITCHELL'),('1971','1971'),('1972','1972')]),
('29.2','29.3','serial',{},[]),
('29.4','29.6','bank',{},[]),
('30.0','30.5','susW',NS,[('1995','1995'),('Duane Weber','DUANE WEBER'),('Jo ने','WIFE: JO'),('1979','1979'),('1998','1998')]),
('31.0','31.4','susK',NS,[('Kenneth Christiansen','KENNETH CHRISTIANSEN'),('2003','2003')]),
('31.5','31.5','susS',NS,[('Sheridan Peterson','SHERIDAN PETERSON'),('Nepal','NEPAL')]),
('31.6','31.7','susR',NS,[('Robert Rackstraw','ROBERT RACKSTRAW'),('2016','2016'),('2019','2019')]),
('32.0','32.4','susL',NS,[('Marla Cooper','MARLA COOPER'),('L. D. Cooper','L. D. COOPER'),('2011','2011')]),
('33.0','33.0','jump',{},[]),
('33.1','33.7','cond_all',NS,[('196','196 MPH'),('10,000','10,000 FT')]),
('33.8','33.8','search',{},[]),
('33.9','33.10','chutes',{},[('चार पैराशूट','4 PARACHUTES')]),
('34.0','34.1','quad1',NS,[('पहली संभावना','THEORY 1')]),
('34.2','34.2','quad2',NS,[('दूसरी','THEORY 2')]),
('34.3','34.3','quad3',NS,[('तीसरी','THEORY 3')]),
('34.4','34.4','quad4',NS,[('चौथी','THEORY 4')]),
('34.5','34.5','quad',NS,[]),
('34.6','34.6','bills',{},[('9,000','9,000+ NOTES MISSING')]),
('35.0','35.1','forest',{'cta':True},[]),
('36.0','36.2','office',{},[('8 जुलाई 2016','8 JULY 2016'),('45 साल','45 YEARS LATER')]),
('36.3','36.3','chutes',{},[]),
('36.4','36.4','files',{},[('66','66 VOLUMES')]),
('36.5','36.6','forestd',{},[]),
('37.0','37.1','cabin',{},[]),
('37.2','37.2','sketch',{},[]),
('37.3','37.3','deplane',{},[('36 यात्रियों','36 PASSENGERS')]),
('37.4','37.5','cab_tina',{},[('Tina Mucklow','TINA MUCKLOW')]),
('37.6','37.6','cockpit',{},[('Scott','CAPT. SCOTT'),('Reno','RENO')]),
('37.7','37.7','deplane',{},[]),
('38.0','38.2','security',{},[]),
('38.3','38.3','crowd',{},[]),
('38.4','38.4','fly',{},[]),
('39.0','39.0','office',{},[]),
('39.1','39.1','cond_c',NS,[]),
('39.2','39.2','jump',{},[]),
('39.3','39.3','office',{},[]),
('39.4','39.4','files',{},[('अनसुलझा','UNSOLVED')]),
('39.5','39.5','forestd',{},[]),
('40.0','40.1','deplane',{},[('36 यात्री','36 PASSENGERS')]),
('40.2','40.2','cabin2',{},[]),
('40.3','40.3','cockpit',{},[]),
('40.4','40.5','deplane',{},[]),
('40.6','40.6','deplane',{},[]),
('41.0','41.0','forest',{},[]),
('41.1','41.1','forest',{},[]),
('41.2','41.2','fly',{},[]),
('41.3','41.3',['tie','bills','hunter'],{},[('50 साल','50+ YEARS'),('800','800+ SUSPECTS')]),
('41.4','41.4','news',{},[]),
('41.5','41.5','forest',{'cta':True},[]),
('41.6','41.6','fly',{},[]),
]
SIDX={s[0]:i for i,s in enumerate(SENT)}
sent_ids=[s[0] for s in SENT]
shot_of={}
for i,(a,b,sc,op,ov) in enumerate(SB):
    for k in range(sent_ids.index(a),sent_ids.index(b)+1):shot_of[sent_ids[k]]=i
def build():
    runs=[];prev=None
    for sg in SEG:
        sid=SENT[seg_sent(sg)][0];i=shot_of.get(sid,prev if prev is not None else 0)
        if prev is not None and i==prev:runs[-1][1]=sg['b']
        else:runs.append([sg['a'],sg['b'],i])
        prev=i
    mr=[]
    for r in runs:
        if mr and (r[1]-r[0])<2.2:mr[-1][1]=r[1]
        else:mr.append(r)
    runs=mr
    runs[0][0]=0.0
    for k in range(len(runs)-1):runs[k][1]=runs[k+1][0]
    runs[-1][1]=TOTAL
    TL=[]
    for a,b,i in runs:
        sc,op=SB[i][2],SB[i][3];d=b-a
        if isinstance(sc,list):
            n=len(sc)
            for j,nm in enumerate(sc):TL.append((a+d*j/n,a+d*(j+1)/n,nm,j,i))
        elif d>9.5 and not op.get('noSplit'):
            n=int(math.ceil(d/7.5))
            for j in range(n):TL.append((a+d*j/n,a+d*(j+1)/n,sc,j,i))
        else:TL.append((a,b,sc,0,i))
    # overlays
    OV=[]
    for i,(a,b,sc,op,ov) in enumerate(SB):
        c0=SENT[sent_ids.index(a)][1];c1=SENT[sent_ids.index(b)][2];txt=SCR[c0:c1]
        for kw,text in ov:
            p=txt.find(kw)
            if p<0:continue
            c=c0+p;tms=[]
            for sg in SEG:
                if sg['rng'][0]<=c<=sg['rng'][1] and SENT[seg_sent(sg)][0] in shot_of and shot_of[SENT[seg_sent(sg)][0]]==i:
                    r0,r1=sg['rng'];f=(c-r0)/max(r1-r0,1);tms.append(sg['a']+f*(sg['b']-sg['a']))
            if not tms:
                cand=[sg for sg in SEG if shot_of.get(SENT[seg_sent(sg)][0])==i]
                if cand:tms=[cand[0]['a']]
            for tt in tms:OV.append((max(0,tt-0.3),tt+3.6,text))
    OV.sort()
    lines=[];OV2=[]
    for a,b,text in OV:
        lines=[l for l in lines if l[1]>a];used={l[2] for l in lines}
        ln=next(k for k in range(6) if k not in used);lines.append((a,b,ln));OV2.append((a,b,text,ln))
    CT=[(TL[k][0]+0.4,TL[k][1]-0.2) for k in range(len(TL)) if SB[TL[k][4]][3].get('cta')]
    return TL,OV2,CT
TL,OVR,CT=build()
STARTS=[x[0] for x in TL];NF=int(TOTAL*FPS)
def frame(i):
    t=i/FPS;k=max(0,bisect.bisect_right(STARTS,t)-1);t0,t1,nm,v,si=TL[k]
    fr=R[nm](t-t0,t1-t0,v);fr=np.clip(fr,0,255).astype(np.uint8) if fr.dtype!=np.uint8 else fr
    for a,b,text,ln in OVR:
        if a<=t<=b:pop_text(fr,text,t,a,b,int(W*0.04),int(H*(0.10+0.095*ln)),int(66*W/1920))
    for a,b in CT:cta(fr,t,a,b)
    fr=finish(fr,t)
    if t1-t<3.2/FPS and k<len(TL)-1:fr=cv2.blur(fr,(int(W*0.07),1))
    return fr
if __name__=='__main__':
    print(len(TL),'shots',round(TOTAL,1),'len OV',len(OVR))
    unm=[s[0] for s in SB]
    miss=[x for x in sent_ids if x not in shot_of];print('sentences not in storyboard:',miss)
    ds=[x[1]-x[0] for x in TL];print('shot dur min/max',round(min(ds),1),round(max(ds),1))
    import collections;print(collections.Counter(x[2] for x in TL).most_common(12))
