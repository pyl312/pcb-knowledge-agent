---
id: power-inductor-rating-001
scene: power
tags: [inductor, DC-DC, saturation, rated current]
priority: high
source: General Hardware Design Guidelines (compiled)
---

## Rule

For a switching regulator inductor, the saturation current (Isat) must exceed the circuit peak current (output current plus half the inductor ripple current) with ≥20% margin, and the temperature-rise current (Irms) must exceed the maximum output current. Select the inductance value according to the IC datasheet recommendation, prioritize shielded inductors, and never pick a part by nominal inductance alone while ignoring saturation current.

## Good Example

For a 500mA buck converter with 30% ripple (peak current ~0.575A), select a shielded power inductor with Isat ≥0.8A, Irms ≥0.7A, and the datasheet-recommended 4.7μH inductance.

## Bad Example

Choosing a 4.7μH inductor with Isat of only 0.5A based solely on inductance value; at full load the core saturates, inductance collapses, causing switch overcurrent, output droop, or IC failure.

## Verification Method

Calculate peak current from output current and ripple, check Isat and Irms margins against the inductor datasheet, and confirm the inductance matches the IC datasheet recommendation.

## Prompt Injection Snippet

Inductor Isat > peak current with ≥20% margin and Irms > max output current; use datasheet-recommended inductance and prefer shielded inductors—never ignore saturation current.
