# A4 assembly packages

**For engineering quotes. Hold fabrication and placement approval.** The [P1 two-layer carrier](../C5-Power/) has its own independent files. Everything below uses the 202 × 160 mm four-layer A4 layout. Never combine A3, A4 and P1 drill, paste or assembly files.

| Populate | Matching parts and positions | Count per board | Socket work left |
| --- | --- | ---: | --- |
| Full, fitted | [BOM](fitted/BOM.csv) · [CPL](fitted/CPL.csv) | 202 | None on the carrier |
| Full, unfitted | [BOM](unfitted/BOM.csv) · [CPL](unfitted/CPL.csv) | 178 | 20 × 1×16 and 4 × 1×7 |
| PD and C5 only, fitted | [BOM](pd-only/fitted/BOM.csv) · [CPL](pd-only/fitted/CPL.csv) | 125 | None on the carrier |
| PD and C5 only, unfitted | [BOM](pd-only/unfitted/BOM.csv) · [CPL](pd-only/unfitted/CPL.csv) | 105 | 20 × 1×16 |

## Assembly and review

- Select exactly one pair of CSVs. The board-level [parts inventory](../parts.csv) includes unpopulated footprints. Do not submit it as a placement BOM. [Batch quantities](batch-5.csv) cover five full boards, excluding assembly attrition. [Planning](planning.csv) includes PD-only counts per carrier and editable unit allowances. Those are budget assumptions, not vendor offers.
- Only source carrier components. All modules and any Pro are owner-supplied. D7 and D8 are empty in every variant. For each reduced assembly, confirm the stencil excludes all absent SMD sites. The generic CAD paste layers include optional positions. Order through-hole installation explicitly. Confirm J1/J2 shell tabs, J3 posts and SW1 are included where specified.
- The [strip map](strip-map.csv) expands the module footprints into 24 physical pieces. J101–J120 are ten pairs of C2905421. J121–J124 are the four C2932672 strips. Check pitch, contact engagement, barrel plating, solder tails, coplanarity and first-piece fit with genuine modules. Keep assembly fixtures off nearby surface-mount parts. The upper and lower socket banks point in opposite directions.
- CPL is top side, millimetres from the lower left with Y increasing upward. The drawings, [orientation guide](orientation.csv) and [placement inventory](../placement.csv) use upper left and Y down. U1 is rotated 90°, U3 uses its normal pin-1 corner, Q1 is opposite Q2, D2 opposite D1, and U24/U25 have pin 1 toward the lower right. J1 faces left, J2 faces right and J3 opens upward. Do a pin-by-pin match against the supplier preview. Angles do not guarantee supplier library zero. Check D5 and D6 cathodes, LED cathodes, C50 positive on pad 1, SW1 common and F9 marking. Check Y1 pads 1 and 3 are active.
- Confirm the listed MPN, package, datasheet revision, incoming stock, lead time and assembly method for each code. Do not substitute switch variants, current-set values, USB parts, PD controller firmware, coils, fuses or capacitor dielectric/voltage without review. Check D6's SOD-123FL lands and available clamp margin. Confirm the 150 µF C50 is Panasonic EEEFT1A151AR and evaluate ripple and ESR. Confirm solder-mask and paste openings after CAM.
- [A4 acceptance checklist](../REVIEW.md) covers power, thermal, connector fit, signal integrity, return paths and coexistence. An online quote is not manufacturing or engineering sign-off.
