---
id: usb-diff-routing-001
scene: usb
tags: [USB, differential, via, layer transition, right angle]
priority: medium
source: General Hardware Design Guidelines (compiled)
---

## Rule

Keep the USB differential pair on the same layer with minimal layer transitions. When changing layers, D+ and D− vias must be placed in symmetric pairs with adjacent return ground vias. Avoid 90° corners by using 45° bends or arcs, and keep both traces uniformly spaced and parallel throughout—never split them widely around obstacles mid-route.

## Good Example

D+/D− run parallel and uniformly spaced on the top layer; at a required layer transition, the two signal vias sit symmetrically side by side with adjacent GND vias, and all bends are 45°, preserving impedance continuity and eye quality.

## Bad Example

Transitioning D+ to another layer while D− stays on top, or placing vias far apart, severing the return path; using multiple 90° bends and splitting the pair around components, causing severe impedance discontinuities and reflections.

## Verification Method

Verify the differential pair stays on one layer or uses paired symmetric transition vias with adjacent GND return vias; confirm 45°/arc bends and uniform parallel spacing end to end.

## Prompt Injection Snippet

Keep USB differential pairs on one layer with minimal transitions; place transition vias symmetrically in pairs with adjacent GND return vias; use 45°/arc bends and uniform parallel spacing without splitting mid-route.
