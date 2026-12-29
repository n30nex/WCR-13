# WCR-13 A3 · Prototype review and bench record

Repeat ERC and DRC with schematic parity after refilling all copper zones. This is an engineering prototype. No production approval, thermal characterization, USB compliance result, firmware guarantee or measured radio performance is implied.

## Mechanical check before buying a full kit

1. Print [socket-fit-A4.svg](socket-fit-A4.svg) on A4 landscape at actual size. Both 100 mm bars must measure 100 mm. Lay down a real DevKitC-1 v1.2 and XIAO stack. Check the carrier labels against the actual boards and verify the pin-1 ends. These sockets are unkeyed. Mark the correct end before fitting.
2. M01–M10 are pairs of parallel 1×16 female strips with nominal 1.02 mm drill holes at 2.54 mm pitch. Spacing across rows is 22.86 mm. Carrier pads 1–16 correspond to DevKit J1. Pads 17–32 correspond to J3. J1.14 receives switched 5 V. J1.15, J3.1, J3.12 and J3.15 are ground. GPIO14 on J3.13 is D+ and GPIO13 on J3.14 is D−. The remaining carrier pads have no electrical connections. The same module also has its own USB branches. Leave both ports unplugged and check the residual branch stubs and provisional carrier 33 Ω series resistors with a scope.
3. With the top row facing north and the lower row facing south, allow the antenna to extend about 5.9 mm beyond the carrier. Check the 25.4 × 53.6 mm DevKit body and 6.5 mm antenna projection. Confirm the 34 mm station pitch, 8.5 mm assumed socket height, actual contacts and underside clearance over the electronics. For a variant with an external antenna, review the coax route separately.
4. X1 and X2 each use two 1×7 strips 15.24 mm apart. With USB facing left, place the Wio board under its XIAO. Check the five required contacts through the stack, including solder joints, tail length and mating depth. Fit longer pass-through headers if needed. Leave module USB ports and batteries disconnected. A2 used isolated mechanical sockets, so do not apply an A2 cabling plan to A3.
5. H1–H4 are 3.2 mm non-plated holes, 5 mm from both edges. Use insulating M3 hardware. The open-sided [fit model](carrier.scad) has a 209 × 182 mm footprint, 6 mm lower standoffs, 31 mm above the PCB and 43.6 mm overall height. Hole spacing is 192 × 150 mm. The cover prints upside down. Use only nonconductive material near antennas and leave sides open for leads. Check bolt grip, ventilation, overhang, print shrinkage, Wio stack height and SDR body clearance. This shell assumes a bench installation and provides no weather seal.
6. Compare both USB-C sockets against the exact HRO production drawing. The older KiCad-style geometry has outer contacts at ±3.25/2.45 mm and the contact row 7.245 mm from the carrier edge. Newer C165948 drawings differ in land length, outer offsets and shield slots. Do not substitute parts by name alone. Seat-test a coupon first. Check the upright J3 connector on the same coupon.
7. J3 is centred at (81.65, 81.50) mm from the upper-left corner in top view. Body assumption 7.0 × 14.65 mm, 13.7 mm high. Check the two 2.30 × 0.80 mm plated slots at y = 75.05 and 87.95 mm. The four 0.95 mm drills share x = 79.35 mm. **The drawing does not confirm electrical orientation.** Ring out an actual SHOU HAN C456015 with a known USB breakout before powering it. Check pin 1 at y = 85 for VBUS, 2 at 82.5 for D−, 3 at 80.5 for D+, 4 at 78 for ground and both stakes for shield. Correct the footprint if mirrored.
8. The cover has a 24 × 38 mm opening centred on J3. The [fit model](carrier.scad) assumes an 18 × 30 × 80 mm receiver with a centred plug. Measure the shoulders, offset, protrusion and plug depth. The flat drawing leaves 0.85 mm between J3 and the C50 envelope and 1.175 mm to D2. Confirm installed clearance, body height, overhang, solder access and dimensional tolerance. Enlarge or offset the aperture for the actual receiver and support the body and antenna independently. The aperture alone does not retain the dongle. Compare RF noise and reception with a remote antenna and with the lid on.

