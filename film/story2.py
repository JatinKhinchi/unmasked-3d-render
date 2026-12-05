import json,re,os,sys,unicodedata,itertools
import story
from sb1 import SB as HAND,x,pin
ROOT=story.ROOT;TOTAL=story.TOTAL
MON={'जनवरी':'JANUARY','फ़रवरी':'FEBRUARY','अप्रैल':'APRIL','जुलाई':'JULY','अगस्त':'AUGUST','दिसंबर':'DECEMBER','जुलाई':'JULY'}
PLACES=[('रावलपिंडी','Rawalpindi',73.06,33.6,40),('पेशावर','Peshawar',71.57,34.01,60),('जमरूद','Jamrud',71.38,33.99,90),('तोरख़म','Torkham',71.09,34.11,80),('लंडी कोटल','Landi Kotal',71.14,34.1,80),('अटक','Attock',72.26,33.9,60),('लाहौर','Lahore',74.35,31.55,40),('मुंबई','Mumbai',72.87,19.09,25),('मरी','Murree',73.39,33.91,70),('लायलपुर','Lyallpur',73.08,31.42,40),('वाघा','Wagah',74.57,31.6,80),('अमृतसर','Amritsar',74.87,31.63,60),('दिल्ली','Delhi',77.2,28.6,25),('शिमला','Shimla',77.17,31.1,40),('आदमपुर','Adampur',75.72,31.43,60),('सिरसा','Sirsa',75.02,29.53,50),('शोरकोट','Shorkot',72.1,30.8,50),('मोंटगोमरी','Montgomery',73.07,30.67,50),('बेंगलुरु','Bengaluru',77.59,12.97,25),('पुणे','Pune',73.86,18.52,40)]
# (keywords, kit, params)
R=[(['इजेक्ट','पैराशूट की डोरी'],'eject_fall',{}),
(['भीड़','गाँव वाल','पीट','घेर'],'mob_rush',{'tod':'dusk'}),
(['गोली','गोलाबारी','तोप','धमाका','बेक़ाबू','जंग'],'sky_jets',{'mode':'hit','n':2,'flak':True,'tod':'day'}),
(['विमान','सुखोई','उड़ान','हंटर','हमला'],'sky_jets',{'mode':'fly','n':2,'tod':'day'}),
(['हवाई अड्डे','स्क्वाड्रन','रडार'],'airfield',{'mode':'park'}),
(['जीप'],'road_ride',{'veh':'jeep'}),(['ट्रक'],'road_ride',{'veh':'truck'}),(['ताँगा','ताँगे'],'tonga_pay',{}),
(['चाय'],'chai_stall',{}),(['ट्रेन','रेल'],'train_ride',{}),(['पटरी'],'walk_trail',{'mode':'rail'}),(['पुलिया'],'walk_trail',{'mode':'culvert'}),
(['चौकी','चौकियाँ'],'checkpost',{'veh':'bus'}),(['छत पर'],'road_ride',{'veh':'bus','roof':True}),(['बस'],'road_ride',{'veh':'bus'}),
(['पहाड़ी','दर्रे','दर्रा','पैदल','चले','आगे बढ़'],'walk_trail',{'mode':'path'}),
(['नक़्शे','नक़्शा','एटलस','स्केच'],'props_demo',{'mode':'atlas'}),(['कम्पास','चुंबकित'],'props_demo',{'mode':'compass'}),
(['सिले','झोले','रेशमी'],'props_demo',{'mode':'sew'}),(['कपड़ों','कुर्ता','क़मीज़','पतलून','पहनावे','दर्ज़ी','जूते'],'props_demo',{'mode':'tailor'}),
(['रुपये','पैसे','किराया','ख़र्च','भत्ते'],'props_demo',{'mode':'cash'}),(['पानी','थैला','गिलाफ़'],'props_demo',{'mode':'water'}),
(['पहचान पत्र','पहचान'],'props_demo',{'mode':'idcard'}),(['पैकेट','मेवे','पार्सल','चॉकलेट','मिल्क'],'props_demo',{'mode':'pack'}),
(['फ़ोन','कॉल','एडीसी'],'office_call',{'mode':'call','who':'clerk'}),(['क्लर्क','तलाशी'],'office_call',{'mode':'search','who':'clerk'}),
(['तहसीलदार','बहस','डाँटा','ग़ुस्सा'],'office_call',{'mode':'angry','who':'clerk'}),(['अख़बार','ख़बर','रिपोर्ट','किताब'],'props_demo',{'mode':'news'}),
(['मलबा','बक्सों','डिब्बों'],'debris_box',{}),(['पलंग','कंबल'],'bed_cover',{}),(['पुतले','तकिए'],'dummies',{}),
(['बल्ले','आख़िरी ईंट','प्लास्टर','सीमेंट'],'dig_side',{'mode':'bat','stage':0.9}),(['खुरच','चाकू','कैंची','पेचकस','खोद'],'wall_scrape',{}),
(['दीवार','ईंट','सुराख़','इंच'],'dig_side',{'mode':'dig','stage':0.5}),
(['घड़ी','बजे','घंटे'],'clock_fast',{'h0':10,'h1':14}),
(['पूछताछ','सवाल','जवाब'],'interrog',{'mode':'desk'}),(['तन्हाई','अकेल'],'solitary',{'mode':'sit'}),(['भूख'],'solitary',{'mode':'hunger'}),(['पंखे','गर्मी'],'solitary',{'mode':'fan'}),
(['कोर्ट','जिनेवा','अनुशासन','सज़ा','हुक्म'],'court_room',{}),(['पहरेदार','गार्ड','पहरा','कमांडेंट'],'camp_night',{'tod':'night'}),
(['अफ़वाह','उम्मीद','इंतज़ार','घर लौट','घर'],'cell_in',{'mode':'whisper','icon':'home'}),
(['बिजली','बादल'],'storm_city',{}),(['बारिश','तूफ़ान','भीग'],'rain_walk',{'tod':'storm'}),
(['भुट्टो','समझौता','बातचीत','कूटनीति','घोषणा'],'treaty',{}),(['वाघा','सरहद पार'],'gate_cross',{'mode':'walk'}),(['स्वागत','हीरो'],'gate_cross',{'mode':'crowd'}),
(['कोठरी','क़ैद','जेल'],'cell_in',{'mode':'group','n':3}),
(['रात'],'camp_night',{'tod':'night'}),(['सुबह'],'town_walk',{'tod':'dawn','crowd':4}),(['बाज़ार','दुकान','टोपियाँ'],'town_walk',{'tod':'day','crowd':8}),
(['चेहरों','सब्सक्राइब','लाइक'],'diya_night',{})]
MOOD=[('cell_in',{'mode':'paced','n':3}),('camp_night',{'tod':'dusk'}),('solitary',{'mode':'sit'}),('cell_in',{'mode':'lie','n':3}),('interrog',{'mode':'corner'}),('walk_trail',{'mode':'path','tod':'dusk'}),('cell_in',{'mode':'group','n':6}),('town_walk',{'tod':'day','crowd':3}),('camp_night',{'tod':'night'})]
def tod_of(s):
    for k,v in [('तूफ़ान','storm'),('बारिश','storm'),('रात','night'),('अँधेरे','night'),('शाम','dusk'),('सुबह','dawn'),('दोपहर','day'),('दिन','day')]:
        if k in s:return v
    return None
