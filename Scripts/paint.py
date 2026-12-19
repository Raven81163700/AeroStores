"""External Python with Pillow and NumPy. Produces unlit, tiling skin maps."""
from catalog import *
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np
from math import pi
def paint(v):
    family,L,diam,*_=items[v]
    id=key(v)
    dest=ROOT/'Textures'/id
    dest.mkdir(parents=True,exist_ok=True)
    def save(im,k):im.save(dest/('AS_'+id+'_'+k+'.png'),compress_level=3)
    rng=np.random.default_rng(256+sum(map(ord,id)))
    W=4096
    H=1024 if family=='Stores' else 768
    if id=='Finish':W=H=1024
    base=colors[skin(v)]
    rgb=tuple(bytes.fromhex(base))
    m=Image.new('RGBA',(W,H));g=ImageDraw.Draw(m)
    h=Image.new('L',(W,H),128);a=ImageDraw.Draw(h)
    for p in seams[family]:
        x=round(W*p)
        g.line((x-3,0,x-3,H),(93,85,75,33),6)
        g.line((x,0,x,H),(47,51,54,167),2)
        g.line((x+2,0,x+2,H),(255,255,255,124),1)
        a.line((x,0,x,H),65,2)
        if p in seams[family][1::2]:
            for y in range(16,H,32):
                for k,b in [(4,(82,74,70,47)),(3,(57,61,66,181)),(2,(*rgb,235))]:
                    g.ellipse((x-11-k,y-k,x-11+k,y+k),b)
                a.ellipse((x-14,y-3,x-8,y+3),90,outline=59)
                g.line((x-12,y-1,x-10,y+1),(60,60,58,145),1)
    if family!='Stores':
        for side in [0,1]:
            # Stencils based on the visual density of archived images. No invented serial.
            t=Image.new('RGBA',(W,H//4)); pen=ImageDraw.Draw(t)
            c=(36,42,44,207)
            for pos,row in [(.29,3),(.57,2),(.736,1)]:
                x=int(W*pos); y=H//8-9
                if family=='PL-8' and pos==.736:continue
                for line in range(row):
                    u=x
                    for k in range(8+line*2):
                        w=int(rng.integers(2,8));pen.rectangle((u,y,u+w,y+int(rng.integers(3,7))),fill=c);u+=w+int(rng.integers(1,4))
                    y+=10
                pen.line((x-7,y+4,x+47,y+4),(144,53,35,162),2)
            if family in ['PL-4','PL-8','PL-5']:
                x=int(.253*W);y=H//8
                pen.polygon([(x-47,y),(x-12,y-8),(x-12,y-3),(x+30,y-3),(x+30,y+3),(x-12,y+3),(x-12,y+8)],fill=(170,52,31,216))
            if family=='PL-12':
                for y in [8,H//4-27]:
                    pen.rounded_rectangle((1620,y,2240,y+19),7,fill=(124,77,47,227),outline=c,width=2)
                    for x in range(1632,2240,72):pen.ellipse((x,y+7,x+4,y+11),fill=(*rgb,223))
            m.alpha_composite(t if side else t.rotate(180),(0,int(H*(.625 if side else .125))))
    from weather import finish
    finish(dest,id,rgb,m,h,seams[family])
if __name__=='__main__':
    seen=set()
    for v in items:
        if key(v) in seen or items[v][0]=='Hardware' or v=='Type23-3_Muzzle':continue
        print(v,key(v),flush=True);paint(v);seen.add(key(v))

