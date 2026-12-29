# What five carriers might cost

**Planning model in US and Canadian dollars, 28 December 2026.** No cart, factory quote, inventory reservation or order. Each row represents a separate order of five identical boards. Blank boards require assembly. Unfitted boards omit the female strips and their soldering. A fitted board still needs the plug-in modules, correct software and supply.

| Five-board option | USD for five before freight and tax | CAD each before freight and tax | CAD each in the example below |
| --- | ---: | ---: | ---: |
| P1 blank PCBs only | 14.06 | 4.02 | 15.85 |
| P1 blank PCBs and every part loose | 30.95 | 8.85 | 21.32 |
| P1 factory terminal and fuses, no strips included | 33.88 | 9.69 | 22.26 |
| P1 factory terminal and fuses, owner adds loose strips | 47.64 | 13.62 | 26.71 |
| **P1 factory fitted, including all 20 strips per board** | **73.88** | **21.13** | **35.19** |
| A4 USB PD and C5 only, no strips | 194.20 | 55.54 | 74.07 |
| A4 USB PD and C5 only, fitted | 234.20 | 66.98 | 87.00 |
| A4 full, no strips | 270.31 | 77.31 | 98.67 |
| A4 full, all 24 strips fitted | 315.01 | 90.09 | 113.12 |

The last column assumes US$35 shipping **per batch**, 1.43 CAD per USD and 13% tax on goods and shipping. These are editable scenario assumptions. For fitted P1, US$25–45 freight gives roughly **CA$32–38 per board**. For full A4, US$55 freight would put the estimate near CA$120 per board. No estimate includes extra postage for loose parts, duties, brokerage, coupons, minimum order quantities, component loss, special handling, substitutions, rework or test fixtures. Radios, mesh stacks, SDR, antennas, power supply, enclosure and labour by the owner are excluded.

## P1 calculation

For ten power-only slots, [P1](C5-Power/) removes the PD controller, USB interfaces and step-down converters. The external supply has to deliver regulated 5 V at the terminal under load. It is usually the lowest board cost if a suitable supply is already available.

| P1 line | Basis | USD for five |
| --- | --- | ---: |
| Two-layer PCBs | Area interpolation for 170 × 122 mm | 14.06 |
| Female 1×16 strips | 100 × $0.1376 | 13.76 |
| Terminal | 5 × $0.1278 | 0.64 |
| Resettable fuses | 50 × $0.05 allowance | 2.50 |
| Setup, stencil, manual labour and one SMT feeder | $8.18 + $1.53 + $3.58 + $3.07 | 16.36 |
| Terminal and fuse joints | 10 × $0.0164 and 100 × $0.0016 | 0.32 |
| Socket joints | 1,600 × $0.0164 | 26.24 |
| **Fitted total** | | **73.88** |

**A useful trade-off** — Hand-soldering the 100 strips saves US$26.24 across five, about CA$7.50 each before tax, if parts cost the same and ship together. Any second shipment reduces the saving. A separate factory order for each socket option may repeat setup and freight. Use one order of five fitted boards when convenience is the priority.

- [JLCPCB rates](https://jlcpcb.com/help/article/pcb-assembly-price) and [assembly limits](https://jlcpcb.com/capabilities/pcb-assembly-capabilities). Model assumes Economic single-side assembly and no through-hole feeder loading. Each extra charged feeder adds US$3.07. Requote if assembly class changes.
- [Published comparison grid](https://circuitwish.com/pcb-cost/jlcpcb.html) gives two-layer reference totals of US$11.30 at 150 × 100 and US$18.50 at 200 × 150 mm. Interpolation is by area, not a supplier commitment. Four-layer A4 uses a separate US$45 allowance.
- [C2905421 socket](https://jlcpcb.com/partdetail/3175195-KH_2_54FH_1X16P_H85/C2905421), [C8465 terminal](https://jlcpcb.com/partdetail/Ningbo_KangnexElec-WJ500V_5_082P/C8465), [C70080 resettable fuse](https://www.lcsc.com/product-detail/C70080.html). Indexed prices can differ from the assembly portal. The fuse allowance includes a small margin.

## A4 calculation

A4 retains 202 × 160 mm four-layer copper for both assemblies. It is the option for one USB-C power connection. The PD-only option saves parts and omits all USB data functions. The full assembly uses one four-port hub in place of A3's two larger hubs. The fitted prices include either 20 or 24 strips. The full assembly saves 1,740 solder joints compared with adding the strips at home.

[Unit allowances](quote/planning.csv) are placeholders for a supplier BOM match. In particular the PD controller, hub, converters and precision passives can move the total substantially. The model budgets 16 and 22 charged SMT feeders respectively, 350 and 540 SMT joints, 7 and 17 manual joints before sockets, and US$8 and US$10 for inspection. These are allowances for comparison. Board finish, X-ray, through-hole processing, special footprints, small drills or a different stack can change them.

## Recalculate

Run `python3 quote/budget.py` from the repository root. Set `--pcb2`, `--pcb4` and `--freight` in US dollars for the whole five-board lot. Set `--ptc`, `--strip` and `--terminal` per part. Change currency assumptions with `--fx` and `--tax`. The printed totals use the local CSVs without contacting a supplier.

For two real full A4 quotes use `python3 quote/estimate.py --fitted F --unfitted U --loose L`, replacing F, U and L with landed amounts in the same currency for five fitted boards, five unfitted boards and all loose strips. Add `--labour` for the batch if desired. Running without arguments checks the two lists and socket alignment.
