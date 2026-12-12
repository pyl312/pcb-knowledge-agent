---
id: power-ground-plane-001
scene: power
tags: [ground plane, return path, stackup, ground split]
priority: high
source: General Hardware Design Guidelines (compiled)
---

## Rule

On a 4-layer board, prefer the stackup "Top Signal – Solid Ground Plane – Power Plane – Bottom Signal", retaining at least one unbroken solid ground plane free of routing cuts. Do not cut long slots in the ground plane, and signals must not cross plane splits. Minimize the loop area of high-current return paths (input capacitor → IC → output capacitor → ground). If analog and digital grounds must be separated, connect them at a single point using a 0Ω resistor or ferrite bead rather than splitting the entire board's ground plane.

## Good Example

L2 is a solid GND plane; decoupling capacitor ground vias drop directly into L2, keeping LDO input/output loops compact; MCU analog ground connects to digital ground at a single point via 0Ω near the ADC.

## Bad Example

Cutting the ground plane into islands with two 20mil traces and routing FB or decoupling traces across the split, forcing return currents to detour, drastically increasing inductance, and degrading output ripple and crosstalk.

## Verification Method

Inspect the ground plane layer in the PCB for crossing traces or slots; highlight each signal net to confirm no split crossings; verify only a single-point connection element exists between separated grounds.

## Prompt Injection Snippet

Keep at least one unbroken ground plane with no long slots or split crossings; minimize high-current return loop area; connect analog/digital grounds at a single point (0Ω/ferrite bead) rather than splitting the board.
