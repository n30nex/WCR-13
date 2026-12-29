# Optional A4 power-only population

Use the existing **A4 four-layer** copper with [fitted](fitted/) or [unfitted](unfitted/) BOM and placement files. This keeps J2, U3, SW1, the two 5 V stages, their indicators and the ten C5 switch networks. Do not combine these files with the smaller [P1](../../C5-Power/) PCB.

The phone input, hub and its 3.3 V stage, XIAO and SDR functions remain empty. There is no charging or data interface. All unused legends remain on the shared silkscreen. Exclude omitted components from the stencil. The A4 socket and power precautions apply. Verify startup and rail sequencing on this separate population because the common PG line has no pull-up here. U4 and U5 enable from the input divider, independently of the hub.

This option is for an existing fixed 15 V, 3 A USB PD supply. It costs substantially more than P1. See [cost comparison](../../COST.md) and [manufacturing checks](../README.md).
