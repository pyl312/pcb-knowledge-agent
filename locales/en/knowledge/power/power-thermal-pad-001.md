---
id: power-thermal-pad-001
scene: power
tags: [thermal, thermal pad, via array, copper pour]
priority: high
source: General Hardware Design Guidelines (compiled)
---

## Rule

Packages with an exposed thermal pad (SOT-223, ESOP-8, DFN/QFN, TO-252) must solder the thermal pad to a GND copper pour. Place ≥4 thermal vias of 0.3mm drill (≤0.3mm to prevent solder wicking) inside the pad area, make the copper pour ≥2× the thermal pad area, pour copper on both top and bottom layers, and stitch them together with the via array. Never leave the thermal pad floating or connect it with only a thin trace.

## Good Example

U1 is an ESOP-8 LDO with a 3.5×2mm bottom thermal pad; 6 vias of 0.3mm drill are placed under the pad, 8×6mm GND copper pours are placed on both top and bottom layers, and the via array bonds both pours together.

## Bad Example

Connecting a DFN thermal pad to ground via only a single 10mil trace with no vias underneath; at full load the junction temperature quickly exceeds limits and triggers repeated thermal shutdown.

## Verification Method

Verify the thermal pad net is GND; count thermal vias under the pad (≥4) and check drill size (≤0.3mm); measure copper pour area (≥2× pad area); confirm a corresponding copper pour exists on the bottom layer.

## Prompt Injection Snippet

Exposed thermal pads must connect to GND copper with ≥4 vias (0.3mm) under the pad, copper area ≥2× pad area, poured on both sides and stitched together—never leave floating.
