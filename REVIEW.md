# WCR-13 A1 · Prototype review and bench record

Repeat ERC and DRC with schematic parity after refilling all copper zones. This is an engineering prototype. No production approval, thermal characterization, USB compliance result, firmware guarantee or measured radio performance is implied.

## Mechanical check before buying a full kit

1. Print [socket-fit-A4.svg](socket-fit-A4.svg) on A4 landscape at actual size. Both 100 mm bars must measure 100 mm. Lay down a real DevKitC-1 v1.2 and XIAO stack. Check the carrier labels against the actual boards and verify the pin-1 ends. These sockets are unkeyed. Mark the correct end before fitting.
2. M01–M10 are pairs of parallel 1×16 female strips with nominal 1.02 mm drill holes at 2.54 mm pitch. Spacing across rows is 22.86 mm. Carrier pads 1–16 correspond to DevKit J1. Pads 17–32 correspond to J3. J1.14 receives switched 5 V. J1.15, J3.1, J3.12 and J3.15 are ground. GPIO14 on J3.13 is D+ and GPIO13 on J3.14 is D−. The remaining carrier pads have no electrical connections. The same module also has its own USB branches. Leave both ports unplugged and check the residual branch stubs and provisional carrier 33 Ω series resistors with a scope.
3. With the top row facing north and the lower row facing south, allow the antenna to extend about 5.9 mm beyond the carrier. Check the 25.4 × 53.6 mm DevKit body and 6.5 mm antenna projection. Confirm the 34 mm station pitch, 8.5 mm assumed socket height, actual contacts and underside clearance over the electronics. For a variant with an external antenna, review the coax route separately.
4. X1 and X2 accept two 1×7 strips 15.24 mm apart. All 28 contacts are independent. Insert the Wio board below the XIAO if the stack has appropriate male tails. Verify tail length, plastic height and mating depth on one kit. If too short, select longer stacking headers or a pin extender. Check antenna clearance, use the left-facing USB port and avoid strain from the cable. No USB data is routed through these headers.
5. H1–H4 are 3.2 mm non-plated holes, 5 mm from both edges. Use insulating M3 hardware. The open-sided [fit model](carrier.scad) has a 219 × 190 mm footprint, 6 mm lower standoffs, 31 mm above the PCB and 43.6 mm overall height. Hole spacing is 202 × 158 mm. The cover prints upside down. Use only nonconductive material near antennas and leave sides open for leads. Check bolt grip, ventilation, overhang, print shrinkage, Wio stack height and SDR cable clearance. This shell assumes a bench installation and provides no weather seal.
6. Compare both USB-C sockets against the exact HRO production drawing. The older KiCad-style geometry has outer contacts at ±3.25/2.45 mm and the contact row 7.245 mm from the carrier edge. Newer C165948 drawings differ in land length, outer offsets and shield slots. Do not substitute parts by name alone. Seat-test a coupon first. Check the 67643 USB-A housing projection, shield drill and mounting stop with the intended panel.

## Electrical budget

| Rail | Loads at the operating allowance | Planning load |
| --- | --- | ---: |
| U4, 5V_TOP | Five C5s and J4 | 3.00 A |
| U5, 5V_BOT | Five C5s, J3 and J5 plus the small link sense load | 3.50 A plus sense |
| U6, 3V3_HUB | Two USB2517i hubs at 0.46 A each | 0.92 A |

The 13 ports at 500 mA each account for 32.5 W. Allow 3.04 W for hubs and 1 W for auxiliaries. At an assumed 85% aggregate conversion efficiency the input would be about 43.0 W or 2.87 A at 15 V. **Only about 2 W of nominal margin remains.** Include cable drop, tolerances, cold start and simultaneous load steps in the test. The per-port limit resistors are sized for about 605 mA nominal fault threshold, so the sum of the individual thresholds exceeds the input budget. A full system cannot rely on those limits for aggregate protection. Measure the real peripherals, especially C5 peaks. Sequence port enable if supported. If margin is inadequate, reduce the simultaneous loads or re-engineer the supply before release.

- **Hold before connecting a PD charger.** Program and read back U3 on a current-limited 5 V fixture. Retain mandatory 5 V PDO1 and set fixed 15 V / 3 A as PDO2. Disable PDO3, set SNK_PDO_NUMB = 2 and POWER_ONLY_ABOVE_5V = 1. Factory defaults may request 20 V, exceeding the candidate 18 V TVS standoff. Ensure 5 V and inadequate current offers leave the load off. The fixture supplies its own suitable open-drain pull-ups. TP2–TP5 are SCL, SDA, GND and reset. Verify I²C logic levels before attaching the fixture.
- J1 CC1 and CC2 each terminate in 5.1 kΩ. PHONE_VBUS feeds D1, C48 and a sense divider only. Ground is shared with J2. Verify no backfeed into J1 in all connection orders, including power loss, hard reset and cable reversal. Q1 and Q2 oppose their body diodes when off. Verify safe operating area, VGS, clamp current, inrush, fuse derating, discharge and reverse current under fault conditions. The on-state switch is bidirectional.
- Check TP6 (15V_SYS), TP8 (PD_SW) and TP7 (ground) before loading the board. Verify nominal 5.02 V on TP9/10 and TP11/12, and 3.32 V on TP13/14. The second pad of each pair is ground. Confirm stability with bias-derated capacitors, at least 30 µF effective on each 5 V output and 50 µF on 3.3 V. Check UVLO and all three open-drain PG outputs joined at TP1 with a 22 kΩ pull-up. Check port inrush, output droop, fault indication and disable behaviour with the three 150 µF USB-A reservoirs.
- Hubs use CFG_SEL[2:0] = 110 for self-powered individual port control. U1 port 5 drives U2. SW_LINK is only a VBUS sense feed. Check suspend, startup, VBUS_DET thresholds, 24 MHz clock margin and reset timing. Verify the desired descriptors before committing to fixed straps.

