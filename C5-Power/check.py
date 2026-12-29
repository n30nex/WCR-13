"""Run with KiCad pcbnew under CI from C5-Power/."""
import pcbnew as k
import csv
import xml.etree.ElementTree as ET
from pathlib import Path

def rows(filename):
    with open(filename+'.csv', encoding='utf-8') as f:
        return list(csv.reader(f))[1:]

b = k.LoadBoard('C5-Power.kicad_pcb')
assert b.GetCopperLayerCount() == 2 and len(b.Zones()) == 2
refs = {m.GetReference():m for m in b.GetFootprints()}
assert len(refs)==35
def net(r, pin):
    p=next(p for p in refs[r].Pads() if p.GetNumber()==str(pin))
    return p.GetNetname()

assert [net('J1',i) for i in [1,2]]==['/V5_IN','/GND']
active = {r for r in refs if not r.startswith('H')}
strips = {f'J{i}' for i in range(101,121)}
for option, wanted in [('fitted',active),('unfitted',active-strips)]:
    bom = [(r,c) for _,ns,_,c in rows(option+'/BOM') for r in ns.split(',')]
    cpl = rows(option+'/CPL')
    assert len(wanted)==len(bom)==len(cpl)
    assert {r for r,_ in bom}==wanted=={row[0] for row in cpl}
    for r,c in bom:
        assert c==('C8465' if r=='J1' else 'C70080' if r.startswith('F') else 'C2905421')
    for r,x,y,side,ang in cpl:
        p=refs[r].GetPosition()
        assert abs(k.ToMM(p.x)-50-float(x[:-2]))<.001 and abs(162-k.ToMM(p.y)-float(y[:-2]))<.001
        assert side=='Top' and int(ang) in (0,90,180,270)
for i in range(10):
    n=f'/SLOT_{i+1:02d}'
    assert [net(f'F{i+1}',a) for a in (1,2)]==['/V5_IN',n]
    for p in range(1,33):
        r=f'J{101+2*i+int(p>16)}'
        actual=net(r,1+(p-1)%16)
        if p==14:
            assert actual==n
        elif p in (15,17,28,31):
            assert actual=='/GND'
        else:
            assert actual.startswith('unconnected-')
points=set()
for slot,ref,pin,header,n,x,y in rows('contacts'):
    pad=next(p for p in refs[ref].Pads() if p.GetNumber()==pin)
    pt=pad.GetPosition()
    assert abs(k.ToMM(pt.x)-50-float(x))<.0001 and abs(k.ToMM(pt.y)-40-float(y))<.0001
    assert abs(k.ToMM(pad.GetDrillSize().x)-1.02)<.001
    assert (pad.GetNetname().startswith('unconnected-') if n=='isolated' else pad.GetNetname()=='/'+n)
    points.add((float(x),float(y)))
circles=ET.parse('fit.svg').iter('{http://www.w3.org/2000/svg}circle')
assert len(points)==320 and points=={(float(c.get('cx')),float(c.get('cy'))) for c in circles if c.get('r')=='0.51'}
k.ZONE_FILLER(b).Fill(b.Zones())
k.SaveBoard('C5-Power.kicad_pcb', b)
print("Verified P1 two layers, 10 fused feeds, 320 holes, 31 fitted placements, 11 unfitted")
