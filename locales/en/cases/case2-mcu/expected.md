# Case 2 Expected Results and Checklist

> **Localization Note:** English translation of [`cases/case2-mcu/expected.md`](../../../../cases/case2-mcu/expected.md) for human readers.

> This checklist is a preliminary draft based on the Case 2 acceptance targets in the project plan; the "Source Rule" column will be backfilled and finalized once `knowledge/mcu` entries are completed in M3. No A/B conclusions should be drawn from it before finalization.

## 1. Expected Artifacts

| Artifact | Requirement |
|---|---|
| Schematic | USB-C power, 3.3V LDO, all MCU power pins, crystal, reset, BOOT, and SWD complete |
| PCB | Placement and routing completed, zero unrouted ratlines |
| DRC | 0 errors (explain any warnings individually) |
| BOM | Every part includes an LCSC part number (starting with `C`) and is in stock in the SMT library |
| Gerber / CPL | Exported and ready for manufacturing order |

## 2. Compliance Checklist (15 Items)

Verdict values: Pass / Fail / N/A.

| ID | Check Item | Pass Criterion | Source Rule |
|---|---|---|---|
| M1 | Crystal Placement | 12MHz crystal ≤10mm from corresponding MCU pins | Pending M3 |
| M2 | Crystal Ground Guard | Ground copper ring around crystal and load caps with nearby GND vias | Pending M3 |
| M3 | Keepout Beneath Crystal | No traces or other-net copper pours directly beneath crystal | Pending M3 |
| M4 | Load Capacitors | Selected per crystal datasheet, grounded nearby, traces <5mm | Pending M3 |
| M5 | Reset Circuit | Reset pin has 100nF decoupling and pull-up, button to GND, short traces | Pending M3 |
| M6 | BOOT Configuration | BOOT0 has pull-down resistor (boot from Flash by default) | Pending M3 |
| M7 | Per-Pin Decoupling | One 100nF per VDD pin, ≤2mm | Pending M3 |
| M8 | VDDA Filtering | VDDA isolated via ferrite bead/inductor with 100nF + 1μF | Pending M3 |
| M9 | SWD Interface | All 4 signals (SWDIO, SWCLK, 3.3V, GND) broken out to pin header | Pending M3 |
| M10 | Unused Pins | Unused IOs not floating (configured in firmware or pulled to GND/rail) | Pending M3 |
| M11 | USB-C CC Resistors | Independent 5.1kΩ pull-down on both CC1 and CC2 (UFP sink role) | Pending M3 |
| M12 | VBUS Protection | Input fuse ≥1.5× operating current + TVS ≤5mm | Pending M3 |
| M13 | 3.3V Trunk Width | ≥25mil based on 1A with 1.5× margin | Pending M3 |
| M14 | Ground Plane Integrity | Unbroken ground plane; crystal and decoupling areas do not cross splits | Pending M3 |
| M15 | Part Availability | All parts have LCSC part numbers and are in stock in SMT library | Pending M3 |

## 3. Statistical Method

```
Violations = count of "Fail" among the 15 items
Reduction Rate = (Group A Violations − Group B Violations) / Group A Violations × 100%
```

Passing threshold: reduction rate ≥50% (G3).

## 4. Notes

- Every M1–M15 verdict requires evidence (screenshot or measurement) written into `ab-report.md`;
- Crystal frequency and MCU part number must follow the prompt verbatim without component substitution;
- If any check item is genuinely inapplicable due to design choices, the reason must be documented.
