"""Build the offline catalogue and downsample textures for the WebGL preview only."""
from media import *
from io import BytesIO
import base64,json,struct,gzip
V=ROOT/'Viewer'
notes=[
'早期红外弹，圆窗、小三角鸭翼与翼尖滚轮。','红色保护帽与棕红色环带取自 S16。','沿用 PL-2 的外形，现有照片不足以区分窗口细节。',
'历史试验型。尖拱罩与梯形中翼参考展品，翼展为估值。','红外方案。乳白色头窗为推定形态，翼展为估值。',
'早期雷达方案。尖头外观属推定，同族翼面作参照。','简单三角鸭翼与红色保护帽，参考 S20。','沿用 B 型轮廓，展示移去保护帽的状态。','短弹体、双三角鸭翼及切尖尾翼。','与 E 型共享外观基线，未虚构内部改进。',
'带黄色保护罩，尾段延伸至翼根之后。','不透明窗口。翼尖滚轮和尾部采用同族外观。','宽弦中翼和独立尾舵，参考 S27 与 S28。','小中翼、后掠尾舵与浅色罩，翼展为估值。','出口型配色，主体沿用 PL-12。保险飘带另列。',
'蓝色训练涂装、红色保护帽和深色环带，参考 S21。','按 S23 文字描述去除前鸭翼和翼尖滚轮。','参考 S01 的蓝色弹体与浅色翼面，翼展为估值。','移去保护罩的窗口外观，采用深色光学材质。','红白试验外挂。按 S14 的模糊照片借用近距弹轮廓，型号未定。','蓝白试验外挂。按 S14 推测色块与轮廓，型号未定。',
'副油箱。依据 S03、S06 及机腹照片估形，尺寸和尾部细节待核。','电子吊舱占位草模。S02 仅有文字线索，外形不代表 KZ900 实物。','250 公斤级炸弹草模。仅有类别记录，未限定型号。','火箭外挂草模。报告只提及类别，筒体与端面为美术假设。','23-3 外露双管罩。参照同族科研机照片 S08，仅表现可见外壳。',
'轻型挂梁。利用 S16、S18 轮廓估形。','加高挂梁。参考 PL-8 同族图像，未复原具体制式接口。','重型挂梁。参考中距弹图像，面板及尺度为估计。','副油箱挂梁。通用外壳，尺寸为估值。','炸弹挂架草模。通用外形推定。','吊舱转接件草模。缺少对应实物近照。','轻型导轨。凹槽、导边及盖板独立分件。','宽体导轨。参考 S05、S22 的可见外形。','重型导轨。参考 S01、S30 的箱形轮廓。','红色地面保险飘带，参考 S30。未杜撰警示语。']
def preview(v):
    data=(ROOT/'Exports'/(v+'.glb')).read_bytes()
    n=struct.unpack_from('<I',data,12)[0];g=json.loads(data[20:20+n]);buf=data[28+n:]
    out=bytearray()
    pictures={f['bufferView'] for f in g.get('images',[])}
    for i,b in enumerate(g['bufferViews']):
        j=b.get('byteOffset',0);s=buf[j:j+b['byteLength']]
        if i in pictures:
            tex=Image.open(BytesIO(s));tex.thumbnail((1536,768),Image.Resampling.LANCZOS)
            dest=BytesIO();tex.save(dest,'JPEG' if g['images'][next(k for k,im in enumerate(g['images']) if im['bufferView']==i)]['mimeType']=='image/jpeg' else 'PNG',quality=91);s=dest.getvalue()
        b['byteOffset']=len(out);b['byteLength']=len(s)
        out+=s;out+=bytes(-len(out)%4)
    g['buffers'][0]['byteLength']=len(out)
    head=json.dumps(g,separators=(',',':')).encode();head+=b' '*(-len(head)%4)
    raw=struct.pack('<4s4I',b'glTF',2,28+len(head)+len(out),len(head),0x4e4f534a)+head+struct.pack('<I4s',len(out),b'BIN\x00')+out
    s=base64.b64encode(gzip.compress(raw,compresslevel=4,mtime=0)).decode()
    (V/(v+'.js')).write_text("window.ASdata['"+v+"']='"+s+"';",encoding='ascii')
def poster():
    im=back(2340,2020);d=ImageDraw.Draw(im)
    d.rectangle((106,99,118,142),fill=mint);d.text((148,122),'AERO  /  STORES      +      01',fill=mint,font=font(35,'mono'),anchor='lm')
    d.text((103,179),'霹雳系列  /  外观对照',font=font(77,'bold'),fill=ice)
    d.text((2225,235),'六组代表外观    ·    独立资产    /    非等比例',font=font(31),fill=slate,anchor='rm')
    for i,v in enumerate(['PL-2A','PL-4A','PL-5E_Blue','PL-8A_Clear','PL-11','PL-12']):
        x=108+i%2*1096;y=356+i//2*533
        d.line((x,y,x+1023,y),fill=rule,width=2)
        d.text((x,y+49),v.split('_')[0],font=font(46,'latin'),fill=ice,anchor='lm')
        d.text((x+1020,y+49),['保护帽状态','历史试验型','训练涂装','光学窗外观','宽弦中翼','后掠尾舵'][i],font=font(28),fill=slate,anchor='rm')
        asset=Image.open(R/'Isolated'/(v+'.png'));asset=asset.crop(asset.getbbox())
        asset.thumbnail((1000,370),Image.Resampling.LANCZOS)
        im.paste(asset,(x+(1023-asset.width)//2,y+96+(373-asset.height)//2),asset)
    im.save(R/'Overview.jpg',quality=96,subsampling=0)
if __name__=='__main__':
    stats=json.loads((ROOT/'Documentation/glTF.json').read_text())
    rows=[]
    assert len(items)==len(notes)+len(spec)
    for i,(v,(f,l,d,s,g,ref)) in enumerate(items.items()):
        typ='系列型号' if i<15 else '外观变体' if i<19 else '试验外挂' if i<21 else '其他外挂' if i<26 else '外部组件'
        level='类别草模' if g=='D' else '外形估计' if g=='C' else '资料复原'
        if v in spec:typ='特种系列';level=spec[v][5]
        tri=stats[v+'.glb']['triangles']
        rows.append(dict(id=v,group=typ,family=f,status=level,reference=ref,triangles=tri,note=notes[i] if v not in spec else spec[v][3]+'  /  '+spec[v][4]+'。'+spec[v][-1]))
        if 'special' in sys.argv and v not in spec:continue
        preview(v)
        img=Image.open(R/'Isolated'/(v+'.png'))
        img.thumbnail((860,430),Image.Resampling.LANCZOS)
        img.save(V/(v+'.webp'),quality=92)
    rows=rows[-len(spec):]+rows[:-len(spec)]
    (V/'catalog.js').write_text('window.assets='+json.dumps(rows,ensure_ascii=False),encoding='utf8')
    with (ROOT/'Documentation'/'Inventory.csv').open('w',newline='',encoding='utf-8-sig') as fp:
        w=csv.DictWriter(fp,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
    if 'special' not in sys.argv:poster()

