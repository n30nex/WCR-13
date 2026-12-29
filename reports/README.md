# WCR-13 visual reports

[C5-Power-P1.pdf](C5-Power-P1.pdf) · [WCR-13-A4-Full.pdf](WCR-13-A4-Full.pdf) · [Side-by-side comparison](WCR-13-comparison.jpg)

Two five-page design reviews based on [the checked KiCad revision](https://github.com/n30nex/WCR-13/tree/13e513dddd1d51447c1ed33db0ff0503085dfb38). Each includes a fitted carrier, an example populated assembly, both PCB surfaces, every copper layer and the five-board cost model.

**Prototype review.** The socket and connector positions follow the design files. Component bodies and module details are illustrative. The plots come from KiCad after zone refill, with colours added for readability. The underside is flipped for physical inspection. All copper plots look down from the component side.

| | [P1 report](C5-Power-P1.pdf) | [A4 Full report](WCR-13-A4-Full.pdf) |
| --- | --- | --- |
| Fitted carrier | [![P1 with socket strips](P1-fitted.jpg)](P1-fitted.jpg) | [![A4 full with socket strips](A4-fitted.jpg)](A4-fitted.jpg) |
| Sample assembly | [![Ten fitted DevKits](P1-loaded.jpg)](P1-loaded.jpg) | [![A4 with sample modules](A4-loaded.jpg)](A4-loaded.jpg) |
| Front PCB | [![P1 front](P1-front.png)](P1-front.png) | [![A4 front](A4-front.png)](A4-front.png) |
| Underside | [![P1 back](P1-back.png)](P1-back.png) | [![A4 back](A4-back.png)](A4-back.png) |
| Copper | [Front](P1-front-copper.png) · [Back](P1-back-copper.png) | [Front](A4-front-copper.png) · [In1](A4-inner1-copper.png) · [In2](A4-inner2-copper.png) · [Back](A4-back-copper.png) |
| Size | 170 × 122 mm | 202 × 160 mm |
| Fitted placements | 31 | 202 |
| Estimated CAD per fitted carrier | $35.19 | $113.12 |

These are [budget estimates](../COST.md) for five matching carriers using an assumed US$35 freight per batch, CA$1.43 per US dollar and 13% tax. The fitted options exclude the DevKits, mesh stacks, SDR, power supplies, accessories and enclosure. Neither board has been physically tested.

[KiCad checks](https://github.com/n30nex/WCR-13/actions/runs/52427282036) · [P1 design notes](../C5-Power/) · [A4 engineering review](../REVIEW.md)
