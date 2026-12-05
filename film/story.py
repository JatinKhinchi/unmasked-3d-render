import json,os,unicodedata,difflib,bisect,re,sys
HERE=os.path.dirname(os.path.abspath(__file__));ROOT=os.path.dirname(HERE)
OFF=[0.0,662.18,1301.11];TOTAL=1681.17
def sk(s):
    s=unicodedata.normalize('NFD',s);return [(c,i) for i,c in enumerate(s) if 'क'<=c<='ह' or c.isdigit()]
def paras():
    return [l.strip() for l in open(f'{ROOT}/vo25/script.txt',encoding='utf8').read().split('\n') if l.strip()]
def asr_words():
    out=[]
    for n in (1,2,3):
        for sg in json.load(open(f'{ROOT}/asr/S_{n}.json')):
            for a,b,w in sg['w']:
                if b-a>2.0:b=a+0.5
                out.append((a+OFF[n-1],b+OFF[n-1],w.strip()))
    return out
def charmap(P):
    # skeleton of full script with (para, charidx-in-para-NFC-agnostic via NFD index)
    seq=[];
    for pi,p in enumerate(P):
        for c,i in sk(p):seq.append((c,pi,i))
    return seq
def para_map(P,W):
    A=[];
    for a,b,w in W:
        for c,i in sk(w):A.append((c,a,b))
    S=charmap(P)
    sm=difflib.SequenceMatcher(None,[c for c,_,_ in S],[c for c,_,_ in A],autojunk=False)
    anch=[]
    for m in sm.get_matching_blocks():
        for k in range(m.size):anch.append((m.a+k,A[m.b+k][1]))
    idx=[a for a,_ in anch];tm=[t for _,t in anch]
    def T(si):
        j=bisect.bisect_left(idx,si)
        if j<len(idx) and idx[j]==si:return tm[j]
        if j==0:return tm[0]
        if j>=len(idx):return tm[-1]
        a0,a1=idx[j-1],idx[j];t0,t1=tm[j-1],tm[j];return t0+(t1-t0)*(si-a0)/(a1-a0)
    return S,T
def build():
    import board
    P=paras();W=asr_words();S,T=para_map(P,W)
    # first skeleton index per paragraph, and per (para,NFD char index)
    first={};pos={}
    for si,(c,pi,i) in enumerate(S):
        first.setdefault(pi,si);pos[(pi,i)]=si
    pst=[T(first[i]) for i in range(len(P))]+[TOTAL]
    pst[0]=0.0
    def tat(pi,sub):
        s=unicodedata.normalize('NFD',P[pi]);k=s.find(unicodedata.normalize('NFD',sub))
        if k<0:return None
        for j in range(k,len(s)):
            if (pi,j) in pos:return T(pos[(pi,j)])
        return None
    shots=[];ovl=[]
    for pi in range(len(P)):
        bs=board.BOARD[pi+1];t0,t1=pst[pi],pst[pi+1]
        ts=[]
        for k,(kit,kw,p) in enumerate(bs):
            t=tat(pi,kw) if kw else None
            if k==0:t=t0
            ts.append(t)
        # fill None by interpolation; enforce order
        n=len(ts)
        for k in range(n):
            if ts[k] is None:ts[k]=t0+(t1-t0)*k/n
            ts[k]=min(max(ts[k],t0),t1)
        for k in range(1,n):ts[k]=max(ts[k],ts[k-1]+0.9)
        # clamp, drop beats starting beyond para end-0.9
        keep=[(ts[k],bs[k]) for k in range(n) if ts[k]<t1-0.8 or k==0]
        for k,(t,(kit,kw,p)) in enumerate(keep):
            te=keep[k+1][0] if k+1<len(keep) else t1
            shots.append(dict(kit=kit,p=p,t=t,te=te,pi=pi))
    # fix contiguity, split long
    out=[]
    for i,s in enumerate(shots):
        te=shots[i+1]['t'] if i+1<len(shots) else TOTAL
        s['te']=te
    for s in shots:
        d=s['te']-s['t']
        if d<=0.05:continue
        n=max(1,int(-(-d//3.4)))
        for j in range(n):
            a=s['t']+d*j/n;b=s['t']+d*(j+1)/n;p=dict(s['p'])
            if j>0:
                p['seed']=p.get('seed',1)*7+j*13
                if 'tod' in p and j%2==1 and p['tod'] in('day','dawn','dusk') and False:pass
            out.append(dict(kit=s['kit'],p=p,t=round(a,3),d=round(b-a,3),pi=s['pi']))
    for kw,txt,kind in board.OVL:
        for pi in range(len(P)):
            t=tat(pi,kw)
            if t is not None:ovl.append(dict(t=round(t,2),txt=txt,kind=kind));break
        else:print('OVL miss',kw,file=sys.stderr)
    cardw=[(x['t'],x['t']+x['d']+0.5) for x in out if x['kit'] in('date_card','numcard','portrait','calendar_flip')]
    ovl.sort(key=lambda o:o['t']);keep=[];last=-9
    for o in ovl:
        if any(a-0.3<=o['t']<=b for a,b in cardw) or o['t']-last<3.1:continue
        keep.append(o);last=o['t']
    print('ovl kept',len(keep),'of',len(ovl),file=sys.stderr)
    return dict(shots=out,ovl=keep,pst=pst)
if __name__=='__main__':
    tl=build();json.dump(tl,open(f'{ROOT}/timeline.json','w'),ensure_ascii=False)
    d=[s['d'] for s in tl['shots']];print(len(d),'shots',min(d),max(d),sum(d))
    print('ovl',len(tl['ovl']));print([round(x) for x in tl['pst'][:12]])
