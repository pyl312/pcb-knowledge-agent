---
id: power-dcdc-loop-001
scene: power
tags: [DC-DC, switching power supply, layout, loop]
priority: high
source: General Hardware Design Guidelines (compiled)
---

## Rule

In a buck DC-DC converter, the high-di/dt switching loop area (input capacitor → high-side switch → low-side switch/freewheeling diode → ground back to input capacitor) must be minimized: keep loop traces short and wide, place the input capacitor directly adjacent to the IC power pins, and keep the loop area within 5mm×5mm. Keep the switch node (SW) copper area only as large as necessary; do not flood large copper pours on SW or route sensitive signal traces above it.

> **Numeric Caveat**: 5mm×5mm is a typical rule of thumb for low-power buck converters and varies significantly with power level, switching frequency, and topology. Always defer to the layout recommendations in the IC datasheet; follow the datasheet whenever it specifies tighter requirements.

## Good Example

Input capacitor C1 positive pad is <1mm from U1 VIN pin and negative pad is <1mm from the IC GND pad; the SW node connects directly to the inductor via a small, short, wide copper polygon, closing the entire power loop within a fingernail-sized area.

## Bad Example

Placing the input capacitor at the board edge connected via long traces, and pouring a large SW copper plane with feedback or analog traces routed over it, causing severe radiated EMI and excessive ripple.

## Verification Method

Trace the loop "input capacitor → IC → inductor → ground → input capacitor" on the PCB and measure whether its maximum bounding side length is ≤5mm; confirm SW node copper is not oversized and has no sensitive traces above it.

## Prompt Injection Snippet

Minimize DC-DC switching loop area (approx. ≤5mm×5mm rule of thumb; follow IC datasheet layout guidelines), place input capacitor right next to VIN/GND; keep SW node short and compact without large pours, and never route feedback or analog signals above SW.
