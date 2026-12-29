# WCR-13 A2 · Five-board budget

**Engineering estimate, 28 December 2026.** JLCPCB has not quoted or reviewed these files. Use USD for all factory costs and CAD for the landed budget. No order has been placed.

| Five-board batch | PCB with sockets only | Populated socket carrier |
| --- | ---: | ---: |
| Six-layer PCB allowance | $113.44 | $113.44 |
| Components including sockets | $20.40 | $217.28 |
| Assembly allowance | $47.97 | $135.78 |
| Factory subtotal, USD | **$181.81** | **$466.50** |
| Assumed shipping, USD | $55 | $55 |
| Landed budget for five, CAD | **$384** | **$845** |
| Per carrier, CAD | **$77** | **$169** |

**Only the second column of prices includes the hubs, switches, USB connectors, protection and power conversion.** The first build needs all those parts installed before it can do anything. Neither includes the removable radios, receiver, power supply, cables, enclosure, programming, rework or testing. See the [owner kit](owner-kit.csv).

Use `python3 quote/estimate.py` to reproduce the calculation and check the socket files. Edit the assumptions in [estimate.py](quote/estimate.py) to substitute vendor prices. The model keeps A1's planning exchange rate of 1.4339 CAD/USD and assumes 13% tax on parts, assembly and shipping. Brokerage, duty, payment fees, minimum buys, attrition and second shipments are outside the estimate. A US$50 change in the batch price moves the per-board budget by about CA$16.20.

### What A2 saves

- A1's 15 [TPSM63606RDLR](https://www.lcsc.com/product-image/C5219325.html) modules at $13.1544 came to $197.32. A2's 15 [TPS56637RPAR](https://www.lcsc.com/product-image/C841386.html) at $2.1368 and 15 [3.3 µH](https://www.lcsc.com/product-image/C167219.html) or [2.2 µH](https://www.lcsc.com/product-image/C167218.html) coils at $0.1695 total $34.59. The difference at unrounded LCSC prices is **US$162.72**. These are catalogue prices, subject to JLCPCB inventory and substitution review.
- The two 5 V stages use the same parts. All 21 of the 100 nF 0603 capacitors use a common 50 V X7R specification. The three lower EN resistors share the 10 kΩ 1% row with 21 other resistors. A2 uses 46 BOM groups and 246 physical components per carrier, compared with 49 groups and 249 components on A1. We still budget 20 extended feeders until JLCPCB matches each row. The calculation carries the rest of the old US$380 components estimate forward at $182.684 including the socket strips and passives. A changed capacitor price or a new minimum purchase changes that allowance.
- Area fell from 35,616 to 32,320 mm², saving about $11.57 per batch if bare PCB price scales with area. The estimate scales JLCPCB's [100 × 100 mm six-layer starting price](https://jlcpcb.com/resources/multi-layer-pcb) of $35.10 for five by 3.232. Actual panel utilization, stack, finish and via treatment can change this substantially.
- We retained two ground planes and the split power planes. [JLCPCB's December 24 notice](https://jlcpcb.com/news/poxy-filled-capped-service-suspension-2026) temporarily suspends epoxy fill and copper cap on two- and four-layer PCBs. Four layers would require rerouting, rechecking impedance and qualifying another via process. Verify [six-layer filled vias](https://jlcpcb.com/news/free-via-in-pad-6-20-layer-pcbs-pofv) on the actual quote. Do not send only four of the six copper films.
- A1's planning figure was about CA$226 per populated carrier. A2 saves about CA$57 per carrier under the same assumptions. To reach CA$150 each, the complete factory subtotal must fall by another **US$59 per batch**, or the shipping and tax assumptions must change.

### Assembly assumptions

We model single-sided [Economic assembly](https://jlcpcb.com/capabilities/pcb-assembly-capabilities), green solder mask, 1.6 mm FR-4, ENIG, a standard approved stack and no panel variants. Confirm eligibility for the via finish, controlled impedance and through-hole work. Request a separate quote for socket-only assembly. If JLCPCB requires Standard assembly, ask about fixture, rail and fiducial costs before changing the panel.

The [assembly fee model](https://jlcpcb.com/help/article/pcb-assembly-price) includes $8.18 setup, $1.53 stencil, $3.58 manual setup and $3.07 per extended feeder. Budget $0.0164 per through-hole joint and $0.0016 per SMT pad. Each full board has 348 socket joints, 18 USB-A joints, eight USB-C shield joints and 728 numbered SMD pad shapes excluding test pads. JLCPCB may count compound pads differently. The full batch includes $24.60 for 30 possible X-ray inspections. The socket option assumes only two feeders, 348 through-hole joints per board and no X-rays. The batch requires 100 long strips and 20 short ones. We allow $0.18 and $0.12 each respectively.

### Socket-only quote files

- [BOM](quote/socket-only-bom.csv) and [placement file](quote/socket-only-cpl.csv) separate the twelve paired sockets into **24 single rows**. These files omit all active electronics. Do not add them to the complete parts list a second time.
- [Strip map](quote/strip-map.csv) maps J101–J124 to KiCad socket references and pad ranges. It uses the upper-left origin of [sockets.csv](sockets.csv). The placement file uses the lower-left corner with +Y up, as viewed from above. The parts are unkeyed. Rotation assumes a horizontal zero with 90° for the vertical rows. Confirm orientation and centroid in the vendor viewer, then check finished drill, tail section, contact depth and solder method with a physical sample.
- The [complete BOM](parts.csv) and [placement table](placement.csv) support engineering review. A complete vendor CPL requires part-specific rotations and split socket aliases. The [release holds](REVIEW.md) apply to both builds.

### Sourcing candidates to verify

| Use | Supplier reference | Quantity per board |
| --- | --- | ---: |
| 1×16 vertical receptacle | Kinghelm [C2905421](https://jlcpcb.com/partdetail/3175195-KH_2_54FH_1X16P_H85/C2905421) | 20 |
| 1×7 vertical receptacle | Kinghelm [C2932672](https://jlcpcb.com/partdetail/3278193-KH_2_54FH_1X7P_H85/C2932672) | 4 |
| U4–U6 | TI [C841386](https://jlcpcb.com/partdetail/TexasInstruments-TPS56637RPAR/C841386) | 3 |
| L1, L2 | cjiang [C167219](https://jlcpcb.com/partdetail/178602-FXL0630_3R3M/C167219) | 2 |
| L3 | cjiang [C167218](https://jlcpcb.com/partdetail/FXL0630-2R2-M/C167218) | 1 |
| 100 nF, 50 V, 0603 | Yageo [C14663](https://jlcpcb.com/partdetail/C14663) | 21 |
| 10 µF, 50 V, 1206 | Murata [C521234](https://jlcpcb.com/partdetail/538317-GRM31CB31H106KA12L/C521234) | 6 |
| 22 µF, 25 V, 1206 | Samsung [C12891](https://jlcpcb.com/partdetail/13537-CL31A226KAHNNNE/C12891) | 6 |

Obtain the capacitor curves and check effective capacitance before freezing these parts. Input and output 1206 orientations differ. These choices do not resolve every remaining connector, protection or timing component.