def has(k,cl,toks):
    if len(k)<=3:return k in toks
    return k in cl
def find_rules(cl):
    out=[];toks=set(re.findall(r'[\u0900-\u097F]+',cl))
    for kws,kit,p in R:
        if any(has(k,cl,toks) for k in kws) and kit not in [o[0] for o in out]:out.append((kit,dict(p)))
    return out
def sent_times(P):
    S=json.load(open(f'{HERE}/sent.json'));W=story.asr_words();SK,T=story.para_map(P,W)
    first={};
    for si,(c,pi,i) in enumerate(SK):first.setdefault(pi,si)
    # recompute times per sentence via NFD index
    pos={(pi,i):si for si,(c,pi,i) in enumerate(SK)}
    ts=[]
    for pi_,_,txt in S:
        pi=pi_-1;p=unicodedata.normalize('NFD',P[pi]);k=p.find(unicodedata.normalize('NFD',txt[:12]))
        t=None
        if k>=0:
            for j in range(k,len(p)):
                if (pi,j) in pos:t=T(pos[(pi,j)]);break
        ts.append(t)
    for i,t in enumerate(ts):
        if t is None:ts[i]=ts[i-1]+3
    ts[0]=0.0
    # redistribute jammed runs by char length
    L=[len(s[2]) for s in S];
    i=0
    while i<len(ts)-1:
        j=i
        while j+1<len(ts) and ts[j+1]-ts[j]<L[j]/14.7*0.4:j+=1
        if j>i:
            while i>0 and (ts[i]-ts[i-1])>1.8*L[i-1]/14.7+2:i-=1
            e=ts[j+1] if j+1<len(ts) else TOTAL;tot=sum(L[i:j+1]);acc=0
            for k in range(i,j+1):ts[k]=ts[i]+(e-ts[i])*acc/tot;acc+=L[k]
        i=j+1
    return S,ts
