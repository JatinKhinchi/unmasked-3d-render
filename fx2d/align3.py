import re,json,bisect,difflib,numpy as np
from rapidfuzz import fuzz
from align import skel,paras,order,pstart,SCR,SS,SI,asr,off,AS
SENT=[]
for pid in order:
    t=paras[pid];s=0;k=0
    for m in list(re.finditer(r'[।?]\s*',t))+[None]:
        e=m.end() if m else len(t)
        if e>s and t[s:e].strip():SENT.append((f'{pid}.{k}',pstart[pid]+s,pstart[pid]+e));k+=1
        s=e
SB=[x[1] for x in SENT]
def sent_at(ci):return max(0,bisect.bisect_right(SB,ci)-1)
SEG=[];pos=0
for f in ['DB_1','DB_2','DB_3','DB_4']:
    for a,b,x in asr['vo/%s.mp3'%f]:
        sk,_=skel(x);SEG.append(dict(a=off[f]+a,b=off[f]+b,txt=x,i0=pos,i1=pos+len(sk)));pos+=len(sk)
sm=difflib.SequenceMatcher(None,SS,AS,autojunk=False)
A2S={}
for m in sm.get_matching_blocks():
    if m.size>=4:
        for k in range(m.size):A2S[m.b+k]=SI[m.a+k]
for sg in SEG:
    cs=[A2S[i] for i in range(sg['i0'],sg['i1']) if i in A2S]
    sg['rng']=(min(cs),max(cs)) if len(cs)>=4 else None
    sg['cs']=cs
# duplicates: copy from similar neighbour
for i,sg in enumerate(SEG):
    if sg['rng'] is None:
        best=None
        for j in range(max(0,i-14),min(len(SEG),i+14)):
            if j!=i and SEG[j]['rng'] and abs(SEG[j]['a']-sg['a'])<70:
                r=fuzz.ratio(sg['txt'],SEG[j]['txt'])
                if r>72 and (best is None or r>best[0]):best=(r,j)
        if best:sg['rng']=SEG[best[1]]['rng'];sg['dup']=best[1]
# remaining: interpolate by neighbours
for i,sg in enumerate(SEG):
    if sg['rng'] is None:
        p=next((SEG[j]['rng'][1] for j in range(i-1,-1,-1) if SEG[j]['rng']),0);n=next((SEG[j]['rng'][0] for j in range(i+1,len(SEG)) if SEG[j]['rng']),p)
        sg['rng']=(p,max(p,n));sg['interp']=1
def seg_sent(sg):return sent_at((sg['rng'][0]+sg['rng'][1])//2)
if __name__=='__main__':
    print(len(SEG),sum(1 for s in SEG if 'dup' in s),sum(1 for s in SEG if 'interp' in s))
    for sg in SEG:
        if 262<sg['a']<292 or 699<sg['a']<772:print(round(sg['a'],1),SENT[seg_sent(sg)][0],'dup' if 'dup' in sg else ('INT' if 'interp' in sg else ''))
