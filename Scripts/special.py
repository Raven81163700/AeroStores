"""AeroStores / depot series. Outward-facing art meshes only."""
from geometry import *
from exhibit import spec,letters
def finishes():
    from finishes import special
    for v in spec:colors[v]=spec[v][7]
    for row in special:
        material(*row)
    mat=material('SweptWing','cbd2d1',.15,.36,.12)
    connect(mat,'KD-6T_Wing','KD-6T')
def curve(nodes):
    # Shape-preserving interpolation for painted curved panels.
    a=[(s-r)/(b-x) for (x,r),(b,s) in zip(nodes,nodes[1:])]
    slope=[a[0]]+[0 if x*y<=0 else 2*x*y/(x+y) for x,y in zip(a,a[1:])]+[a[-1]]
    points=[]
    for i,((x,r),(b,s)) in enumerate(zip(nodes,nodes[1:])):
        n=1 if r==s else 4
        for j in range(n):
            t=j/n
            points.append((x+t*(b-x),r+(s-r)*t*t*(3-2*t)+(b-x)*t*(1-t)*((1-t)*slope[i]-t*slope[i+1])))
    return points+nodes[-1:]
def skinpiece(u,name,pr,m=None):
    nodes=[(a*u.L,b*u.r) for a,b in pr]
    return u.profile(name,curve(nodes),m or u.v,96,mapUV=m is None)
def bands(u,rows):
    for x,w,rr,m in rows:
        u.ring('Collar_'+m,x*u.L,w,u.r*rr,m,96)
def bosses(u,rows):
    u.bolts('Panel_heads',[(x*u.L,r*u.r,n) for x,r,n in rows],'Nickel',u.r*.024,10)
def plate(u,x,a,length,width,m):
    # Flush, rounded insert with an inset rim and four fasteners.
    q=Quaternion(X,a);cx=x*u.L
    for inset,z,thick,mat in [(0,-.004,.013,'Seal'),(.005,.004,.006,m)]:
        u.box('Cover',q@V((cx,0,u.r+z)),(length-2*inset,width-2*inset,thick),mat,.0028,q)
    for k in (-1,1):
        for j in (-1,1):
            p=q@V((cx+k*(length/2-.015),j*(width/2-.014),u.r+.007))
            u.stud('Catch',p,q@Z,.0055,.003,'Titan',12)
def repeat(u,angles,work):
    old=set(u.col.objects);work()
    obs=[o for o in u.col.objects if o not in old]
    for a in angles:
        q=Quaternion(X,a)
        for o in obs:
            t=o.copy();u.col.objects.link(t);t.location=q@o.location
            t.rotation_mode='QUATERNION';t.rotation_quaternion=q@(o.rotation_quaternion if o.rotation_mode=='QUATERNION' else o.rotation_euler.to_quaternion())
def vane(u,n,rows,thick,m,q,tip=None,edge=None):
    o=u.airfoil(n,rows,thick,m,q);me=o.data
    if n in ('Swept_panel','Keel'):
        me.materials[0]=mats['SweptWing']
        uv=me.uv_layers.active
        for loop in me.loops:
            x,y,z=me.vertices[loop.vertex_index].co
            # Port and starboard use separate fin numerals on one atlas.
            if n=='Keel':
                t=z/3.46
                uv.data[loop.index].uv=((x-2.07)/3.46 if y<0 else (5.53-x)/3.46,t)
            else:uv.data[loop.index].uv=((x-2.07)/3.46,(1.73+z)/3.46)
    for extra in (tip,edge):
        if extra:me.materials.append(mats[extra])
    if tip or edge:
        for p in me.polygons:
            if tip and min(me.vertices[i].co.z for i in p.vertices)>rows[-2][0]-.00001:p.material_index=1
            elif edge and p.index<(len(rows)-1)*10 and p.index%10 in (0,8,9):p.material_index=len(me.materials)-1
    return o
def base(u,x1,x2,z,q,mat,w=.048):
    u.prism('Shoe',[(x1,z-.024),(x2,z-.024),(x2-.01,z+.017),(x1+.07,z+.017)],w,mat,.003,q)
    for a in [x1+.085,x2-.054]:
        for k in (-1,1):
            u.stud('Rivet',q@V((a,k*w*.5,z+.003)),q@(Y*k),.005,.003,'Edge',12)
def back(u,end,r,m):
    u.profile('Rolled_edge',[(end-.045,r*.987),(end-.036,r),(end-.005,r),(end-.0015,r*.97),(end-.0015,r*.877),(end-.006,r*.86),(end-.045,r*.854)],m,96,closed=True)
    u.profile('Shadow',[(end-.04,r*.872),(end-.006,r*.872)],'Void',80)
    u.ring('Return',end-.007,.005,r*.694,'Heat',80)
    for j in range(16):
        a=tau*j/16
        u.stud('Crown_head',V((end-.001,r*.928*cos(a),r*.928*sin(a))),X,.0035,.002,'Nickel',10)
