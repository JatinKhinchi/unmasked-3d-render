import sys,json,os
from kits1 import *
import importlib
for m in ['kits2','kits3','kits4']:
    try:importlib.import_module(m)
    except ModuleNotFoundError:pass
def sheet(specs,out,d=3.2,ts=(0.15,0.5,0.85),cols=3,sc=0.25):
    rows=[]
    for name,p in specs:
        fn=KITS[name];ims=[]
        for u in ts:
            fr=fn(u*d,d,dict(seed=1,**p));ims.append(cv2.resize(np.clip(fr,0,255).astype(np.uint8),(int(W*sc),int(H*sc))))
        rows.append(np.hstack(ims))
    cv2.imwrite(out,cv2.cvtColor(np.vstack(rows),cv2.COLOR_RGB2BGR))
if __name__=='__main__':
    specs=json.loads(sys.argv[1]);sheet(specs,sys.argv[2])
