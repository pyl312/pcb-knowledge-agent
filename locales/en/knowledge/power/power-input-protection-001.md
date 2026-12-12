---
id: power-input-protection-001
scene: power
tags: [input protection, fuse, TVS, reverse polarity, USB power]
priority: high
source: General Hardware Design Guidelines (compiled)
---

## Rule

The external power input protection order must be: Connector → Fuse or resettable PTC → TVS → downstream circuitry. Fuse rated current must be ≥1.5× maximum operating current and rated voltage ≥ maximum input voltage. The TVS reverse standoff voltage must be slightly above maximum operating voltage, clamping voltage ≤ downstream IC absolute maximum voltage rating, placed ≤5mm from the connector with ground vias directly adjacent. When reverse-polarity protection is needed, add a Schottky diode or ideal diode after the TVS and verify its voltage drop and thermal dissipation.

## Good Example

USB-C input: 0.75A resettable PTC + 5.6V bidirectional TVS (SOD-323, 3mm from connector), TVS ground pad tied to the ground plane via two 0.3mm vias, followed by the LDO input capacitor.

## Bad Example

Placing the TVS on the LDO output side 30mm from the connector so ESD surges traverse the whole trace before clamping, destroying the LDO input pin; or using a 0.1A fuse on a 0.5A load, causing nuisance tripping.

## Verification Method

Verify protection component order between connector and downstream stage; measure TVS-to-connector distance (≤5mm); check fuse current rating multiple relative to max load current; verify TVS clamping voltage is below downstream absolute max rating.

## Prompt Injection Snippet

Input protection order: Connector → fuse/PTC (≥1.5× operating current) → TVS (clamping voltage below downstream max rating, ≤5mm from connector, adjacent ground vias) → downstream stage; add series Schottky if reverse-polarity protection is required.
