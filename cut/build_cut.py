import sys,os,re,json,itertools,unicodedata
HERE=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,HERE+'/../film')
import story,story2
from story2 import PLACES,ovl_of,tod_of
TOTAL=story.TOTAL
W,H=1920,1080
PIL=['parulkar','grewal','harish']
# (keywords, scene, args)
R=[(['इजेक्ट','पैराशूट'],'eject',{}),(['भीड़','गाँव वाल','पीट','घेर'],'village',{}),
(['गोली','गोलाबारी','तोप','धमाका','बेक़ाबू','जंग'],'airhit',{}),(['विमान','सुखोई','उड़ान','हंटर','हमला','बमबारी'],'jets',{}),
(['हवाई अड्डे','स्क्वाड्रन','रडार'],'airfield',{}),(['जीप'],'road',{'veh':'jeep'}),(['ट्रक'],'road',{'veh':'truck'}),(['ताँगा','ताँगे'],'road',{'veh':'tonga'}),
(['चाय','बाज़ार','दुकान','टोपियाँ'],'bazaar',{}),(['ट्रेन','रेल','पटरी'],'train',{}),(['चौकी','चौकियाँ','बस'],'road',{'veh':'bus'}),
(['पहाड़ी','दर्रे','दर्रा','पैदल','चले','आगे बढ़','रास्ते','चलते'],'trail',{}),
(['नक़्शे','नक़्शा','एटलस','स्केच'],'plain',{'icon':'book'}),(['कम्पास','चुंबकित'],'plain',{'icon':'gear'}),
(['रुपये','पैसे','किराया','ख़र्च','भत्ते'],'plain',{'icon':'money'}),(['पानी','थैला'],'plain',{'icon':'bag'}),(['पहचान पत्र','पहचान'],'plain',{'icon':'briefcase'}),
(['फ़ोन','कॉल','एडीसी'],'office',{'icon':'phone'}),(['क्लर्क','तलाशी','तहसीलदार'],'office',{}),(['अख़बार','ख़बर','रिपोर्ट','किताब'],'plain',{'icon':'bill'}),
(['घड़ी','बजे','घंटे'],'plain',{'icon':'clock'}),(['सिले','झोले','रेशमी','कपड़ों','कुर्ता','क़मीज़','पतलून','जूते'],'bazaar',{}),
(['बल्ले','आख़िरी ईंट','प्लास्टर','सीमेंट','खुरच','चाकू','कैंची','पेचकस','खोद','दीवार','ईंट','सुराख़','मलबा'],'dig',{}),
(['पलंग','कंबल','पुतले','तकिए'],'nightcell',{}),
(['पूछताछ','सवाल','जवाब'],'interrog',{}),(['तन्हाई','अकेल','भूख'],'solitary',{}),
(['कोर्ट','जिनेवा','अनुशासन','सज़ा','हुक्म','कमांडेंट'],'court',{}),(['पहरेदार','गार्ड','पहरा'],'camp',{}),
(['बिजली','बादल','बारिश','तूफ़ान'],'storm',{}),(['वाघा','स्वागत','हीरो','सरहद पार'],'border',{}),
(['समझौता','भुट्टो','कूटनीति'],'court',{}),(['अफ़वाह','उम्मीद','इंतज़ार','घर'],'cell',{}),(['कोठरी','क़ैद','जेल'],'cell',{}),(['रात'],'camp',{})]
MOOD=['cell','camp','trail','nightcell','airfield','solitary','village','jets']
EXPR=[(['डर','घबरा','ख़ौफ़'],'worried'),(['ग़ुस्सा','चिल्ला','पीट','धमकी'],'angry'),(['हँस','ख़ुश','जश्न','स्वागत','आज़ाद'],'happy'),(['सोच','योजना','समझ'],'think'),(['थके','भूख','दर्द','अकेल'],'sad'),(['चौंक','हैरान','अचानक'],'shock')]
def has(k,cl,toks):return (k in toks) if len(k)<=3 else (k in cl)
def rules(cl):
    toks=set(re.findall(r'[ऀ-ॿ]+',cl));o=[]
    for kws,sc,a in R:
        if any(has(k,cl,toks) for k in kws) and sc not in [x[0] for x in o]:o.append((sc,dict(a)))
    return o
