---
id: usb-cc-resistor-001
scene: usb
tags: [Type-C, CC resistor, 5.1k, pull-down]
priority: high
source: General Hardware Design Guidelines (compiled)
---

## Rule

On a USB Type-C sink (UFP) device, CC1 and CC2 must each be pulled down to ground (Rd) through its own independent 5.1kΩ resistor—two separate resistors, never shared. Because a reversible Type-C plug connects only one CC line depending on orientation, both channels must be populated. Never leave CC floating or use only a single shared pull-down, or power negotiation will fail.

## Good Example

USB-C receptacle pins CC1 (A5) and CC2 (B5) each connect to GND via an independent 5.1kΩ resistor, allowing the device to be identified as a Sink and draw 5V in either plug orientation.

## Bad Example

Leaving CC1/CC2 floating so Type-C chargers output no power; or sharing one 5.1kΩ resistor between CC1 and CC2, causing negotiation failures with certain cables or chargers.

## Verification Method

Verify CC1 and CC2 each have an independent 5.1kΩ pull-down; test power delivery in both orientations of a Type-C cable; measure ~5.1kΩ from each CC pin to ground.

## Prompt Injection Snippet

On Type-C sink devices, pull CC1 and CC2 to GND via separate 5.1kΩ resistors (Rd); never leave floating or share one resistor; power negotiation must work in both plug orientations.