## Copper and CAM review

- Six layers, nominal 1.6 mm. Front signals, In1 ground, In2 split 5 V and raw VBUS island, In3 3.3 V and switched 15 V, In4 ground, back signals. Refill all seven zones. The project uses 0.16 mm copper clearance, 0.12 mm minimum track and 0.20/0.25 mm via drills with 0.50/0.55 mm lands. Confirm the selected fab stack, finished holes, annular rings, copper thickness and plated slots. The converter and QFN thermal lands contain vias. **Specify resin fill and copper capping for via-in-pad** and verify the stencil windows. Do not leave these vias open under paste.
- Validate 90 Ω differential USB on the actual stack. Most pair sections use 0.18 mm traces and 0.20 mm edge spacing. Check breakouts, residual DevKit branches and the cascaded D− layer change, including return vias, skew and plane continuity. Check high-speed links with an analyser. Review all clock, switching current and feedback loops physically. ERC uses passive pin-map symbols and cannot validate drive type, thermal performance, voltage domains, PD firmware or signal integrity.
- The [parts list](parts.csv) contains proposed values and families. Freeze exact part numbers, operating voltage and temperature ratings, polarity, crystal loading, HRO revision, assembly courtyards and placement rotations. The Gerber ZIP is for review only. Inspect all six copper plots, mask, paste, silkscreen, outline, plated slots and both drill files in a CAM viewer. Obtain fabricator DFM and controlled-impedance sign-off before releasing a pilot.

## Bench acceptance record

| Step | Acceptance criterion | Result |
| --- | --- | --- |
| App on known-good powered hubs | Native USB C5 works first, then each mesh radio, then both and the receiver together. Add C5s one at a time. Verify distinct sources in the app through cold boot, lock, disconnect and an hour of use. | Untested |
| Empty baseboard | Correct polarity, no power shorts or VBUS backfeed, valid PD contract, every disabled output off. | Untested |
| Dummy loads | Stable rails at minimum and maximum loads, fault isolation, acceptable temperature rise, repeatable detach and recovery. | Untested |
| Single C5 and mesh | Correct pin alignment, contact engagement, USB orientation and enumeration. | Untested |
| Complete stack | Reliable concurrent operation on the target phone, intact USB signals, adequate RF isolation and thermal margin in the case. | Untested |

## References

- Espressif [DevKitC-1 v1.2 guide](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32c5/esp32-c5-devkitc-1/user_guide.html), [mechanical drawing](https://dl.espressif.com/dl/schematics/Dimension_esp32-c5-devkitc-1_v1.2_20250509.pdf), [schematic](https://dl.espressif.com/dl/schematics/SCH_ESP32-C5-DevkitC-1_V1.2_20250211.pdf).
- Seeed [mesh kit drawing and assembly](https://files.seeedstudio.com/Bazaar/product_pdf/102010710.pdf).
- [HRO connector revision comparison](https://datasheet.lcsc.com/datasheet/pdf/9e56b777c022540fcce7c7f67825f55e.pdf?productCode=C165948), [JLCPCB capabilities](https://jlcpcb.com/capabilities/pcb-capabilities) and [filled via-in-pad](https://jlcpcb.com/news/free-via-in-pad-6-20-layer-pcbs-pofv).
- [Microchip USB2517i](https://ww1.microchip.com/downloads/en/DeviceDoc/USB2517-USB2517i-Data-Sheet-00001598C.pdf) and [design checklist](https://ww1.microchip.com/downloads/aemDocuments/documents/UNG/ProductDocuments/DesignChecklist/USB2517-Hardware-Design-Checklist-00004211.pdf).
- [STUSB4500](https://www.st.com/resource/en/datasheet/stusb4500.pdf) — section 2.2.12, figure 9 and table 19. [USBLC6-2SC6](https://www.st.com/resource/en/datasheet/usblc6-2.pdf).
- [FDS4435BZ](https://www.onsemi.com/pdf/datasheet/fds4435bz-d.pdf) — Q1 and Q2 are opposed. Q1 is rotated relative to Q2. Confirm SOA at maximum inrush.
- [TPSM63606](https://www.ti.com/lit/ds/symlink/tpsm63606.pdf) — sections 7 and 8, RDL0020A. [TPS2553](https://www.ti.com/lit/ds/symlink/tps2553.pdf) — DBV pinout, limit table.
- [XIAO nRF52840 + Wio-SX1262](https://wiki.seeedstudio.com/xiao_nrf52840%26_wio_SX1262_kit_for_meshtastic/), [MeshCore target](https://github.com/meshcore-dev/MeshCore/blob/main/variants/xiao_nrf52/platformio.ini), [Wardrive Go](https://play.google.com/store/apps/details?id=com.rocketgod.wardrive) and [WardriveESP](https://rocketgod.dev/WardriveESP/).
- Connector dimensions cross-checked against the [KiCad USB connector footprints](https://github.com/KiCad/kicad-footprints/tree/master/Connector_USB.pretty) for HRO TYPE-C-31-M-12 and Molex 67643. Confirm the exact production variants.
