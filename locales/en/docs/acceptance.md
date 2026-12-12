# Acceptance Criteria

> **Localization Note:** English translation of [`docs/acceptance.md`](../../../docs/acceptance.md) for human readers.

> Compiled from Chapter 3 (G1–G5) of the project plan and contest deliverables. The "Current Status" column updates with each milestone, and measured data is filled in uniformly at M6; unfinished items are marked honestly without premature claims.

## 1. Overall Goal Acceptance

| ID | Acceptance Goal | Verification Method | Evidence Location | Current Status |
|---|---|---|---|---|
| G1 | Structured PCB design knowledge base v1 covering Power / MCU minimum system / USB interface protection | ≥30 entries; each includes Rule, Good Example, Bad Example, Verification Method, and Prompt Injection Snippet | `knowledge/power`, `knowledge/mcu`, `knowledge/usb` | Met (30/30: power 14 / mcu 8 / usb 8) |
| G2 | 3 runnable test cases | Generate schematic & PCB from a one-sentence prompt; DRC = 0; every BOM item has an LCSC part number | `cases/case1-ldo`, `cases/case2-mcu`, `cases/case3-usb` | Not started |
| G3 | Control group per case with same model, same prompt, and knowledge base disabled | Knowledge-base group reduces rule violations by ≥50% vs. control; checklist items and results are verifiable | `reports/caseX-ab.md` | Not started |
| G4 | Pass real-world tests on at least 2 LLM providers | Same codebase version + same test suite; record model name/version, access method, commands, expected vs. actual results | `docs/model-validation.md` | Not started |
| G5 | Deliver open-source materials | Public GitHub repository (Chinese README, acceptance table, setup & reproduction instructions) + demo video | Repo root + video link | In progress (repo and README ready) |

## 2. Per-Case Artifact Acceptance

Every case must satisfy all 5 items below; missing any single item fails the case:

| # | Check Item | Pass Criterion | Evidence |
|---|---|---|---|
| 1 | Complete Schematic | All components and net connections complete; no floating critical nets (power, ground, reset, clock) | Schematic project file in case directory |
| 2 | PCB Placed & Routed | No unrouted ratlines; power and ground connected | PCB project file |
| 3 | DRC Passed | DRC error count = 0 (warnings must be explained individually) | DRC report or log screenshot |
| 4 | Orderable BOM | Every component has an LCSC part number (starting with `C`) and is in stock in the LCSC SMT library | BOM file |
| 5 | Complete Manufacturing Outputs | Gerber, BOM, and pick-and-place (CPL) files exported | Exported files in case directory |

## 3. Reproduction Requirements

Reviewers following the README should be able to independently complete:

1. Install EasyEDA Pro (JLCEDA Pro) 4.1.70+ and confirm `lceda-pro doctor` reports healthy;
2. Clone the repo and configure model API key environment variables;
3. Run using the original prompt in `cases/caseX/prompt.md`;
4. Check off each criterion against `cases/caseX/expected.md`;
5. Verify commands and logs using `cases/caseX/run-log.md`.

## 4. Reporting Conventions

- Status values: Not started / In progress / Completed / Failed (with reason);
- Every "Completed" entry must have a clickable evidence path—verbal descriptions alone are not accepted;
- If schedules slip, trim M8 stretch goals first to protect G1–G5.
