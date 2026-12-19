"""AeroStores depot finish. Deterministic sRGB exterior patina, roughness and tangent relief."""
from pathlib import Path
import numpy as np,cv2,zlib
from PIL import Image
cv2.setNumThreads(2)
def sat(x):return np.clip(x,0,1)
def byte(x):return np.clip(x+.5,0,255).astype('uint8')
def finish(dest,key,rgb,mask,height,joins=(),kind='shell',strength=1):
    rng=np.random.default_rng(zlib.crc32(key.encode()))
    W,H=mask.size; size=(W,H)
    def noise(q,sy=None):
        a=rng.standard_normal((max(3,round(H/(sy or q))),max(3,round(W/q))),dtype=np.float32)
        return cv2.resize(a,size,interpolation=cv2.INTER_CUBIC)
    def blur(a,r):return cv2.GaussianBlur(a,(0,0),r)
    def emit(k,a):
        f=dest/('AS_'+key+'_'+k)
        if k=='BaseColor' and aux:Image.fromarray(byte(a)).save(str(f)+'.jpg',quality=96,subsampling=0,optimize=True)
        else:Image.fromarray(byte(a)).save(str(f)+'.png',compress_level=5)
    # Wear is biased to raised lips, seams, fittings and two broad handling zones.
    aux=kind in ('paint','metal','cloth')
    x=np.arange(W,dtype='f')[None,:];y=np.arange(H,dtype='f')[:,None]
    seam=np.zeros((1,W),'f'); rub=seam.copy()
    for t in joins:
        d=abs(x-W*t)
        seam=np.maximum(seam,.58*np.exp(-d/8)+.42*np.exp(-d/32))
    if aux:
        seam=np.maximum(np.exp(-np.minimum(x,W-1-x)/12),np.exp(-np.minimum(y,H-1-y)/9))
    elif kind!='wing':
        for t in [.36,.695]:
            d=abs(x-W*(t+rng.uniform(-.042,.042)))
            rub+=.46*np.exp(-(d/67)**2)+.45*np.exp(-abs(d-42)/8)
    h=np.array(height,dtype='f')
    fastener=sat((128-h)/50)
    fine=noise(1);grain=noise(3);flake=noise(8);cloud=noise(29);large=noise(105 if not aux else 60)
    grime=sat(.25+.24*large+.19*cloud+.13*flake+.08*grain)
    edge=seam+.56*blur(fastener,4)+.19*fastener
    # Interrupted scrapes with satellite flecks, short cross scratches and shallow skid lines.
    scars=np.zeros((H,W),'f')
    for _ in range(int(W*H/28500)+4):
        cx,cy=rng.integers(W),rng.integers(H)
        a=rng.normal(0,.185) if rng.random()<.73 else rng.uniform(0,3.14)
        mag=rng.uniform(12,125 if not aux else 62)
        for j in range(rng.integers(1,6)):
            px=int(cx+rng.normal(0,11));py=int(cy+rng.normal(0,5))
            k=mag*rng.uniform(.35,1.28);ang=a+rng.normal(0,.03)
            cv2.line(scars,(px,py),(int(px+k*np.cos(ang)),int(py+k*np.sin(ang))),rng.uniform(.35,1.23),int(rng.choice([1,1,1,2,3])))
    abrasion=sat(.43*noise(17,3)+.56*grime+.12)*rub
    score=(.36*fine+.48*grain+.51*flake+.39*cloud+.29*large+edge*1.84+abrasion*1.46+scars*2.03)
    if aux:
        score+=seam*(1.14+.63*cloud)-.12
    else:
        # Variable pressure from broad handling scuffs. Keep the pale belly wrap continuous.
        drag=noise(36,7)
        score+=.9*abrasion*sat(.76+drag)+sat(cloud-1.1)*.46
        if kind=='wing':score+=sat(fastener)*.9
        for f in (score,grime,large,cloud,grain,fine,flake,scars,abrasion):
            mid=.5*(f[:1]+f[-1:])
            for j in range(9):
                s=(j/9)**.5
                f[j:j+1]=s*f[j:j+1]+(1-s)*mid
                f[H-j-1:H-j]=s*f[H-j-1:H-j]+(1-s)*mid
    peel=sat((score-1.99)*2.65)*strength
    chip=sat((score-2.22)*3.8)*strength
    scratch=sat(scars*(.86+.32*grain+.26*fine+.24*cloud))*strength
    if kind=='cloth':chip*=0;peel*=0;scratch*=.26
    metal=kind=='metal'
    # Separate dull primer, dark exposed underlayer and polished scratch centres.
    under=np.array([129,116,89] if sum(rgb)>440 else [186,165,123],'f')
    steel=np.array([72,70,64] if sum(rgb)>430 else [53,49,43],'f')
    if metal:under=np.array([103,90,71],'f');steel=np.array([155,154,145],'f')
    halo=blur(peel,2.4)
    dust=sat(grime*.32+edge*(.4+.61*grime)+halo*.65+.23*abrasion)*strength
    shade=(fine*2.7+grain*2.3+flake*2.6+cloud*4.6+large*5.3+abrasion*13-3.7)*strength
    if kind=='cloth':shade+=np.sin(y*1.8)*5+np.cos(x*2.5)*4
    m=np.array(mask)
    opacity=sat(.87+.068*grain+.095*fine+.062*cloud-scratch*.54-.44*chip)
    m[:,:,3]=byte(m[:,:,3]*opacity)
    if not aux:emit('Markings',m)
    color=np.empty((H,W,3),'uint8')
    for i,base in enumerate(rgb):
        col=base*.931+[185,175,154][i]*.069
        z=col+(m[:,:,i].astype('f')-col)*(m[:,:,3]/np.float32(255))
        z+=shade
        z+=([94,79,59][i]-z)*(dust*(.51 if not metal else .4))
        z+=((under[i]+fine*9)-z)*peel
        z+=(steel[i]+cloud*12+grain*15-z)*chip
        z+=(179+fine*16-z)*scratch*.38
        z+=sat(blur(chip,1)-chip)*37
        color[:,:,i]=byte(z)
    emit('BaseColor',color)
    if aux:
        base=194 if kind=='cloth' else (115 if metal else 147)
        matte=base+cloud*8+large*5+grain*4+dust*54-chip*51-scratch*28
        emit('Roughness',np.round(matte/6)*6)
        return
    emit('Wear',np.maximum(peel,scratch*.65)*255)
    rough=142+(15 if key in ('HT-2','Bomb_250_Class') else 0)+cloud*7+large*5+dust*57+grain*3-chip*69-scratch*28
    emit('Roughness',np.round(rough/5)*5)
    relief=blur((h-128)*.006-.19*peel-.26*chip-.12*scratch,.76)
    dy,dx=np.gradient(relief)
    inv=127.5/np.sqrt(1+dx*dx+dy*dy)
    emit('Normal',np.stack((128-dx*inv,128+dy*inv,127.5+inv),axis=2))
def secondary():
    from catalog import colors,ROOT
    from PIL import Image
    out=ROOT/'Textures'/'Parts';out.mkdir(exist_ok=True)
    # Secondary part colours are shared with the Blender palette.
    from finishes import extra
    for name,c in {**colors,**{r[0]:r[1] for r in extra}}.items():
        if name in ('Lens','Opal','Crown','Void'):continue
        metal=name in ('Edge','Dural','Heat','Titan','Nickel','Brass','Blued','Seal')
        kind='metal' if metal else 'cloth' if name=='Canvas' else 'paint'
        size=(1024,512) if not metal else (512,256)
        finish(out,name,tuple(bytes.fromhex(c)),Image.new('RGBA',size),Image.new('L',size,128),kind=kind,strength=.75 if metal or name in ('Green','Bone','Amber','Cap') else 1.)
if __name__=='__main__':secondary()

