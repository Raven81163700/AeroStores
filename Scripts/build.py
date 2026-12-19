"""blender -b --factory-startup --python-exit-code 1 -P Scripts/build.py"""
import sys,os,json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from missiles import *
from stores import store,hardware
from studio import *
from special import make_special,spec,finishes

if not bpy.app.background:raise RuntimeError('Run on a fresh background process')
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene;sc.name='01 | Six families'
palette()
finishes()
def make(v):
    if v in spec:return make_special(v)
    f=items[v][0]
    return (store if f=='Stores' else hardware if f=='Hardware' else build_missile)(v)
def previews(c,v):
    fp=ROOT/'Renders'/'Preview'/(v+'.png')
    if fp.is_file():
        with bpy.context.temp_override(id=c):
            bpy.ops.ed.lib_id_load_custom_preview(filepath=str(fp))
def snap():
    for img in bpy.data.images:
        if img.source=='FILE' and not img.packed_file:img.pack()
def export(u):
    col=u.col
    sc.collection.children.link(col)
    bpy.context.view_layer.update()
    temporary=[]
    for o in col.objects:
        o.select_set(True)
        if o.type=='MESH' and o.data.uv_layers and not any(x.type=='TRIANGULATE' for x in o.modifiers):
            mod=o.modifiers.new('Export tangent basis','TRIANGULATE');mod.min_vertices=5
            temporary.append((o,mod))
    bpy.context.view_layer.update()
    target=ROOT/'Exports'/(u.v+'.glb')
    bpy.ops.export_scene.gltf(filepath=str(target),export_format='GLB',use_selection=True,export_apply=True,export_extras=True,export_yup=True,export_animations=False,export_cameras=False,export_lights=False,export_tangents=True)
    from compact import compact
    compact(target)
    for o,mod in temporary:o.modifiers.remove(mod)
    for o in col.objects:o.select_set(False)
    sc.collection.children.unlink(col)
def parts(units):
    parts=set()
    for v in ['PL-2','PL-4A','PL-4B','PL-5A','PL-5B','PL-5E','PL-8A','PL-8A_Clear','PL-8B','PL-11','PL-12',*list(spec)[:4]]:
        u=units[v]
        for name,parent in u.groups.items():
            if v in ['PL-4B','PL-5A','PL-8A_Clear','PL-8B'] and name!='Nose':continue
            c=bpy.data.collections.new('Part_'+v+'_'+name);parts.add(c)
            c.asset_mark();c.asset_data.tags.new(name);c.asset_data.tags.new(v)
            c.asset_data.description='Visual component | '+v+' | '+name+' | origin on longitudinal axis'
            new=empty(c.name,c)
            meshes=[o for o in u.col.objects if o.parent==parent]
            x=min(o.location.x+(o.rotation_quaternion@pt.co if o.rotation_mode=='QUATERNION' else pt.co).x for o in meshes for pt in o.data.vertices)
            new['original_offset_x']=x
            for o in meshes:
                copy=o.copy();copy.location.x-=x;c.objects.link(copy);copy.parent=new
    bpy.data.libraries.write(str(ROOT/'Modeling'/'Components.blend'),parts,fake_user=True,compress=True)
    (ROOT/'Documentation'/'Components.txt').write_text('\n'.join(sorted(c.name for c in parts)),encoding='utf8')
    for c in parts:
        for obj in list(c.objects):bpy.data.objects.remove(obj,do_unlink=True)
        bpy.data.collections.remove(c)
def arrange(units):
    cam=studio(sc);cam.data.ortho_scale=8.72;cam.location=(0,-12,0);cam.rotation_euler=(pi/2,0,0)
    for i,v in enumerate(['PL-2A','PL-4A','PL-5E_Blue','PL-8A_Clear','PL-11','PL-12']):
        o=instance(units[v].col,sc,((-2.075,2.075)[i%2],0,(1-i//2)*1.43))
        o.rotation_euler=(.19,-.13,-.27)
    gallery=bpy.data.scenes.new('02 | PL and stores')
    cam=studio(gallery);cam.location=(0,-25,0);cam.rotation_euler=(pi/2,0,0);cam.data.ortho_scale=20
    for i,u in enumerate(list(units.values())[:36]):
        x=[-7.325,-2.875,2.375,7.35][i//9];z=(4-i%9)*1.19
        ob=instance(u.col,gallery,(x,0,z));ob.rotation_euler=(.07,-.046,-.19)
    extra=bpy.data.scenes.new('03 | Special collection')
    cam=studio(extra);cam.location=(0,-17,0);cam.rotation_euler=(pi/2,0,0);cam.data.ortho_scale=11.1
    for i,v in enumerate(spec):
        x,z=[(-2.95,1.82),(1.87,.65),(-2.95,-1.86),(2.08,-1.86),(-2.95,.26)][i]
        ob=instance(units[v].col,extra,(x,0,z));ob.rotation_euler=(.12,-.06,-.24)
    bpy.context.window.scene=extra
    for area in bpy.context.screen.areas:
        if area.type=='VIEW_3D':
            s=area.spaces.active;s.overlay.show_overlays=False;s.shading.color_type='TEXTURE';s.shading.light='STUDIO';s.shading.show_cavity=True;s.shading.cavity_type='WORLD'
            rv=s.region_3d;rv.view_perspective='ORTHO';rv.view_rotation=Quaternion(X,pi/2);rv.view_distance=7.4;rv.view_location=(0,0,0)
def main():
    units={}
    for v in items:
        print('CREATE',v,flush=True)
        u=make(v);units[v]=u;previews(u.col,v)
        if not os.getenv('AS_SKIP_GLB') and (v in spec or not os.getenv('AS_KEEP_BASE')):export(u)
    snap()
    for m in mats.values():m.asset_mark()
    compat=bpy.app.version[:2]==(4,3)
    if not compat:
        bpy.data.libraries.write(str(ROOT/'Materials'/'AS_Materials.blend'),set(mats.values()),fake_user=True,compress=True)
        parts(units)
    arrange(units)
    bpy.context.preferences.filepaths.save_version=0
    target='AeroStores_43.blend' if compat else 'AeroStores.blend'
    bpy.ops.wm.save_as_mainfile(filepath=str(ROOT/'Modeling'/target),compress=True)
if __name__=='__main__':main()



