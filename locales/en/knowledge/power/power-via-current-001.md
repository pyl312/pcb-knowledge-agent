---
id: power-via-current-001
scene: power
tags: [via, current capacity, current density, power path]
priority: medium
source: General Hardware Design Guidelines (compiled, referencing IPC-2221 rules of thumb)
---

## Rule

Layer transitions on power paths must use enough vias to carry the current: a 0.3mm drill (0.6mm pad) carries roughly 1A/via, and a 0.2mm drill carries roughly 0.5A/via (both estimated for 10°C temperature rise). Size for 1.5× actual maximum current: a 2A path requires at least 3 parallel 0.3mm vias. Distribute vias across the copper pour rather than clustering them at a single point, and never pass high current through a single via.

## Good Example

When a 2A 5V trunk transitions layers, 4 vias of 0.3mm drill are spaced evenly across a 3mm-wide copper pour; an additional 6 vias of 0.3mm drill sit beneath the LDO thermal pad.

## Bad Example

Transitioning a 3A output through a single 0.3mm via, causing excessive via heating and eventual barrel plating failure manifesting as intermittent power dropouts.

## Verification Method

Highlight power nets and count vias and drill sizes at layer transitions; verify 1.5× margin using 1A/via (0.3mm); confirm vias are distributed across copper pours rather than isolated at one point.

## Prompt Injection Snippet

Size power transition vias at ~1A/via (0.3mm) or ~0.5A/via (0.2mm) with 1.5× margin—at least 3 distributed 0.3mm vias for a 2A path.
