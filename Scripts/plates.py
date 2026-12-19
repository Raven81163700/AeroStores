from media import *
from io import BytesIO
import zipfile,shutil
def details():
    out=Image.new('RGB',(2360,2128),'#101b24');d=ImageDraw.Draw(out)
    d.text((70,74),'库存旧化  /  材质近景',fill=ice,font=font(56,'bold'),anchor='lm')
    d.text((2285,79),'AERO  /  STORES      +      1.3',font=font(32,'mono'),fill=mint,anchor='rm')
    for i,(v,title,txt,*_) in enumerate(shots):
        x=72+i%2*1128;y=161+i//2*649
        im=Image.open(T/'raw'/f'{i:02}_036.png')
        a,b=[(850,543),(902,539),(730,565),(1000,518),(714,546),(920,545)][i]
        im=im.crop((a-658,b-324,a+658,b+324)).resize((1088,536),Image.Resampling.LANCZOS)
        d.rectangle((x,y,x+1087,y+535),fill='#253645')
        out.paste(im,(x,y),im)
        d.text((x,y+581),v,font=font(38,'latin'),anchor='lm',fill=mint)
        d.text((x+1088,y+581),txt,font=font(28),anchor='rm',fill=ice)
    out.save(R/'Details.jpg',quality=96,subsampling=0)
    shutil.copyfile(T/'all.jpg',R/'Inventory.jpg')
def revision():
    old=ROOT.parent/'AeroStores_v1.2.zip'
    if not old.exists():return
    out=Image.new('RGB',(2160,2130),'#101b24');d=ImageDraw.Draw(out)
    d.text((76,83),'1.2    /    原始涂装',font=font(44,'bold'),fill=slate,anchor='lm')
    d.text((1104,83),'1.3    /    库存旧化',font=font(44,'bold'),fill=mint,anchor='lm')
    with zipfile.ZipFile(old) as z:
        for i,v in enumerate(['PL-4T','KD-6T','HT-2','HH-3T','PL-12','Beam_Heavy']):
            x0,y0=[(874,676),(925,852),(962,779),(931,672),(1090,607),(936,664)][i]
            y=162+i*325
            for j,image in enumerate([Image.open(BytesIO(z.read('AeroStores/Renders/Isolated/'+v+'.png'))),Image.open(R/'Isolated'/(v+'.png'))]):
                x=76+1026*j
                im=image.crop((x0-490,y0-130,x0+490,y0+130))
                d.rectangle((x,y,x+979,y+259),fill='#283b4c');out.paste(im,(x,y),im)
                d.text((x,y+287),v,font=font(23,'mono'),fill=slate if j==0 else mint,anchor='lm')
    out.save(R/'Revision.jpg',quality=96,subsampling=0)
if __name__=='__main__':details();revision()


