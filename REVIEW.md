# A4 engineering review

Release state is **prototype, no physical sign-off**. The project includes a schematic, layout, library files, mechanical sketches and quote candidates. No manufacturer has approved the layouts. No result here establishes software, RF, thermal, USB compliance or enclosure fit.

## Mechanical checks before a batch purchase

- Print [socket-fit-A4.svg](socket-fit-A4.svg) at actual size. M01–M10 use two 1×16 strips at 22.86 mm centres. Carrier pads 1–16 correspond to DevKit J1, pads 17–32 to J3. Pad 14 receives switched 5 V. Pads 15, 17, 28 and 31 are ground. All remaining pads, including both USB lines, are isolated. The 3V3 marking identifies pin 1 on the module. No 3.3 V feed is provided there.
- Check the exact **ESP32-C5-DevKitC-1 v1.2** against the template, including both male rows, underside obstructions, 25.4 × 53.6 mm body and 34 mm station pitch. Antenna ends face out, lower row rotated 180°. The working model assumes 8.5 mm socket height. Confirm actual antenna overhang and copper clearance. Check connector and RF clearance with all modules fitted.
- X1 and X2 are pairs of seven-contact strips 15.24 mm apart. USB faces left. Inspect the actual Wio underside. The kit has to expose male tails of the right size and length through the lower board. Verify continuity, seating and standoff height on one sample. A flush-bottom assembly needs a different header stack. A factory-fitted carrier alone cannot fix this.
- The [open-sided enclosure](carrier.scad) uses four insulating M3 fasteners on 192 × 150 mm centres, 6 mm lower standoffs and 34 mm clearance above the PCB. Overall envelope 209 × 182 × 46.6 mm before receiver and optional mount. SW1 has side access and a lid opening. Verify switch direction and finger clearance. The cover prints upside down. Check lid and column deflection under insertion loads, antenna and wire access and ventilation. No weather seal.
- J3 centre is 81.65 × 81.50 mm from the upper-left PCB corner. Check the 24 × 38 mm opening against the actual receiver body and any connector offset. Support the antenna and receiver independently. Clearance from J3's nominal outline to C50's land envelope is 0.50 mm. Check C50, D2, shell and assembly tolerances on a mechanical sample.
- The optional external cradle is parameterized for an **assumed** 88 × 56 mm unit. Measure the actual Pro, buttons, antenna and cable before cutting or printing. Edit the unit dimensions, check clearance and showCradle in OpenSCAD. Two 10 mm straps loop through the base. Trial fit removable insulating feet under the central strip, leaving the vents, J3 and switch free. Check retention before movement. The Pro needs independent power. There is no electrical dock.

## Power architecture

