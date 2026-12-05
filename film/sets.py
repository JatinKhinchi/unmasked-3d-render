from props import *
import functools
TOD={
 'day':    (['#6fb0e4','#a9d3f0','#f2ead0'],'#d9d4c0',('#7d8fb0','#b6bfd0'),('#6b7d8a','#9aa8b0'),'#b79b6a','#fff3c0'),
 'dusk':   (['#2b3868','#9a5f7e','#f0a066'],'#f2b48a',('#3a3f6a','#7a5a7a'),('#2a2e52','#5a4468'),'#6a5a4a','#ffd9a0'),
 'night':  (['#03060e','#0a1230','#1b2a58'],'#8a9ac8',('#0c1226','#1a2442'),('#070b18','#10182e'),'#121620','#cfd8ff'),
 'storm':  (['#0e1218','#222b38','#44505e'],'#6a7480',('#1a222c','#2c3744'),('#10161e','#1c2530'),'#1c222a','#aab8c8'),
 'dawn':   (['#2e3d6c','#c27d8c','#f7c98f'],'#ffd9a8',('#4a5080','#9a7a8a'),('#3a4068','#7a6478'),'#7a6a58','#ffe4b0'),
 'haze':   (['#c9a468','#e6c78c','#f4ddb0'],'#fff0c8',('#a88c62','#cdb084'),('#8c7650','#b49a6c'),'#b69a68','#fff0c8'),
 'hill':   (['#5f9ed0','#9cc6e0','#ece3c4'],'#ffffff',('#5a6a7a','#9aa8b4'),('#3f4f52','#6f7f7a'),'#8a8062','#fff3c0'),
}
def tile(fr,img,y,d,cam,x0=0,s=1.0,alpha=1.0,flip=False):
    w=img.shape[1]*s;z=cam.z
    left=(cam.x*d-(W/2)/z)-x0;i0=int(math.floor(left/w))-0;
    x=i0*w
    while True:
        sx=x+x0
        put(fr,img,sx+w/2,y,d,cam,s,0,alpha,flip=flip)
        x+=w
        if (x+x0-cam.x*d)*z>W/2+w*z:break
        if x-i0*w>w*14:break
@functools.lru_cache(maxsize=64)
def layers(kind,seed,tod):
    sk,glw,rd1,rd2,gnd,sunc=TOD[tod];night=tod in('night','storm')
    L_={}
    L_['rf']=ridge(seed,3200,600,rd1[0],rd1[1],rough=.75,base=.5)
    L_['rn']=ridge(seed+1,3200,520,rd2[0],rd2[1],rough=.6,base=.45)
    L_['h']=houses(seed+2,2800,380,night=night,wall=('#b89a6f','#a07f55','#c9ab7c','#9c8a6a') if not night else ('#2a2e3c','#262a36','#303546'))
    L_['t']=trees(seed+3,2800,380,col='#2f4a2c' if not night else '#0c1a14')
    L_['c1']=clouds(seed+4,2800,360,col='#ffffff' if tod in('day','hill') else ('#e8b0a0' if tod in('dusk','dawn') else ('#2a3550' if night else '#f0dcb0')),n=7,op=.75 if not night else .5)
    L_['c2']=clouds(seed+5,2800,360,col='#ffffff' if tod in('day','hill') else ('#c8808a' if tod in('dusk','dawn') else ('#1a2238' if night else '#e0c890')),n=7,op=.55)
    L_['fl']=field(seed+6,2400,200,cols=('#7a8f3c','#8aa047','#6c8236') if not night else ('#10180e','#141d10','#0e150c'))
    L_['mud']=houses(seed+7,3000,260,wall=('#a0825a','#b89a6f','#947850'),night=night)
    return L_
