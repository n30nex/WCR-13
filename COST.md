# WCR-13 A3 · Five-board budget

**Planning estimate in Canadian dollars, 28 December 2026.** No JLCPCB quote, DFM acceptance or order. All four rows exclude plug-in radios, SDR, antennas, supply, case, firmware, testing and rework. Only the last two include the carrier electronics.

| Five boards | Batch before shipping and tax, USD | Batch with modelled freight and tax, CAD | Each, CAD |
| --- | ---: | ---: | ---: |
| Bare boards and loose strips | $65.41 | $195.10 | $39.02 |
| Only socket strips installed by JLCPCB | $107.23 | $262.87 | $52.57 |
| Assembled electronics with loose strips | $350.75 | $657.44 | $131.49 |
| Assembled electronics and fitted strips | $379.28 | $703.67 | $140.73 |

Hand fitting 120 strips means **1,740 joints** for five boards. It saves about CA$46 on the populated batch if you already have tools, source the same sockets at the same price and pay no extra postage. The remaining connectors still need manual assembly. The electronics-free options require a separate build of the active circuit before use.

### What drives the estimate

The old [A2 budget](https://github.com/n30nex/WCR-13/blob/0e4cb4e489b699597c53e4d691ab5480ed342c42/COST.md) was about CA$845 for five populated carriers. The A3 model saves about CA$141. **US$68.43 of the US$87.22 factory difference depends on the bare-board assumption.** If the four-layer boards cost as much as the A2 allowance, the populated total rises to CA$815 for five. A US$70 bare-board quote would give about CA$744 for five.

| Five-board factory allowance, USD | Socket assembly only | All electronics and strips |
| --- | ---: | ---: |
| Bare boards | $45.01 | $45.01 |
| Components | $20.40 | $199.16 |
| Assembly | $41.83 | $135.12 |

Figures are rounded independently. The board proxy holds the $25 engineering line from a [JLCPCB example](https://rs.jlcpcb.com/static/image/blog/pcb-assembly/test-board-on-the-pcb-quote-page.png) fixed and scales the $6.50 board line by 202 × 160 / (140 × 75). Different panel utilization, finish, test, impedance and minimums could invalidate this extrapolation. Get an actual five-piece price before relying on the savings. Request four layers, 1.6 mm FR-4, green, single-sided Economic assembly and a stack approved for the USB pairs. Confirm copper weight, finish, mask webs, drill registration and impedance. The reroute avoids intentional via-in-pad. Check the mask and paste in CAM before committing to standard tented vias.

The [assembly model](https://jlcpcb.com/help/article/pcb-assembly-price) includes $8.18 setup, $1.53 stencil, $3.58 hand-soldering labour and $0.0164 per manual joint. The socket-only case conservatively keeps setup and stencil, subject to service eligibility. [Through-hole parts carry no feeder charge](https://jlcpcb.com/blog/reduce-pcb-assembly-cost-prototype). The A2 socket-only model overcounted this by $6.14. A populated board has 348 socket joints, six J3 joints and eight USB-C shield stakes. Allow 768 SMD pad shapes at $0.0016 each, 20 charged extended feeders per batch at $3.07, and 30 possible X-rays at $0.82. JLCPCB may count compound pads differently. Confirm component availability, hand-assembly eligibility and the need for tooling rails.

### Component changes for five boards

- Start from A2's estimated $217.28 including the regulator and inductor changes. The unpriced remainder is still an allowance. It has not been matched line by line with JLCPCB.
- 70 [AP22653W6-7](https://www.lcsc.com/product-image/C2158037.html) at $0.2008 replace 70 [TPS2553DBVR](https://www.lcsc.com/product-image/C55266.html) at $0.3812. The difference is $12.63. Use the active-high non-latching part. Verify the footprint and 41.2 kΩ limit network.
- Remove 15 horizontal sockets at $0.6907 and ten external mesh-port protection arrays at $0.1678. Retain D1 for J1 and D2 for J3. Budget ten vertical sockets at $0.0505, allowing five spares, and ten bridges at $0.5041. The net reduction is $6.49. Reserve $1 for changed passives. The two external mesh leads disappear from the owner kit. Their price was never included.
- The 48 BOM groups represent 262 components per board. Catalogue cost deltas are illustrative. Verify minimum buys, attrition, availability, substitutions, assembly tier and soldering process. The socket allowance is 100 long strips at $0.18 plus 20 short ones at $0.12.

### Recalculate from a quote

Run `python3 quote/estimate.py` to check 24 strip placements and print the table. The default assumes US$55 freight, 1.4339 CAD per USD and 13% tax on the subtotal including freight. Brokerage, duty, extra shipments and payment fees are excluded. Example with an updated PCB charge and exchange rate:

```sh
python3 quote/estimate.py --pcb 70 --parts 199.158 --feeders 20 --shipping 55 --fx 1.40 --tax 13
```

Supply batch totals in USD. The parts override includes the sockets for populated builds. Every US$10 change to factory or freight costs moves the default estimate by CA$3.24 per board.

### Socket-only quote files

- [BOM](quote/socket-only-bom.csv) and [placement file](quote/socket-only-cpl.csv) separate the twelve paired sockets into **24 single rows**. These files omit all active electronics. Do not add them to the complete parts list a second time.
- [Strip map](quote/strip-map.csv) maps J101–J124 to KiCad socket references and pad ranges. It uses the upper-left origin of [sockets.csv](sockets.csv). The placement file uses the lower-left corner with +Y up, as viewed from above. The parts are unkeyed. Rotation assumes a horizontal zero with 90° for the vertical rows. Confirm orientation and centroid in the vendor viewer, then check finished drill, tail section, contact depth and solder method with a physical sample.
- The [complete BOM](parts.csv) and [placement table](placement.csv) support engineering review. A complete vendor CPL requires part-specific rotations and split socket aliases. The [release holds](REVIEW.md) apply to both builds.

### Sourcing candidates to verify

| Use | Supplier reference | Quantity per board |
| --- | --- | ---: |
| 1×16 vertical receptacle | Kinghelm [C2905421](https://jlcpcb.com/partdetail/3175195-KH_2_54FH_1X16P_H85/C2905421) | 20 |
| 1×7 vertical receptacle | Kinghelm [C2932672](https://jlcpcb.com/partdetail/3278193-KH_2_54FH_1X7P_H85/C2932672) | 4 |
| J3 upright, 13.7 mm | SHOU HAN [C456015](https://www.lcsc.com/product-detail/C456015.html) | 1 |
| U24, U25 | WCH [C2977777](https://www.lcsc.com/product-image/C2977777.html) | 2 |
| U10–U23 | Diodes [C2158037](https://www.lcsc.com/product-image/C2158037.html) | 14 |
| 41.2 kΩ, 1%, 0603 | [C23166](https://www.lcsc.com/product-detail/C23166.html) | 14 |
| U4–U6 | TI [C841386](https://jlcpcb.com/partdetail/TexasInstruments-TPS56637RPAR/C841386) | 3 |
| L1, L2 | cjiang [C167219](https://jlcpcb.com/partdetail/178602-FXL0630_3R3M/C167219) | 2 |
| L3 | cjiang [C167218](https://jlcpcb.com/partdetail/FXL0630-2R2-M/C167218) | 1 |
| 100 nF, 50 V, 0603 | Yageo [C14663](https://jlcpcb.com/partdetail/C14663) | 39 |
| 10 µF, 50 V, 1206 | Murata [C521234](https://jlcpcb.com/partdetail/538317-GRM31CB31H106KA12L/C521234) | 6 |
| 22 µF, 25 V, 1206 | Samsung [C12891](https://jlcpcb.com/partdetail/13537-CL31A226KAHNNNE/C12891) | 6 |

Obtain the capacitor curves and check effective capacitance before freezing these parts. Input and output 1206 orientations differ. These choices do not resolve every remaining connector, protection or timing component.