def seamcover(u,a,start,end,w,coat):
    q=Quaternion(X,a);r=u.r
    u.prism('Raised_cover',[(start,r-.011),(end,r-.011),(end-.081,r+.017),(start+.095,r+.017)],w,coat,.005,q)
    for t in (.18,.51,.82):
        x=start+(end-start)*t
        u.box('Strap',q@V((x,0,r+.009)),(.022,w+.008,.021),'Dural',.002,q)
        u.stud('Screw',q@V((x,0,r+.019)),q@Z,.004,.003,'Titan',10)
def panel(u,t,a,rad,m):
    q=Quaternion(X,a)
    for off,scale,d,mat in [(-.001,1,.011,'Titan'),(.004,.919,.005,m),(.007,.155,.003,'Nickel')]:
        u.stud('Round_cover',q@V((t*u.L,0,u.r+off)),q@Z,rad*scale,d,mat,48 if scale>.5 else 8)
    for i in range(6):
        b=tau*i/6
        u.stud('Lock',q@V((t*u.L+.771*rad*cos(b),.771*rad*sin(b),u.r+.006)),q@Z,.003,.002,'Titan',10)
def pl(u):
    coat='Sky' if 'Blue' in u.v else 'Milk'
    u.part('Nose')
    skinpiece(u,'Tip',[(0,.032),(.003,.079),(.017,.199),(.0325,.311)],'Vermilion' if coat=='Sky' else 'Bone')
    skinpiece(u,'Ogive',[(.032,.309),(.091,.686),(.165,.955),(.201,1)],coat if coat=='Sky' else 'Bone')
    bands(u,[(.201,.014,1.009,'Titan'),(.205,.006,1.009,'Edge')])
    u.part('Body')
    skinpiece(u,'Barrel',[(.201,1),(.893,1),(.948,.97),(.992,.894)])
    bands(u,[(.279,.012,1.009,'Stone'),(.426,.009,1.008,'Nickel'),(.68,.019,1.013,'Titan'),(.764,.011,1.01,'Dural'),(.918,.022,1.003,'Dural')])
    bosses(u,[(.214,1,20),(.268,1,20),(.414,1,22),(.692,1,24),(.776,1,24)])
    u.part('Trim')
    seamcover(u,0,.957,2.876,.073,coat)
    for a in [-1,1]:
        plate(u,.364,.94*a,.167,.066,coat);panel(u,.729,a*1.15,.035,coat)
    u.part('Midwing')
    def wing():
        q=Quaternion(X,pi/4)
        base(u,1.554,2.23,.184,q,coat)
        vane(u,'Broad_panel',[(.17,1.572,2.221),(.225,1.622,2.225),(.525,1.953,2.301),(.553,1.987,2.275)],.033,coat,q,None,'Dural')
        u.profile('Root_spline',[(1.594,.003),(1.676,.016),(2.141,.016),(2.258,.003)],coat,20,q@V((0,0,.222)))
        for x in [1.735,2.095]:
            u.profile('Root_joint',[(x-.008,.017),(x+.008,.017)],'Dural',20,q@V((0,0,.222)))
        u.prism('End_plate',[(2.186,.482),(2.28,.482),(2.263,.544),(2.201,.544)],.012,'Dural',.001,q)
        for j in [-1,1]:
            u.stud('Face_pin',q@V((2.23,.006*j,.513)),q@(Y*j),.009,.003,'Nickel',12)
    repeat(u,[pi/2,pi,1.5*pi],wing)
    u.part('Tail')
    def tail():
        q=Quaternion(X,pi/4)
        base(u,2.94,3.414,.179,q,coat)
        vane(u,'Aft_panel',[(.168,2.967,3.386),(.217,2.999,3.386),(.405,3.155,3.435),(.423,3.178,3.423)],.029,coat,q,None,'Dural')
        u.prism('Heel',[(3.319,.295),(3.387,.297),(3.413,.4),(3.38,.4)],.014,coat,.001,q)
    repeat(u,[pi/2,pi,1.5*pi],tail)
    u.part('Endcap');back(u,u.L,.166,'Titan')

