---
id: power-enable-pin-001
scene: power
tags: [enable pin, EN, pull-up, pull-down, resistor divider]
priority: medium
source: General Hardware Design Guidelines (compiled)
---

## Rule

Enable pins such as EN/CE must not be left floating. For always-on operation, pull up to VIN through a 100kΩ resistor; if VIN exceeds the absolute maximum voltage rating of the EN pin, a resistor divider must be used to step EN down within its rated range. When controlled by an MCU GPIO, add a 100kΩ pull-down to keep the regulator disabled by default during reset/power-up. For soft-start delay, connect an RC delay network (e.g., 100kΩ + 100nF ≈ 10ms time constant) to EN.

## Good Example

For an LDO with 12V input and 6V EN absolute max rating: use a 100kΩ/47kΩ divider to pull EN to ~3.8V, and add 100nF from EN to ground for a ~7ms soft start.

## Bad Example

Leaving EN floating so noise toggles the output randomly; or pulling 12V directly to a 6V-rated EN pin via 100kΩ, damaging the enable pin on power-up.

## Verification Method

Search for the EN net in the schematic and verify a pull-up, pull-down, or divider is present; calculate the actual EN voltage against its absolute maximum rating; confirm a default-off pull-down exists in GPIO-controlled designs.

## Prompt Injection Snippet

Never leave EN floating: for always-on, pull up to VIN via 100kΩ (use a resistor divider if VIN exceeds EN max voltage); for GPIO control, add a 100kΩ pull-down; for soft-start, use a 100kΩ + 100nF RC delay.
