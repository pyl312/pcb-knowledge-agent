---
id: power-ldo-io-cap-001
scene: power
tags: [LDO, input capacitor, output capacitor, stability]
priority: high
source: General Hardware Design Guidelines (compiled)
---

## Rule

Place at least one ≥1μF ceramic capacitor (X5R/X7R) in parallel with one 100nF high-frequency decoupling capacitor on both the LDO input and output. Output capacitance must not be below the datasheet-recommended minimum, and ESR must fall within the datasheet's stability region. Keep trace length from capacitor body to its respective pin ≤3mm, and connect the ground pad directly to the ground plane via a dedicated via.

## Good Example

1μF + 100nF within 2mm of U1's IN pin, and 2.2μF + 100nF within 2mm of its OUT pin; each capacitor's ground pad has a dedicated 0.3mm via to the L2 ground plane, and the input capacitor GND shares the same copper pour as the LDO's GND pad.

## Bad Example

Placing only a single 10μF capacitor at the board input connected by a 15mm thin trace to OUT, or placing only 100nF on the output, causing severe voltage droop during load transients, loop instability, or oscillation.

## Verification Method

Measure pad-center-to-pad-center distance from each capacitor to its corresponding pin (must be ≤3mm); confirm each capacitor GND pad has a dedicated via to the ground plane; verify BOM capacitance against datasheet ranges; check output ripple and load-step recovery on an oscilloscope after power-up.

## Prompt Injection Snippet

LDO input and output each require ≥1μF ceramic + 100nF within ≤3mm of the pin with local GND vias to the ground plane; output capacitance and ESR must fall within the datasheet stability region.
