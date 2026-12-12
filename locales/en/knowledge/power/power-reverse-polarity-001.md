---
id: power-reverse-polarity-001
scene: power
tags: [reverse polarity, protection, input, MOSFET]
priority: high
source: General Hardware Design Guidelines (compiled)
---

## Rule

Inputs powered from external connectors must include reverse-polarity protection: for low-power/low-current (<1A), a series Schottky diode may be used; when voltage drop is critical or current is higher, use a P-channel MOSFET wired as an ideal diode. The reverse-polarity device must sit after the input connector and before the main bulk filter capacitor, with voltage and current ratings >1.5× the maximum input values.

## Good Example

USB-C 5V input passes through an SS34 Schottky diode before reaching the 10μF input capacitor; or an AO3401 P-MOSFET has its source at the input, drain to the downstream rail, and gate pulled to ground via a resistor so the MOSFET stays off under reverse polarity.

## Bad Example

Connecting the input directly to bulk capacitors and the regulator so reverse polarity immediately destroys the LDO/capacitors; or using a protection diode rated below the actual load current, causing thermal failure during sustained operation.

## Verification Method

Confirm a reverse-polarity protection device exists between the input connector and main bulk capacitor; verify its voltage/current ratings are ≥1.5× maximum input values; verify zero voltage reaches the downstream circuit under simulated reverse input.

## Prompt Injection Snippet

Add reverse-polarity protection on externally powered inputs: Schottky diode for low current, P-MOSFET ideal diode for high current or low drop; place after the connector and before the main bulk capacitor, rated ≥1.5× max input.
