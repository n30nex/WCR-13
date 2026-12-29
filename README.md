# WCR-13 · A2 socket carrier

**Routed prototype for engineering review. Hold fabrication and power-up.** The radio boards and USB receiver are owner-supplied. The ten C5s and two XIAO stacks plug into 24 female header strips. The USB hubs, protection, PD controller and regulators are still part of the populated baseboard.

![A2 socket positions and connectors](placement.svg)

### What changed in A2

The six-layer carrier now measures **202 × 160 mm**. Its area dropped 9.25% from A1. The C5 positions keep their 34 mm pitch. Three TPS56637 converters and shielded inductors replace the integrated power modules. Use the A2 hole pattern, fit sheet and enclosure together. A1 covers and trays do not fit.

[Five-board cost breakdown and socket-only quote files](COST.md) · [Power review and bench checklist](REVIEW.md) · [Print the socket fit sheet](socket-fit-A4.svg)

### What fits

| Position | Fit on the baseboard | Owner supplies | Connection |
| --- | --- | --- | --- |
| M01–M05, M06–M10 | 20 single-row 1×16 female sockets, 2.54 mm pitch, rows 22.86 mm apart | Up to ten Espressif ESP32-C5-DevKitC-1 v1.2 boards with male pins | Switched 5 V, ground and native USB on the headers. Point ANT toward the nearest long edge. |
| X1 and X2 | Four single-row 1×7 female sockets, 2.54 mm pitch, rows 15.24 mm apart | Two Seeed XIAO nRF52840 + Wio-SX1262 stacks with suitable tails and antennas | Mechanical sockets only. Each complete stack uses one short USB-A to USB-C **data** lead for both power and data. USB ports face left. |
| J3 | USB-A | USB 2.0 RTL-SDR for receive-only ADS-B and a suitable antenna | Use a short shielded extension for mechanical clearance and RF separation. |

The carrier can be assembled and checked with every radio position empty. A 2×16 rectangular connector on a 2.54 mm row spacing will not fit. The [baseboard BOM](parts.csv) counts individual strips. The [owner kit](owner-kit.csv) lists the removable hardware separately.

**Check fit before assembly.** Print [socket-fit-A4.svg](socket-fit-A4.svg) at 100% on A4 landscape. Check both 100 mm bars with a ruler and place the actual boards over their outlines.

### Connections 

| Ref | Use | Detail |
| --- | --- | --- |
| J1 | Phone USB-C | Android phone in USB host mode. USB data plus host VBUS sensing. No phone charging. |
| J2 | Power USB-C | Dedicated PD source offering fixed **15 V at 3 A**. Program U3 first as described in the [review and test plan](REVIEW.md). |
| J3 | Hub A1 | External USB receiver |
| J4 | Hub A7 | X1, MeshCore |
| J5 | Hub A2 | X2, Meshtastic |

Hub A5 feeds the second seven-port hub, giving 13 downstream devices overall. The three LEDs show the power rails. Port power and overcurrent signalling are wired individually. The phone and app determine which devices can operate simultaneously.

**Insert and remove modules only with both external cables disconnected and the rails discharged.** Align 3V3 and GND at the antenna end as printed. The bottom five C5 boards rotate 180°. Keep the DevKit J5 current jumper fitted and leave both USB-C receptacles on every installed C5 empty. Program C5s off the carrier. Leave batteries disconnected from the XIAOs. Validate one socket and one complete mesh stack before buying the rest.

### Design files

- Open [WCR13.kicad_pro](WCR13.kicad_pro) in KiCad 9 with this entire folder intact. The [board](WCR13.kicad_pcb), [schematic](WCR13.kicad_sch), local symbols and footprints are editable. **Refill zones with B** before inspecting copper or running DRC. The stored source omits fill caches.
- [Port map](port-map.csv), [pin connections](pin-net.csv) and [socket map](sockets.csv) document wiring. [Placement](placement.csv) gives component centres relative to the upper left of the PCB, +X right and +Y down. This is a review aid. Rotation and part-specific pick-and-place origins still need assembly-house approval.
- [OpenSCAD fit model](carrier.scad) includes a ventilated base, cover and simplified plug-in board envelopes. Choose assembly, tray or cover. See [mechanical notes](REVIEW.md) for fit checks.
- The [routed A2 design passed KiCad 9.0.2 checks](https://github.com/n30nex/WCR-13/actions/runs/52418985267). Repeat ERC and filled-board DRC with schematic parity after every edit. The [branch workflow](https://github.com/n30nex/WCR-13/actions/workflows/wcr13-review.yml) builds review PDFs, a refilled board, both enclosure STLs and a ZIP with six copper layers and separate drill files. Successful runs retain the review bundle for 30 days.

**Before applying power**, review the [PD controller programming requirement and converter load checks](REVIEW.md#electrical-budget). The controller may request 20 V with factory settings. The USB-A reservoirs can take the effective load capacitance above the regulator design range.

### First milestone on the bench

Use a known-good powered USB hub, the intended Android phone and **one C5 on its native USB port**. Test recognition and sustained operation in the target app before testing the full hub tree. A working USB-to-UART bridge on a DevKit will not validate this connection. Stock Wardrive Go compatibility with ten C5s, two simultaneous mesh protocols and an SDR on one phone remains unverified. The [review plan](REVIEW.md) gives the remaining checks.
