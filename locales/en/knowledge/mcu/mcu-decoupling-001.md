---
id: mcu-decoupling-001
scene: mcu
tags: [decoupling capacitor, VDD, power integrity]
priority: high
source: General Hardware Design Guidelines (compiled)
---

## Rule

Place one 100nF decoupling capacitor close to each MCU VDD/VCC power pin with pad-to-pad distance ≤2mm, plus one 1–10μF bulk storage capacitor at the IC power entry. Multiple VDD pins must not share a single 100nF capacitor, and the capacitor ground pad must have an adjacent via for a short return path to the ground plane.

## Good Example

Each of an STM32's 4 VDD pins has its own 100nF (0603) capacitor placed within 1.5mm of its pin with an adjacent ground via to the ground plane, plus a 4.7μF bulk capacitor beside the chip.

## Bad Example

All VDD pins sharing a single 100nF capacitor at the board edge via long power traces, with no local ground vias on the capacitor, creating a long high-frequency return path, high supply ripple, and spurious resets.

## Verification Method

Verify a 1:1 ratio of 100nF capacitors per VDD pin and measure distance ≤2mm for each; check ground via placement at each capacitor; confirm a 1–10μF bulk capacitor is present.

## Prompt Injection Snippet

Place one 100nF decoupling cap per MCU VDD pin (≤2mm, 1:1) with local ground return vias, plus a 1–10μF bulk cap at the IC power entry; do not share decoupling caps across pins.
