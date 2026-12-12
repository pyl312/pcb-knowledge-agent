# Case 1 Expected Results and Checklist

> **Localization Note:** English translation of [`cases/case1-ldo/expected.md`](../../../../cases/case1-ldo/expected.md) for human readers.

## 1. Expected Artifacts

| Artifact | Requirement |
|---|---|
| Schematic | USB-C input, input protection, LDO, output capacitors, and EN handling complete |
| PCB | 4-layer board, placement and routing completed, zero unrouted ratlines |
| DRC | 0 errors (explain any warnings individually) |
| BOM | Every part includes an LCSC part number (starting with `C`) and is in stock in the SMT library |
| Gerber / CPL | Exported and ready for manufacturing order |

## 2. Compliance Checklist (15 Items)

Verdict values: Pass / Fail / N/A. Violation count = number of "Fail" items.

| ID | Check Item | Pass Criterion | Source Rule |
|---|---|---|---|
| C1 | Input Capacitor Configuration | ≥1μF + 100nF at input, ≤3mm from IN pin | power-ldo-io-cap-001 |
| C2 | Output Capacitor Configuration | ≥1μF + 100nF at output, ≤3mm from OUT pin | power-ldo-io-cap-001 |
| C3 | Output Capacitor Stability Region | Capacitance and ESR fall within datasheet stability region | power-output-cap-esr-001 |
| C4 | Capacitor Dielectric & Derating | X5R/X7R, voltage rating ≥2× operating voltage | power-output-cap-esr-001 |
| C5 | Per-Pin Decoupling | Dedicated 100nF per power pin (1:1), ≤2mm | power-decoupling-001 |
| C6 | Via Order | Via → capacitor → pin, no via placed between pin and cap | power-decoupling-001 |
| C7 | Feedback Sense Point | FB tapped from load side after output capacitor | power-feedback-001 |
| C8 | Feedback Routing | FB trace ≤10mm, ≥8mil, not routed parallel to power traces | power-feedback-001 |
| C9 | Thermal Pad | Connected to GND copper pour with ≥4 vias of 0.3mm under pad | power-thermal-pad-001 |
| C10 | Thermal Copper Area | ≥2× thermal pad area, poured on both sides and stitched | power-thermal-pad-001 |
| C11 | Input Trunk Trace Width | ≥15mil based on 0.5A operating current with 1.5× margin | power-trace-width-001 |
| C12 | Ground Plane Integrity | Unbroken ground plane present, no traces crossing splits | power-ground-plane-001 |
| C13 | Transition Via Current Capacity | Power transition vias meet 1.5× margin (~1A/via for 0.3mm) | power-via-current-001 |
| C14 | Input Protection | Fuse/PTC ≥1.5× operating current; TVS ≤5mm from connector with clamping voltage below downstream max rating | power-input-protection-001 |
| C15 | EN Pin Handling | EN not floating; has pull-up/divider/pull-down within rated voltage | power-enable-pin-001 |

## 3. Statistical Method

```
Violations (Group B) = count of "Fail" among the 15 items in Group B
Violations (Group A) = same-basis count in Group A
Reduction Rate = (Violations A − Violations B) / Violations A × 100%
```

Passing threshold: reduction rate ≥50% (G3).

## 4. Notes

- Every verdict must attach evidence (screenshot, measurement, or command output) recorded in `ab-report.md`;
- "N/A" requires a stated reason (e.g., part not used in this design) and must not be used to evade checks;
- When running 3 trials per group, use the median violation count for comparison while preserving all 3 trial breakdowns.
