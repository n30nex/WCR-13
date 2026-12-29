"""Check A4 quote sets and compare same-quantity quotes in one currency."""
import argparse
import csv
from pathlib import Path
from math import isclose, isfinite

ROOT = Path(__file__).resolve().parents[1]


def read(name):
    with (ROOT / name).open(encoding="utf-8", newline="") as f:
        return list(csv.reader(f))[1:]


def verify():
    # Compare all 24 strip aliases with the original module pin coordinates.
    aliases = {f"J{i}" for i in range(101, 125)}
    holes = {(ref, int(num)): (float(x), float(y))
             for ref, num, _, _, _, x, y in read("sockets.csv")}
    placements = {r: (float(x[:-2]), float(y[:-2]), side, int(rot))
                  for r, x, y, side, rot in read("quote/fitted/CPL.csv") if r in aliases}
    bom = {r: code for _, refs, _, code in read("quote/fitted/BOM.csv")
           for r in refs.split(",") if r in aliases}
    strips = read("quote/strip-map.csv")
    assert len(holes) == 348 and len(placements) == len(bom) == len(strips) == 24
    checked = set()
    for alias, ref, span, pitch, x, y, axis, code in strips:
        a, b = map(int, span.split(".."))
        vertical = ref.startswith("M")
        assert b - a + 1 == (16 if vertical else 7)
        assert axis == ("vertical" if vertical else "horizontal")
        assert bom[alias] == code == ("C2905421" if vertical else "C2932672")
        assert float(pitch) == 2.54
        mid_x, mid_y, side, rotation = placements[alias]
        assert side == "Top" and rotation == (90 if vertical else 0)
        assert isclose(mid_x, float(x)) and isclose(160 - mid_y, float(y))
        for pin in range(a, b+1):
            px, py = holes[ref, pin]
            offset = abs((pin - (a + b)/2) * 2.54)
            assert abs(abs(px - mid_x) - (0 if vertical else offset)) < .0001
            assert abs(abs(py - float(y)) - (offset if vertical else 0)) < .0001
            checked.add((ref, pin))
    assert checked == set(holes)
    live = {r: (v, float(x), float(y)) for r, _, x, y, _, _, v in read("placement.csv")
            if not r.startswith(("TP", "H", "X", "M")) and r not in {"D7", "D8"}}
    assert len(live) == 178
    variants = {}
    for variant in ("unfitted", "fitted"):
        expected = set(live) | (aliases if variant == "fitted" else set())
        prefix = f"quote/{variant}/"
        parts = [(r, (v, pkg, c)) for v, refs, pkg, c in read(prefix + "BOM.csv")
                 for r in refs.split(",")]
        pos = read(prefix + "CPL.csv")
        d = dict(parts)
        assert set(d) == expected == {r[0] for r in pos}
        assert len(parts) == len(pos) == len(expected)
        for r,x,y,layer,rot in pos:
            assert layer == "Top" and int(rot) in (0,90,180,270)
            assert d[r][2].startswith("C") and d[r][2][1:].isdigit()
            if r in live:
                value, px, py = live[r]
                assert d[r][0] == value and abs(px-float(x[:-2])) < .001, r
                assert abs(py+float(y[:-2])-160) < .001, r
        variants[variant] = {r:[d[r], x, y, rot] for r,x,y,_,rot in pos}
        print(f"{variant} verified, {len(pos)} placements")
    assert all(variants["fitted"][r] == entry for r,entry in variants["unfitted"].items())
    from collections import Counter
    for i, v in enumerate(("unfitted", "fitted")):
        batch = {r[0]:int(r[2+i]) for r in read("quote/batch-5.csv") if int(r[2+i])}
        assert Counter(e[0][2] for e in variants[v].values()) == {k:n//5 for k,n in batch.items()}
        assert all(n%5==0 for n in batch.values())
    assert len(read("usb-lengths.csv"))==4
    print("24 socket strips and 348 plated contacts checked against the module map")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--fitted", type=float, help="landed cost of five fitted boards")
    parser.add_argument("--unfitted", type=float, help="landed cost of five boards without sockets")
    parser.add_argument("--loose", type=float, help="cost of all 120 loose strips including freight")
    parser.add_argument("--labour", type=float, default=0, help="optional total labour allowance")
    a = parser.parse_args()
    verify()
    req = (a.fitted,a.unfitted,a.loose)
    if any(v is not None for v in req):
        if None in req or any(not isfinite(v) or v<0 for v in vars(a).values()):
            parser.error("Pass all three costs as finite nonnegative amounts in the same currency")
        diy = a.unfitted+a.loose+a.labour
        print(f"Per carrier, fitted {a.fitted/5:.2f}, owner fitted {diy/5:.2f}")
        print(f"Fitted premium per board {(a.fitted-diy)/5:.2f}")
    else:
        print(f"Five boards, indicative socket soldering alone USD {5*348*.0164:.2f}")
