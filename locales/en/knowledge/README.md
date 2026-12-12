# Knowledge Base Guide

> **Localization Note:** This is the English translation of [`knowledge/README.md`](../../../knowledge/README.md) for human readers. The Python validator (`agent/knowledge.py`) parses the original Chinese files in [`knowledge/`](../../../knowledge/) and requires Chinese section headings (`规则`, `正例`, `反例`, `检查方法`, `注入提示词片段`) there.

This directory contains structured PCB design guidelines for the Agent to retrieve by scene and inject into prompts, and also serves as the source of the "Rule Verification Checklist" in the A/B controlled experiments.

## 1. Directories and Scenes

| Directory | Scene | Target Entries | Initial Target |
|---|---|---|---|
| `power/` | Power: LDO/DC-DC peripherals, decoupling, current capacity, protection | ≥12 | 10 |
| `mcu/` | MCU Minimum System: crystal, reset, BOOT, SWD, decoupling | ≥10 | 0 |
| `usb/` | USB Interface: differential pairs, ESD, CC resistors, VBUS protection | ≥8 | 0 |

*(Note: Total entries currently implemented: 30 — `power` 14 / `mcu` 8 / `usb` 8.)*

## 2. Entry Format

Each entry is a single Markdown file; see [_template.md](_template.md):

```markdown
---
id: power-decoupling-001
scene: power
tags: [Decoupling Capacitor, Power Integrity]
priority: high
source: General Hardware Design Guidelines (compiled)
---

## Rule
## Good Example
## Bad Example
## Verification Method
## Prompt Injection Snippet
```

Field conventions:

| Field | Description |
|---|---|
| `id` | Unique identifier in `scene-topic-number` format; must not repeat |
| `scene` | Must be `power` / `mcu` / `usb`, matching its parent directory |
| `tags` | Used for rule-matching retrieval; 2–4 keywords |
| `priority` | `high` / `medium` / `low`; `high` is prioritized on tied scores |
| `source` | Guideline source; compiled rules use "General Hardware Design Guidelines (compiled)", and cited standards must specify the standard number |

Body requirements:

- **Rule**: One actionable "must / must not" statement with quantifiable thresholds (distance, trace width, count);
- **Good Example**: Observable concrete practice (placement, routing, vias);
- **Bad Example**: Common violation and its consequences;
- **Verification Method**: What to measure, which layer to inspect, what to count;
- **Prompt Injection Snippet**: Concise text that the Agent splices directly into the prompt.

## 3. Entry Index

### Power Scene (14 entries)

| id | Topic | Priority |
|---|---|---|
| [power-ldo-io-cap-001](power/power-ldo-io-cap-001.md) | LDO Input/Output Capacitor Configuration | high |
| [power-decoupling-001](power/power-decoupling-001.md) | IC Power Pin Decoupling and Via Order | high |
| [power-feedback-001](power/power-feedback-001.md) | Feedback Sense Point and Routing | high |
| [power-thermal-pad-001](power/power-thermal-pad-001.md) | Thermal Pad and Copper Pour | high |
| [power-trace-width-001](power/power-trace-width-001.md) | Trace Width and Current Capacity | high |
| [power-ground-plane-001](power/power-ground-plane-001.md) | Ground Plane Integrity and Return Path | high |
| [power-via-current-001](power/power-via-current-001.md) | Power Via Current Capacity | medium |
| [power-input-protection-001](power/power-input-protection-001.md) | Input Protection (Fuse / TVS / Reverse Polarity) | high |
| [power-output-cap-esr-001](power/power-output-cap-esr-001.md) | Output Capacitor Selection and Derating | medium |
| [power-enable-pin-001](power/power-enable-pin-001.md) | EN Pin Handling | medium |
| [power-dcdc-loop-001](power/power-dcdc-loop-001.md) | DC-DC Switching Loop Minimization | high |
| [power-reverse-polarity-001](power/power-reverse-polarity-001.md) | Input Reverse Polarity Protection | high |
| [power-inductor-rating-001](power/power-inductor-rating-001.md) | Inductor Rated Current and Saturation | high |
| [power-creepage-001](power/power-creepage-001.md) | Creepage Distance and Clearance | high |

### MCU Scene (8 entries)

| id | Topic | Priority |
|---|---|---|
| [mcu-crystal-001](mcu/mcu-crystal-001.md) | Crystal Placement and Routing | high |
| [mcu-crystal-load-001](mcu/mcu-crystal-load-001.md) | Crystal Load Capacitance Calculation | medium |
| [mcu-reset-001](mcu/mcu-reset-001.md) | Reset Circuit Pull-up and Button | high |
| [mcu-swd-001](mcu/mcu-swd-001.md) | SWD Debug Header Breakout | high |
| [mcu-decoupling-001](mcu/mcu-decoupling-001.md) | VDD Decoupling Capacitor Configuration | high |
| [mcu-boot-001](mcu/mcu-boot-001.md) | BOOT Mode Pin Configuration | high |
| [mcu-analog-power-001](mcu/mcu-analog-power-001.md) | VDDA Analog Power Filtering | medium |
| [mcu-unused-pin-001](mcu/mcu-unused-pin-001.md) | Unused Pin Handling | low |

### USB Scene (8 entries)

| id | Topic | Priority |
|---|---|---|
| [usb-diff-impedance-001](usb/usb-diff-impedance-001.md) | Differential 90Ω Impedance | high |
| [usb-diff-length-001](usb/usb-diff-length-001.md) | Intra-Pair Differential Length Matching | high |
| [usb-esd-001](usb/usb-esd-001.md) | ESD Protection Device | high |
| [usb-cc-resistor-001](usb/usb-cc-resistor-001.md) | Type-C CC Pull-down Resistors | high |
| [usb-vbus-cap-001](usb/usb-vbus-cap-001.md) | VBUS Input Capacitance | high |
| [usb-shield-ground-001](usb/usb-shield-ground-001.md) | Shield Grounding | medium |
| [usb-diff-routing-001](usb/usb-diff-routing-001.md) | Differential Pair Layer Transitions and Bends | medium |
| [usb-common-mode-001](usb/usb-common-mode-001.md) | Common-Mode Choke Usage | low |

Total: 30 entries (`power` 14 / `mcu` 8 / `usb` 8).

## 4. Retrieval and Injection Conventions (MVP)

1. Identify the scene from the requirement (`power` / `mcu` / `usb`) and retrieve only from the corresponding directory;
2. Sort by `tags` hit count and weight by `priority`, taking the top 5–8 rules to keep prompt length bounded;
3. Inject "Rule + Prompt Injection Snippet" before design; inject "Verification Method" as a self-check list after artifact generation;
4. Vector retrieval will be introduced in a later phase; no extra dependencies are added in the MVP.

## 5. Adding New Entries

1. Copy [_template.md](_template.md) and name the file `<scene>-<topic>-<number>.md`;
2. Fill in the YAML metadata, ensuring `id` is unique and `scene` matches the directory;
3. Rules must contain quantifiable thresholds, and verification methods must be actionable;
4. Update the "Entry Index" in this file;
5. Commit separately: `feat(knowledge): add <id>`.
