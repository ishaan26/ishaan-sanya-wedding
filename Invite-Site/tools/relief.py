# Sculpted envelope face and wax seal: height maps -> colour, normal, rough/metal maps.
# python tools/relief.py <petal cutouts dir> <font woff2> <monogram> <out dir>
import sys,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
cut,font,mono,out=sys.argv[1:5];rng=np.random.default_rng(5)
blur=lambda a,r:np.asarray(Image.fromarray(a.astype(np.float32),'F').filter(ImageFilter.GaussianBlur(r)),float) if r<3 else _b(a,r)
def _b(a,r):
    for _ in range(3):
        k=max(1,int(r*.95));
        for ax in(0,1):
            p=np.pad(a,[(k+1,k) if i==ax else (0,0) for i in(0,1)],'edge');c=np.cumsum(p,ax);n=2*k+1
            a=(np.take(c,range(n,c.shape[ax]),ax)-np.take(c,range(0,c.shape[ax]-n),ax))/n
    return a
def b1(a,r): return _b(a,r) if r>=1.5 else a
def stamp(n):
    i=Image.open(f'{cut}/petal_{n:02d}.png').convert('RGBA');bb=i.getchannel('A').getbbox();i=i.crop(bb);i.thumbnail((420,420));p=20
    c=Image.new('RGBA',(i.width+2*p,i.height+2*p));c.paste(i,(p,p));a=np.asarray(c).astype(float);al=a[...,3]/255
    l=(a[...,:3]@[.3,.5,.2])/255;l=l*al+(1-al)*(l*al).sum()/al.sum()
    hp=b1(l,1.5)-b1(l,40);hp=np.clip(hp/(np.abs(hp[al>.5]).max()*.75),-1,1)
    d=np.sqrt(np.clip(b1(al,16)*2-1,0,1))
    return np.dstack([(.62*d+.42*hp+.1)*al,al])
S={n:stamp(n) for n in range(1,13)}
def put(H,n,x,y,s,rot,lift,amp):
    st=S[n];k=s/max(st.shape[:2]);im=[Image.fromarray(st[...,c].astype(np.float32),'F').resize((max(2,int(st.shape[1]*k)),max(2,int(st.shape[0]*k))),Image.LANCZOS).rotate(rot,Image.BICUBIC,expand=True) for c in(0,1)]
    h,a=[np.asarray(i,float) for i in im];a=np.clip(a,0,1);hh,ww=h.shape;x0,y0=int(x-ww/2),int(y-hh/2)
    X0,Y0,X1,Y1=max(0,x0),max(0,y0),min(H.shape[1],x0+ww),min(H.shape[0],y0+hh)
    if X1<=X0 or Y1<=Y0:return
    h=h[Y0-y0:Y1-y0,X0-x0:X1-x0];a=a[Y0-y0:Y1-y0,X0-x0:X1-x0];v=H[Y0:Y1,X0:X1]
    H[Y0:Y1,X0:X1]=v*(1-a)+a*(v*.35+lift+h*amp)
def normal(H,s):
    gy,gx=np.gradient(H);n=np.dstack([-gx*s,gy*s,np.ones_like(H)]);n/=np.linalg.norm(n,axis=2,keepdims=True);return Image.fromarray(((n*.5+.5)*255).astype(np.uint8))
def save(a,n,q=88):
    (a if isinstance(a,Image.Image) else Image.fromarray(np.clip(a,0,255).astype(np.uint8))).save(f'{out}/{n}.webp',quality=q,method=6);print(n)
# ---- envelope face 1160x1780
W,Hh=1160,1780;H=np.zeros((Hh,W));cx,cy=W/2,Hh/2
L=[]
for k,(f,s,n,kind) in enumerate([(1.28,250,30,'f'),(1.12,270,26,'m'),(.97,250,26,'f'),(.83,210,24,'r'),(.70,205,20,'m'),(.56,200,20,'f'),(.44,120,20,'j')]):
    for i in range(n):
        a=(i+.5*(k%2))/n*2*np.pi;x=cx+np.cos(a)*W*.56*f;y=cy+np.sin(a)*Hh*.54*f
        t={'f':[1,2,3,4],'m':[5,6],'r':[10,11,12],'j':[7,8,9]}[kind];t=t[i%len(t)]
        rot=-np.degrees(np.arctan2(y-cy,x-cx))-90 if kind in'fr' else rng.uniform(0,360)
        put(H,t,x,y,s*(.92+.16*rng.random()),rot+rng.uniform(-6,6),.16,1.0)