def expr_of(s):
    for ks,e in EXPR:
        if any(k in s for k in ks):return e
    return 'neutral'
NAMES=[('पारुलकर','parulkar'),('ग्रेवाल','grewal'),('हरीश','harish')]
def who_of(s):
    w=[n for k,n in NAMES if k in s];return w or None
def chars_for(sc,v,who,ex):
    P=(who or PIL[v%3:]+PIL[:v%3]);pi=lambda i:P[i%len(P)];pose=lambda i:['idle','hips','cross','think','shrug','hold','present','sad'][(v+i)%8]
    mk=lambda n,x,s=1.25,**k:dict(dict(n=n,x=x,s=s,pose=pose(int(x)),expr=ex,flip=False),**k)
    if sc in('cell','nightcell'):
        k=1+(v%3);xs=[[960],[640,1280],[480,960,1440]][k-1];return [mk(pi(i),x,1.15,flip=(x>960),talk=[(0,9)] if i==0 else []) for i,x in enumerate(xs)]
    if sc=='solitary':return [mk(pi(0),700+(v%3)*200,1.4,expr='sad',pose='sad')]
    if sc=='camp':return [mk('guard',300+(v*380)%1300,0.8,y=850,walk=True,dx=22*(1 if v%2 else -1),flip=v%2==0,pose='hips')] if v%3 else []
    if sc=='trail':return [mk(pi(i),700+i*190,0.95,y=930,walk=True,dx=18,pose='idle') for i in range(3)]
    if sc=='village':return [mk(pi(0),960,1.15,y=1000,expr='worried',pose='up')]+[mk('villager',x,1.1,y=1010,expr='angry',flip=x>960,pose='point',talk=[(0,9)]) for x in(420,1500,1760)]
    if sc=='office':return [mk('clerk',420,1.15,y=1000,expr=ex,talk=[(0,9)]),mk(pi(0),1500,1.15,y=1000,flip=True)]
    if sc=='interrog':return [mk('officer',480,1.3,y=1030,expr='angry',talk=[(0,9)],pose='point'),mk(pi(0),1480,1.3,y=1030,flip=True,expr='worried',pose='sad')]
    if sc=='court':return [mk('officer',700,1.1,y=1020,pose='hips',expr='angry',talk=[(0,9)]),mk(pi(0),1250,1.2,y=1030,flip=True,expr='sad')]
    if sc=='border':return [mk(pi(i),620+i*220+(v*60)%200,1.0,y=1030,walk=True,dx=16,expr='happy') for i in range(3)]
    if sc=='celeb':return [mk(pi(i),620+i*340,1.25,pose='wave',expr='happy',flip=i==2) for i in range(3)]
    if sc=='bazaar':return [mk('villager' if i==0 else pi(i),600+i*340,1.0,y=1000,walk=True,dx=10,expr=ex) for i in range(3)]
    if sc=='airfield':return [mk(pi(0),1500-(v%3)*500,1.0,y=1030)]
    if sc=='hole':return [mk(pi(i),500+i*160,0.62,y=905,walk=True,dx=34,expr='worried',pose='idle') for i in range(3)]
    if sc=='refugees':return [mk('villager' if i%2==0 else 'indian',300+i*230,0.8,y=930+(i%3)*30,walk=True,dx=24+(i%3)*4,expr='sad',pose='idle') for i in range(7)]
    if sc=='portrait':return [mk(pi(0),960,1.5,pose='hips',expr='neutral')]
    return []
