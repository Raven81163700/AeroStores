"""Build the offline visual guide and release plate from final project renders."""
from media import *
import json,csv
from pathlib import Path
from html import escape
D=ROOT/'Documentation'
# Image filenames identify the specific photograph, not the entire article.
refs={row['code']:row['url'] for row in csv.DictReader((D/'Sources.csv').open(encoding='utf-8-sig'))}
refs['SU']='https://commons.wikimedia.org/wiki/File:S24B_maks2009.jpg'
references=[
('霹雳四号展品及地面照片','S34','PL-4_museum_exhibit.jpg · PL-4_ground_test_mount.jpg','两张照片分别能看出浅色长罩、宽中翼与窄红环。取两张照片的共同轮廓，分色取自地面照片。','原 XA-16 仅保留特殊空空武器的设定。重画中翼和小尾翼，增加背部整流条。弹体比例、翼角补片及“特型”编号均为虚构。','这批米白色外壳经过多次转库，红环留有细小缺口，环缝两边的面漆比筒身磨损得更明显。','沿用霹雳系列的轮廓，让特型与普通空空弹并列存放时仍可区别。'),
('歼-7FS 早期 139 号机','S12','J7FS_139_early_ground.jpg','照片里的深绿色机头、白色机身和红色折线，成为这一款的主色和图案依据。','去掉旧版 XG-42 的短舱和前翼，以后掠翼、低置平尾和单垂尾形成完整侧影。浅灰主色、绿色垂尾顶端及短红折线均为原创配色。','这一批沿用了早期机身的绿灰分色。前段只留一笔褪色的短折线，垂尾取消大号数字，白灰漆面能看见存放时留下的擦痕。','把早期国产验证机的分色移到空地弹外壳上，保留墨绿、浅灰与一笔朱红。'),
('歼-7FS 后期迷彩照片','S14','J7FS_139_later_camo_armed_hires.jpg','只从机身迷彩提取橄榄绿与黄褐色的配色关系。该照片没有给出这款炸弹的外形。','用圆肩、收腰尾锥、冲压感尾板和外环箍取代 XB-07 的棕色头盖、银壳及三片翼。尾部借鉴早期苏式航弹的整体观感，具体轮廓为原创。','旧库移交时，弹体还留着暗绿底漆和浅黄批号。尾箍的折边掉了漆，冲压板上留有不规则的擦痕。','四块带压筋的尾板和环箍构成后视图的主要特征。'),
('霹雳二号翼下照片','S16','PL-2_underwing_redcap.jpg · S24B_maks2009.jpg','国产照片中可见红色端帽、浅色弹身及深色窄带。苏制 S-24B 展品只提供短翼和深色尾段的外观参照。','取消 XR-24 的亮橙色和黑色圆头，改用灰蓝筒身、锥形浅色罩和带压筋的尾片。核火箭弹是本项目的架空类别，与实物的性质无关。','这批灰蓝筒身沿用红色端帽。尾套与翼片之间颜色较深，接缝旁有细小磕痕，淡色环带局部褪色。','从侧面看，长直筒身一直延伸到深色尾套，短翼集中在末端。'),
('霹雳五号 E 型展示照片','S21','PL-5E_training_1.jpg','照片里可以直接观察到天蓝色外壳、红色端帽和黑色印字。这里只取展示配色。','由 PL-4T 的造型生成独立网格和贴图。保留深色窄环，天蓝底漆上只印小号批次数字。','训练库存沿用天蓝色和红色端帽，长期周转让环带和翼缘出现磨损。颜色仍与白色批次分开。','替代 XA-16 教练色版，可与白色特型直接比较。')]
def poster():
    im=back(2400,1700);d=ImageDraw.Draw(im)
    d.rectangle((100,83,111,120),fill=mint);d.text((133,102),'AERO / STORES     +     1.3',font=font(32,'mono'),fill=mint,anchor='lm')
    d.text((95,200),'特种系列    /    库存旧化涂装',font=font(68,'bold'),fill=ice,anchor='lm')
    d.text((2296,207),'架空外观设计     ·     各图独立取景',font=font(30),fill=slate,anchor='rm')
    for i,(v,row) in enumerate(list(spec.items())[:4]):
        x=100+i%2*1130;y=322+i//2*662
        d.line((x,y,x+1066,y),fill=rule,width=2)
        d.text((x,y+66),v,font=font(56,'latin'),fill=ice,anchor='lm')
        d.text((x+230,y+63),row[3],font=font(39,'bold'),fill=ice,anchor='lm')
        d.text((x+1066,y+62),row[4],font=font(30),fill=mint,anchor='rm')
        m=Image.open(R/'Isolated'/(v+'.png'));m=m.crop(m.getbbox());m.thumbnail((1030,480),Image.Resampling.LANCZOS)
        im.paste(m,(x+(1066-m.width)//2,y+133+(480-m.height)//2),m)
    im.save(R/'Special.jpg',quality=96,subsampling=0)
def write():
    poster()
    hrefs=[];sections=[];sources=[]
    stats=json.loads((D/'glTF.json').read_text())
    for i,(v,(L,d,m,n,cat,kind,code,c,desc)) in enumerate(spec.items()):
        label,key,filenames,observed,original,story,intent=references[i]
        url=refs[key]
        sources.append([code,v,label,url,filenames,observed,original])
        more='　·　[S-24B 展品]('+refs['SU']+')' if i==3 else ''
        extra='<a href="'+refs['SU']+'" target="_blank" rel="noreferrer">　S-24B ↗</a>' if i==3 else ''
        if i==3:sources.append([code,v,'S-24B 展品',refs['SU'],'S24B_maks2009.jpg','短翼和深色尾段','仅参照外形'])
        facts=f'{L:.2f} m　/　{d:.3f} m　/　{m:,} kg'
        fn=v+'.md'
        lines=[f'# {v}　{n}',f'{cat}　·　{kind}　·　非功能性外观',intent,f'![前侧](../Renders/Isolated/{v}.png)','## 架空背景',story,f'架空展示参数（总长 / 主体直径 / 质量）　{facts}。仅用于场景比例与图录。',f'## 实物参考　{code}',f'[{label} 资料]({url}){more}　{filenames}',observed,'## 原创处理',original,desc,f'![后侧](../Renders/Reverse/{v}.png)',f'Blender 集合 `AS_{v}`　·　[独立 GLB](../Exports/{v}.glb)　·　[贴图](../Textures/{v}/)　·　[返回图录](../Special.html#{v})']
        (D/fn).write_text('\n\n'.join(lines)+'\n',encoding='utf8')
        hrefs.append(f'<a href="#{v}">{v.replace("_Blue"," 教练色")}</a>')
        sections.append(f"""<article id="{v}"><div class="visual"><a href="Renders/Isolated/{v}.png"><img src="Renders/Isolated/{v}.png" alt="{n}前侧"></a><a href="Renders/Reverse/{v}.png"><img src="Renders/Reverse/{v}.png" alt="{n}后侧"></a></div>
<section><small>0{i+1}　/　{cat}　　 {kind}</small><h2>{v.replace('_Blue','')}　{n}</h2><p class="lead">{intent}</p>
<div class="data"><div>总长<b>{L:.2f} m</b></div><div>主体直径<b>{d:.3f} m</b></div><div>展示质量<b>{m:,} kg</b></div></div>
<h3>架空背景</h3><p>{story}</p><h3>实物参照　<a href="{url}" target="_blank" rel="noreferrer">{code}　{label} ↗</a>{extra}</h3><p>{observed}</p><h3>原创处理</h3><p>{original}</p>
<footer><a href="Exports/{v}.glb" download>下载 GLB ↓</a><a href="index.html#{v}">旋转查看 ↗</a><a href="Textures/{v}/">贴图 ↗</a><code>{stats[v+'.glb']['triangles']:,} TRI</code></footer></section></article>""")
    with (D/'Exhibit_sources.csv').open('w',newline='',encoding='utf-8-sig') as f:
        w=csv.writer(f);w.writerow(['ref','id','subject','source url','reference filenames','visual evidence','fictional changes']);w.writerows(sources)
    html="""<!doctype html><html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>特种系列 · AeroStores 1.3</title><style>
*{box-sizing:border-box}body{margin:0 auto;width:min(92%,1536px);background:#0e1823;color:#edf5fc;font:16px/1.76 'Microsoft YaHei',sans-serif;padding:48px 0}
a,small,header,code{color:#81e1d4;text-decoration:none}a:hover{text-decoration:underline}a:focus-visible{outline:2px solid #81e1d4}
header,nav,footer,.data{display:flex;align-items:center;gap:20px;flex-wrap:wrap}header{justify-content:space-between}header strong{font:18px Consolas;letter-spacing:2px;border-left:5px solid;padding-left:14px}
h1{font-size:clamp(30px,4vw,64px);line-height:1.2;margin:56px 0 14px}h2{font-size:clamp(27px,2.6vw,46px);margin:4px 0;line-height:1.48}h3{font-size:16px;margin:20px 0 4px}
p,.data{color:#b1c4d2;margin:0}nav{margin:30px 0;gap:12px}nav a,footer a{border:1px solid #385263;border-radius:6px;padding:6px 14px}nav a{font:16px Consolas,sans-serif}
article{display:grid;grid-template-columns:1.25fr 1fr;align-items:center;gap:5%;padding:60px 0;border-top:1px solid #3b5060}
.visual{background:radial-gradient(ellipse,#344956,#182835);border-radius:9px}.visual a{display:block}.visual a+a{border-top:1px solid #405464}img{display:block;width:100%}
.lead{font-size:18px;color:#e1edf3}.data{font-size:13px;padding:16px 0;border-block:1px solid #344853;margin:24px 0 18px;gap:10%}.data b{display:block;font:22px/1.6 Bahnschrift,Consolas;color:#edf5fc}
small{font-size:15px}footer{margin-top:26px;font-size:14px;gap:10px}footer a:first-child{background:#81e1d4;color:#102130}code{margin-left:auto}
@media(max-width:900px){article{grid-template-columns:1fr;gap:25px;padding:32px 0}.visual{display:grid;grid-template-columns:1fr 1fr}.visual a+a{border:0}.data{justify-content:space-between;gap:4px}.data b{font-size:18px}body{font-size:15px}code{display:none}footer a{padding:6px 10px}}
@media(max-width:560px){.visual{display:block}.visual a+a{border-top:1px solid #405464}}
</style><header><strong>AERO / STORES　 +　 1.3</strong><a href="index.html">← 全部资产</a></header>
<h1>特种系列</h1><p>本辑以国产战斗机和霹雳系列实拍为主，局部借鉴苏式轮廓。四个型号及一套教练配色均属架空设定。旧化版取消中文喷字和展品印章，批次数字为虚构。尺寸、质量和标识仅用于展示。<br>“霹雳”和“空地”沿用中文类别习惯。“航特”和“航火”是本项目对航空特种炸弹和航空火箭弹的简称，T 表示特型。</p><nav>""" + ''.join(hrefs)+"""</nav>"""+''.join(sections)+"""<footer><a href="index.html">返回资产库</a><a href="Renders/Revision.jpg">库存旧化对照</a><a href="Documentation/Exhibit_sources.csv">参考索引</a><a href="#">回到顶部 ↑</a></footer></html>"""
    (ROOT/'Special.html').write_text(html,encoding='utf8')
if __name__=='__main__':write()
