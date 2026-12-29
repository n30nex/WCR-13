from pathlib import Path
from PIL import Image
for p in sorted(Path('/tmp/render').glob('*.png')):
    if p.stem.endswith(('-loaded','-fitted')):
        Image.open(p).convert('RGB').save(Path('/tmp/report')/(p.stem+'.jpg'),quality=92,optimize=True,subsampling=0)
