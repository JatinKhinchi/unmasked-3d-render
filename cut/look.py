# FaithvsFact-style painted look helpers
import cairo,math,random,numpy as np
from engine import *
INDOOR=('cell','solitary','office','interrog','court','nightcell','hole','dig','plain','map','portrait')
def cloud_band(c,t,seed,y,sc,alpha,col,spd):
    r=random.Random(seed)
    for i in range(7):
        x=((r.uniform(0,W+600)+t*spd)%(W+700))-350;yy=y+r.uniform(-50,50);w=r.uniform(260,520)*sc;h=w*0.22
        g=cairo.RadialGradient(x,yy,5,x,yy,w*0.6);g.add_color_stop_rgba(0,col[0],col[1],col[2],alpha);g.add_color_stop_rgba(1,col[0],col[1],col[2],0)
        c.save();c.translate(x,yy);c.scale(1,h/(w*0.6));c.translate(-x,-yy);c.set_source(g);c.arc(x,yy,w*0.6,0,6.3);c.fill();c.restore()
def clouds(c,t,v,warm=True):
    col=(1,0.86,0.66) if warm else (0.7,0.75,0.9)
    cloud_band(c,t,v*7+1,230,1.5,0.24,col,9);cloud_band(c,t,v*7+2,420,1.2,0.14,col,16)
def halo(c,x,y,r,t,a=0.30):
    k=1+0.05*math.sin(t*1.6);g=cairo.RadialGradient(x,y,10,x,y,r*k);g.add_color_stop_rgba(0,1,0.82,0.5,a);g.add_color_stop_rgba(1,1,0.7,0.3,0);c.set_source(g);c.paint()
def rays(c,t,x,y,n=9,a=0.06):
    for i in range(n):
        ang=t*0.05+i*6.283/n;c.save();c.translate(x,y);c.rotate(ang);c.move_to(0,0);c.line_to(1800,-90);c.line_to(1800,90);c.close_path()
        g=cairo.LinearGradient(0,0,1800,0);g.add_color_stop_rgba(0,1,0.9,0.6,a);g.add_color_stop_rgba(1,1,0.9,0.6,0);c.set_source(g);c.fill();c.restore()
_rng=np.random.RandomState(7);GR=(_rng.randn(H,W).astype(np.float32)*5.5)
PAP=None
def grain_paper(a,t):
    global PAP
    if PAP is None:
        yy,xx=np.mgrid[0:H,0:W].astype(np.float32);PAP=(np.sin(xx*0.031)*np.sin(yy*0.027)*4+np.sin(xx*0.007+yy*0.011)*5).astype(np.float32)
    s=int(t*24)%5;g=np.roll(GR,(s*37,s*91),(0,1))
    a[...,:3]+=(g+PAP)[...,None];return a
def bloom(a):
    # cheap glow: bright areas lifted
    l=a[...,:3].mean(2,keepdims=True);m=np.clip((l-170)/85,0,1);a[...,:3]+=m*18*np.array([1.0,0.8,0.5],np.float32);return a
