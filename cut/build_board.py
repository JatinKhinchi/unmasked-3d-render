import sys,os,json,itertools,re
HERE=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,HERE+'/../film');sys.path.insert(0,HERE)
import story,story2
from build_cut import chars_for,CAMS,PIL,NAMES,PLACES
from board_cut import BOARD
from board_p2 import BOARD2
from board_p3 import BOARD3
from board_p4 import BOARD4
BOARD.update(BOARD2);BOARD.update(BOARD3);BOARD.update(BOARD4)
W,H=1920,1080;TOTAL=story.TOTAL
NM={'parulkar':'DILIP PARULKAR','grewal':'M. S. GREWAL','harish':'HARISH SINHJI'}
PL={q[1]:q for q in PLACES}
def build(upto=None):
    P=story.paras();S,ts=story2.sent_times(P);shots=[];cnt=itertools.count(1);named=set()
    idx=sorted(BOARD)
    for i in idx:
        if upto is not None and i>upto:break
        t0=ts[i];t1=ts[i+1] if i+1<len(ts) else TOTAL;d=t1-t0;bs=BOARD[i];n=len(bs)
        if d/n<0.9:n=max(1,int(d/0.9));bs=bs[:n]
        for j,(sc,a) in enumerate(bs):
            a=dict(a);a0=t0+d*j/n;a1=t0+d*(j+1)/n;m=max(1,int(-(-(a1-a0)//3.3)))
            for q in range(m):
                v=next(cnt)*2+q*5+a.get('vs',0);cam=CAMS[(v*3+len(sc)+q)%len(CAMS)]
                who=a.get('who');ch=chars_for(sc,v,who,a.get('ex','neutral'))
                sh=dict(bg=sc,v=v,t0=round(a0+(a1-a0)*q/m,3),t1=round(a0+(a1-a0)*(q+1)/m,3),chars=ch,zoom=cam[0],focus=cam[1],ov=[],args={})
                if sc=='road':sh['args']={'veh':a.get('veh','bus'),'tod':a.get('tod',v%4)}
                if sc=='jets':sh['args']={'n':a.get('n',2+(v%2)),'flak':a.get('flak',False)}
                if sc=='map':
                    p=a['pin'];p=PL[p][1:] if isinstance(p,str) else p
                    pins=[[p[0],p[1],p[2]]] if len(p)==5 else [[p[0],p[1],p[2]]]
                    sh['args']={'c0':[p[1],p[2],p[3]] if len(p)>=4 else [p[1],p[2],40],'pins':[[p[0],p[1],p[2]]],'dur':a1-a0}
                    if a.get('pts'):sh['args']['pts']=a['pts']
                    if a.get('pins'):sh['args']['pins']=a['pins']
                    sh['pan']=0;sh['zoom']=[1,1]
                if sc=='plain':
                    if 'icon' in a:sh['ov'].append(['icon',0.1,960,430 if 'big' in a else 520,a['icon'],3.0])
                    if 'big' in a:sh['ov'].append(['big',0.2,960,H/2+150 if 'icon' in a else H/2-30,a['big'],a.get('sz',150),[1,0.86,0.35]])
                    sh['v']=a.get('pal',v)
                for k in ('tag',):
                    if k in a:sh['ov'].append(['tag',0.3,a[k][0],a[k][1],a[k][2],a[k][3] if len(a[k])>3 else None])
                if a.get('name') and a['name'] not in named:
                    named.add(a['name']);sh['ov'].append(['tag',0.3,1380 if v%2 else 540,300,NM[a['name']],a.get('rank','Flight Lieutenant')])
                if a.get('date'):sh['ov'].append(['tag',0.2,960,170,a['date'],None])
                shots.append(sh)
    shots[0]['t0']=0.0
    for a_,b_ in zip(shots,shots[1:]):a_['t1']=b_['t0']
    shots[-1]['t1']=min(shots[-1]['t1'],TOTAL) if upto is None else shots[-1]['t1']
    return dict(shots=shots,T=shots[-1]['t1'] if upto is not None else TOTAL)
if __name__=='__main__':
    up=int(sys.argv[1]) if len(sys.argv)>1 else None
    tl=build(up);json.dump(tl,open(HERE+'/../timeline_cut.json','w'),ensure_ascii=False)
    d=[s['t1']-s['t0'] for s in tl['shots']];print(len(d),round(max(d),2),round(tl['T'],1))
