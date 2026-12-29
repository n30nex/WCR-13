from pathlib import Path
from PIL import Image
import io, base64, hashlib
def share(name, data):
    print('MEDIA',name,len(data),hashlib.sha256(data).hexdigest())
    encoded=base64.b64encode(data).decode('ascii')
    for i in range(0,len(encoded),7800):
        print('PIC|'+name+'|'+encoded[i:i+7800])
for p in sorted(Path('/tmp/render').glob('*-check.jpg')):share(p.name,p.read_bytes())
for p in sorted(Path('/tmp/report').glob('*.pdf')):share(p.name,p.read_bytes())
