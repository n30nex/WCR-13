from pathlib import Path
from PIL import Image
import io, base64, hashlib
def share(name, data):
    print('MEDIA',name,len(data),hashlib.sha256(data).hexdigest())
    encoded=base64.b64encode(data).decode('ascii')
    for i in range(0,len(encoded),7800):
        print('PIC|'+name+'|'+encoded[i:i+7800])
for p in sorted(Path('/tmp/render').glob('*.png')):
    if p.stem.endswith(('-loaded','-fitted')):
        Image.open(p).convert('RGB').save(Path('/tmp/report')/(p.stem+'.jpg'),quality=92,optimize=True,subsampling=0)
for p in sorted(Path('/tmp/report').glob('*.*')):
    if p.suffix not in ('.jpg','.png','.pdf'): continue
    if p.suffix!='.pdf':
        im=Image.open(p).convert("RGB")
        im.thumbnail((720,620),Image.Resampling.LANCZOS)
        b=io.BytesIO()
        im.save(b,format='JPEG',quality=85)
        share('small-'+p.name,b.getvalue())
    share(p.name,p.read_bytes())