HERE=story.HERE
def ovl_of(s):
    m=re.findall(r'\d+',s);mon=[v for k,v in MON.items() if k in s]
    if mon and m:
        d=[n for n in m if len(n)<=2];y=[n for n in m if len(n)==4]
        return ' '.join(d[:1]+mon[:1]+y[:1])
    return None
def build():
    P=story.paras();S,ts=sent_times(P);shots=[];used=set();seen_place=set();cnt=itertools.count(10);prev=None
    def uniq(kit,p):
        p=dict(p)
        while (kit,json.dumps(p,sort_keys=True,default=str)) in used:p['seed']=next(cnt)*7+3
        used.add((kit,json.dumps(p,sort_keys=True,default=str)));return p
    mi=0;ovls=[]
    for i,(pn,_,txt) in enumerate(S):
        t0=ts[i];t1=ts[i+1] if i+1<len(ts) else TOTAL;d=t1-t0
        if i in HAND:beats=[(k,dict(p)) for k,p in HAND[i]]
        else:
            beats=[];cls=[c for c in re.split(r'[,،]',txt) if c.strip()]
            merged=[];
            for c in cls:
                if merged and len(merged[-1])<28:merged[-1]+=','+c
                else:merged.append(c)
            td=tod_of(txt)
            for c in merged:
                pl=[q for q in PLACES if q[0] in c and q[1] not in seen_place]
                if pl:
                    q=pl[0];seen_place.add(q[1]);beats.append(('map_route',dict(c0=(q[2],q[3],q[4]),pins=[(q[1],q[2],q[3],0.1)])));continue
                ov0=ovl_of(c)
                if ov0 and len(txt)<45:beats.append(('date_card',dict(txt=ov0,sub='',seed=next(cnt))));continue
                rr=find_rules(c)
                if rr:beats.append(rr[0])
                else:
                    k,p=MOOD[mi%len(MOOD)];mi+=1;beats.append((k,dict(p)))
            # second pass: more beats if long
        need=max(1,int(-(-d//3.2)))
        if i not in HAND and len(beats)<need:
            extra=[r for c in re.split(r'[,،]',txt) for r in find_rules(c)]+[MOOD[(mi+j)%len(MOOD)] for j in range(4)]
            for r in extra:
                if len(beats)>=need:break
                if r[0] not in [b[0] for b in beats]:beats.append((r[0],dict(r[1])));
            while len(beats)<need:
                k,p=MOOD[mi%len(MOOD)];mi+=1;beats.append((k,dict(p)))
        n=len(beats);
        if d/n<1.0:n=max(1,int(d/1.0));beats=beats[:n]
        td=tod_of(txt)
        ov=ovl_of(txt)
        for j,(k,p) in enumerate(beats):
            if td and 'tod' in p and i not in HAND:p['tod']=td
            if k in('walk_trail','road_ride','camp_night','rain_walk','sky_jets','airfield','town_walk','mob_rush') and 'tod' not in p:p['tod']=td or ['day','dawn','dusk'][j%3]
            if k==prev and i not in HAND:
                k2,p2=MOOD[mi%len(MOOD)];mi+=1
                if k2!=k:k,p=k2,dict(p2)
            p=uniq(k,p);a=t0+d*j/n;b=t0+d*(j+1)/n
            # split any >3.4
            m=max(1,int(-(-(b-a)//3.4)))
            for q in range(m):
                pp=dict(p)
                if q:pp['seed']=next(cnt)*11+q;pp=uniq(k,pp)
                shots.append(dict(kit=k,p=pp,t=round(a+(b-a)*q/m,3),d=round((b-a)/m,3),pi=pn-1))
            prev=k
        if ov and not any(b[0] in('date_card','calendar_flip') for b in beats):ovls.append(dict(t=round(t0+0.3,2),txt=ov,kind='d'))
    c=0;pc=-1
    for sh in shots:
        c=(c*5+3+len(sh['kit']))%8
        if c==pc:c=(c+1)%8
        sh['cam']=c;pc=c
    return dict(shots=shots,ovl=ovls)
if __name__=='__main__':
    tl=build();json.dump(tl,open(f'{ROOT}/timeline.json','w'),ensure_ascii=False)
    d=[s['d'] for s in tl['shots']];print(len(d),'shots',min(d),max(d),sum(d),'ovl',len(tl['ovl']))
    import collections;print(collections.Counter(s['kit'] for s in tl['shots']).most_common(8))