SUN=glowimg(300,'#ffe2a0');MOON=glowimg(160,'#cfd8ff')
def outdoor(fr,t,cam,tod='day',seed=1,horizon=140,houses_=True,trees_=True,field_=False,sun=(0.55,-0.28),clouds_=True,ridges=True,gcol=None):
    sk,glw,rd1,rd2,gnd,sunc=TOD[tod];Ls=layers('o',seed,tod)
    vgrad(fr,[(0,sk[0]),(.35,sk[1]),(horizon/H*0+0.62,sk[2]),(1,sk[2])])
    if tod=='night' or tod=='storm':
        if tod=='night':
            r=R(seed);
            for i in range(60):
                x=r.uniform(0,W);y=r.uniform(0,H*.5);rect(fr,x,y,x+2,y+2,(255,255,255),0.5+0.5*math.sin(t*2+i))
        put(fr,MOON,W*(sun[0]-.5)*1.0+0,-300,0.05,cam,1.0,add=True,alpha=.9) if tod=='night' else None
    else:
        put(fr,SUN,(sun[0]-.5)*W*1.4,(sun[1])*H*1.2,0.04,cam,1.4,add=True,alpha=.9)
    if clouds_:
        tile(fr,Ls['c2'],-190,0.12,cam,x0=-t*14,alpha=.9);tile(fr,Ls['c1'],-40,0.22,cam,x0=-t*24,alpha=.9)
    B=lambda img,bot:bot-img.shape[0]/2
    if ridges:
        tile(fr,Ls['rf'],B(Ls['rf'],horizon+10),0.18,cam);tile(fr,Ls['rn'],B(Ls['rn'],horizon+40),0.32,cam)
    if houses_:tile(fr,Ls['h'],B(Ls['h'],horizon+85),0.55,cam)
    if trees_:tile(fr,Ls['t'],B(Ls['t'],horizon+105),0.75,cam)
    g=hx(gcol or gnd)
    gy=int(H/2+(horizon+60-cam.y*0.9)*cam.z)
    if gy<H:
        rect(fr,0,gy,W,H,g)
        shade=np.linspace(0,.35,max(1,H-gy))[:,None,None];fr[gy:H]*=(1-shade)
    if field_:tile(fr,Ls['fl'],B(Ls['fl'],horizon+250),0.95,cam,s=1.3)
    return gy
def road(fr,cam,y=330,col='#3a3a40',t=0,dash=True,d=1.0,band=170):
    sy=int(H/2+(y-cam.y*d)*cam.z);hh=int(band*cam.z)
    rect(fr,0,sy,W,sy+hh,col)
    rect(fr,0,sy,W,sy+4,(255,255,255),0.18)
    if dash:
        ww=140;gap=120;off=(-cam.x*d*cam.z)%((ww+gap)*cam.z)
        x=-off
        while x<W:
            rect(fr,x,sy+hh*0.5,x+ww*cam.z,sy+hh*0.5+8*cam.z,(230,220,180),0.7);x+=(ww+gap)*cam.z
def rain(fr,t,intensity=1.0,ang=0.35,seed=1,col=(190,205,230),n=170,layer=0):
    r=np.random.RandomState(seed+layer);xs=r.rand(n);ys=r.rand(n);sp=r.uniform(1100,1700,n);ln=r.uniform(26,60,n)
    m=np.zeros((H,W),np.uint8)
    for i in range(int(n*intensity)):
        y=(ys[i]*H+t*sp[i])%(H+80)-40;x=(xs[i]*(W+400)-t*sp[i]*ang)%(W+400)-200
        cv2.line(m,(int(x),int(y)),(int(x-ln[i]*ang),int(y+ln[i])),255,2,cv2.LINE_AA)
    a=(m[...,None].astype(np.float32)/255*0.45);fr[:]=fr*(1-a)+np.array(col,np.float32)*a
def lightning(fr,t,seed,period=2.3,flash=0.55):
    ph=(t+seed*0.37)%period
    if ph<0.12:fr*=1.0;fr+=255*flash*(1-ph/0.12)*(0.6+0.4*math.sin(ph*90)**2)
def dust(fr,t,seed=1,n=60,col=(230,210,170),a=0.35,speed=40,size=3):
    r=np.random.RandomState(seed);xs=r.rand(n)*W;ys=r.rand(n)*H;sp=r.uniform(.4,1.4,n)
    for i in range(n):
        x=(xs[i]+t*speed*sp[i])%W;y=(ys[i]-t*speed*0.4*sp[i])%H
        rect(fr,x,y,x+size*sp[i]*1.4,y+size*sp[i]*1.4,col,a*(0.5+0.5*math.sin(t*2+i)))
def flash_circle(fr,x,y,r,col=(255,200,120),a=1.0):
    circle_soft=glowimg(int(max(8,r)),'#%02x%02x%02x'%col);blit_add(fr,circle_soft,x,y,1.0,0,a)
def vign_dark(fr,k=.5):
    y,x=np.mgrid[0:H,0:W];r=np.sqrt(((x-W/2)/(W/2))**2+((y-H/2)/(H/2))**2);fr*= (1-k*np.clip(r-.55,0,1)**1.3)[...,None]
