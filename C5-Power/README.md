# C5 Power   /   P1

**Standalone 170 × 122 mm two-layer carrier for ten ESP32-C5-DevKitC-1 v1.2 boards.** Only 5 V and ground are connected. All USB and GPIO contacts are isolated. No hub, phone connector, onboard regulator, PD negotiation, data interface, XIAO or SDR. No controller is required for power.

**Prototype only.** Check the supply, polarity, load and connector fit before ordering a batch. A PCB without the small fuses leaves all ten 5 V feeds open.

![C5 Power actual-size socket check](fit.svg)

## Order choices for a quote

- [Fitted](fitted/) includes all 31 parts. Twenty 1×16 female strips, ten 1206 resettable fuses and the two-position wire terminal. Use pre-headered DevKits to avoid soldering.
- [Unfitted](unfitted/) includes the terminal and ten resettable fuses. Add twenty identical strips per board and solder 320 contacts. Buy the loose parts separately. JLC assembly inventory is not a bag of loose parts.
- Blank PCBs need all 31 parts fitted. Each board has 322 through-hole solder joints and 20 surface-mount contacts. See the [five-board budget](../COST.md).

Use FR-4, 1.6 mm, 1 oz, green mask and top assembly for pricing. Confirm board handling, availability and any panel surcharge. Confirm the supplier positions against pad 1 in the editor. J1 faces left, its square terminal is positive. Check the actual terminal side entry, tail fit and orientation before approval. The [contact table](contacts.csv) labels each strip with the header name on the DevKit. Carrier J1 is the supply terminal.

## Electrical limits and first article

- J1 accepts **regulated 5 V DC only**. Design load is 10 × 0.50 A, or 5 A / 25 W. Allow a current-limited 5 V, 6 A supply with protected leads, sufficient wire gauge and independently validated fault protection. Verify polarity with a meter. There is no reverse-input, overvoltage or main overcurrent protection on P1. Never apply raw USB PD voltage, 12 V or vehicle battery voltage. Do not connect USB or any second supply on seated modules.
- C8465 uses 5.08 mm pitch and two 1.50 mm holes. Confirm screw access, conductor retention, contact temperature and wire strain relief under full load. Verify the positive plane on the front and ground on the back after refill. Power pours stop 10 mm short of each antenna edge.
- C70080 is a 0.75 A hold / 1.5 A trip PPTC at 25 °C. It heats and trips with delay. It cannot enforce a 500 mA ceiling. At 0.50 Ω, even 0.50 A costs 0.25 V before wire and terminal losses. Verify part lot, post-trip resistance, pad dimensions and hot enclosure derating. Do not bridge missing fuses. Revise the parts or layout if the farthest board sees insufficient voltage.
- Use isolated dummy loads first. Record slot voltage, input current, connector temperature and fuse drop at individual load steps and at the full 5 A design load. Check startup, load steps, single-slot faults and recovery under controlled conditions before installing valuable modules. Do not proceed if any rail leaves the module manufacturer's permitted range or any part exceeds its ratings.
- Print [fit.svg](fit.svg) at actual size. Verify the 100 mm bar. Confirm 38.10 mm along each 16-contact strip, 22.86 mm across each pair, 32 mm slot pitch and 1.02 mm plated holes. Use an insulating support at the four M3 holes. Mock up both facing rows and check USB-end clearance before ordering. Disconnect supply before changing modules.

[Board](C5-Power.kicad_pcb) · [Schematic](C5-Power.kicad_sch) · [Validation](check.py) · [Espressif power options](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32c5/esp32-c5-devkitc-1/user_guide.html) · [Terminal drawing](https://datasheet.lcsc.com/datasheet/pdf/5a3d038c44f6e3872ef57456c5bdf975.pdf?productCode=C8465) · [PPTC data](https://datasheet.lcsc.com/lcsc/2304041600_TECHFUSE-nSMD075-16V_C70080.pdf)
