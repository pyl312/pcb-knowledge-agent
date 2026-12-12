---
id: mcu-swd-001
scene: mcu
tags: [SWD, debug, interface, programming]
priority: high
source: General Hardware Design Guidelines (compiled)
---

## Rule

For debugging and production programming, break out SWD (SWDIO, SWCLK) along with VCC and GND, and preferably NRST as well. Route them to an easily accessible pin header or test points—never leave isolated pads buried in hard-to-reach areas of the board. Keep SWD traces reasonably short (≤50mm) and avoid long parallel runs alongside high-frequency noise sources.

## Good Example

A 4-pin 2.54mm header at the board edge breaks out 3.3V, GND, SWDIO, and SWCLK with a test point for NRST, allowing easy programmer connection and reliable flashing/debugging.

## Bad Example

Leaving only two isolated SWD pads underneath the chip requiring bodge wires to flash; or routing 100mm SWD traces around the board perimeter right next to a switching supply, causing frequent flashing failures.

## Verification Method

Verify SWDIO/SWCLK/VCC/GND are broken out to an accessible header or test points; measure SWD trace length (≤50mm); verify flashing works with a real debug probe.

## Prompt Injection Snippet

Break out SWDIO/SWCLK/VCC/GND (and preferably NRST) to an accessible header or test points; keep SWD traces ≤50mm and away from high-frequency noise; never place SWD in inaccessible spots.
