from geometry import *
# Root, tip and intermediate stations for each distinct silhouette, from the reference plates.
def plan(u):
    v=u.v;f=u.family;L=u.L;r=u.r;S=.5*u.S
    if f=='PL-2':
        return [(r-.002,.483,.72),(.173,.699,.72)],[(r-.002,2.40,2.958),(S-.014,2.606,2.958),(S,2.622,2.944)]
    if f=='PL-5':
        if v.startswith('PL-5E'):
            return [(r-.002,.323,.531),(.127,.441,.529),(.236,.505,.525)],[(r-.002,2.263,2.862),(S-.038,2.446,2.854),(S,2.471,2.78)]
        return [(r-.002,.337,.58),(.225,.562,.58)],[(r-.002,2.474,3.096),(S-.026,2.69,3.096),(S,2.713,3.052)]
    if f=='PL-8':
        return [(r-.002,.46,.767),(.207,.666,.767),(.229,.739,.758)],[(r-.003,2.096,2.479),(S-.022,2.438,2.85),(S,2.468,2.831)]
    if f=='PL-4':
        return [(r-.003,L*.478,L*.645),(S,L*.652,L*.699)],[(r-.003,L*.839,L*.985),(.34,L*.944,L*.991)]
    if f=='PL-11':
        return [(r-.004,1.49,2.19),(S,2.003,2.216)],[(r-.002,3.088,3.65),(.395,3.491,3.641)]
    return [(r-.003,2.076,2.593),(.327,2.441,2.613)],[(r-.002,3.291,3.701),(.24,3.452,3.755),(.269,3.508,3.75),(.306,3.524,3.773),(S-.023,3.683,3.844),(S,3.706,3.825)]
def nose(u):
    f,v,L,r=u.family,u.v,u.L,u.r
    u.part('Nose')
    if f in ['PL-11','PL-12'] or v in ['PL-4A','PL-5A']:
        end=L*{'PL-11':.223,'PL-12':.225,'PL-4':.205,'PL-5':.107}[f]
        exponent={'PL-11':1.87,'PL-4':2.05,'PL-12':2.29,'PL-5':1.74}[f]
        pr=[(end*i/36,r*(.035+.965*(1-(1-i/36)**exponent))) for i in range(37)]
        u.profile('Ogive',pr,'Bone' if v!='PL-12_Blue' else 'Pearl',96)
        u.ring('Ceramic_joint',end,.006,r+.00075,'Nickel')
        u.ring('Gasket',end+.004,.0024,r+.0008,'Seal')
        if f=='PL-11':
            for a in [0,pi]:
                p=V((end-.026,r*cos(a),r*sin(a)))
                u.stud('Boss',p,(0,cos(a),sin(a)),.011,.008,'Stone')
        return end
    cap=v in ['PL-2A','PL-5B','PL-5E_Blue','PL-8A','PL-8_Trainer','Trial_Red']
    a,b={'PL-2':(.04,.283),'PL-5':(.038,.276),'PL-8':(.061,.256),'PL-4':(.079,.372)}[f]
    if cap:a*=1.10
    color='Amber' if v in ['PL-8A','PL-8_Trainer'] else 'Cap'
    if v=='Trial_Red':color='Red'
    glass='Opal' if v in ['PL-8B','PL-4B'] else 'Lens'
    pr=[(a*(1-cos(pi*i/36)),a*sin(pi*i/36)) for i in range(1,19)]
    pr[0]=(0,a*.036)
    u.profile('Dust_cover' if cap else 'Optical_dome',pr,color if cap else glass,80)
    if not cap and glass=='Lens':
        for i,w,film in [(.35,.002,'Crown'),(.59,.001,'Edge')]:
            x=a*(1-cos(i));u.ring('Lens_rim',x,w,a*sin(i)+.00075,film)
    front=a*1.56 if cap else a*1.09
    u.profile('Collar',[(a-.0003,a),(front-.001,a+.0008),(front,a)],color if cap else 'Titan')
    u.ring('Lip',front,.005,a+.0016,'Wine' if cap else 'Edge')
    u.profile('Seeker',[(front-.0004,a),(front+.007,a*1.032),(b-.021,r*.997),(b,r)],u.paint)
    if cap and v=='PL-5E_Blue':
        u.profile('Cuff',[(front+.002,a*1.04),(front+.039,a+(r-a)*.20+.002)],'Wine')
    u.ring('Trim',b,.004,r+.0008,'Titan')
    u.bolts('Retainers',[(b-.012,r*.999,10)],rad=.0021)
    return b
