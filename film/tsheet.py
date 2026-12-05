import sys;sys.argv=['x','--out','/dev/null']
exec(open('film/render.py').read().split("n0=int")[0])
import numpy as np,cv2
ts=[float(x) for x in open('/tmp/ts.txt').read().split()]
ims=[cv2.resize(frame(t),(480,270)) for t in ts]
rows=[np.hstack(ims[i:i+4]) for i in range(0,len(ims),4)]
cv2.imwrite('/tmp/ts.jpg',cv2.cvtColor(np.vstack(rows),cv2.COLOR_RGB2BGR))
