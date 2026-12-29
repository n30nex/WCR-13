"""Plot board layers from the KiCad project. The source checkout is disposable."""
import subprocess as sp
from pathlib import Path
import pcbnew as k
from PIL import Image, ImageOps, ImageDraw, ImageChops
import json
cache=Path('/tmp/render')
out=Path('/tmp/report')
scale=20
def run(*args):
    sp.run([str(x) for x in args],check=True)
helptext=sp.run(['kicad-cli','pcb','export','pdf','--help'],stdout=sp.PIPE,stderr=sp.STDOUT,text=True).stdout
print(helptext,flush=True)
def film(layer):
    name=cache/(tag+layer+'.pdf')
    opts=[a for a in ['--black-and-white','--exclude-drawing-sheet','--mode-single'] if a in helptext]
    run('kicad-cli','pcb','export','pdf','-l',layer,*opts,'-o',name,path)
    run('pdftoppm','-singlefile','-r',scale*25.4,'-gray','-x',ox*scale,'-y',oy*scale,'-W',w*scale,'-H',h*scale,name,cache/'mask')
    with Image.open(cache/'mask.pgm') as src:
        assert src.size==(w*scale,h*scale)
        img=ImageOps.invert(src.convert('L'))
    print('PLOT',tag,layer,img.getbbox(),sum(img.histogram()[128:]),flush=True)
    return img
def tint(im,c,m):
    im.paste(c,(0,0,*im.size),m)
def write(layer,im):
    im=im.resize((w*12,h*12),Image.Resampling.LANCZOS)
    im.quantize(112,method=Image.Quantize.FASTOCTREE,dither=Image.Dither.NONE).save(out/(tag+'-'+layer+'.png'),optimize=True)
for tag,name,ox,oy,w,h in [('P1','C5-Power/C5-Power',50,40,170,122),('A4','WCR13',52,23,202,160)]:
    path=Path(name+'.kicad_pcb')
    b=k.LoadBoard(str(path))
    assert b is not None
    k.ZONE_FILLER(b).Fill(b.Zones())
    k.SaveBoard(str(path),b)
    run('kicad-cli','pcb','drc','--schematic-parity','--exit-code-violations','-o',cache/(tag+'-drc.txt'),path)
    run('kicad-cli','sch','erc','--exit-code-violations','-o',cache/(tag+'-erc.txt'),name+'.kicad_sch')
    pads=Image.new('L',(w*scale,h*scale),0)
    holes=pads.copy()
    ring=pads.copy()
    drills=[]
    def hole(pt,dx,dy,via=False):
        x,y=(k.ToMM(pt.x)-ox)*scale,(k.ToMM(pt.y)-oy)*scale
        dx,dy=k.ToMM(dx)*scale,k.ToMM(dy)*scale
        drills.append([round(x/scale,4),round(y/scale,4),round(dx/scale,3),round(dy/scale,3)])
        for a,margin in [(holes,0),(ring,2)]:
            u=dx/2+margin
            v=dy/2+margin
            ImageDraw.Draw(a).rounded_rectangle((x-u,y-v,x+u,y+v),radius=min(u,v),fill=255)
    for p in [p for m in b.GetFootprints() for p in m.Pads()]:
        dr=p.GetDrillSize()
        if dr.x: hole(p.GetPosition(),dr.x,dr.y)
    for tr in b.GetTracks():
        if isinstance(tr,k.PCB_VIA): hole(tr.GetPosition(),tr.GetDrillValue(),tr.GetDrillValue(),True)
    (cache/(tag+'-holes.json')).write_text(json.dumps(drills))
    for side,label in [('F','front'),('B','back')]+([('In1','inner1'),('In2','inner2')] if tag=='A4' else []):
        cu=film(side+'.Cu')
        image=Image.new('RGB',cu.size,'#101f2b')
        tint(image,'#f3b564' if side in ('F','In2') else '#55c9c8',cu)
        tint(image,'#e6eced',ring)
        tint(image,'#0b1922',holes)
        write(label+'-copper',image)
        if side.startswith('In'): continue
        mask=film(side+'.Mask')
        image=Image.new('RGB',cu.size,'#074537')
        tint(image,'#0c7153',cu)
        tint(image,'#f4ce86',mask)
        if side=='F':
            silk=film('F.Silkscreen')
            tint(image,'#f1f6f0',silk)
        tint(image,'#c3a66c',ImageChops.multiply(ring,mask))
        tint(image,'#0d1a24',holes)
        if side=='F': image.save(cache/(tag+'-texture.png'))
        write(label,ImageOps.mirror(image) if side=='B' else image)
    print("PCB done",tag,len(drills),flush=True)
