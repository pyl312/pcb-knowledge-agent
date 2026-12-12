---
id: power-trace-width-001
scene: power
tags: [trace width, current capacity, current density, temperature rise]
priority: high
source: General Hardware Design Guidelines (compiled, referencing IPC-2221 rules of thumb)
---

## Rule

Use 1oz outer-layer copper with 10°C allowable temperature rise rules of thumb for trace width: 0.5A → ≥15mil, 1A → ≥25mil, 2A → ≥50mil, 3A → ≥80mil. Size design current at 1.5× the actual maximum operating current; because inner layers dissipate heat poorly, use 1.5–2× the outer-layer trace width for inner-layer routing. Power trunks and paths from connectors to ICs must never use thin traces narrower than 10mil.

## Good Example

A 5V/2A USB input trunk sized with a 3A margin uses an 80mil (~2mm) trace at constant width from the connector pad through the input capacitor to the LDO input pin, with 45° or curved bends.

## Bad Example

Routing a 2A current path with only a 20mil trace, causing >30°C temperature rise at full load, significant voltage drop, and copper discoloration or open failure over time.

## Verification Method

Highlight power nets in the PCB and measure trace widths segment by segment against the current table; run DRC width rules to check minimum widths; confirm inner-layer power traces are widened by 1.5–2×.

## Prompt Injection Snippet

Size trace widths per 1oz/10°C rule of thumb: 0.5A→15mil, 1A→25mil, 2A→50mil, 3A→80mil; apply 1.5× current margin, and multiply width by 1.5–2× on inner layers.