CAMS=[([1.0,1.12],[960,600],1),([1.35,1.2],[640,620],1),([1.35,1.2],[1280,620],1),([1.15,1.5],[960,640],0),([1.6,1.25],[960,700],0),([1.2,1.2],[700,600],1),([1.2,1.2],[1260,600],1),([1.3,1.0],[960,640],1)]
def build():
    P=story.paras();S,ts=story2.sent_times(P);shots=[];seen=set();cnt=itertools.count(1);prev=None;mi=0;pcam=-1
    first_name=set()
    for i,(pn,_,txt) in enumerate(S):
        t0=ts[i];t1=ts[i+1] if i+1<len(ts) else TOTAL;d=t1-t0
        cls=[c for c in re.split(r'[,،]',txt) if c.strip()];mg=[]
        for c in cls:
            if mg and len(mg[-1])<28:mg[-1]+=','+c
            else:mg.append(c)
        pool=[]
        for q in range(max(0,i-1),min(len(S),i+2)):
            if S[q][0]==pn:
                for r in rules(S[q][2]):
                    if r[0] not in pool and r[0] not in('map','plain'):pool.append(r[0])
        pool=pool or MOOD
        beats=[]
        for c in mg:
            ov0=ovl_of(c)
            if ov0 and len(txt)<45:beats.append(('plain',{'big':ov0},c));continue
            pl=[q for q in PLACES if q[0] in c and q[1] not in seen]
            if pl:q=pl[0];seen.add(q[1]);beats.append(('map',{'pin':q},c));continue
            rr=rules(c)
            if rr:beats.append((rr[0][0],rr[0][1],c))
            else:beats.append((pool[mi%len(pool)],{},c));mi+=1
        need=max(1,int(-(-d//3.2)))
        extra=[(r[0],r[1],txt) for c in mg for r in rules(c)]
        while len(beats)<need:
            beats.append((pool[mi%len(pool)],{},txt));mi+=1
        n=len(beats)
        if d/n<1.0:n=max(1,int(d/1.0));beats=beats[:n]
        for j,(sc,a,c) in enumerate(beats):
            if sc==prev:
                alt=[x for x in pool+MOOD if x!=sc and x!=prev];sc=alt[mi%len(alt)];mi+=1;a={}
            a0=t0+d*j/n;a1=t0+d*(j+1)/n;m=max(1,int(-(-(a1-a0)//3.4)))
            for q in range(m):
                v=next(cnt)+q*5;cam=CAMS[(v*3+len(sc))%len(CAMS)]
                if cam is CAMS[pcam%8] and False:pass
                ex=expr_of(c);who=who_of(c);ch=chars_for(sc,v,who,ex)
                sh=dict(bg=sc if sc not in('airhit','celeb') else sc,v=v,t0=round(a0+(a1-a0)*q/m,3),t1=round(a0+(a1-a0)*(q+1)/m,3),chars=ch,zoom=cam[0],focus=cam[1],ov=[],args={})
                if sc=='road':sh['args']={'veh':a.get('veh','bus'),'tod':v%4}
                if sc=='jets':sh['args']={'n':2+(v%2),'flak':('गोली' in c or 'तोप' in c)}
                if sc=='map':
                    qq=a['pin'];sh['args']={'c0':[qq[2],qq[3],qq[4]],'pins':[[qq[1],qq[2],qq[3]]],'dur':a1-a0};sh['pan']=0;sh['zoom']=[1,1];sh['ov']=[]
                if sc=='plain':
                    if 'big' in a:sh['ov']=[['big',0.2,960,H/2-30,a['big'],110,[1,0.86,0.35]]]
                    elif 'icon' in a:sh['ov']=[['icon',0.1,960,520,a['icon'],3.2]]
                if sc=='dig':sh['ov']=[]
                # overlays: names first mention
                for k,nm in NAMES:
                    if k in c and nm not in first_name and sc not in('map','plain'):
                        first_name.add(nm);sh['ov'].append(['tag',0.3,560 if (v%2) else 1360,330,{'parulkar':'DILIP PARULKAR','grewal':'M. S. GREWAL','harish':'HARISH SINHJI'}[nm],'Flight Lieutenant'])
                ov0=ovl_of(c)
                if ov0 and sc not in('plain',):sh['ov'].append(['tag',0.2,960,200,ov0,None])
                shots.append(sh)
            prev=sc
    shots[0]['t0']=0.0
    for a,b in zip(shots,shots[1:]):a['t1']=b['t0']
    shots[-1]['t1']=TOTAL
    return dict(shots=shots,T=TOTAL)
if __name__=='__main__':
    tl=build();json.dump(tl,open(HERE+'/../timeline_cut.json','w'),ensure_ascii=False);d=[s['t1']-s['t0'] for s in tl['shots']]
    import collections;print(len(d),min(d),max(d),collections.Counter(s['bg'] for s in tl['shots']).most_common(10))
