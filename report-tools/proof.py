from pathlib import Path
from PIL import Image
import io, base64, hashlib
def share(name, data):
    print('MEDIA',name,len(data),hashlib.sha256(data).hexdigest())
    encoded=base64.b64encode(data).decode('ascii')
    for i in range(0,len(encoded),7800):
        print('PIC|'+name+'|'+encoded[i:i+7800])
p=Path('/tmp/report/WCR-13-comparison.jpg')
share(p.name,p.read_bytes())
with Image.open(p) as im:
    im.thumbnail((940,940),Image.Resampling.LANCZOS)
    b=io.BytesIO()
    im.save(b,format='JPEG',quality=89)
    share('small-'+p.name,b.getvalue())