def tail(u):
    r,L=u.r,u.L
    u.part('Exhaust')
    u.profile('Skirt',[(L-.051,r*.997),(L-.039,r),(L-.009,r*.955),(L-.006,r*.929),(L-.006,r*.811),(L-.049,r*.775)],'Stone',80,closed=True)
    u.profile('Lip',[(L-.018,r*.88),(L-.0015,r*.895),(L,r*.881),(L,r*.771),(L-.003,r*.752),(L-.02,r*.74)],'Nickel',80,closed=True)
    u.profile('Recess',[(L-.004,r*.78),(L-.011,r*.736),(L-.042,r*.59),(L-.047,r*.58),(L-.047,r*.84)],'Heat',80,closed=True)
    u.profile('Shadow',[(L-.05,r*.605),(L-.042,r*.605)],'Void')
    u.ring('Soot_ring',L-.024,.003,r*.68,'Titan')
    u.bolts('Collar_screws',[(L-.057,r,16)],rad=.0022)
def surfaces(u,rows,rear):
    start=set(u.col.objects)
    v,f,r=u.v,u.family,u.r
    q=Quaternion(X,pi/4)
    z,a,b=rows[0];s,c,d=rows[-1]
    root=b-a;paint='Pearl' if v=='PL-12_Blue' else u.paint
    label='Tail' if rear else 'Canard' if f in ['PL-2','PL-5','PL-8'] else 'Midwing'
    u.part(label)
    thick=.009 if r<.07 else .012 if r<.09 else .016
    u.airfoil(label+'_blade',rows,thick,paint,q)
    u.prism('Fairing',[(a-.009,z-.001),(a+.018,z+.011),(b-.018,z+.011),(b+.009,z-.001)],thick*1.67,'Stone' if paint=='Pearl' else paint,.002,q)
    for j in range(2 if root<.3 else 5):
        x=a+root*(.15+.70*j/(1 if root<.3 else 4))
        u.stud('Fastener',q@V((x,thick*.84,z+.005)),q@Y,.0027,.0014,'Titan',10)
    if rear and f in ('PL-8','PL-5','PL-2'):
        for sign in [-1,1]:
            for j in range(7):
                t=.185+j*.101
                x=a+(c-a)*t+(b-a+(d-c-b+a)*t)*.163
                u.stud('Flush_head',q@V((x,sign*thick*.45*(1-.54*t),z+(s-z)*t)),q@(sign*Y),.00195,.00075,'Enamel',10)
    if not rear or f in ('PL-11','PL-12'):
        x=a+root*.621
        for sign in [-1,1]:
            for h,R,mat in [(.58,.013,'Nickel'),(.73,.009,'Edge'),(.87,.0038,'Seal')]:
                u.stud('Pivot',q@V((x,sign*thick*h,r+.017)),q@(sign*Y),R,thick*.22,mat)
    if rear and f in ['PL-8','PL-5','PL-2'] and v not in ('PL-8_Trainer','Trial_Blue','Trial_Red'):
        # Exposed corner plate and fluted wheel on the visible tip.
        xx=d-.055 if f!='PL-8' else d-.062
        zz=s-.019
        u.prism('Tip_plate',[(xx-.059,s-.002),(xx-.02,s-.049),(xx+.022,s-.049),(xx+.038,s-.002)],.009,'Brass' if f=='PL-8' else 'Nickel',.0015,q)
        center=q@V((xx,0,zz))
        for R,h,mat in [(.018,.014,'Heat'),(.014,.016,'Nickel'),(.008,.018,'Edge'),(.003,.019,'Seal')]:
            u.stud('Roller',center,q@Y,R,h,mat,24)
        for j in range(12):
            rot=Quaternion(Y,tau*j/12)
            u.box('Flute',center+q@(rot@(Z*.018)),(.004,.015,.0025),'Brass',0,q@rot)
        u.stud('Pin',q@V((xx-.034,0,s-.011)),q@Y,.003,.011,'Edge',12)
    u.clone_rotated([o for o in u.col.objects if o.type=='MESH' and o not in start])
