---
id: usb-diff-impedance-001
scene: usb
tags: [USB, differential, impedance, 90 ohm]
priority: high
source: General Hardware Design Guidelines (compiled)
---

## Rule

Route USB 2.0 D+/D− as a 90Ω differential pair with trace width and spacing calculated from the board stackup impedance, referenced to a single solid ground plane. Avoid crossing reference plane splits; if a split cannot be avoided, place return ground vias immediately adjacent to the crossing. Never pick trace widths by guesswork without calculating impedance.

## Good Example

Trace width and spacing for 90Ω differential impedance are calculated from a 1.6mm 4-layer stackup, and D+/D− run with uniform width and spacing entirely over an unbroken GND plane, meeting measured impedance targets.

## Bad Example

Routing D+/D− with arbitrary standard signal trace widths and crossing a ground plane split, causing impedance discontinuities, signal reflections, degraded eye diagrams, and high-speed USB dropouts.

## Verification Method

Use a stackup impedance calculator to verify trace width/spacing yields 90Ω differential impedance; inspect the reference plane beneath the differential pair to ensure it is solid and unbroken.

## Prompt Injection Snippet

Route USB D+/D− for 90Ω differential impedance with width/spacing calculated from stackup; keep an unbroken ground reference plane underneath, avoid plane splits, and never guess trace widths.
