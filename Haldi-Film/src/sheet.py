import sys,glob
from PIL import Image
d,o,n,w=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]);f=sorted(glob.glob(d+'/*.jpg'));h=w*16//9;r=-(-len(f)//n);B=Image.new('RGB',(n*(w+4),r*(h+4)))
for i,x in enumerate(f):B.paste(Image.open(x).resize((w,h),Image.LANCZOS),(i%n*(w+4),i//n*(h+4)))
B.save(o)
