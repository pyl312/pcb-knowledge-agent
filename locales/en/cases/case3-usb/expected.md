# Case 3 Expected Results and Checklist

> **Localization Note:** English translation of [`cases/case3-usb/expected.md`](../../../../cases/case3-usb/expected.md) for human readers.

> This checklist is a preliminary draft based on the Case 3 acceptance targets in the project plan; the "Source Rule" column will be backfilled and finalized once `knowledge/usb` entries are completed in M4.

## 1. Expected Artifacts

| Artifact | Requirement |
|---|---|
| Schematic | USB-C connector, ESD, CC resistors, VBUS protection, and pin header interface complete |
| PCB | 4-layer board, impedance-controlled differential pair routed, zero unrouted ratlines |
| DRC | 0 errors (explain any warnings individually) |
| BOM | Every part includes an LCSC part number (starting with `C`) and is in stock in the SMT library |
| Gerber / CPL | Exported and ready for manufacturing order |

## 2. Compliance Checklist (15 Items)

Verdict values: Pass / Fail / N/A.

| ID | Check Item | Pass Criterion | Source Rule |
|---|---|---|---|
| U1 | Differential Length Matching | D+/D− length mismatch ≤5mil | Pending M4 |
| U2 | Differential Impedance | Controlled to 90Ω ±10% per 4-layer stackup | Pending M4 |
| U3 | Differential Pair Parallelism | Uniform parallel spacing end-to-end, no detours or branching | Pending M4 |
| U4 | Differential Reference Plane | Unbroken ground plane beneath pair, no split crossings | Pending M4 |
| U5 | ESD Placement | ESD device ≤5mm from connector; traces pass ESD before header | Pending M4 |
| U6 | ESD Grounding | ESD GND pin has ≥1 nearby 0.3mm via to ground plane | Pending M4 |
| U7 | CC Resistors | Independent 5.1kΩ pull-down to GND on CC1 and CC2 (device role) | Pending M4 |
| U8 | VBUS Fuse | Rated current ≥1.5× maximum operating current | Pending M4 |
| U9 | VBUS TVS | ≤5mm from connector, clamping voltage below downstream max rating | Pending M4 |
| U10 | VBUS Trace Width | ≥50mil based on 2A with 1.5× margin | Pending M4 |
| U11 | VBUS Capacitors | 10μF + 100nF placed close to connector | Pending M4 |
| U12 | Connector Mounting/Shield | Mounting tabs/shield reliably grounded with multiple vias | Pending M4 |
| U13 | Header Pinout | GND pin adjacent to signals; silkscreen labels VBUS/D+/D−/GND | Pending M4 |
| U14 | Ground Plane Integrity | Continuous board-wide ground plane; no ground splits in USB zone | Pending M4 |
| U15 | Part Availability | All parts have LCSC part numbers and are in stock in SMT library | Pending M4 |

## 3. Statistical Method

```
Violations = count of "Fail" among the 15 items
Reduction Rate = (Group A Violations − Group B Violations) / Group A Violations × 100%
```

Passing threshold: reduction rate ≥50% (G3).

## 4. Notes

- U2 impedance must state stackup parameters and calculator tool—do not merely write "impedance controlled";
- Differential pair lengths use measured/tool-reported values with screenshots saved in `ab-report.md`;
- This case does not include an MCU; if the model adds unrequested features, log as "out of scope" without counting as a rule violation, and note separately.
