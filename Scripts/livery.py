"""Generate original fictional depot liveries, not historical insignia."""
from exhibit import *
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import numpy as np,math
def paint(v):
    L,D,_,_,_,_,_,base,_=spec[v]
    series=letters[v]; blue='Blue' in v
    W,H=4096,2048 if series=='B' else 1024
    factor=math.pi*D/L*W/H
    out=ROOT/'Textures'/v;out.mkdir(exist_ok=True)
    rng=np.random.default_rng(194+sum(map(ord,v)))
    def save(im,n):im.save(out/('AS_'+v+'_'+n+'.png'),compress_level=6)
    c=Image.new('RGB',(W,H),'#'+base)
    mask=Image.new('RGBA',c.size);g=ImageDraw.Draw(mask)
    bump=Image.new('L',c.size,128);h=ImageDraw.Draw(bump)

    ink='#252929' if series!='B' else '#ede0a5'
    red='#b2281c' if series!='B' else '#efe5bc'
    def stripe(a,b,col):g.rectangle((W*a,0,W*b,H),col)
    if series=='A':
        stripe(.234,.246, '#2b3536' if blue else '#bb3023')
        stripe(.661,.668,'#283538')
    if series=='G':
        stripe(.185,.191,red);stripe(.719,.723,'#55605d')
    if series=='B':
        stripe(.27,.277,'#d3c68a')
        stripe(.58,.585,'#4d553a')
    if series=='R':
        stripe(.251,.272,'#394747');stripe(.778,.787,'#e1e4d3')
    seams=dict(A=[.203,.28,.426,.61,.68,.765,.921],B=[.185,.291,.56,.612],G=[.171,.232,.387,.554,.623,.743,.885],R=[.22,.303,.472,.676,.816])
    for t in seams[series]:
        x=int(t*W)
        g.line((x-3,0,x-3,H),(20,16,10,40),5);g.line((x,0,x,H),(20,24,28,176),2);g.line((x+2,0,x+2,H),(246,245,239,125),1)
        h.line((x,0,x,H),52,3)
        for y in range(12,H,32):
            for a in (x+10,x-10):
                g.ellipse((a-2,y-2,a+2,y+2),(25,30,29,116));h.ellipse((a-2,y-2,a+2,y+2),58)
    for j in [.125,.375,.625,.875]:
        y=int(j*H)
        g.line((W*.32,y,W*.76,y),(20,21,23,90),2);h.line((W*.32,y,W*.76,y),88,2)
    def label(px,py,img):
        img=img.resize((img.width,max(2,round(img.height/factor))),Image.Resampling.LANCZOS)
        x=int(px*W-img.width/2)
        mask.alpha_composite(img,(x,int(H*py-img.height/2)))
        mask.alpha_composite(img.rotate(180),(x,int(H*(1-py)-img.height/2)))

    # Low-contrast fictional lot numbers in place of exhibition graphics.
    numbers=dict(A='72-18',G='63-05',B='81-37',R='64-21')
    main=Image.new('RGBA',(230,88));a=ImageDraw.Draw(main)
    face='C:/Windows/Fonts/bahnschrift.ttf'
    def stamp(x,y,s,px):
        a.text((x,y),s,font=ImageFont.truetype(face,px),fill=ink,anchor='lm')
    stamp(12,26,'52-09' if blue else numbers[series],45)
    stamp(15,64,{'A':'014  6','G':'026  3','B':'061  2','R':'032  7'}[series],23)
    a.line((164,9,164,70),fill=ink,width=3)
    for i in range(3):a.rectangle((176,16+i*18,207-i*7,19+i*18),fill=ink)
    w=dict(A=164,G=147,B=221,R=163)[series]
    label(dict(A=.348,G=.295,B=.411,R=.373)[series],.75,main.resize((w,round(w*.383)),Image.Resampling.LANCZOS))
    if series=='G':
        path=[(.201,.602),(.245,.602),(.239,.613),(.297,.602),(.225,.629),(.231,.617),(.201,.617)]
        for side in [1,-1]:g.polygon([(W*x,H*(y if side>0 else 1-y)) for x,y in path],'#92382c')
    for x,y in [(.314,.44),(.492,.555),(.64,.48),(.755,.38)]:
        if x>.59 and series=='B':continue
        a=int(W*x);b=int(H*y)
        g.rounded_rectangle((a-69,b-29,a+69,b+29),13,outline=(35,35,35,159),width=3)
        for j in [-1,1]:
            for k in [-1,1]:
                i=a+j*55;r=b+k*15;g.ellipse((i-3,r-3,i+3,r+3),fill=(26,25,24,155))
    from weather import finish
    finish(out,v,tuple(bytes.fromhex(base)),mask,bump,seams[series])
def wingpaint():
    W=2048
    folder=ROOT/'Textures'/'KD-6T';folder.mkdir(exist_ok=True)
    m=Image.new('RGBA',(W,W));d=ImageDraw.Draw(m)
    gray=(68,82,85,178)
    def line(pts,w=2,c=gray):
        d.line([((x-2.07)*W/3.46,(1.73-y)*W/3.46) for x,y in pts],c,width=w)
    for t in [.44,.83,1.19,1.42]:
        line([(2.14+t,t),(4.48,t)])
    for dx in [0,.011]:
        line([(2.5+dx,.25),(3.91+dx,1.49)])
        line([(3.761+dx,.27),(4.16+dx,1.49)])
    for x,y in [(3.2,.62),(3.76,1.024)]:
        line([(x,y),(x+.158,y),(x+.158,y+.099),(x,y+.099),(x,y)])
        for j in range(4):line([(x+.036,y+.026+j*.015),(x+.113,y+.026+j*.015)],3)
    line([(4.49,-.358),(5.406,-.358)]);line([(5.14,-.32),(5.21,-.982)])
    line([(4.65,-.755),(5.398,-.755)])
    # Mirror the recessed panel lines across both fin sides.
    patch=m.crop((1100,1024,2048,1740)).transpose(Image.Transpose.FLIP_LEFT_RIGHT)
    m.paste(patch,(0,1024))
    m.paste(m.crop((0,1024,2048,2048)).transpose(Image.Transpose.FLIP_TOP_BOTTOM),(0,1024))
    from weather import finish
    finish(folder,'KD-6T_Wing',(203,210,209),m,Image.eval(m.getchannel('A'),lambda a:128-a*.35),kind='wing')
if __name__=='__main__':
    wingpaint()
    for v in spec:print(v,flush=True);paint(v)


