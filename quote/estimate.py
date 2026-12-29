"""WCR-13 A3. Run python3 quote/estimate.py from the repo. Five boards only."""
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
    holes = {(ref, int(num)): (float(x), float(y))
             for ref, num, _, _, _, x, y in read("sockets.csv")}
    placements = {r: (float(x[:-2]), float(y[:-2]), side, int(rot))
                  for r, x, y, side, rot in read("quote/socket-only-cpl.csv")}
    bom = {r: code for _, refs, _, code in read("quote/socket-only-bom.csv")
           for r in refs.split(",")}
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
    items = read("parts.csv")
    assert sum(int(row[0]) for row in items) == 262 and len(items) == 48
    assert len(read("usb-lengths.csv")) == 15
    print("Verified 24 physical socket strips, 348 contacts and 262 parts per full carrier")


# Editable assumptions for a five-board batch. Prices in USD. No network requests.
cad_per_usd = 1.4339
tax_factor = 1.13
shipping = 55.00
boards = 5
pcb = 25.00 + 6.50 * 202 * 160 / (140 * 75)
a1_modules = 15 * 13.1544
a2_regulators = 15 * 2.1368 + 15 * .1695
# Retain A1's non-module allowance including sockets and passives.
switch_delta = 70 * (.2008 - .3812)
usb_delta = 10 * .0505 - 15 * .6907 - 10 * .1678 + 10 * .5041
passive_reserve = 1.00
full_parts = (380.00 - a1_modules + a2_regulators
              + switch_delta + usb_delta + passive_reserve)
socket_parts = 100 * .18 + 20 * .12


def report(label, parts, service):
    factory = pcb + parts + service
    delivered = (factory + shipping) * cad_per_usd * tax_factor
    print(f"{label}: USD {factory:.2f} before freight and tax, "
          f"CAD {delivered:.2f} landed, CAD {delivered/boards:.2f} per board")
    return delivered


def estimate(label, parts, feeders, smt, manual, xray):
    service = (8.18 + 1.53 + 3.58 + 3.07 * feeders
               + boards * (smt * .0016 + manual * .0164) + xray)
    return report(label, parts, service)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Estimate five A3 carriers. All input costs are USD per batch.")
    parser.add_argument("--pcb", type=float, default=pcb, help="Bare PCB total including stack, finish and tooling")
    parser.add_argument("--parts", type=float, default=full_parts, help="All components including the socket rows")
    parser.add_argument("--feeders", type=int, default=20, help="Charged extended SMD types")
    parser.add_argument("--shipping", type=float, default=shipping)
    parser.add_argument("--fx", type=float, default=cad_per_usd, help="CAD per USD")
    parser.add_argument("--tax", type=float, default=13, help="Tax in percent")
    args = parser.parse_args()
    if any(not isfinite(v) or v < 0 for v in vars(args).values()) or args.fx == 0:
        parser.error("Costs and rates must be finite and nonnegative. FX must be positive.")
    pcb, shipping, cad_per_usd, tax_factor = args.pcb, args.shipping, args.fx, 1 + args.tax / 100
    verify()
    print("Budget only. DIY assumes the same parts prices, free labour and one shipment.")
    report("Bare PCBs plus loose sockets", socket_parts, 0)
    estimate("Socket strips only", socket_parts, 0, 0, 348, 0)
    diy = estimate("Carrier with loose sockets", args.parts, args.feeders, 768, 14, 30 * .82)
    full = estimate("Populated carrier", args.parts, args.feeders, 768, 362, 30 * .82)
    print(f"Soldering the strips yourself saves CAD {full-diy:.2f} across 1,740 joints.")
