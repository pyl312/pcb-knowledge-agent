---
id: power-feedback-001
scene: power
tags: [LDO, feedback network, sense point, routing]
priority: high
source: General Hardware Design Guidelines (compiled)
---

## Rule

The feedback (FB/ADJ) sense point must be taken from the load side after the output capacitor, never from the inductor or switch-node side. The FB trace must be ≥8mil wide and ≤10mm long, with the resistor divider placed directly adjacent to the FB pin. Keep the FB trace ≥20mil away from the SW node, inductor, and high-current power traces, never route it parallel to power traces, and never cross a reference plane split.

## Good Example

Divider resistors R1/R2 are placed right next to U1's FB pin, the sense tap is routed from the load-side pad of output capacitor C_out, and the FB trace runs as a dedicated 10mil trace entirely over an unbroken ground plane.

## Bad Example

Tapping the sense trace directly from the inductor output terminal and running the FB trace 20mm parallel to the SW node, causing inaccurate output voltage and ripple coupling into FB that induces oscillation/jitter.

## Verification Method

Confirm in the schematic that the FB sense net connects after the output capacitor; measure FB trace length and minimum clearance to the SW net in the PCB; verify a continuous, unsplit reference plane beneath the FB trace.

## Prompt Injection Snippet

Tap FB sense after the output capacitor (load side), route ≥8mil wide and ≤10mm long, keep ≥20mil from SW/inductor, do not cross plane splits, and place divider resistors right next to the FB pin.
