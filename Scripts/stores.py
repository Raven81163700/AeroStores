from geometry import *
def hull(u,pr):
    # Smooth the authored longitudinal outline without a subdivision dependency.
    for _ in range(3):
        t=[pr[0]]
        for (a,b),(c,d) in zip(pr,pr[1:]): t.extend([(.75*a+.25*c,.75*b+.25*d),(.25*a+.75*c,.25*b+.75*d)])
        pr=t+[pr[-1]]
    u.profile('Shell',[(p*u.L,r*u.r) for p,r in pr],atlas(u.v),80,mapUV=True)
def hardpoints(u,xs):
    u.part('Fittings')
    for x in xs:
        u.box('Saddle',(x,0,u.r),(.137,.063,.02),'Enamel',.006)
        u.box('Locating_lug',(x,0,u.r+.015),(.058,.025,.024),'Titan',.004)
        for offset in [-.047,.047]:u.stud('Rivet',(x+offset,0,u.r+.011),Z,.005,.003,'Nickel',12)
def store(v):
    u=Unit(v);L,r=u.L,u.r
    if v=='FYC1400':
        hull(u,[(0,.03),(.012,.24),(.05,.54),(.123,.825),(.233,.987),(.34,1),(.562,1),(.727,.85),(.87,.609),(.975,.36),(1,.28)])
        u.part('Tail')
        for a in [pi/2,-pi/2]:
            q=Quaternion(X,a)
            u.airfoil('Stabilizer',[(.114,4.29,5.198),(.62,4.754,5.175),(.649,4.81,5.149)],.031,'Gray',q)
            u.prism('End_fence',[(4.754,.625),(4.828,.691),(5.145,.691),(5.171,.625)],.303,'Gray',.009,q)
        u.part('Body')
        u.ring('Aft_rim',L-.016,.03,r*.301,'Titan',80)
        for x in [1.94,2.82]:u.ring('Joint',x,.009,r+.001,'Enamel',80)
        u.stud('Cap',(1.82,-r,0),-Y,.059,.006,'Enamel',40)
        u.stud('Inset',(1.82,-r-.003,0),-Y,.05,.004,'Gray',40)
        hardpoints(u,[1.965,2.836])
    elif v=='KZ900_Study':
        hull(u,[(0,.08),(.018,.55),(.06,.94),(.12,1),(.8,1),(.919,.95),(.986,.61),(1,.29)])
        for p in [.155,.834]:
            u.ring('Panel_seal',p*L,.016,r+.002,'Seal')
        for side in [-1,1]:
            u.box('Side_fairing',(L/2,r*side,0),(1.67,.039,.163),'Enamel',.019)
            u.box('Cover',(L/2,(r+.019)*side,0),(1.62,.006,.14),'Stone',.002)
        hardpoints(u,[1.25,2.31])
    elif v=='Bomb_250_Class':
        hull(u,[(0,.145),(.027,.58),(.09,.923),(.18,1),(.53,1),(.62,.956),(.793,.535),(.887,.385),(.954,.29),(1,.24)])
        u.ring('Band',.572,.031,r+.0009,'Stone')
        u.part('Tail')
        for i in range(4):
            q=Quaternion(X,pi/4+pi*i/2)
            u.airfoil('Fin',[(.036,1.595,2.215),(.25,1.902,2.21)],.009,'Olive',q)
            u.box('Brace',(2.136,0,.174),(.146,.351,.006),'Olive',.001,Quaternion(X,i*pi/2))
        hardpoints(u,[.633,1.115])
    elif v=='RocketPod_Study':
        hull(u,[(.01,.895),(.042,1),(.9,1),(.99,.95)])
        for sign,p in [(-1,.024),(1,L-.024)]:
            u.stud('Face',X*p,X*sign,r*.955,.028,'Titan',64)
            for j in range(7):
                a=j*tau/6
                point=X*(p+.015*sign)+(Y*cos(a)+Z*sin(a))*(.101 if j else 0)
                u.stud('Bezel',point,X*sign,.046,.006,'Nickel',32)
                u.stud('Closed_recess',point+X*(sign*.003),X*sign,.04,.003,'Void',32)
        for x in [.25,1.41]:u.ring('Rim',x,.022,r+.001,'Stone')
        hardpoints(u,[.55,1.13])
    else:
        # Only the visible slotted muzzle shrouds of the related exhibit.
        for y in [-.043,.043]:
            for z in [-.033,.033]:u.box('Slotted_cover',(.189,y,z),(.378,.072,.013),'Heat',.0055)
            for i in range(8):
                for side in [-1,1]:
                    u.box('Web',(.011+.05*i,y+.03*side,0),(.017,.012,.065),'Heat',.0045)
            u.box('Dark_insert',(.253,y,0),(.19,.048,.045),'Void',.009)
        u.box('Backplate',(.368,0,0),(.034,.19,.107),'Titan',.009)
        for y in [-.084,.084]:
            for z in [-.042,.042]:u.stud('Rivet',(.351,y,z),-X,.004,.003,'Edge')
    return u