def kd(u):
    u.part('Nose')
    skinpiece(u,'Jade_fairing',[(0,.056),(.004,.172),(.021,.393),(.065,.715),(.116,.926),(.161,.996),(.171,1)],'Green')
    bands(u,[(.171,.017,1.009,'Titan'),(.167,.007,1.002,'Seal')])
    u.part('Body')
    skinpiece(u,'Monocoque',[(.171,1),(.728,1),(.791,.957),(.869,.854),(.944,.773),(.994,.767)])
    bands(u,[(.232,.014,1.006,'Stone'),(.388,.014,1.008,'Dural'),(.622,.017,1.007,'Titan'),(.743,.016,1.004,'Nickel'),(.94,.019,.786,'Dural')])
    bosses(u,[(.18,1,32),(.221,1,28),(.396,1,32),(.634,1,32),(.731,1,28)])
    u.part('Trim')
    seamcover(u,0,1.421,3.925,.122,'ChinaGray')
    for a in [-1,1]:
        plate(u,.322,a*.32,.285,.111,'ChinaGray')
        panel(u,.433,a*1.41,.065,'ChinaGray')
        plate(u,.57,a*.77,.301,.112,'Stone')
        seamcover(u,a*2.21,2.505,3.781,.086,'ChinaGray')
    u.part('Wing')
    def wing():
        q=Quaternion(X,pi/2)
        base(u,2.292,3.873,.284,q,'ChinaGray',.117)
        vane(u,'Swept_panel',[(.232,2.24,3.84),(.36,2.391,3.911),(1.351,3.601,4.285),(1.467,3.779,4.315),(1.497,3.826,4.293)],.099,'ChinaGray',q,None,'Dural')
        u.prism('Trailing_panel',[(3.782,.424),(3.948,.427),(4.25,1.345),(4.14,1.345)],.037,'Stone',.003,q)
        for z,x in [(.55,3.944),(1.169,4.176)]:
            u.profile('Wing_bead',[(x-.313,.003),(x-.208,.028),(x-.029,.03),(x+.091,.004)],'ChinaGray',32,q@V((0,0,z)))
    repeat(u,[pi],wing)
    u.part('Fin')
    q=Quaternion(X,0)
    vane(u,'Keel',[(.186,4.221,5.312),(.333,4.398,5.305),(.874,4.986,5.324),(.938,5.058,5.306)],.071,'ChinaGray',q,'Green','Dural')
    u.prism('Dorsal_fillet',[(3.896,.275),(4.405,.222),(4.628,.496),(4.351,.368)],.08,'ChinaGray',.009,q)
    u.prism('Hinge_panel',[(5.178,.299),(5.307,.299),(5.313,.853),(5.235,.852)],.031,'Stone',.002,q)
    u.part('Tail')
    for sign in [-1,1]:
        q=Quaternion(X,sign*1.725)
        vane(u,'Stabilizer',[(.164,4.486,5.282),(.268,4.548,5.297),(.771,4.932,5.376),(.805,4.969,5.371)],.049,'ChinaGray',q,None,'Dural')
        u.profile('Fillet',[(4.425,.002),(4.622,.054),(5.205,.041),(5.356,.004)],'Stone',32,q@V((0,0,.232)))
    u.part('Endcap');back(u,u.L,.229,'Blued')
def ht(u):
    u.part('Nose')
    skinpiece(u,'Face',[(0,.132),(.002,.178),(.009,.262),(.026,.49),(.066,.736),(.121,.912),(.172,.981),(.185,.992)],'Khaki')
    u.profile('Plug',[(0,.048),(.006,.055),(.013,.054)],'Blued',48)
    bands(u,[(.009,.023,.289,'Forest'),(.182,.023,1,'Forest')])
    u.part('Body')
    skinpiece(u,'Pressed_shell',[(.185,.992),(.235,1),(.558,1),(.618,.949)])
    bands(u,[(.29,.021,1.01,'Forest'),(.557,.018,1.009,'Forest'),(.615,.031,.97,'Khaki')])
    bosses(u,[(.302,1,26),(.544,1,26)])
    u.part('Trim')
    for a in (-.79,.79):
        plate(u,.438,a,.342,.133,'Khaki')
        panel(u,.357,2.72*a,.058,'Forest')
    for t in [.334,.51]:
        plate(u,t,0,.179,.104,'Forest')
        u.stud('Crown',(t*u.L,0,.397),Z,.032,.019,'Khaki',12)
        u.stud('Insert',(t*u.L,0,.405),Z,.02,.008,'Titan',8)
    u.part('Tailcone')
    skinpiece(u,'Slope',[(.618,.949),(.703,.798),(.851,.496),(.922,.368),(.968,.328),(.99,.326)],'Khaki')
    bands(u,[(.705,.02,.807,'Forest'),(.917,.023,.396,'Forest'),(.979,.037,.346,'Forest')])
    u.profile('Aft_disc',[(3.116,.127),(3.151,.129),(3.157,.121),(3.158,.046)],'Forest',72)
    u.stud('Aft_plug',(3.158,0,0),X,.041,.012,'Blued',12)
    u.part('Tail')
    def fin():
        q=Quaternion(X,pi/4)
        u.prism('Ribbed_sheet',[(2.19,.291),(2.473,.435),(3.168,.435),(3.168,.154),(3.071,.112),(2.663,.188)],.027,'Khaki',.004,q)
        u.prism('Foot',[(2.167,.29),(2.674,.165),(3.112,.112),(3.114,.158),(2.595,.225),(2.23,.329)],.061,'Forest',.006,q)
        for z,dx in [(.244,.31),(.325,.04)]:
            u.prism('Pressed_rib',[(2.426+dx,z),(2.494+dx,z+.009),(3.08,z+.013),(3.111,z+.025),(3.044,z+.032),(2.486+dx,z+.028)],.044,'Khaki',.005,q)
        u.prism('Folded_edge',[(2.451,.411),(3.157,.411),(3.157,.436),(2.491,.436)],.048,'Forest',.004,q)
    repeat(u,[pi/2,pi,1.5*pi],fin)
    u.part('Hoop')
    u.profile('Sheet_band',[(2.828,.433),(2.831,.444),(3.175,.444),(3.18,.439),(3.18,.432),(3.175,.428),(2.833,.428)],'Khaki',112,closed=True)
    for x in [2.843,3.162]:u.ring('Folded_lip',x,.024,.45,'Forest',112)
    u.bolts('Rivets',[(2.866,.444,32),(3.139,.444,32)],'Nickel',.005,10)