def fittings(u):
    u.part('Fittings')
    r,L,f=u.r,u.L,u.family
    for pos in [.368,.701]:
        x=L*pos
        u.box('Pad',(x,0,r+.002),(.109,.037,.009),'Stone',.003)
        u.box('Shoe',(x,0,r+.011),(.072,.019,.014),'Titan',.002)
        u.box('Ear',(x,0,r+.021),(.081,.033,.007),'Nickel',.0015)
        for dx in [-.043,.043]:u.stud('Screw',(x+dx,0,r+.007),Z,.004,.002,'Titan')
    if f in ['PL-4','PL-11','PL-12']:
        u.prism('Belly_fairing',[(L*.305,-r+.003),(L*.337,-r-.024),(L*.65,-r-.024),(L*.674,-r+.003)],.053,u.paint,.005)
        u.box('Socket_plate',(L*.391,0,-r-.024),(.12,.045,.004),'Stone',.001)
        u.stud('Socket',(L*.39,0,-r-.029),-Z,.017,.01,'Titan')
        u.stud('Recess',(L*.39,0,-r-.034),-Z,.012,.002,'Void')
    if u.v in ('Trial_Red','Trial_Blue'):
        u.ring('Contrast_panel',L*.438,L*.19,r+.00067,'Pearl')
    if f=='PL-8':
        for i in range(4):
            q=Quaternion(X,pi*i*.5)
            u.box('Window',q@V((L*.305,0,r)),(.022,.013,.005),'Seal',.002,q)
    if f=='PL-12':
        for sign in [-1,1]:
            u.box('Raceway',(.719*L,sign*r,0),(.58,.013,.033),u.paint,.005)
            for x in [.653,.778]:u.box('Strap',(x*L,sign*(r+.0055),0),(.009,.004,.034),'Stone',.001)
    if f=='PL-2' or u.v in ['PL-5B','PL-5E_Blue']:
        x=L*(.299 if f=='PL-2' else .39)
        color='Wine' if u.v=='PL-2A' else 'Seal' if f=='PL-2' or u.v=='PL-5E_Blue' else 'Amber'
        u.ring('Band',x,.063,r+.00062,color)
    if u.v=='PL-5B':
        u.ring('Stripe',L*.55,.022,r+.00055,'Wine')
def build_missile(v):
    u=Unit(v);b=nose(u);r,L=u.r,u.L
    u.part('Body')
    u.profile('Skin',[(b-.0006,r),(L-.051,r),(L-.049,r*.99)],atlas(v),96,mapUV=True)
    xs=[x*L for x in seams[u.family] if b+.012<x*L<L-.07]
    for i,x in enumerate(xs):
        u.ring('Splice',x,.004 if i%2 else .006,r+.00082,'Stone' if u.paint=='Pearl' else u.paint)
        u.ring('Line',x-.0033,.0015,r+.00043,'Titan')
    u.bolts('Panel_screws',[(x+.009,r,12) for x in xs[::2]],rad=.00225,N=10)
    tail(u)
    a,b=plan(u)
    if v!='PL-8_Trainer':surfaces(u,a,False)
    surfaces(u,b,True);fittings(u)
    return u

