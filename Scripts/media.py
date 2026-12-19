"""Use Python 3 + Pillow + numpy. Windows fonts are used only for raster captions."""
from shots import *
from exhibit import spec
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from functools import lru_cache
import os,sys,time
import numpy as np
T=Path(os.getenv('AS_CACHE',ROOT.parent.parent/'work')).resolve()
R=ROOT/'Renders'
W,H=1920,1080
@lru_cache(None)
def font(n,k='reg'):
    return ImageFont.truetype('C:/Windows/Fonts/'+{'reg':'msyh.ttc','bold':'msyhbd.ttc','mono':'consola.ttf','latin':'bahnschrift.ttf'}[k],n)
def back(w,h):
    y,x=np.mgrid[0:h,0:w].astype('float32')
    v=np.exp(-((x/w-.535)**2*2.7+(y/h-.45)**2*5.3))[:,:,None]
    n=np.random.default_rng(2).normal(0,.64,(h,w,1))
    return Image.fromarray((np.array([12,21,32])+v*[30,41,49]+n).clip(0,255).astype('uint8'))
mint='#7fe1d3';ice='#ebf4fa';slate='#afc3d0';rule='#415261'
def movie():
    bg=back(W,H);seq=T/'frames';seq.mkdir(exist_ok=True)
    t=0
    for i,(v,heading,txt,s,*_) in enumerate(shots):
        plate=bg.copy()
        print(i,heading,flush=True)
        for j in range(s*fps):
            path=T/'raw'/f'{i:02}_{j:03}.png'
            out=seq/f'{t:04}.jpg';t+=1
            if out.is_file() and 'refresh' not in sys.argv :continue
            for trial in range(180):
                try:
                    with Image.open(path) as im:
                        crop=im.crop(im.getbbox())
                        crop.load()
                    break
                except (OSError,ValueError,SyntaxError):time.sleep(.45)
            else:raise RuntimeError(path)
            img=plate.copy()
            with Image.open(path) as shot:img.paste(shot,(0,-22),shot)
            strip=Image.new('RGB',(W,120),'#101b24')
            img.paste(strip,(0,960))
            draw=ImageDraw.Draw(img)
            draw.text((62,1018),heading,font=font(50,'latin'),fill=ice,anchor='lm')
            draw.text((380,1018),txt,font=font(32),fill=slate,anchor='lm')
            draw.text((1850,1018),f'DEPOT   /   {i+1:02}   +   {len(shots):02}',font=font(27,'mono'),fill=mint,anchor='rm')
            draw.line((0,960,1920*(j+1)/(s*fps),960),fill=mint,width=3)
            if t<=10 or i==len(shots)-1 and j>=s*fps-10:
                img=Image.blend(bg,img,min(t/10,(s*fps-j)/10))
            img.save(out,quality=96,subsampling=0)
def thumbs():
    (R/'Preview').mkdir(exist_ok=True)
    thumb=Image.new('RGB',(1500,7*142),'#26394c');draw=ImageDraw.Draw(thumb)
    for i,v in enumerate(items):
        if 'special' in sys.argv and v not in spec:continue
        path=R/'Isolated'/(v+'.png')
        im=Image.open(path);im.load()
        a,b,c,d=im.getbbox()
        assert 0<a<c<2400 and 0<b<d<1200,v
        if path.stat().st_size>4000000:im.save(path,compress_level=4)
        im=im.crop((a,b,c,d))
        tile=back(256,256);im.thumbnail((242,220),Image.Resampling.LANCZOS)
        tile.paste(im,((256-im.width)//2,(256-im.height)//2),im)
        tile.save(R/'Preview'/(v+'.png'))
        x,y=i%6*250,i//6*142
        im.thumbnail((232,112))
        thumb.paste(im,(x+(250-im.width)//2,y+(110-im.height)//2),im)
        draw.text((x+125,y+121),v,font=font(16,'mono'),fill=ice,anchor='mm')
    thumb.save(T/'all.jpg',quality=93)
if __name__=='__main__':
    if 'thumbs' in sys.argv:thumbs()
    if 'movie' in sys.argv:movie()

