"""Five-board engineering estimate. All costs USD unless explicitly labelled CAD."""
from pathlib import Path
from collections import Counter
from argparse import ArgumentParser
from math import isfinite
import csv

ROOT = Path(__file__).resolve().parents[1]

def read(name):
    with (ROOT / name).open(encoding="utf-8", newline="") as f:
        return list(csv.reader(f))[1:]

def variant(name):
    parts = {r:c for _,rs,_,c in read(name+'/BOM.csv') for r in rs.split(',')}
    pos = {r:(x,y,s,o) for r,x,y,s,o in read(name+'/CPL.csv')}
    assert set(parts)==set(pos)
    assert len(parts)==len(read(name+'/CPL.csv'))==sum(len(row[1].split(',')) for row in read(name+'/BOM.csv'))
    return {r:(c,pos[r]) for r,c in parts.items()}

def verify():
    # Confirm the PD-only assembly retains both complete 5 V channels.
    full = variant("quote/fitted")
    bare = variant("quote/pd-only/unfitted")
    pd = variant("quote/pd-only/fitted")
    strips = {f'J{i}' for i in range(101,121)}
    keep = {r for r,_,_,_,g,_,_ in read("placement.csv")
            if not r.startswith(('M','TP','H')) and r not in ('D7','D8')
            and (g in ('PD','Buck 5V_TOP','Buck 5V_BOT') or g.startswith('M') and g[1:].isdigit()
                 or r in ('D10','D11','R102','R103'))}
    assert set(bare)==keep and len(keep)==105 and set(pd)==keep|strips
    assert all(full[r]==item for r,item in pd.items()) and all(pd[r]==item for r,item in bare.items())
    assert not set(pd) & {'U1','J1','J3','U6','U10','U11','U16','U24','U25','J121','J124'}
    assert {'U3','U4','U5','J2','SW1','F9','D6','R85','Q1','Q2'} <= keep
    nets = dict(read("pin-net.csv"))
    for slot in range(1,11):
        name = f"M{slot:02d}"
        pads = nets["SW_"+name].split()
        assert name+'.14' in pads and len(pads)==4
        assert all(pad.split('.')[0] in keep|{name} for pad in pads)
    for name in ('SW_MC','SW_MT','SW_SDR'):
        assert all(pad.split('.')[0] not in keep for pad in nets[name].split())
    for index,group in [(3,full),(4,pd)]:
        assert Counter(c for c,_ in group.values())=={r[0]:int(r[index]) for r in read('quote/planning.csv') if int(r[index])}
    print("PD-only subset verified, 105 / 125 placements")

def service(feeders,smt,manual,xray):
    return (8.18 + 1.53 + 3.58 + 3.07*feeders + 5*(.0016*smt+.0164*manual) + xray)

def show(name, usd):
    print(f"{name:32} USD {usd:6.2f} for five   USD {usd/5:5.2f} each   "
          f"CAD {usd*a.fx/5:5.2f} before freight/tax   "
          f"CAD {(usd+a.freight)*a.fx*(1+a.tax/100)/5:5.2f} each delivered scenario")

if __name__ == "__main__":
    p=ArgumentParser(description=__doc__)
    p.add_argument("--pcb2",type=float,default=11.30+7.20*(170*122-15000)/15000)
    p.add_argument("--pcb4",type=float,default=45.0)
    p.add_argument("--strip",type=float,default=.1376)
    p.add_argument("--terminal",type=float,default=.1278)
    p.add_argument("--ptc",type=float,default=.05)
    p.add_argument("--freight",type=float,default=35.0)
    p.add_argument("--tax",type=float,default=13)
    p.add_argument("--fx",type=float,default=1.43)
    a=p.parse_args()
    if a.fx<=0 or any(not isfinite(n) or n<0 for n in vars(a).values()):
        p.error("Use nonnegative finite inputs and a positive FX rate")
    verify()
    print("Estimates only. One separate order of five per row. Freight applies once per row.")
    print("Unfitted excludes sockets. DIY includes loose sockets and free labour.")
    light=a.pcb2+5*a.terminal+50*a.ptc
    carrier=light+service(1,20,2,0)
    show("P1 / blank PCB",a.pcb2)
    show("P1 / DIY all parts",light+100*a.strip)
    show("P1 / unfitted",carrier)
    show("P1 / DIY socket strips",carrier+100*a.strip)
    show("P1 / fitted",carrier+100*a.strip+1600*.0164)
    for name,col,feeders,smt,manual,extra,inspect in [
            ("A4 PD only",4,16,350,7,320,8),
            ("A4 full",3,22,540,17,348,10)]:
        lines=read("quote/planning.csv")
        parts=sum(float(r[2])*int(r[col]) for r in lines if r[0] not in ('C2905421','C2932672'))
        strips=20*a.strip+sum(float(r[2])*int(r[col]) for r in lines if r[0]=='C2932672')
        base=a.pcb4+5*parts+service(feeders,smt,manual,inspect)
        show(name+" / unfitted",base)
        show(name+" / fitted",base+5*strips+5*extra*.0164)