J2 supplies U3 directly. The [CYPD3177 data sheet](https://www.infineon.com/assets/row/public/documents/30/49/infineon-cypd3177-24lqxq-datasheet-en.pdf) tables for minimum, maximum and coarse current give equal 5.1 kΩ ±1% dividers at pins 1, 2 and 5 for a single 15 V, 3 A target. Fine current is grounded. Pin 4 safe power has no load path. Compare against the [CY4533 reference](https://www.infineon.com/assets/row/public/documents/30/60/infineon-cy4533-ez-pd-bcr-evk-board-schematic-pcbdesigndata-en.pdf). Qualify firmware 4.05 or later with [Infineon's update notice](https://community.infineon.com/t5/Knowledge-Base-Articles/CYPD3177-EZ-PD-BCR-Device-Firmware-Updates/ta-p/251759), starting with lot code YYWW 2047 or newer. Verify the actual lot and rejection behavior. No user EEPROM programming is planned.

SW1 closes 1–2 to allow the active-low PD output to drive Q1 and Q2 through R85. R84 biases the common sources to the gate. R86 and C59 return to raw input. D5 limits gate stress. The switch controls the load and leaves U3 live. The MOSFET path conducts both ways when on. Never inject another supply. Scope gate voltage, inrush, turn-off and discharge. Check that switching off during a valid contract and turning back on works with the controller's VDC_OUT sensing. No test has established hot-plug safety.

- F9 is [Littelfuse 0440004.WR](https://www.littelfuse.com/assetdocs/fuse-440-datasheet?assetguid=940D0796-6FE6-45C7-8A1A-6BC17D56C743). Its 4 A rating allows 3.20 A continuous at 25 °C using the manufacturer's 80% factor. Recheck at operating temperature. The 3 A source may never open this fuse. Verify independent source current limiting, wiring and fault containment. F9 is downstream of the input and PFETs.
- Check D6 pulse energy, placement and voltage at the protected pins. [SMF18A](https://datasheet.lcsc.com/datasheet/pdf/84d6c6ec87898465fcb747c8ed9c5364.pdf) can clamp at 29.2 V under the specified pulse. That is above the converters' operating range and close to device absolute limits. **Resolve transient margin before release.** Do not rely on TVS protection against continuous input faults. D7 and D8 are optional, unpopulated 0603 CC protection sites. Review CC surge and ESD separately with C83/C84 and the controller.
- Each C5 switch ties EN to its own bank input. Ten AP22653W6-7 channels use 41.2 kΩ set resistors, approximately 0.6 A nominal limit each. Confirm the non-A variant, tolerances and short-circuit behavior from the [Diodes data sheet](https://www.diodes.com/datasheet/download/AP22652_AP22653_AP22652A_AP22653A.pdf). C5 faults have no telemetry. Shutdown and retry can cycle a bad load. Allow 0.5 A at 5 V per socket including its plug-in board. Individual limits do not enforce the combined input budget.
- Top loads are C5 01–05 and X1. Bottom loads are 06–10, X2 and J3. At 500 mA each, bank loads are 3.0 and 3.5 A. Full nominal load is 32.5 W. Adding a provisional 0.16 A at 3.3 V plus 1 W auxiliaries and assuming 85% conversion gives about 40.0 W, 2.67 A at 15 V. The nominal 45 W ceiling leaves little margin for transients. Verify input tolerance, simultaneous inrush, cable loss and thermal derating. The Pro and phone are not powered from this budget.

## Mesh serial links

X1 uses U24 on U1 port 1. X2 uses U25 on U1 port 2. The modules have separate switched rails and independent UART links. The [XIAO pinout](https://wiki.seeedstudio.com/XIAO_BLE/), [Wio schematic](https://files.seeedstudio.com/products/SenseCAP/Wio_SX1262/Schematic_Diagram_Wio-SX1262_for_XIAO.pdf) and [CH340N SOP-8 table](https://media.soselectronic.com/KatList/WCH/CH340DS1.PDF) are the design references.

| Socket pad | XIAO function | Board connection |
| --- | --- | --- |
| 7 | D6, P1.11, TX | CH340N RXD, pin 7 |
| 8 | D7, P1.12, RX | CH340N TXD, pin 6 |
| 12 | 3.3 V output | Local bridge VCC and V3, pins 5 and 8 |
| 13 | GND | Common ground |
| 14 | 5 V | SW_MC or SW_MT from U16 or U11 |

All other carrier contacts are open. CH340N RTS is unused. Test 3.3 V headroom with the Wio active and confirm that each bridge disappears when its module loses power. Verify no voltage on an empty socket's signal lines that could back-power a removed or partially seated module. Reflash off-board. No onboard reset or boot control is provided.

Both nodes need firmware exposing compatible framed protocols on these two hardware pins. Verify no pin conflicts, 3.3 V logic, baud, framing and host support for two identical bridges. An application that expects only native USB or BLE may not accept this connection. The carrier does not translate protocols.

## Converter review

The RPA0010A layout uses three instances of the same 28 V, 6 A TPS56637RPAR. Only the two 5 V banks share an inductor value. MODE is grounded for Eco-mode. NC pin 5 is isolated. Each SW pin drives exactly one coil and one side of its bootstrap capacitor. Each converter senses its own output from the filter capacitor area. The EN network is 82.5 kΩ over 10 kΩ, about 10.83 V rising and 9.95 V falling at typical device currents. Test start and stop at the voltage and temperature extremes. This divider does not verify a 3 A contract.

| Rail | Controller | Upper / lower FB | Coil | Local output | Bootstrap / bypass |
| --- | --- | --- | --- | --- | --- |
| 5V_TOP | U4 | R87 73.2 kΩ / R88 10 kΩ | L1 3.3 µH | C62, C63 | C65 / C66 |
| 5V_BOT | U5 | R92 73.2 kΩ / R93 10 kΩ | L2 3.3 µH | C69, C70 | C72 / C73 |
| 3V3_HUB | U6 | R97 45.3 kΩ / R98 10 kΩ | L3 2.2 µH | C76, C77 | C79 / C80 |

- The nominal reference is 0.600 V. Multiply by one plus the upper-to-lower resistance ratio. Use 0.1% feedback resistors. Characterize the output with the actual parts and all combinations of plug-in loads. The optional feed-forward network is omitted. A tuning change may need a layout change.
- At 15 V in and nominal 500 kHz in continuous conduction, ideal peak-to-peak inductor ripple is about 2.02 A on the 5 V stages and 2.35 A at 3.318 V. The low-load 3.3 V stage may enter discontinuous operation. Check the coil land pattern, saturation at elevated temperature, load-step peaks, short-circuit behavior and the regulator's maximum valley limit separately. A coil suitable at nominal load can saturate during a fault.
- Each input has two 10 µF, 50 V, 1206 ceramics and a local 100 nF, 50 V bypass. Check effective input capacitance above 10 µF at 15 V with tolerance and temperature. Rate the input ceramics for ripple. Verify the regulator-side supply edges for overshoot and the PD switch for inrush into all three input banks.
- Each output starts with two 22 µF, 25 V, 1206 ceramics. Target 30 µF effective for each 5 V rail and 35 µF for 3.3 V. Verify the selected part's bias curves. The TI example's 1210 body does not fit this 1206 land pattern. **The local capacitor calculation alone cannot qualify these rails.** Enabling J3 connects another 150 µF through U10 on the bottom bank, in addition to the C5 and X2 decoupling. This can exceed TI's recommended 100 µF output range at low frequency. Check transient response, startup, loop margin and the effects of switch impedance with each combination of enabled loads. Resolve any need for isolation, damping or a different converter with TI before release. Do not assume the switches isolate all capacitance.
- Before enabling radios, scope the three PG outputs as a group at TP1. Check reset assertion and release on slow ramps, shutdown and each independent rail fault. The combined signal cannot identify which regulator failed. Check conducted ripple at the receiver and clocks at both light and full load.

## USB and production review

U1 is [USB2514B-I/M2](https://ww1.microchip.com/downloads/aemDocuments/documents/UNG/ProductDocuments/DataSheets/USB251xB-xBi-Data-Sheet-DS00001692D.pdf#page=9), self-powered, configuration 00. Port 3 has both data pins strapped high for disable. See [Microchip checklist](https://www.microchip.com/content/dam/mchp/documents/OTH/ProductDocuments/SupportingCollateral/SchematicChecklistUSB2514BQFNRevA.pdf#page=23) and [port map](port-map.csv). Confirm reset timing, VBUS sensing, power switching, overcurrent response, 24 MHz startup, load capacitors, analog bead and both supply domains. J1 takes host VBUS sense only. Verify both orientations and no host backfeed in all power sequences.

- Four layers, nominal 1.6 mm. Front components and signals, In1 ground, In2 split power and local returns, back control and power. Refill nine zones. Review 0.20/0.25 mm via drills, 0.50/0.55 mm lands, mask webs, copper bottlenecks, QFN paste windows, thermal paths and return continuity. Effective current capacity needs a thermal check. Confirm 90 Ω USB with a field solver for the actual stack, including MC layer changes and planes underneath. [Route lengths](usb-lengths.csv) are segment totals, not timing sign-off. High-speed host and receiver require eye and long-run tests.
- Check the [HRO drawing](https://item.szlcsc.com/177331.html) against J1/J2, especially shell slots, pegs, contact row depth and board-edge overhang. Power/ground signal centres follow ±2.40 and ±3.20 mm. Compare a physical J3 with the supplier drawing and continuity-test each pin before applying power. Confirm capacitor polarity and actual socket footprints with the assembler.
- Symbols use passive pin types. ERC and schematic parity can detect missing nets but cannot establish that the pins match the silicon. Independently audit high-current, power-control, boot and USB pins. Review the actual fabrication and paste files before approval.

## Acceptance log

| Required test | Pass condition | Result |
| --- | --- | --- |
| Unpowered sample | Footprints, polarity, mating, hole sizes, no shorts | Pending |
| PD analyzer and dummy loads | 15 V / 3 A source admitted. Reject absent, weak, 5 V only, 9 V only and 15 V / 2 A contracts. Verify switch cycle and disconnect | Pending |
| All ten feeds at once | Stable voltage and temperature under steps, hot restart, full dummy loads and one branch fault | Pending |
| Full A4 only | Both XIAO bridges and receiver enumerate repeatedly and sustain simultaneous operation with no backfeed | Pending |
| User software | Confirm the intended controller or phone can maintain the required count using benign device status tests. Record hardware, versions and disconnects | Pending |
| PD-only population | Check independent startup without U6, the RESET_N pull-up, hub and USB circuits. Verify unused power-good outputs are safe | Pending |

## Additional references

- Espressif [DevKitC-1 v1.2 guide](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32c5/esp32-c5-devkitc-1/user_guide.html), [mechanical drawing](https://dl.espressif.com/dl/schematics/Dimension_esp32-c5-devkitc-1_v1.2_20250509.pdf), [schematic](https://dl.espressif.com/dl/schematics/SCH_ESP32-C5-DevkitC-1_V1.2_20250211.pdf).
- Seeed [mesh kit drawing and assembly](https://files.seeedstudio.com/Bazaar/product_pdf/102010710.pdf).
- [FDS4435BZ](https://www.onsemi.com/pdf/datasheet/fds4435bz-d.pdf) — Q1 and Q2 are opposed. Q1 is rotated relative to Q2. Confirm SOA at maximum inrush.
- [TPS56637](https://www.ti.com/lit/ds/symlink/tps56637.pdf) — sections 7 and 8, Table 4, RPA0010A land pattern and stencil.
- Connector dimensions cross-checked against the [KiCad USB connector footprints](https://github.com/KiCad/kicad-footprints/tree/master/Connector_USB.pretty) for HRO TYPE-C-31-M-12 and the [J3 supplier drawing](https://datasheet.lcsc.com/datasheet/pdf/90521810aaec9712a9381042aa2fbfc9.pdf?productCode=C456015#page=1). Confirm the exact production variants.
