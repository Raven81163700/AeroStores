"""Run after build.py. Arguments after -- : stills or movie, then optional shot indices."""
import sys,os
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from studio import *
from shots import *
from exhibit import spec
argv=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else ['stills']
temp=Path(os.getenv('AS_CACHE',ROOT.parent.parent/'work')).resolve()
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene;cam=studio(sc);gpu(sc)
r=sc.render;r.image_settings.compression=26;r.image_settings.color_mode='RGBA';r.film_transparent=True;r.use_persistent_data=True
sc.cycles.max_bounces=3
if sc.cycles.device=='GPU' and bpy.context.preferences.addons['cycles'].preferences.compute_device_type=='OPTIX':sc.cycles.denoiser='OPTIX'
def load(v):
    key='AS_'+v
    if key not in bpy.data.collections:
        with bpy.data.libraries.load(str(ROOT/'Modeling'/'AeroStores.blend'),link=False) as (src,dst):
            dst.collections=[key]
    return instance(bpy.data.collections[key],sc)
def pose(ob,yaw,roll,k,x=0,elev=.305,tilt=0):
    a=math.radians(yaw)
    ob.rotation_euler=(math.radians(roll),tilt,0)
    L=items[ob.instance_collection.name[3:]][1]
    vec=V((sin(a),-cos(a),elev))
    cam.location=vec*8+X*(x*L);cam.rotation_euler=(-vec).to_track_quat('-Z','Y').to_euler()
    cam.data.ortho_scale=k*L
def frame(path):
    path.parent.mkdir(exist_ok=True,parents=True)
    r.filepath=str(path)
    bpy.ops.render.render(write_still=True)
if argv[0]=='stills':
    sc.cycles.samples=28
    r.resolution_x=2400;r.resolution_y=1200
    for i,v in enumerate(items):
        if len(argv)>1 and v not in argv[1:]:continue
        o=load(v)
        f=items[v][0]
        yaw=-29 if f!='Hardware' else -20
        if v in ['Type23-3_Muzzle','RocketPod_Study']:yaw=-42
        k=1.146
        if v=='Type23-3_Muzzle':k=1.59
        pose(o,yaw,6 if f not in ('Stores','Hardware') else 0,k,elev=.365,tilt=-.034)
        if v in spec:
            cam.data.shift_y=.059 if v=='KD-6T' else .009
            pose(o,-32 if v!='KD-6T' else -38,{'KD-6T':-7,'HT-2':12,'HH-3T':5}.get(v,4),1.155,elev=.46 if v=='KD-6T' else .39,tilt=-.046)
        frame(ROOT/'Renders'/'Isolated'/(v+'.png'))
        if v in spec:
            cam.data.shift_y=.008 if v=='KD-6T' else -.016
            pose(o,43,{'KD-6T':10,'HT-2':27}.get(v,-10),1.14,elev=-.34 if v=='KD-6T' else .39,tilt=.025)
            frame(ROOT/'Renders'/'Reverse'/(v+'.png'))
        bpy.data.objects.remove(o,do_unlink=True)
else:
    sc.cycles.samples=9;r.resolution_x=1920;r.resolution_y=1080
    for j,(v,title,txt,seconds,a,b,c,d,k,x) in enumerate(shots):
        if len(argv)>1 and str(j) not in argv[1:]:continue
        o=load(v);n=fps*seconds
        for i in range(n):
            f=i/(n-1);f=f*.32+.68*f*f*(3-2*f)
            pose(o,a+(b-a)*f,c+(d-c)*f,k*(1-.055*f),x,elev=.257+.096*sin(pi*f))
            frame(temp/'raw'/f'{j:02}_{i:03}.png')
        bpy.data.objects.remove(o,do_unlink=True)



