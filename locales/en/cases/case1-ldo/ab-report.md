# case1-ldo A/B Comparison Report

> **Localization Note:** English translation of [`cases/case1-ldo/ab-report.md`](../../../../cases/case1-ldo/ab-report.md) for human readers.

- Model: `deepseek-chat`
- Generated: 2026-12-11 15:02
- Group A: No knowledge base injected (baseline)
- Group B: 8 knowledge base rules injected (`power-ldo-io-cap-001`, `power-decoupling-001`, `power-feedback-001`, `power-thermal-pad-001`, `power-trace-width-001`, `power-input-protection-001`, `power-output-cap-esr-001`, `power-enable-pin-001`)
- Verdict basis: Pass / Fail / N/A; Violation count = number of Fail items

> Evaluation Scope: This report is based on two runs after injecting real CLI tool capabilities (2026-12-11 15:00). The evaluated artifact is the design plan text—no PCB artifacts exist yet, so this cannot serve as final G3 acceptance evidence.

## 1. Summary

| Metric | Group A (Baseline) | Group B (Knowledge Base) |
|---|---|---|
| Pass | 1 | 7 |
| Fail | 6 | 0 |
| N/A | 1 | 1 |
| Total Check Items | 8 | 8 |

Reduction Rate = (6 − 0) / 6 × 100% ≈ 100.0%

Target ≥50%: **Met**

## 2. Item-by-Item Breakdown

| Check Item | Group A | Group B |
|---|---|---|
| K1 | Fail | Pass |
| K2 | Fail | Pass |
| K3 | N/A | N/A |
| K4 | Fail | Pass |
| K5 | Pass | Pass |
| K6 | Fail | Pass |
| K7 | Fail | Pass |
| K8 | Fail | Pass |
