import sys,os,json,re,asyncio
HERE=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,HERE+'/../film')
import story,story2
from playwright.sync_api import sync_playwright
P=story.paras();S,ts=story2.sent_times(P);TOTAL=story.TOTAL
chunks=[]
for i,s in enumerate([x[2] for x in S]):
    if not s.strip():continue
    t0=ts[i];t1=(ts[i+1] if i+1<len(ts) else TOTAL)-0.12;ws=s.split()
    L=sum(len(w)+1 for w in ws);acc=0;tm=[]
    for w in ws:
        a=t0+(t1-t0)*acc/L;acc+=len(w)+1;tm.append((a,t0+(t1-t0)*acc/L,w))
    cur=[];n=0
    for a,b,w in tm:
        cur.append((a,b,w));n+=len(w)+1
        if n>=34 or re.search(r'[,।?!;:]$',w) and n>=18:chunks.append(cur);cur=[];n=0
    if cur:
        if chunks and len(cur)<=2 and n<14 and chunks[-1][-1][1]>=cur[0][0]-0.01 and sum(len(x[2])+1 for x in chunks[-1])+n<44 and abs(chunks[-1][-1][1]-cur[0][0])<0.05:chunks[-1]+=cur
        else:chunks.append(cur)
HEAD='<html><body style="margin:0;background:transparent"><style>@font-face{font-family:P;src:url(file://%s/fonts/NSD-700.woff2)}.l{display:inline-block;white-space:nowrap;font:700 58px P;letter-spacing:0.5px;color:#f6e7c1;padding:6px 14px;text-shadow:0 0 10px #000,0 3px 6px #000,2px 2px 0 #1b1008,-2px 2px 0 #1b1008;margin:10px;position:absolute;left:0}</style>'%HERE
out=[]
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1900,'height':1400})
    for B in range(0,len(chunks),10):
        sub=chunks[B:B+10];h=HEAD
        for j,ch in enumerate(sub):h+='<div class="l" id="c%d" style="top:%dpx">'%(j,j*120)+''.join('<span>%s</span> '%w for a,b2,w in ch)+'</div>'
        pg.set_content(h+'</body></html>');pg.wait_for_timeout(250)
        for j,ch in enumerate(sub):
            k=B+j;el=pg.query_selector('#c%d'%j);bb=el.bounding_box()
            xs=pg.evaluate("(i)=>[...document.querySelectorAll('#c'+i+' span')].map(s=>{const r=s.getBoundingClientRect();return [r.left,r.right]})",j)
            el.screenshot(path=f'{HERE}/subs/{k:04d}.png',omit_background=True)
            out.append(dict(f=f'{k:04d}.png',t0=round(ch[0][0],3),t1=round(ch[-1][1]+0.12,3),w=bb['width'],h=bb['height'],words=[[round(a,3),round(b2,3),round(x[1]-bb['x'],1)] for (a,b2,w),x in zip(ch,xs)]))
    b.close()
json.dump(out,open(HERE+'/subs/subs.json','w'),ensure_ascii=False)
print(len(out),'chunks',max(o['w'] for o in out))
