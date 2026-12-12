---
id: power-creepage-001
scene: power
tags: [creepage, clearance, safety, isolation]
priority: high
source: General Hardware Design Guidelines (compiled)
---

## Rule

Sufficient creepage distance and clearance must be maintained between AC mains or high voltage (>60V) and the low-voltage side: typically ≥6.4mm creepage and ≥4mm clearance between primary and secondary on 220V AC mains; increase for higher pollution degrees or higher voltages. Copper pours, traces, vias, and bridging components are prohibited inside the isolation barrier; add routing slots if necessary to increase creepage distance.

> **Numeric Caveat**: The millimeter values above are general example figures, not a universal standard. Actual designs must be calculated item by item according to the applicable safety standard (such as IEC 60664-1 / GB/T 16935.1) based on working voltage, insulation class, pollution degree, material group, and altitude. For certified boards, the certification body's determination governs; do not blindly copy 6.4mm / 4mm from this rule.

## Good Example

A ≥6.4mm isolation keepout zone is left between the primary and secondary sides of a flyback transformer, with zero copper or traces inside and a routing slot cut under the transformer; optocouplers and Y-capacitors bridging the isolation boundary use packages that meet the required creepage.

## Bad Example

Only 2mm spacing with flooded copper between primary high voltage and secondary low voltage, causing surface tracking and arcing in humid conditions with electrocution and fire hazards.

## Verification Method

Measure the shortest creepage path and air clearance between primary and secondary sides to verify compliance; confirm the isolation zone has no copper, traces, or vias, and that boundary-crossing components meet safety ratings.

## Prompt Injection Snippet

Maintain ≥6.4mm creepage and ≥4mm clearance between high voltage (>60V) and low voltage (general example values; calculate per IEC 60664-1 and insulation/pollution degree; certification body rules govern). No copper/traces/vias in the isolation band; slot if needed; use safety-rated isolation-bridging components.
