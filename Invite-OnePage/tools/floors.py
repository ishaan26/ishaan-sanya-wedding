# Its input, the old site, is only in the git history. To run this again, first do this in the repo root: git checkout ab1c227 -- Invite-Site
# Fills the holes in the two floor pictures. Run in Invite-OnePage:
# uv run --with pillow --with opencv-python-headless --with numpy python tools/floors.py
import cv2,numpy as np
from PIL import Image
for d in ('cocktail','wedding'):
    for v in ('a','m'):
        src=f'../Invite-Site/deploy/{d}/{v}/a_floor.webp'; im=np.asarray(Image.open(src).convert('RGB')).copy(); H,W=im.shape[:2]
        lum=im.astype(int).sum(2)/3; m=(lum<40).astype('uint8')
        if d=='wedding': m[:int(H*.38)]=0
        m=cv2.dilate(m,np.ones((9,9)))
        if d=='cocktail':
            cv2.ellipse(m,(W//2,int(H*.456)),(int(W*.15),int(H*.055)),0,0,360,1,-1); m[:int(H*.2)]=0
        k=2; s=cv2.inpaint(cv2.resize(im,None,fx=1/k,fy=1/k,interpolation=cv2.INTER_AREA),cv2.resize(m,None,fx=1/k,fy=1/k,interpolation=cv2.INTER_NEAREST),9,cv2.INPAINT_TELEA)
        s=cv2.GaussianBlur(cv2.resize(s,(W,H),interpolation=cv2.INTER_CUBIC),(0,0),3); a=cv2.GaussianBlur(m.astype('float32'),(0,0),2)[...,None]; o=im*(1-a)+s*a
        Image.fromarray(o.clip(0,255).astype('uint8')).save(f'public/art/{d}/{v}/floor.webp',quality=84,method=6); print(d,v,W,H,round(float(m.mean()),3))
