from sc3 import *
import eng
S=lambda t0,t1,fn,**kw:(t0,t1,fn,kw)
PLAN=[S(0.0,2.9,city_night),S(2.9,5.74,clock),S(5.74,8.7,storm_sky),S(8.7,11.74,lamps_out),S(11.74,15.02,camp_wall),S(15.02,18.26,hole_exit),
S(18.26,21.86,trio_walk),S(21.86,24.76,empty_hands),S(24.76,27.94,knife_fork),S(27.94,30.9,compass),S(30.9,34.74,bus_night),S(34.74,38.5,tonga),S(38.5,42.26,feet_walk),
S(42.26,44.9,map_route),S(44.9,47.52,map_afg),S(47.52,49.1,mistake),S(49.1,53.12,name_vanish),S(53.12,54.8,hourglass),S(54.8,57.4,trio_stand),S(57.4,59.4,bars),S(59.4,62.82,archive),
S(62.82,65.9,calendar_back),S(65.9,69.0,crowd_flags),S(69.0,72.4,refugees),S(72.4,75.7,border_tension),S(75.7,78.4,radar),S(78.4,81.22,airbase_dusk),S(81.22,84.4,jets_attack),S(84.4,87.0,bombs_runway),S(87.0,89.04,runway_fire),
S(89.04,91.74,radio),S(91.74,95.0,fronts),S(95.0,97.84,days),S(97.84,101.0,surrender),S(101.0,103.8,pow_column),S(103.8,107.4,celebration),S(107.4,111.0,lone_window),S(111.0,114.2,pows_guarded),S(114.2,116.88,pows_guarded,v=1)]
TOTAL=PLAN[-1][1];NF=int(round(TOTAL*FPS))
WHT=(255,255,255);YEL=(255,214,40);RED=(255,80,70)
OV=[('RAWALPINDI, PAKISTAN',0.35,2.8,W/2,900,78,WHT),('13 AUGUST 1972',3.0,5.6,W/2,860,92,YEL),('12:30 AM',3.5,5.6,W/2,970,72,WHT),
('INDIAN AIR FORCE',18.5,21.7,W/2,900,78,WHT),('9 HOURS',31.2,34.4,W/2,900,110,YEL),('TORKHAM',45.2,47.4,W/2,930,80,WHT),
('3 INDIAN PILOTS',55.0,57.3,W/2,900,90,YEL),('1971',63.0,65.8,W/2,900,130,YEL),('EAST PAKISTAN, 1971',66.1,68.9,W/2,920,80,WHT),
('3 DECEMBER 1971',78.6,81.1,W/2,920,88,YEL),('OPERATION CHENGIZ KHAN',86.2,89.0,W/2,920,84,RED),('13 DAYS',96.0,97.8,W/2,920,120,YEL),
('DHAKA, 16 DECEMBER 1971',98.0,100.9,W/2,920,80,WHT),('POWs',102.4,103.7,W/2,720,100,YEL)]
def raw(i,t):
    a,b,f,kw=PLAN[i];return f(min(max(t-a,0),b-a-1e-3),b-a,**kw)
def idx(t):
    for i,(a,b,f,kw) in enumerate(PLAN):
        if a<=t<b:return i
    return len(PLAN)-1
def frame(k):
    t=k/FPS;i=idx(t);a,b,f,kw=PLAN[i];fr=raw(i,t)
    if i>0 and t-a<0.12:
        w=1-(t-a)/0.12;pa,pb,pf,pkw=PLAN[i-1];fr=fr*(1-w)+pf(pb-pa-1e-3,pb-pa,**pkw)*w
    for txt,t0,t1,x,y,sz,col in OV:label(fr,txt,t,t0,t1,x,y,sz,col)
    return eng.finish(fr,t,bloom=0.10)
