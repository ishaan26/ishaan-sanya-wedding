# props: trim, scale, add soft tinted shadow, pad
import sys
from PIL import Image,ImageFilter,ImageChops
import numpy as np
Image.MAX_IMAGE_PIXELS=None
dec,cut,out=sys.argv[1:4]
def go(src,name,maxpx,shadow=True,clean=0,pad=.05):
    i=Image.open(src).convert('RGBA')
    if clean:
        a=np.asarray(i).copy();x=a[...,3].astype(float);a[...,3]=np.clip((x-clean)/(255-clean),0,1)*255;i=Image.fromarray(a)
    w0,h0=i.size;k=maxpx/max(i.size);i=i.resize((round(w0*k),round(h0*k)),Image.LANCZOS)
    p=round(max(i.size)*pad);c=Image.new('RGBA',(i.width+2*p,i.height+2*p),(0,0,0,0))
    if shadow:
        s=Image.new('RGBA',c.size,(80,25,5,0));m=Image.new('L',c.size,0);m.paste(i.getchannel('A'),(p+round(p*.12),p+round(p*.2)))
        m=m.filter(ImageFilter.GaussianBlur(p*.12)).point(lambda v:int(v*.34));s.putalpha(m);c=s
    t=Image.new('RGBA',c.size,(0,0,0,0));t.paste(i,(p,p));c=Image.alpha_composite(c,t);c.save(f'{out}/{name}.png',compress_level=3);print(name,c.size)
D={'toran':('01_Marigold_Entrance_Toran',2700,0),'urli':('02_Floating_Flower_Urli',1500,0),'thali':('03_Haldi_Ritual_Thali',1400,0),'dhol':('04_Traditional_Dhol',1600,0),'chowki':('05_Ritual_Chowki',1600,50),'kalash':('06_Floral_Kalash',1600,0),'parasol':('07_Decorative_Floral_Parasol',2000,0),'corner':('08_Marigold_Floral_Corner',1300,0),'canopy':('09_Draped_Haldi_Canopy',3200,70)}
for n,(f,m,c) in D.items(): go(f'{dec}/{f}.png',n,m,True,c)
for k in range(1,13): go(f'{cut}/petal_{k:02d}.png',f'p{k:02d}',440,False,0,.14)

go(f'{cut}/02_Front_Portrait.png','couple',3400,False)
