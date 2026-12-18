# python tools/pack.py <Haldi-Film/tex> : png -> webp, card cover foil maps
import sys,glob,os,json,numpy as np
from PIL import Image,ImageFilter
src=sys.argv[1]
for f in glob.glob('work/*.png'):
    n=os.path.basename(f)[:-4];Image.open(f).convert('RGBA' if n[0]in'ws' and n!='bg' else 'RGB').save(f'site/a/{n}.webp',quality=84,method=6)
i=np.asarray(Image.open('work/cover.png').convert('RGB')).astype(float)
m=np.clip((i[...,1]-95)/50,0,1);h=np.asarray(Image.fromarray((m*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.3))).astype(float)/255
gy,gx=np.gradient(h);n=np.dstack([-gx*2.2,gy*2.2,np.ones_like(h)]);n/=np.linalg.norm(n,axis=2,keepdims=True)
Image.fromarray(((n*.5+.5)*255).astype(np.uint8)).save('site/a/cover_n.webp',quality=90);Image.fromarray(np.dstack([np.full_like(m,255),(.72-.44*m)*255,m*255]).astype(np.uint8)).save('site/a/cover_m.webp',quality=90)
dim={}
for n,w in dict(toran=1400,corner=760,parasol=820,kalash=820,dhol=900,urli=900,thali=860).items():
    p=Image.open(f'{src}/{n}.png');pad=max(p.size)/1.1*.05;W0=p.width;p.thumbnail((w,w));p.save(f'site/a/{n}.webp',quality=86,method=6);dim[n]=[p.width,p.height,round(pad*p.width/W0,2)]
meta=json.load(open('work/meta.json'));json.dump({'r':meta,'p':dim},open('src/meta.json','w'))
