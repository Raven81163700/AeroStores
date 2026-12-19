"""Check an unpacked AeroStores snapshot without Blender or network access."""
import hashlib
from pathlib import Path
root=Path(__file__).resolve().parent.parent
def digest(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        for b in iter(lambda:f.read(1024*1024),b''):h.update(b)
    return h.hexdigest()
if __name__=='__main__':
    bad=[]
    lines=(root/'SHA256SUMS.txt').read_text(encoding='utf8').splitlines()
    for line in lines:
        checksum,k=line.split('  ',1)
        file=root/k
        if not file.is_file() or digest(file)!=checksum:bad.append(k)
    print('Files checked:',len(lines),'Differences:',len(bad))
    for k in bad:print(k)
    raise SystemExit(int(bool(bad)))

