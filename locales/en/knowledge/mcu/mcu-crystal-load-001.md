---
id: mcu-crystal-load-001
scene: mcu
tags: [crystal, load capacitance, clock]
priority: medium
source: General Hardware Design Guidelines (compiled)
---

## Rule

Load capacitors on both sides of a passive crystal must be calculated from the crystal's nominal load capacitance CL and board parasitic capacitance Cs (typically 2–5pF): CL ≈ (C1×C2)/(C1+C2) + Cs, so when C1=C2, C1=C2 ≈ 2×(CL−Cs). For example, with CL=12pF and Cs≈3pF, use ~18pF. Never blindly apply a fixed capacitor value or omit load capacitors.

## Good Example

For a crystal rated at CL=12pF, 18pF capacitors are placed from each terminal to ground, producing a stable clock within frequency tolerance.

## Bad Example

Putting 22pF on a crystal rated for CL=8pF, overloading the oscillator so it fails to start or stalls; or omitting load capacitors entirely, causing large frequency drift and unreliable startup.

## Verification Method

Check the crystal datasheet's CL rating and verify both capacitor values against the formula; observe startup waveform with an oscilloscope if needed (accounting for probe capacitance).

## Prompt Injection Snippet

Calculate passive crystal load caps using CL ≈ (C1·C2)/(C1+C2) + Cs, with C1=C2 ≈ 2×(CL−Cs); never hardcode a fixed value or omit load capacitors.
