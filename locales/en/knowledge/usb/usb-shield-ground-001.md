---
id: usb-shield-ground-001
scene: usb
tags: [shield, grounding, chassis, EMC]
priority: medium
source: General Hardware Design Guidelines (compiled)
---

## Rule

The metal shell of a USB connector must be properly grounded: connect the shield tabs locally to the ground plane using multiple vias, or tie chassis ground to signal ground at a single point through a 1MΩ resistor in parallel with a 100nF/2kV capacitor when balancing ESD discharge and isolation. Never leave the shield floating or ground it through a single long thin trace.

> **Numeric Caveat**: Several schemes exist for connecting chassis ground to signal ground (direct tie, 1MΩ∥100nF, ferrite bead, etc.); the RC network here is one common option and not exclusive. Final selection and exact values of 1MΩ and 100nF should be tuned based on system-level EMC/ESD test results.

## Good Example

All 4 shield tabs of the USB-C receptacle drop via local ground vias to the ground plane, with chassis ground tied to signal ground at a single point via 1MΩ + 100nF, passing ESD and radiated emissions tests.

## Bad Example

Leaving the shield floating so plug-in ESD has no discharge path and EMC fails; or routing the shield to ground via a long thin trace with high high-frequency impedance.

## Verification Method

Confirm local ground vias exist at shield tab pads; verify the chassis-to-signal ground connection scheme; validate with ESD/radiated emissions testing if needed.

## Prompt Injection Snippet

Connect USB connector shield tabs locally with multiple GND vias; chassis ground may tie to signal ground at a single point via 1MΩ∥100nF (direct tie/bead are also common; select per EMC testing); never leave the shield floating or on a thin long trace.
