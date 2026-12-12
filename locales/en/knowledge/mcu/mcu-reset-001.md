---
id: mcu-reset-001
scene: mcu
tags: [reset, pull-up, minimum system]
priority: high
source: General Hardware Design Guidelines (compiled)
---

## Rule

The MCU reset pin (NRST) must be pulled up per datasheet: typically via a 10kΩ resistor to VDD, with an optional 100nF capacitor to ground for power-on reset delay. If a manual reset button is needed, wire the button between NRST and ground. Never leave NRST floating or short it hard to VDD, which disables reset capability.

## Good Example

NRST is pulled up to 3.3V via 10kΩ with 100nF to ground; a tactile switch connects NRST to GND, providing reliable manual reset and clean power-on reset.

## Bad Example

Leaving NRST floating, causing unreliable power-on reset and intermittent startup failures; or shorting NRST directly to VDD, preventing both manual reset and debugger-controlled reset.

## Verification Method

Confirm NRST has a 10kΩ pull-up and (optional) 100nF cap to ground; verify reset button wiring; confirm NRST measures logic high after power-up.

## Prompt Injection Snippet

Pull NRST up to VDD via 10kΩ with optional 100nF to ground for POR delay; wire reset button between NRST and GND; never leave NRST floating or shorted directly to VDD.
