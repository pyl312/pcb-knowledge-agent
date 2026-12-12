---
id: mcu-unused-pin-001
scene: mcu
tags: [unused pins, GPIO, noise immunity]
priority: low
source: General Hardware Design Guidelines (compiled)
---

## Rule

Unused MCU GPIOs must not remain floating indefinitely: configure them in firmware as output low or input with pull-up/pull-down enabled. In power-sensitive or EMC-critical designs, tie unused pins to ground or to a defined logic level via resistors. Never leave large numbers of unused pins unconnected and configured as floating inputs, which invites noise pickup and increases power consumption.

## Good Example

Unused GPIOs are initialized in firmware as push-pull output low, and unused pins with long exposed traces are pulled down to GND via 10kΩ resistors, meeting both standby current and EMC targets.

## Bad Example

Leaving dozens of unused pins as floating inputs whose logic levels toggle randomly, elevating standby current and increasing susceptibility to ESD/EMI glitches.

## Verification Method

Verify firmware initialization settings for unused GPIOs; confirm any unused pins with long traces have a defined external level; measure standby current and EMI behavior.

## Prompt Injection Snippet

Configure unused GPIOs as output low or input with pull-up/down, and terminate long unused pin traces to a defined level via resistors; do not leave unused pins floating.
