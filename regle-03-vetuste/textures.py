"""Textures du gabarit B : bois de nuit / de jour, moquette neuve / usée."""
import numpy as np, cv2
rng=np.random.default_rng(7)
def noise(h,w,sx,sy):
    n=rng.random((max(2,int(h/sy)),max(2,int(w/sx)))).astype(np.float32)
    return cv2.resize(n,(w,h),interpolation=cv2.INTER_CUBIC)
def wood(base,contrast,name):
    H,W=1600,1600
    g=noise(H,W,400,6)*.5+noise(H,W,900,18)*.35+noise(H,W,200,2)*.25
    warp=noise(H,W,500,300)*60
    yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
    g=cv2.remap(g,xx,yy+warp-30,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    g=(g-g.mean())/g.std()
    v=1+g*contrast
    for k,y in enumerate(range(0,H,400)):
        v[y:y+400]*=1+(rng.random()-.5)*contrast*1.6
        v[y:y+3]*=.6
    img=np.clip(np.array(base,np.float32)[None,None]*v[...,None],0,255).astype(np.uint8)
    img=np.hstack([img,img[:,::-1]]); img=np.vstack([img,img[::-1]])  # raccord invisible
    cv2.imwrite(f'assets/{name}.jpg',img[...,::-1],[cv2.IMWRITE_JPEG_QUALITY,90])
wood((40,36,37),.10,'bois-nuit'); wood((222,196,160),.035,'bois-jour')
def carpet(base,wear,stain,name,H=760,W=980):
    global rng
    rng=np.random.default_rng(11)
    f=cv2.GaussianBlur(rng.random((H,W)).astype(np.float32),(0,0),1.6); f=(f-f.mean())/f.std()
    l=cv2.GaussianBlur(rng.random((H,W)).astype(np.float32),(0,0),4); l=(l-l.mean())/l.std()
    v=1+f*(.12-.03*wear)+l*.05
    img=np.array(base,np.float32)[None,None]*v[...,None]
    if wear:
        m=noise(H,W,330,240); m=np.clip((m-.35)*1.8,0,1)*wear
        img=img*(1-m[...,None]*.45)+np.array((190,180,166),np.float32)*m[...,None]*.45
    if stain:
        yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
        def blob(cx,cy,r,s):
            a=np.arctan2(yy-cy,xx-cx); rr=r*(1+.10*np.sin(3*a+1)+.06*np.sin(7*a)+.035*np.sin(13*a+2))
            d=np.hypot(xx-cx,yy-cy)/rr; e=np.clip((1-d)*14,0,1)
            return e*(.55+.45*np.exp(-((d-.94)/.07)**2))*s
        s=np.maximum.reduce([blob(630,330,150,1),blob(455,490,46,.9),blob(800,520,30,.9),blob(420,250,20,.8)])
        img*=1-s[...,None]*np.array((.46,.58,.70),np.float32)
    # bords
    rgb=np.clip(img,0,255).astype(np.uint8)
    a=np.zeros((H,W),np.uint8); z=20
    pts=[]
    for x in range(0,W,z*2): pts+= [(x,z),(x+z,2)]
    for y in range(0,H,z*2): pts+= [(W-z,y+z//2),(W-2,y+z+z//2)]
    for x in range(W,0,-z*2): pts+= [(x-z,H-z),(x-2*z,H-2)]
    for y in range(H,0,-z*2): pts+= [(z,y-z),(2,y-2*z)]
    cv2.fillPoly(a,[np.array(pts,np.int32)],255,cv2.LINE_AA)
    cv2.imwrite(f'assets/{name}.png',np.dstack([rgb[...,::-1],a]))
carpet((150,158,170),0,False,'moquette-neuve'); carpet((150,150,152),1,False,'moquette-usee'); carpet((150,150,152),1,True,'moquette-tachee')
