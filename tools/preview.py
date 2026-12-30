import sys, os, pymupdf
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
out=sys.argv[1]; os.makedirs(out,exist_ok=True)
for path in sys.argv[2:]:
    name=os.path.basename(path).rsplit('.',1)[0]
    ext=path.lower().rsplit('.',1)[-1]
    try:
        if ext in('pdf','ai'):
            d=pymupdf.open(path); p=d[0]; r=p.rect
            z=700/max(r.width,r.height)
            p.get_pixmap(matrix=pymupdf.Matrix(z,z)).save(f"{out}/{name}.png")
            info=f"{len(d)}p {r.width/72:.1f}x{r.height/72:.1f}in"
        else:
            if ext=='psd':
                from psd_tools import PSDImage
                im=PSDImage.open(path).composite()
            else:
                im=Image.open(path)
            info=f"{im.size[0]}x{im.size[1]}"
            im=im.convert('RGB'); im.thumbnail((700,700)); im.save(f"{out}/{name}.png")
        print(f"OK {info:>18}  {path}")
    except Exception as e:
        print("ERR",path,e)