def hh(u):
    u.part('Nose')
    skinpiece(u,'Cover',[(0,.076),(.006,.153),(.019,.238),(.029,.275)],'Vermilion')
    skinpiece(u,'Pencil',[(.029,.275),(.049,.358),(.128,.683),(.177,.872),(.198,.961),(.223,1)],'Milk')
    bands(u,[(.029,.009,.286,'Titan'),(.198,.013,.97,'Dural'),(.22,.018,1.012,'Titan')])
    u.part('Body')
    skinpiece(u,'Tube',[(.223,1),(.814,1),(.827,.98)])
    bands(u,[(.302,.009,1.009,'Nickel'),(.473,.012,1.015,'Dural'),(.676,.013,1.015,'Titan'),(.814,.016,1.017,'Dural')])
    bosses(u,[(.234,1,18),(.312,1,18),(.664,1,18),(.804,1,18)])
    u.part('Trim')
    seamcover(u,0,.858,1.884,.056,'Celadon')
    for a in [-1,1]:
        plate(u,.523,a*.782,.155,.066,'Celadon')
        panel(u,.731,a*1.17,.031,'Blued')
    u.part('Tail')
    skinpiece(u,'Boot',[(.82,.99),(.846,1.015),(.866,1.015),(.902,.931),(.954,.909),(.989,.901)],'Blued')
    bands(u,[(.854,.018,1.024,'Dural'),(.938,.014,.93,'Nickel'),(.979,.021,.914,'Titan')])
    def blade():
        q=Quaternion(X,0)
        u.prism('Anchor',[(2.228,.138),(2.707,.119),(2.704,.165),(2.314,.178)],.06,'Blued',.006,q)
        u.prism('Blade',[(2.262,.147),(2.489,.363),(2.693,.363),(2.727,.331),(2.643,.147)],.022,'Celadon',.003,q)
        u.prism('Pressed_channel',[(2.356,.177),(2.514,.335),(2.549,.335),(2.4,.177)],.032,'Stone',.003,q)
        u.prism('Pressed_channel',[(2.511,.177),(2.591,.335),(2.623,.335),(2.553,.177)],.032,'Celadon',.003,q)
        u.profile('Rod',[(2.301,.004),(2.338,.017),(2.642,.017),(2.683,.006)],'Dural',24,q@V((0,0,.174)))
        for x in [2.372,2.612]:
            u.profile('Socket',[(x-.018,.02),(x+.018,.02)],'Blued',24,q@V((0,0,.174)))
    repeat(u,[pi/2,pi,1.5*pi],blade)
    u.part('Endcap');back(u,u.L,.137,'Titan')

def make_special(v):
    u=Unit(v);atlas(v)
    bs=mats[v].node_tree.nodes.get('Principled BSDF')
    bs.inputs['Coat Roughness'].default_value=.27
    bs.inputs['Coat Weight'].default_value=.0 if letters[v]=='B' else .025
    l,d,m,n,cat,status,ref,_,_=spec[v]
    u.root['fictional']=True;u.root['display_mass_kg']=m;u.root['exhibit_name']=n;u.root['category']=cat
    u.col.asset_data.description='Fictional exterior / '+n+' / '+cat+' / '+status+' / '+ref
    for t in ['特种系列',cat,n]:u.col.asset_data.tags.new(t)
    {'A':pl,'G':kd,'B':ht,'R':hh}[letters[v]](u)
    return u