## Mesh serial links

X1 uses U24 on hub A7. X2 uses U25 on A2. The modules have separate switched rails and independent UART links. The [XIAO pinout](https://wiki.seeedstudio.com/XIAO_BLE/), [Wio schematic](https://files.seeedstudio.com/products/SenseCAP/Wio_SX1262/Schematic_Diagram_Wio-SX1262_for_XIAO.pdf) and [CH340N SOP-8 table](https://media.soselectronic.com/KatList/WCH/CH340DS1.PDF) are the design references.

| Socket pad | XIAO function | Board connection |
| --- | --- | --- |
| 7 | D6, P1.11, TX | CH340N RXD, pin 7 |
| 8 | D7, P1.12, RX | CH340N TXD, pin 6 |
| 12 | 3.3 V output | Local bridge VCC and V3, pins 5 and 8 |
| 13 | GND | Common ground |
| 14 | 5 V | SW_MC or SW_MT from U16 or U11 |

All other carrier contacts are open. CH340N RTS is unused. Test 3.3 V headroom with the Wio active and confirm that each bridge disappears when its module loses power. Verify no voltage on an empty socket's signal lines that could back-power a removed or partially seated module. Reflash off-board. No onboard reset or boot control is provided.

- Confirm the exact target's pin assignments first. Reserve D6 and D7 for hardware UART. Remove any conflicting I²C, GPS or debug assignment. Test a MeshCore companion with its framed protocol on the hardware serial port. A USB-only or BLE-only build may need a custom transport.
- On the Meshtastic node, check support for the serial module with PROTO framing on D6 TX and D7 RX. Confirm the firmware's numbering convention, baud and host framing. Do not interleave debug strings. These are integration requirements, not tested firmware configurations.
- With a known-good hub, check the actual app and two CH340 adapters simultaneously. Identify nodes by physical path and protocol handshake if the bridges share an identifier. Test both plug orders, independent resets and loss of either node. Successful USB enumeration alone does not prove application support.

## Electrical budget

| Rail | Loads at the operating allowance | Planning load |
| --- | --- | ---: |
| U4, 5V_TOP | Five C5s and X1 including U24 | 3.00 A |
| U5, 5V_BOT | Five C5s, J3 and X2 including U25 plus the small link sense load | 3.50 A plus sense |
| U6, 3V3_HUB | Two USB2517i hubs at 0.46 A each | 0.92 A |

The 13 ports at 500 mA each account for 32.5 W. Allow 3.04 W for hubs and 1 W for auxiliaries. At an assumed 85% aggregate conversion efficiency the input would be about 43.0 W or 2.87 A at 15 V. **Only about 2 W of nominal margin remains.** Include cable drop, tolerances, cold start and simultaneous load steps in the test. The per-port limit resistors are sized for about 600 mA nominal fault threshold, so the sum of the individual thresholds exceeds the input budget. A full system cannot rely on those limits for aggregate protection. Measure the real peripherals, especially C5 peaks. Sequence port enable if supported. If margin is inadequate, reduce the simultaneous loads or re-engineer the supply before release.

- **Hold before connecting a PD charger.** Program and read back U3 on a current-limited 5 V fixture. Retain mandatory 5 V PDO1 and set fixed 15 V / 3 A as PDO2. Disable PDO3, set SNK_PDO_NUMB = 2 and POWER_ONLY_ABOVE_5V = 1. Factory defaults may request 20 V, exceeding the candidate 18 V TVS standoff. Ensure 5 V and inadequate current offers leave the load off. The fixture supplies its own suitable open-drain pull-ups. TP2–TP5 are SCL, SDA, GND and reset. Verify I²C logic levels before attaching the fixture.
- J1 CC1 and CC2 each terminate in 5.1 kΩ. PHONE_VBUS feeds D1, C48 and a sense divider only. Ground is shared with J2. Verify no backfeed into J1 in all connection orders, including power loss, hard reset and cable reversal. Q1 and Q2 oppose their body diodes when off. Verify safe operating area, VGS, clamp current, inrush, fuse derating, discharge and reverse current under fault conditions. The on-state switch is bidirectional.
- Check TP6 (15V_SYS), TP8 (PD_SW) and TP7 (ground) before loading the board. Verify nominal 4.992 V on TP9/10 and TP11/12, and 3.318 V on TP13/14. The second pad of each pair is ground. Confirm stability with bias-derated capacitors. Target 20–100 µF effective local capacitance on each rail per TI Table 4. See [converter notes](#converter-review) for the downstream capacitance risk. Check UVLO and all three open-drain PG outputs joined at TP1 with a 22 kΩ pull-up. Check port inrush, output droop, fault indication and disable behaviour with the 150 µF C50 reservoir on J3 and the 10 µF C52 and C54 reservoirs at X1 and X2.
- U10–U23 use [AP22653W6-7](https://www.diodes.com/datasheet/download/AP22652_AP22653_AP22652A_AP22653A.pdf) in SOT26. Check active-high enable and active-low open-drain fault. The 41.2 kΩ ±1% network gives an estimated 526–678 mA trip band from the data sheet equations. Verify behaviour over temperature with controlled loads. Check C100–C113 at the switches. The larger output capacitors on the mesh and receiver paths are at the loads. Confirm transient response and effective capacitance at the IC, especially on the longest branch. U14 only drives a sense network with C47 and C104.
- Hubs use CFG_SEL[2:0] = 110 for self-powered individual port control. U1 port 5 drives U2. SW_LINK is only a VBUS sense feed. Check suspend, startup, VBUS_DET thresholds, 24 MHz clock margin and reset timing. Verify the desired descriptors before committing to fixed straps.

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

## Copper and CAM review

- Four layers, nominal 1.6 mm. Front signal and components, In1 ground, In2 split 5 V with raw VBUS, 3.3 V and local ground regions, back control with switched 15 V and 3.3 V pours. Refill all nine zones. Project rules use 0.16 mm copper clearance, 0.12 mm minimum tracks and 0.20/0.25 mm via drills with 0.50/0.55 mm lands. Confirm the stack, finished holes, annular rings, copper thickness and plated slots. Check supply bottlenecks, stitching, return current paths and voltage drop around plane cutouts. Via drills were moved outside the solder pads. Confirm mask registration and tenting. Re-evaluate hub and regulator junction temperatures with the relocated thermal vias. U4–U6 use two paste windows on each of SW and PGND, following TI's 0.10 mm stencil example. Inspect the three fingers of VIN as a single contiguous opening and verify the small mask webs with the assembler.
- Validate 90 Ω differential USB on the actual stack. Most pair sections use 0.18 mm traces and 0.20 mm edge spacing. The candidate [JLC04161H-2116](https://jlcpcb.com/blog/pcb-layout-parasitic-capacitance) stack needs the fabricator's field-solver confirmation. Inspect the local In2 ground under the underside sections of LINK and SDR. Check both ends of every layer change. The [USB length report](usb-lengths.csv) sums planar segments on both sides of any series resistors. It excludes packages, pads, the vertical length of vias, plug-in boards and cables. The largest planar mismatch is 2.1404 mm on SDR with two vias per side. LINK D− has two extra vias. Check breakouts, residual DevKit branches and the cascaded D− layer change, including return vias, skew and plane continuity. Check high-speed links with an analyser. Review all clock, switching current and feedback loops physically. ERC uses passive pin-map symbols and cannot validate drive type, thermal performance, voltage domains, PD firmware or signal integrity.
- The [A3 cost and sourcing notes](COST.md) cover provisional supplier codes and socket row aliases. The [parts list](parts.csv) contains proposed values and families. Freeze exact part numbers, operating voltage and temperature ratings, polarity, crystal loading, HRO revision, assembly courtyards and placement rotations. The Gerber ZIP is for review only. Inspect all four copper plots, mask, paste, silkscreen, outline, plated slots and both drill files in a CAM viewer. Obtain fabricator DFM and controlled-impedance sign-off before releasing a pilot.

## Bench acceptance record

| Step | Acceptance criterion | Result |
| --- | --- | --- |
| App on known-good powered hubs | Native USB C5 works first, then each mesh radio via CH340N, then both and the receiver together. Add C5s one at a time. Verify distinct sources in the app through cold boot, lock, disconnect and an hour of use. | Untested |
| Empty baseboard | Correct polarity, no power shorts or VBUS backfeed, valid PD contract, every disabled output off. | Untested |
| Dummy loads | Stable rails at minimum and maximum loads, fault isolation, acceptable temperature rise, repeatable detach and recovery. | Untested |
| Single C5 and mesh | Correct pin alignment, contact engagement, USB orientation and enumeration. | Untested |
| Complete stack | Reliable concurrent operation on the target phone, intact USB signals, adequate RF isolation and thermal margin in the case. | Untested |

## References

- Espressif [DevKitC-1 v1.2 guide](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32c5/esp32-c5-devkitc-1/user_guide.html), [mechanical drawing](https://dl.espressif.com/dl/schematics/Dimension_esp32-c5-devkitc-1_v1.2_20250509.pdf), [schematic](https://dl.espressif.com/dl/schematics/SCH_ESP32-C5-DevkitC-1_V1.2_20250211.pdf).
- Seeed [mesh kit drawing and assembly](https://files.seeedstudio.com/Bazaar/product_pdf/102010710.pdf).
- [HRO connector revision comparison](https://datasheet.lcsc.com/datasheet/pdf/9e56b777c022540fcce7c7f67825f55e.pdf?productCode=C165948) and [JLCPCB capabilities](https://jlcpcb.com/capabilities/pcb-capabilities).
- [Microchip USB2517i](https://ww1.microchip.com/downloads/en/DeviceDoc/USB2517-USB2517i-Data-Sheet-00001598C.pdf) and [design checklist](https://ww1.microchip.com/downloads/aemDocuments/documents/UNG/ProductDocuments/DesignChecklist/USB2517-Hardware-Design-Checklist-00004211.pdf).
- [STUSB4500](https://www.st.com/resource/en/datasheet/stusb4500.pdf) — section 2.2.12, figure 9 and table 19. [USBLC6-2SC6](https://www.st.com/resource/en/datasheet/usblc6-2.pdf).
- [FDS4435BZ](https://www.onsemi.com/pdf/datasheet/fds4435bz-d.pdf) — Q1 and Q2 are opposed. Q1 is rotated relative to Q2. Confirm SOA at maximum inrush.
- [TPS56637](https://www.ti.com/lit/ds/symlink/tps56637.pdf) — sections 7 and 8, Table 4, RPA0010A land pattern and stencil.
- [XIAO nRF52840 + Wio-SX1262](https://wiki.seeedstudio.com/xiao_nrf52840%26_wio_SX1262_kit_for_meshtastic/), [MeshCore target](https://github.com/meshcore-dev/MeshCore/blob/main/variants/xiao_nrf52/platformio.ini), [Wardrive Go](https://play.google.com/store/apps/details?id=com.rocketgod.wardrive) and [WardriveESP](https://rocketgod.dev/WardriveESP/).
- Connector dimensions cross-checked against the [KiCad USB connector footprints](https://github.com/KiCad/kicad-footprints/tree/master/Connector_USB.pretty) for HRO TYPE-C-31-M-12 and the [J3 supplier drawing](https://datasheet.lcsc.com/datasheet/pdf/90521810aaec9712a9381042aa2fbfc9.pdf?productCode=C456015#page=1). Confirm the exact production variants.
