import sys,os,glob
from PIL import Image,ImageDraw
out=sys.argv[1]; files=sys.argv[2:]
W=360; cols=4; H=360+28
rows=(len(files)+cols-1)//cols
S=Image.new('RGB',(W*cols,H*rows),'white'); d=ImageDraw.Draw(S)
for i,f in enumerate(files):
    im=Image.open(f).convert('RGB'); im.thumbnail((W-10,W-10))
    x=(i%cols)*W; y=(i//cols)*H
    S.paste(im,(x+5,y+5)); d.rectangle([x+4,y+4,x+5+im.width,y+5+im.height],outline='#999')
    d.text((x+5,y+W+4),os.path.basename(f)[:58],fill='black')
S.save(out)
