"""Blender 4.5 visual asset primitives. Every factory call owns its mesh data."""
import bpy,bmesh,math
from math import cos,sin,pi,tau,sqrt
from mathutils import Vector,Quaternion
from catalog import *
V=Vector
X,Y,Z=map(V,[(1,0,0),(0,1,0),(0,0,1)])
mats={}
def material(k,hexcolor,metal=0,rough=.38,coat=0):
    m=bpy.data.materials.new('AS_'+k); mats[k]=m
    m.use_nodes=True
    bs=m.node_tree.nodes.get('Principled BSDF')
    rgb=tuple(((c/255+.055)/1.055)**2.4 for c in bytes.fromhex(hexcolor))+(1,)
    bs.inputs['Base Color'].default_value=rgb
    bs.inputs['Metallic'].default_value=metal
    bs.inputs['Roughness'].default_value=rough
    bs.inputs['Coat Weight'].default_value=coat
    tex=ROOT/'Textures'/'Parts'/('AS_'+k+'_BaseColor.jpg')
    if tex.exists():
        img=m.node_tree.nodes.new('ShaderNodeTexImage')
        img.image=bpy.data.images.load(str(tex),check_existing=True);img.location=(-420,270)
        m.node_tree.links.new(img.outputs[0],bs.inputs['Base Color'])
        roughtex=m.node_tree.nodes.new('ShaderNodeTexImage')
        roughtex.location=(-420,-105)
        roughtex.image=bpy.data.images.load(str(tex).replace('_BaseColor.jpg','_Roughness.png'),check_existing=True)
        roughtex.image.colorspace_settings.name='Non-Color'
        m.node_tree.links.new(roughtex.outputs[0],bs.inputs['Roughness'])
        m.node_tree.nodes.active=img
        rough=min(.85,rough+(.11 if metal>.52 else .18))
        bs.inputs['Roughness'].default_value=rough
        bs.inputs['Coat Weight'].default_value=coat*.26
    m.diffuse_color=rgb;m.metallic=metal;m.roughness=rough
    return m
def palette():
    from finishes import base
    for name,c in colors.items():material(name,c,.12,.365,.12)
    for line in base:material(*line)
def atlas(v):
    k=key(v)
    if k in mats:return k
    m=material(k,colors[skin(v)],.11,.56,.025)
    connect(m,k,k)
    return k
def connect(m,k,folder):
    tree=m.node_tree; bs=tree.nodes.get('Principled BSDF')
    for i,(s,t) in enumerate([('BaseColor','Base Color'),('Roughness','Roughness'),('Normal','Normal')]):
        file=ROOT/'Textures'/folder/('AS_'+k+'_'+s+'.png')
        n=tree.nodes.new('ShaderNodeTexImage');n.image=bpy.data.images.load(str(file),check_existing=True)
        n.location=(-645,340-i*355)
        if i==0:color_image=n
        if i:n.image.colorspace_settings.name='Non-Color'
        if i==2:
            normal=tree.nodes.new('ShaderNodeNormalMap');normal.location=(-300,-330)
            normal.inputs['Strength'].default_value=.85;normal.uv_map='UVMap'
            tree.links.new(n.outputs[0],normal.inputs['Color']);n=normal
        tree.links.new(n.outputs[0],bs.inputs[t])
    tree.nodes.active=color_image
    return k
def empty(n,c,parent=None):
    o=bpy.data.objects.new(n,None);c.objects.link(o);o.parent=parent
    o.empty_display_size=.065
    return o
