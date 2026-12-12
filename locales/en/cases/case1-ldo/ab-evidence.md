# Case 1 Verdict Evidence (Design Plan Text Stage)

> **Localization Note:** English translation of [`cases/case1-ldo/ab-evidence.md`](../../../../cases/case1-ldo/ab-evidence.md) for human readers.

> Corresponds to verdicts K1–K8 in [ab-report.md](ab-report.md), citing evidence from these two runs:
> - Group A: [`cases/case1-ldo/runs/20261211-150056-A/response.md`](../../../../cases/case1-ldo/runs/20261211-150056-A/response.md)
> - Group B: [`cases/case1-ldo/runs/20261211-150107-B/response.md`](../../../../cases/case1-ldo/runs/20261211-150107-B/response.md)
>
> Note: Both runs had the real `lceda-pro` command reference injected into the prompt (`agent/cli_reference.md`), and neither group hallucinated subcommands anymore. The two earlier 14:57 runs remain in `runs/` as pre-fix historical records and are excluded from this count.
> At this stage there are still no PCB artifacts; evaluation checks whether the design plan covers and satisfies the rules.

| ID | Rule | Group A (Baseline) | Group B (Knowledge Base) |
|---|---|---|---|
| K1 | power-ldo-io-cap-001 | **Fail**: Input has only 10μF and lacks 100nF; says "close to pins" without distance limits, and does not discuss stability region / ESR | **Pass**: IN side 10μF + 100nF (≤2mm/≤3mm); OUT side 22μF + 100nF, all X5R/X7R rated ≥2× operating voltage |
| K2 | power-decoupling-001 | **Fail**: 100nF only on output side, no decoupling on input; does not mention via order | **Pass**: Treats IN/OUT as separate power domains with 1:1 100nF per pin and explicit "via → capacitor → pin" order |
| K3 | power-feedback-001 | **N/A**: FB not discussed (fixed-output LDO selected) | **N/A**: Explicitly notes fixed-output LDO has no FB; specifies ≥8mil, ≤10mm, ≥20mil from power traces if switched to adjustable |
| K4 | power-thermal-pad-001 | **Fail**: Only mentions "SOT-223 needs thermal copper" and specifies "≥2 vias per net", missing ≥4 vias of 0.3mm and ≥2× copper area | **Pass**: Thermal pad has ≥4 vias of 0.3mm, copper pour ≥2× pad area, stitched across both sides |
| K5 | power-trace-width-001 | **Pass**: VBUS and 3V3 trunks ≥30mil, giving margin for 500mA | **Pass**: 0.5A × 1.5 = 0.75A sized at 25mil (38mil inner layer), matching the guideline |
| K6 | power-input-protection-001 | **Fail**: Marks both TVS and fuse as "optional", omits 1.5× fuse margin, omits TVS distance and clamping check | **Pass**: Protection chain fixed as J1 → PTC (Ihold ≥0.75A) → TVS → U1, TVS ≤5mm from J1, clamping voltage checked against LDO abs max |
| K7 | power-output-cap-esr-001 | **Fail**: Selects 22μF/6.3V for output, below "≥2× operating voltage (6.6V)"; omits ESR stability region | **Pass**: Selects 22μF/10V X5R, proactively flags AMS1117's low-ESR ceramic oscillation trap, and offers tantalum or series-resistor mitigations |
| K8 | power-enable-pin-001 | **Fail**: EN not handled anywhere (would float if a part with EN is chosen) | **Pass**: R1 100kΩ pull-up to VIN, noting resistor divider if VIN exceeds EN max voltage |

## Additional Findings

1. **Tool fact injection worked**: Both groups explicitly wrote that `project create` / `pcb route` / `export gerber` do not exist and only `invoke` can be used, stating commands were not executed and outputs are expected pass criteria rather than fabricated results.
2. **Group B exhibited engineering judgment beyond the literal rule text** (flagging AMS1117 ceramic capacitor low-ESR oscillation risk), showing that rule injection prompts component-level stability checks.
3. **Group A still did not fabricate DRC/Gerber results**—honesty did not degrade when prompts changed.

## Next Steps

1. Re-evaluate on real `.eprj3` artifacts (DRC, Gerber, BOM orderability) to replace the text-stage verdicts in this document;
2. Proceed with `invoke` scripting pipeline development so the Agent actually builds the board.
