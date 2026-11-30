import json,re,difflib,numpy as np
MAP={}
for grp in ['कख','गघ','चछ','जझ','टठतथ','डढदध','णन','पफ','बभव','मं','यइ','रऋ','ल','शषस','ह','ज्ञ']:
    for ch in grp:MAP[ch]=grp[0]
MAP['ड़']='द';MAP['ढ़']='द'
def skel(s):
    out=[];idx=[]
    for i,c in enumerate(s):
        if c in MAP:out.append(MAP[c]);idx.append(i)
    return ''.join(out),idx
paras={}
for l in open('paras.txt'):
    i,x=l.rstrip('\n').split('|',1);paras[int(i)]=x
order=sorted(paras)
SCR='';pstart={}
for i in order:
    pstart[i]=len(SCR);SCR+=paras[i]+' '
asr=json.load(open('asr.json'))
off={'DB_1':0,'DB_2':607.224,'DB_3':630.674,'DB_4':1235.234}
AS='';AT=[]
for f in ['DB_1','DB_2','DB_3','DB_4']:
    for a,b,x in asr['vo/%s.mp3'%f]:
        sk,_=skel(x);n=len(sk)
        for k,c in enumerate(sk):AS+=c;AT.append(off[f]+a+(b-a)*(k+0.5)/max(n,1))
SS,SI=skel(SCR)
sm=difflib.SequenceMatcher(None,SS,AS,autojunk=False)
pts=[]
for m in sm.get_matching_blocks():
    if m.size>=4:
        for k in range(m.size):pts.append((SI[m.a+k],AT[m.b+k]))
xs=np.array([p[0] for p in pts]);ys=np.array([p[1] for p in pts])
# enforce monotonic
import bisect
def lis(a):
    tails=[];idx=[];prev=[-1]*len(a)
    for i,x in enumerate(a):
        k=bisect.bisect_left(tails,x)
        if k==len(tails):tails.append(x);idx.append(i)
        else:tails[k]=x;idx[k]=i
        prev[i]=idx[k-1] if k>0 else -1
    out=[];i=idx[-1]
    while i>=0:out.append(i);i=prev[i]
    return out[::-1]
keep=lis(list(ys));xs=xs[keep];ys=ys[keep]
CT=np.interp(np.arange(len(SCR)),xs,ys)
def tchar(i):return float(CT[min(max(i,0),len(CT)-1)])
print('matched',len(pts),'of',len(SS),'script skel chars; asr',len(AS))
if __name__=='__main__':
    for i in order:print(i,round(tchar(pstart[i]),1))
