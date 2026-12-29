# WCR-13   /   Rev A4

A socket carrier for ten Espressif ESP32-C5-DevKitC-1 v1.2 boards, two XIAO nRF52840 + Wio-SX1262 stacks and one upright USB receiver. An existing Biscuit Pro can stay external. The board has no dependency on it.

**Engineering prototype. Hold production orders.** CAD checks cover connectivity and geometry. Module fit, power, USB behavior and application compatibility still need physical tests. See the [release checklist](REVIEW.md) and [cost model for five](COST.md).

| Choose | C5 connections | Additional hardware | Supply |
| --- | --- | --- | --- |
| [C5 Power P1](C5-Power/) | Ten power-only sockets | Two-layer standalone board with one resettable fuse per slot | External regulated 5 V DC, wire terminal |
| [A4 with only the PD and C5 parts](quote/pd-only/) | Ten power-only sockets | Same A4 PCB, no phone, hub, XIAOs or SDR populated | USB-C PD 15 V, 3 A |
| **A4 full** | Ten power-only sockets | Two UART bridges, upright SDR, one phone data cable | USB-C PD 15 V, 3 A |
| [A3 wired](https://github.com/n30nex/WCR-13/tree/rev-a3-wired) | Ten separate USB data connections | Original wired design, separate files and requirements | See A3 |

![A4 top view, power sockets and connectors](placement.svg)

## One board for two groups

- **Existing Pro owner** — The Pro is removable, independently powered and has no electrical connection to A4. [Biscuit’s limits](https://codehedge.github.io/Biscuit-Wiki/devices/node.html) are six active encrypted nodes or twenty unencrypted. Ten fit only the latter limit. If encryption is required, a single Pro cannot provide ten encrypted links. These are vendor limits, not a ten-board test.
- **Friends without a Pro** — The [Wardrive Go listing](https://play.google.com/store/apps/details?id=com.rocketgod.wardrive) and [WardriveESP compatibility page](https://rocketgod.dev/WardriveESP/) describe Bluetooth support. Ten concurrent C5s on a specific phone remain unverified. The phone cannot reach the C5s by USB through A4. Keep A3 for a wired requirement.
- **Firmware matters** — Biscuit Node and the direct phone interface have different firmware requirements. Buying pre-headered boards solves soldering only. Neither an empty Pro cradle nor SW1 changes software compatibility. Check a sample of each exact module with the intended software before a group purchase.

## Assembly choices

| A4 full | Factory installs | Owner supplies |
| --- | --- | --- |
| [Fitted](quote/fitted/) | 178 common parts and 24 socket strips | Pre-headered modules, antennas, receiver, power and phone cable |
| [Unfitted](quote/unfitted/) | Same 178 parts | Same kit plus 20 long and four short female strips, 348 solder joints |

For first-time builders the fitted option avoids the most hand work. Both variants leave D7 and D8 unpopulated pending CC protection review. The factory should use the selected BOM and placement list together. Read [assembly notes](quote/README.md) first. The [owner kit](owner-kit.csv) is separate.

## Connections and fit

1. Check the [printable socket template](socket-fit-A4.svg) on A4 landscape paper at 100%. Both scale bars must measure 100 mm. Long strips have 16 contacts per side at 2.54 mm pitch, spaced 22.86 mm. Short strips have seven contacts per side, spaced 15.24 mm. All are female. Antenna ends face outward. Pin rows are unkeyed.
2. J2 is the only supply input. Use a compliant source and C-to-C cable offering a **fixed 15 V at 3 A on one port**. A total wattage label alone is insufficient. SW1 controls the main load and leaves the PD front end live. Disconnect power for every insertion or removal. Never use module USB or batteries while seated.
3. J1 is the Android host data connection and does not charge the phone. The C5 power feeds are independent of J1. The phone and hub control power to both XIAOs and J3. The XIAOs need compatible hardware UART firmware and a stack with accessible male tails underneath. A stock kit with flush pads cannot plug into these sockets. J3 needs a mechanical support for the receiver and antenna.
4. For CAD review open [the schematic](WCR13.kicad_sch) and [the PCB](WCR13.kicad_pcb) in KiCad, refill zones and run the checks. The [verification workflow](.github/workflows/wcr13-review.yml) exports separate prototype drawings and drill files for A4 and P1. Do not mix their fabrication files.

[Pin map](pin-net.csv) · [Socket coordinates](sockets.csv) · [USB map](port-map.csv) · [Mechanical model](carrier.scad) · [Wired A3 snapshot](https://github.com/n30nex/WCR-13/tree/676b521140763d2f3e691fddad2ffc249a856fed)
