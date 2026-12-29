# Visual report sources

[View both reports](../reports/). The design baseline is [13e513d](https://github.com/n30nex/WCR-13/tree/13e513dddd1d51447c1ed33db0ff0503085dfb38).

## Figures

Use a disposable checkout of this branch. The plotting script refills and saves both KiCad boards in place. It runs DRC with schematic parity and ERC before composing the plots. The [render build](https://github.com/n30nex/WCR-13/actions/runs/52431063476) used Debian trixie, KiCad 9, Blender 4.3, Poppler, Python 3 and Pillow. Run from the repository root in a clean environment.

```sh
mkdir -p /tmp/report /tmp/render
python3 report-tools/planes.py
blender -b -noaudio --python-exit-code 1 --python report-tools/blender.py
python3 report-tools/figures.py
```

Each 1:1 KiCad PDF film is rasterized at 20 pixels/mm and cropped to the edge coordinates. PCB artwork uses those films, colourized solder mask and pads, and drilled openings. Copper figures look through the board from above. The underside is mirrored for physical inspection. These are illustrations. Use the KiCad project for measurements and production review.

The Blender script positions simplified package models using the socket and placement data and carrier dimensions. The representative DevKits, stacks, receiver and antenna show a possible fit. Actual module appearance, antenna layout, height and connector tolerances can differ. The reference run used a 13-sample Cycles fallback when denoising was unavailable.

## Reports

The [review workflow](../.github/workflows/visual-reports.yml) checks the stored images before typesetting. For a local build, install Python 3, ReportLab, Pillow, Lato, DejaVu and Poppler. In a disposable Linux environment run the following from the project root.

```sh
mkdir -p /tmp/report /tmp/render
(cd reports && sha256sum -c SHA256SUMS)
cp reports/*.png reports/*.jpg /tmp/report/
python3 report-tools/report.py
```

The two PDFs are in `/tmp/report`. Contact sheets for visual review are in `/tmp/render`. No hardware tests are implied.