class Unit:
    def __init__(self,v):
        self.v=v;self.family,self.L,d,self.S,grade,src=items[v];self.r=d/2
        self.col=c=bpy.data.collections.new('AS_'+v)
        c.asset_mark(); c.use_fake_user=True
        c.asset_data.description=f'{v} | {self.family} | {grade} | {src} | visual study'
        for tag in [self.family,'AeroStores','v1.3','Depot']:c.asset_data.tags.new(tag)
        self.root=empty('AS_'+v,c);self.root['finish']='Depot_13'
        for k,b in [('reference',src),('evidence',grade),('asset_id',v),('family',self.family),('visual_only',True)]:self.root[k]=b
        self.groups={};self.paint=skin(v);self.part('Body')
    def part(self,n):
        if n not in self.groups:self.groups[n]=empty(self.v+'_'+n,self.col,self.root)
        self.g=self.groups[n]
    def put(self,n,me,pos=(0,0,0),q=None):
        o=bpy.data.objects.new(self.v+'_'+n,me);self.col.objects.link(o);o.parent=self.g
        o.location=V(pos)-X*(self.L/2)
        if q:o.rotation_mode='QUATERNION';o.rotation_quaternion=q
        return o
    def geom(self,n,vs,fs,m,pos=(0,0,0),q=None,bev=0,smooth=False,uv=None,fix=False):
        me=bpy.data.meshes.new(self.v+'_'+n);me.from_pydata(vs,[],fs);me.materials.append(mats[m])
        if fix:
            bm=bmesh.new();bm.from_mesh(me);bmesh.ops.recalc_face_normals(bm,faces=list(bm.faces));bm.to_mesh(me);bm.free()
        if uv:
            layer=me.uv_layers.new(name='UVMap')
            for loop,co in zip(layer.data,uv):loop.uv=co
        elif m not in ('Lens','Crown','Opal','Void','SweptWing'):
            # Local projection. Keep the extremities in the worn border of the texture.
            layer=me.uv_layers.new(name='UVMap')
            lo=[min(p.co[k] for p in me.vertices) for k in range(3)]
            dims=[max(p.co[k] for p in me.vertices)-lo[k] for k in range(3)]
            for face in me.polygons:
                normal=max(range(3),key=lambda k:abs(face.normal[k]))
                i,j=sorted([k for k in range(3) if k!=normal],key=lambda k:-dims[k])
                for l in face.loop_indices:
                    co=me.vertices[me.loops[l].vertex_index].co
                    u=(co[i]-lo[i])/max(.000001,dims[i])
                    w=(co[j]-lo[j])/max(.000001,dims[j])
                    if face.normal[normal]<0:u=1-u
                    layer.data[l].uv=(.004+.992*u,.006+.988*w)
        if smooth:
            for p in me.polygons:p.use_smooth=(smooth is True or p.index<smooth)
        me.update()
        o=self.put(n,me,pos,q)
        if uv:
            o.modifiers.new('Tangent basis','TRIANGULATE').min_vertices=5
        if bev:
            mod=o.modifiers.new('Edge radius','BEVEL');mod.width=bev;mod.segments=2;mod.harden_normals=True
            wn=o.modifiers.new('Face normals','WEIGHTED_NORMAL');wn.keep_sharp=True
        return o
    def box(self,n,p,size,m,bev=0,q=None):
        a,b,c=[w*.5 for w in size]
        return self.geom(n,[(i*a,j*b,k*c) for k in (-1,1) for i,j in [(-1,-1),(1,-1),(1,1),(-1,1)]],[(3,2,1,0),(4,5,6,7)]+[(i,(i+1)%4,(i+1)%4+4,i+4) for i in range(4)],m,p,q,bev)
    def profile(self,n,pr,m,N=64,base=(0,0,0),axis=X,mapUV=False,closed=False):
        vs=[];fs=[];uv=[]
        for x,r in pr:
            for j in range(N):
                a=tau*j/N-pi/2;vs.append((x,cos(a)*r,sin(a)*r))
        for i in range(len(pr) if closed else len(pr)-1):
            u=(i+1)%len(pr)
            for j in range(N):
                k=(j+1)%N;fs.append((i*N+j,i*N+k,u*N+k,u*N+j))
                if mapUV:
                    a=pr[i][0]/self.L;b=pr[u][0]/self.L
                    uv.extend([(a,1-j/N),(a,1-(j+1)/N),(b,1-(j+1)/N),(b,1-j/N)])
        count=len(fs)
        if not closed:
            fs.extend([tuple(reversed(range(N))),tuple(range(len(vs)-N,len(vs)))])
            if mapUV:
                for face in fs[-2:]:
                    for j in face:uv.append((.4+vs[j][1]*.045,.395+vs[j][2]*.34))
        obj=self.geom(n,vs,fs,m,base,X.rotation_difference(V(axis).normalized()),smooth=count,uv=uv)
        if not mapUV and obj.data.uv_layers:
            # Cylindrical side projection. On thin rings, long texture axis follows circumference.
            data=obj.data.uv_layers.active.data
            low=min(x for x,r in pr);width=max(1e-6,max(x for x,r in pr)-low)
            radius=max(r for x,r in pr)
            swap=width<radius*2.4
            window=min(1,max(.11,width/(radius*2.45))) if swap else 1
            phase=(sum(map(ord,n+self.v))%57)/57
            for i in range(count):
                j=i%N
                for loop,k in zip(obj.data.polygons[i].loop_indices,[j,j+1,j+1,j]):
                    a=(vs[obj.data.loops[loop].vertex_index][0]-low)/width
                    t=k/N
                    data[loop].uv=((t+phase, .006+.988*a*window) if swap else (.004+.992*a, t))
        return obj
    def ring(self,n,x,w,r,m,N=64):
        b=min(w*.24,r*.012)
        return self.profile(n,[(x-w/2,r-b),(x-w/2+b,r),(x+w/2-b,r),(x+w/2,r-b),(x+w/2,r*.955),(x-w/2,r*.955)],m,N,closed=True)
    def stud(self,n,p,axis,r,d,m,N=16):
        return self.profile(n,[(-d*.5,r),(.29*d,r),(.5*d,r*.86)],m,N,p,axis)
    def bolts(self,n,rows,m='Titan',rad=.0026,N=12):
        vs=[];fs=[]
        for x,r,count in rows:
            for i in range(count):
                a=tau*(i+.5)/count
                out=V((0,cos(a),sin(a)));t=out.cross(X);p=X*x+out*r
                for f,z in [(1,-.0006),(1,.00045),(.76,.001)]:
                    for j in range(N):vs.append(p+rad*f*(X*cos(j*tau/N)+t*sin(j*tau/N))+out*z)
                b=len(vs)-3*N
                for k in [b,b+N]:
                    for j in range(N):
                        l=(j+1)%N;fs.append((k+j,k+l,k+l+N,k+j+N))
                fs.extend([tuple(reversed(range(b,b+N))),tuple(range(b+2*N,b+3*N))])
        return self.geom(n,vs,fs,m)
    def prism(self,n,outline,w,m,bevel=.001,q=None,p=(0,0,0)):
        size=len(outline);vs=[(x,y,z) for y in (-w/2,w/2) for x,z in outline]
        fs=[tuple(range(size)),tuple(range(size,2*size))]
        fs.extend([(i,(i+1)%size,(i+1)%size+size,i+size) for i in range(size)])
        return self.geom(n,vs,fs,m,p,q,bevel,fix=True)
    def airfoil(self,n,rows,t,m,q):
        # Tapered, bevelled leading and trailing edges. Each row is height, leading X, trailing X.
        vs=[];fs=[]
        for i,(z,a,b) in enumerate(rows):
            h=t*(1-.54*(z-rows[0][0])/(rows[-1][0]-rows[0][0]))*.5
            for u,f in [(0,-.13),(.13,-.89),(.36,-1),(.86,-.61),(1,-.135),(1,.135),(.86,.61),(.36,1),(.13,.89),(0,.13)]:
                vs.append((a+u*(b-a),h*f,z))
            if i:
                for j in range(10):
                    k=(j+1)%10;l=(i-1)*10
                    fs.append((l+j,l+k,l+10+k,l+10+j))
        fs+=[tuple(range(10)),tuple(range(len(vs)-10,len(vs)))]
        obj=self.geom(n,vs,fs,m,q=q,fix=True,bev=.00048)
        if obj.data.uv_layers:
            layer=obj.data.uv_layers.active
            for loop in obj.data.loops:
                i=loop.vertex_index
                z,a,b=rows[i//10]
                u=(vs[i][0]-a)/(b-a)
                if vs[i][1]>0:u=1-u
                layer.data[loop.index].uv=(.005+.99*u,.008+.984*(z-rows[0][0])/(rows[-1][0]-rows[0][0]))
        return obj
    def clone_rotated(self,objects):
        for angle in [pi/2,pi,pi*1.5]:
            rot=Quaternion(X,angle)
            for o in objects:
                t=o.copy();self.col.objects.link(t);t.location=rot@o.location
                t.rotation_mode='QUATERNION';t.rotation_quaternion=rot@(o.rotation_quaternion if o.rotation_mode=='QUATERNION' else o.rotation_euler.to_quaternion())

