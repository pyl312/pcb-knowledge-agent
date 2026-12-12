---
id: mcu-crystal-001
scene: mcu
tags: [crystal, clock, layout, length matching]
priority: high
source: General Hardware Design Guidelines (compiled)
---

## Rule

The MCU external crystal must be placed right next to the OSC_IN/OSC_OUT pins, with both crystal traces kept as short as possible (≤5mm), length-matched, symmetric, and away from high-frequency and high-current signals. Keep an unbroken ground plane beneath the crystal area with a local cutout beneath the crystal traces if desired, and never route high-speed signals underneath the crystal or on adjacent layers.

> **Numeric Caveat**: ≤5mm is a common recommendation; follow the IC datasheet (Oscillator Layout Guidelines). Industry practice varies on ground plane treatment under a crystal (full pour / local cutout / trace-only cutout); keeping a solid ground with a local cutout is a common compromise and is not claimed as the sole valid approach.

## Good Example

An 8MHz crystal sits 3mm from the STM32 OSC pins with two symmetric, length-matched traces ~4mm long; load capacitors sit right next to the crystal, surrounded by a ground via guard ring with no other signals crossing the zone.

## Bad Example

Placing the crystal near the board edge with 20mm traces to the MCU right next to USB differential pairs or a switching regulator, causing startup failure, high clock jitter, and intermittent lockups.

## Verification Method

Measure trace lengths from crystal pads to OSC pads (≤5mm) and verify length matching and symmetry; inspect the surrounding area for high-speed or high-current traces.

## Prompt Injection Snippet

Place the crystal right next to the MCU OSC pins with traces ≤5mm (defer to datasheet layout guidelines), length-matched and symmetric; keep load caps adjacent to the crystal; isolate from high-speed/high-current traces with a solid ground plane and local cutout beneath (multiple ground strategies exist).
