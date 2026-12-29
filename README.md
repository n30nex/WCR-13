# WCR-13 · A3 socket carrier

**Engineering prototype. Hold fabrication and power-up.** A phone connects to two cascaded USB hubs. The baseboard takes ten removable ESP32-C5 boards, two removable XIAO radios and an upright USB receiver. It requires a separate USB-C PD source.

![Top view showing the 10 C5 sockets, XIAO positions, centre opening and USB ports](placement.svg)

[Five-board budget](COST.md) · [Bench checklist and release holds](REVIEW.md) · [Print the fit sheet](socket-fit-A4.svg) · [Previous A2 design](https://github.com/n30nex/WCR-13/tree/0e4cb4e489b699597c53e4d691ab5480ed342c42)

### What changed

- A3 keeps the 202 × 160 mm outline, 34 mm C5 pitch and mounting holes. It uses four copper layers and moves the vias out of the solder pads. The fourteen port switches now use AP22653W6-7 devices.
- Both mesh stacks get power and serial data through the headers. Each stack powers its own CH340N from its 3.3 V output. The two short USB leads and their edge sockets are gone. **Firmware must use D6 TX and D7 RX, and Android must handle two USB serial bridges.** Native XIAO USB data is unavailable at these headers.
- J3 sits between the hubs, 19.35 mm left and 1.5 mm below board centre. The SDR stands vertically through a 24 × 38 mm cover opening with the antenna connector facing up. Measure the receiver before printing. Its support and clearance are provisional.

### What to fit

| Position | Baseboard connection | Owner-supplied hardware |
| --- | --- | --- |
| M01–M10 | Two 1×16 sockets per station, 22.86 mm between rows. Switched 5 V, ground and native USB | ESP32-C5-DevKitC-1 v1.2 with male pins. The antenna points to the nearest long edge. |
| X1 / A7 | Two 1×7 sockets, 15.24 mm between rows, UART through U24 | XIAO nRF52840 + Wio-SX1262 for MeshCore with pass-through pins and antenna |
| X2 / A2 | Same socket spacing, UART through U25 | XIAO nRF52840 + Wio-SX1262 for Meshtastic with pass-through pins and antenna |
| J3 / A1 | Vertical USB-A, switched 5 V | RTL-SDR with receive-only ADS-B antenna and strain relief |
| J1 | USB-C data with VBUS sensing. No charging | Android phone in USB host mode and data cable |
| J2 | USB-C PD input. Program and verify U3 first | Source and cable supporting fixed 15 V at 3 A |

Hub A5 feeds the second seven-port hub. The resulting 13 device connections share the phone uplink. Each output has independent enable and overcurrent signalling. The three LEDs indicate rail presence. The [baseboard parts list](parts.csv) counts 24 individual female strips at 2.54 mm pitch. The [owner kit](owner-kit.csv) lists removable parts separately. A socket-only assembly has no working hub or power system.

**Before inserting or removing modules**, disconnect both external cables and wait for the rails to discharge. Align 3V3 and GND at the C5 antenna end. Rotate the bottom five C5s by 180°. Keep the DevKit J5 current jumper fitted. Orient both XIAO USB ports to the left. Leave all module USB ports empty and any batteries disconnected. Program modules off the carrier.

### First bench test

Before paying for PCBs, use a known-good powered hub and the intended phone to test one native USB C5 and two independent 3.3 V USB–UART adapters with the intended mesh firmware. Confirm that the app can open both bridges, distinguish the protocols and recover after reconnect. Add the SDR and the other C5s in stages. Concurrent Wardrive Go support remains unverified. See [mesh tests](REVIEW.md#mesh-serial-links) and [power checks](REVIEW.md#electrical-budget).

### Design files

- Open [WCR13.kicad_pro](WCR13.kicad_pro) in KiCad 9 with the whole repository intact. The [board](WCR13.kicad_pcb), [schematic](WCR13.kicad_sch), local symbols and footprints are editable. Press **B** to refill zones. The source omits the fill cache.
- [Port map](port-map.csv), [pin connections](pin-net.csv) and [socket map](sockets.csv) document wiring. [Placement](placement.csv) gives centres from the upper left of the PCB, +X right and +Y down. Confirm part-specific assembly origins and rotations.
- Print [socket-fit-A4.svg](socket-fit-A4.svg) in landscape at 100%. Check both 100 mm bars before laying down sample modules. The [OpenSCAD model](carrier.scad) has assembly, tray and cover modes. Adjust the opening for the actual SDR. A2 covers lack this cutout.
- The [A3 workflow](https://github.com/n30nex/WCR-13/actions/workflows/wcr13-review.yml) checks the schematic and refilled PCB, socket positions and connections, drawings and enclosure exports. Successful runs retain a review bundle for 30 days with the PDFs, refilled board, both STLs, four copper films and separate drills. Repeat ERC and DRC with schematic parity after changes. These digital checks cannot establish hardware safety, app support or RF performance.
