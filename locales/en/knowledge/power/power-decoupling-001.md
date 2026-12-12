---
id: power-decoupling-001
scene: power
tags: [decoupling capacitor, power integrity, high frequency]
priority: high
source: General Hardware Design Guidelines (compiled)
---

## Rule

Place one 100nF decoupling capacitor on every power pin with pad-to-pad distance ≤2mm; add at least one 1–10μF bulk storage capacitor per power domain. The via routing order must be "via → capacitor → pin", meaning the via goes to the capacitor pad first and then from the capacitor pad to the IC pin; placing a via between the pin and the capacitor is prohibited. Multiple power pins on the same IC must not share a single 100nF capacitor.

## Good Example

A 100nF capacitor is placed 1.5mm from U1's VDD pin; the ground via sits directly against the capacitor GND pad and the power via also lands on the capacitor pad, forming the shortest "via-capacitor-pin" loop; a 4.7μF bulk capacitor is placed on the opposite corner of the IC.

## Bad Example

Sharing one 100nF capacitor placed near the board edge for all VDD pins via long traces, or placing the capacitor on the bottom side connected back to the pin by a single thin trace, rendering high-frequency decoupling ineffective.

## Verification Method

Measure the pad-center-to-pad-center distance from each 100nF capacitor to its corresponding power pin (must be ≤2mm); inspect relative via-to-pad ordering; verify the ratio of 100nF capacitors to power pins is 1:1.

## Prompt Injection Snippet

Place one 100nF capacitor per power pin within ≤2mm, strictly following "via → capacitor → pin" order, no sharing across multiple pins; add at least one 1–10μF bulk capacitor per power domain.
