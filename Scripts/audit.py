"""Background-only check of the packed .blend and all GLBs, no network needed."""
import bpy,sys,struct,json,math,bmesh
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from exhibit import *
assert bpy.app.background
def check():
    compat=bpy.app.version[:2]==(4,3)
    bpy.ops.wm.open_mainfile(filepath=str(ROOT/'Modeling'/('AeroStores_43.blend' if compat else 'AeroStores.blend')),load_ui=False)
    images=[m for m in bpy.data.images if m.source=='FILE']
    assert all(m.packed_file for m in images)
    assert len(bpy.data.scenes)==3
    data={'version':bpy.app.version_string,'images':len(images),'scenes':[s.name for s in bpy.data.scenes],'assets':{}}
    owner={}
    for v,(family,L,diam,span,grade,src) in items.items():
        col=bpy.data.collections['AS_'+v]
        assert col.asset_data
        obs=[o for o in col.objects if o.type=='MESH']
        mes=set(o.data for o in obs)
        assert obs
        for me in mes:
            assert me not in owner,(v,owner.get(me))
            owner[me]=v
            bm=bmesh.new();bm.from_mesh(me)
            if v!='Tag_Red':assert all(e.is_manifold for e in bm.edges),me.name
            bm.free()
        verts=[o.location+(o.rotation_quaternion@p.co if o.rotation_mode=='QUATERNION' else p.co) for o in obs for p in o.data.vertices]
        actual=max(p.x for p in verts)-min(p.x for p in verts)
        extent=2*math.sqrt(max(p.y*p.y+p.z*p.z for p in verts))
        if v in spec:assert abs(actual-L)<.001,(v,L,actual)
        if span:
            assert abs(actual-L)<.001,(v,L,actual)
            assert abs(extent-span)<.004,(v,span,extent)
        glb=ROOT/'Exports'/(v+'.glb')
        with glb.open('rb') as f:
            magic,version,size,n,kind=struct.unpack('<4s4I',f.read(20))
            assert magic==b'glTF' and version==2 and size==glb.stat().st_size
            d=json.loads(f.read(n))
        assert not d.get('animations') and not d.get('cameras')
        assert all('bufferView' in i for i in d.get('images',[]))
        assert all('uri' not in b for b in d['buffers'])
        assert len(d['scenes'][0]['nodes'])==1
        if span:assert len(d.get('images',[]))>=3
        data['assets'][v]=dict(objects=len(obs),unique_meshes=len(mes),length=round(actual,5),max_radial_diameter=round(extent,5),glb_images=len(d.get('images',[])),thumbnail=bool(col.preview and col.preview.image_size[0]))
    with bpy.data.libraries.load(str(ROOT/'Modeling'/'Components.blend')) as (src,dst):
        data['components']=len(src.collections)
        assert data['components']==len((ROOT/'Documentation'/'Components.txt').read_text().splitlines())
    with bpy.data.libraries.load(str(ROOT/'Materials'/'AS_Materials.blend')) as (src,dst):
        data['materials']=len(src.materials)
    (ROOT/'Documentation'/('audit_43.json' if compat else 'audit.json')).write_text(json.dumps(data,indent=2),encoding='utf8')
    print('PASS',len(items),data['components'],data['materials'],len(images))
if __name__=='__main__':check()