def hardware(v):
    u=Unit(v);L,r=u.L,u.r
    if v=='Tag_Red':
        u.profile('Eye',[(0,.012),(.004,.012),(.004,.006),(0,.006)],'Nickel',32,(.015,-.001,0),Y,closed=True)
        vs=[];fs=[]
        for i in range(41):
            x=i*L/40
            for z in [-.022,.022]:vs.append((x,.012*sin(15*x)+z*x*sin(32*x),z+.011*sin(28*x)))
            if i:fs.append((2*i-2,2*i-1,2*i+1,2*i))
        o=u.geom('Streamer',vs,fs,'Canvas',smooth=True)
        o.modifiers.new('Fabric','SOLIDIFY').thickness=.0013
        return u
    rail=v.startswith('Rail')
    if rail:
        h=r*1.14
        u.prism('Dorsal',[(0,-h*.3),(.062,h*.56),(.188,h),(L-.111,h),(L,h*.23),(L,-h*.59),(.029,-h*.59)],r*2,'Stone',.006)
        u.box('Shadow_channel',(L*.518,0,-h*.7),(.945*L,r*1.53,.019),'Seal',.002)
        for side in [-1,1]:
            u.box('Guide_lip',(L*.51,side*r*.774,-h*.919),(.962*L,.019,.037),'Enamel',.003)
            u.box('Wear_strip',(L*.52,side*r*.65,-h*1.21),(.928*L,.022,.006),'Nickel',.001)
        u.box('End_cap',(L-.023,0,-h*.417),(.045,1.89*r,h*1.25),'Titan',.006)
        for p in [.21,.746]:u.box('Top_cover',(p*L,0,h),(.178,1.79*r,.01),'Enamel',.002)
    else:
        h={'Beam_Light':.113,'Beam_High':.218,'Beam_Heavy':.167,'Beam_Tank':.138,'Rack_Bomb':.089,'Adapter_Pod':.112}[v]
        top=.298 if v=='Beam_High' else .21 if v=='Beam_Heavy' else .159
        u.prism('Fairing',[(0,-h*.6),(L*.031,-h*.32),(L*top,h),(L*.749,h),(L*.914,h*.394),(L,-h*.586),(L,-h),(L*.038,-h)],2*r,'Gray',.012)
        u.box('Foot',(L*.514,0,-h),(.947*L,r*2.04,.018),'Enamel',.004)
        u.box('Seal',(L*(top+.749)*.5,0,h),((.749-top)*L,r*1.79,.009),'Titan',.003)
        for x in [.317*L,.69*L]:
            for side in [-1,1]:
                q=Quaternion(X,.44*side)
                u.box('Brace',(x,side*r,-h+.002),(.071,.03,.1),'Titan',.005,q)
                u.stud('Pad',(x,side*(r+.021),-h-.045),q@(-Z),.022,.013,'Nickel')
    u.part('Access')
    for sign in [-1,1]:
        for i,p in enumerate([.369,.612]):
            z=.013 if rail else -.024
            size=.039 if rail else h*.824
            width=L*(.141 if i else .182)
            pos=(p*L,sign*r,z)
            u.box('Panel_reveal',pos,(width,.003,size),'Titan',.001)
            u.box('Hatch',(p*L,sign*(r+.0018),z),(width-.005,.003,size-.005),'Stone' if rail else 'Gray',.001)
            for j in [-1,1]:
                for k in [-1,1]:
                    u.stud('Lock',(p*L+j*(width/2-.009),sign*(r+.0036),z+k*(size/2-.009)),Y*sign,.003,.0016,'Titan',12)
        for x in [.235,.494,.774]:
            u.stud('Plug',(x*L,sign*r,-h*.222),Y*sign,.011,.004,'Titan')
            u.stud('Recess',(x*L,sign*(r+.002),-h*.222),Y*sign,.007,.002,'Seal')
    return u