H=b1(H,1.6);yy,xx=np.mgrid[0:Hh,0:W]
u=np.abs(xx-cx)/(W/2);v=np.abs(yy-cy)/(Hh/2);d=(u-v)*(W/2)*(Hh/2)/np.hypot(W/2,Hh/2)  # signed distance to the fold diagonals
wob=9*np.sin(np.pi*np.clip(u,0,1)*2);d=d+wob
edge=np.minimum.reduce([xx,yy,W-1-xx,Hh-1-yy])
band=np.clip((19-np.abs(d))/3,0,1);H=H*(1-band)+band*.42
gold=np.clip((2.6-np.abs(np.abs(d)-13))/1.2,0,1);gold=np.maximum(gold,np.clip((2.6-np.abs(edge-14))/1.2,0,1));eb=np.clip((21-edge)/3,0,1);H=H*(1-eb)+eb*.42
bead=np.clip((3.6-np.hypot((((np.hypot(xx-cx,yy-cy))%18)-9),d*0+np.abs(d)-6.5*0))/1.5,0,1)*(np.abs(d)<9)
gold=np.maximum(gold,bead);H+=gold*.16
grain=b1(rng.normal(size=H.shape),1.5);H2=H+grain*.02
ao=np.clip(1-(b1(H,14)-H)*1.05,.6,1.08);t=np.clip(H/1.25,0,1)[...,None]
lo,mid,hi=np.array([226,150,38]),np.array([243,184,66]),np.array([252,214,116])
c=np.where(t<.5,lo+(mid-lo)*t*2,mid+(hi-mid)*(t-.5)*2)*(ao[...,None]**.8);g=gold[...,None];c=c*(1-g)+np.array([255,214,120])*g
save(c,'env_c');save(normal(H2,15),'env_n',92);save(np.dstack([ao*255,(.62-.34*gold)*255,gold*255]),'env_m')
# ---- wax seal 640
N=640;y,x=np.mgrid[0:N,0:N];X=(x-N/2)/(N/2);Y=(y-N/2)/(N/2);r=np.hypot(X,Y);th=np.arctan2(Y,X)
rim=.86+.035*np.sin(3*th+.6)+.022*np.sin(5*th+2)+.014*np.sin(9*th+1);a=np.clip((rim-r)*N/2/2,0,1)
Hs=np.sqrt(np.clip((rim-r)/.16,0,1)*(2-np.clip((rim-r)/.16,0,1)))*.75
press=np.clip((.655-r)/.03,0,1);Hs=Hs*(1-press)+press*.36
ring=np.zeros((N,N))
for n,R0,s,kk in[(20,.53,92,1),(20,.43,76,3)]:
    for i in range(n):
        q=(i+.5*(kk==3))/n*2*np.pi;put(ring,kk,N/2+np.cos(q)*R0*N/2,N/2+np.sin(q)*R0*N/2,s,-np.degrees(q)-90,.12,.5)
Hs+=b1(ring,1.6)*press*.8;core=np.clip((.335-r)/.025,0,1);Hs=Hs*(1-core)+core*.5
f=ImageFont.truetype(font,round(250 if len(mono)==1 else 130));m=Image.new('L',(N,N));ImageDraw.Draw(m).text((N/2,N/2),mono,255,f,anchor='mm')
bx=m.getbbox();m=ImageFont and Image.fromarray(np.roll(np.asarray(m),(int(N/2-(bx[1]+bx[3])/2),int(N/2-(bx[0]+bx[2])/2)),(0,1)));M=b1(np.asarray(m,float)/255,2.2);Hs+=M*.34
gl=np.clip((.012-np.abs(r-.345))/.006,0,1);Hs+=gl*.1;Hs=b1(Hs,1.5)
ao=np.clip(1-(b1(Hs,9)-Hs)*1.6,.35,1.15);c=np.array([142,20,22])*(ao*(.72+.45*Hs))[...,None];gm=np.clip(M*1.3-.15,0,1);gm=np.maximum(gm,gl);c=c*(1-gm[...,None])+np.array([255,212,120])*gm[...,None]
crack=.05*np.sin(Y*9+.5)+.035*np.sin(Y*23)+.02*np.sin(Y*51+1)
for nm,h in(('seal_l',X<crack),('seal_r',X>=crack)): save(np.dstack([np.clip(c,0,255),a*255*b1(h.astype(float),1.5)]),nm,92)
save(normal(Hs+b1(rng.normal(size=Hs.shape),3)*.03,20),'seal_n',92);save(np.dstack([Hs/1.3*255]*3),'seal_h',90);save(np.dstack([ao*255,(.3+.02*gm)*255,gm*235]),'seal_m')
# ---- petal atlas 4x3, 256 px cells
at=Image.new('RGBA',(1024,768))
for n in range(1,13):
    i=Image.open(f'{cut}/petal_{n:02d}.png').convert('RGBA');i=i.crop(i.getchannel('A').getbbox());i.thumbnail((232,232),Image.LANCZOS);at.paste(i,((n-1)%4*256+(256-i.width)//2,(n-1)//4*256+(256-i.height)//2))
at.save(f'{out}/petals.webp',quality=88,method=6)
# the haldi paste is made by tools/paste.py
