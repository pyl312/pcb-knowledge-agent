---
id: power-output-cap-esr-001
scene: power
tags: [output capacitor, selection, ESR, derating, inrush]
priority: medium
source: General Hardware Design Guidelines (compiled)
---

## Rule

Select output capacitors according to the datasheet's stable operating region: prefer X5R/X7R ceramic capacitors and prohibit Y5V; rate ceramic capacitors at ≥2× the actual operating voltage to offset DC-bias capacitance loss. When using tantalum capacitors, derate voltage to below 50% of the rated value. When total output capacitance is large (≥22μF), verify that power-on inrush current stays within the ratings of the input fuse and connector, adding soft-start if necessary.

## Good Example

For a 3.3V output, select 10μF/16V X7R + 100nF, retaining >60% capacitance under 3.3V DC bias; total output capacitance is 11μF with 0.5A inrush lasting <1ms, so the 0.75A input PTC does not trip.

## Bad Example

Using a 10μF/6.3V Y5V capacitor on a 5V output so effective capacitance drops to 20% under DC bias, causing loop instability; or using a 22μF tantalum capacitor on 5V (insufficient derating), causing short-circuit breakdown from power-on inrush.

## Verification Method

Verify capacitor dielectric type (X5R/X7R) and voltage rating in the BOM; estimate effective capacitance from the datasheet capacitance-vs-DC-bias curve; calculate total output capacitance and inrush current against input protection ratings.

## Prompt Injection Snippet

Select output capacitors within the datasheet stability region, preferring X5R/X7R rated ≥2× operating voltage; derate tantalum by 50%; verify inrush current and soft-start when total capacitance ≥22μF.
