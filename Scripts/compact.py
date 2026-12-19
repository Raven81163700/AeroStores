"""Trim unused tangent streams from static AeroStores GLBs. No shape edits."""
import json,struct
from pathlib import Path
def compact(path):
    b=path.read_bytes()
    n=struct.unpack_from('<I',b,12)[0];d=json.loads(b[20:20+n]);src=memoryview(b)[28+n:]
    assert not set(d).intersection(('skins','animations')) and len(d['buffers'])==1
    prim=[p for m in d['meshes'] for p in m['primitives']]
    attrs=[]
    for p in prim:
        assert 'targets' not in p and 'extensions' not in p
        mat=d['materials'][p['material']]
        if 'normalTexture' not in mat:p['attributes'].pop('TANGENT',None)
        attrs.extend([(p,'indices')]+[(p['attributes'],k) for k in p['attributes']])
    def remap(key,pairs):
        keep=sorted({a[k] for a,k in pairs})
        ids={idx:i for i,idx in enumerate(keep)}
        d[key]=[d[key][i] for i in keep]
        for a,k in pairs:a[k]=ids[a[k]]
    remap('accessors',attrs)
    assert all('sparse' not in a for a in d['accessors'])
    remap('bufferViews',[(a,'bufferView') for a in d['accessors']+d['images']])
    out=bytearray()
    for v in d['bufferViews']:
        j=v.get('byteOffset',0);v['byteOffset']=len(out)
        out+=src[j:j+v['byteLength']];out+=bytes(-len(out)%4)
    d['buffers'][0]['byteLength']=len(out)
    head=json.dumps(d,separators=(',',':')).encode();head+=b' '*(-len(head)%4)
    raw=struct.pack('<4s4I',b'glTF',2,28+len(head)+len(out),len(head),0x4e4f534a)+head+struct.pack('<II',len(out),0x4E4942)+out
    temp=path.with_suffix('.tmp');temp.write_bytes(raw);temp.replace(path)
if __name__=='__main__':
    for path in (Path(__file__).resolve().parents[1]/'Exports').glob('*.glb'):compact(path)


