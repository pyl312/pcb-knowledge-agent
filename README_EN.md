# PCB-K Agent — Knowledge-Base-Augmented PCB Design Agent

> Language: [中文](README.md) | **English**
>
> **Localization Note:** `README_EN.md` and [`locales/en/`](locales/en/) provide a parallel English translation for human readers. The Python agent runtime (`agent/`) continues to parse and inject the original Chinese files in [`knowledge/`](knowledge/), [`docs/`](docs/), and [`cases/`](cases/) without modification.

Contest Topic: `#嘉立创EDA AI生态热身赛`

> Event: "AI-Driven Hardware Development — Tool Ecosystem Warm-Up Contest"
> Track: AI Agent Track / Standalone Agent
> The contest topic above is the official submission tag and is preserved verbatim in the Chinese README.

> Current Status: **M2 In Progress**. Knowledge base v1, Case 1 A/B comparison, and the real board-building pipeline based on `lceda-pro invoke` (create project → place parts → wire nets → sync to PCB → board outline → 4-layer copper → auto-place & auto-route → DRC 0 violations) have been verified with raw response logs saved. Physical stackup parameters (board thickness/dielectric/impedance), Gerber/BOM export, and manual review are not yet completed; see [locales/en/docs/limitations.md](locales/en/docs/limitations.md).

## 1. Project Overview

General-purpose LLMs combined with the `lceda-pro` CLI can already complete the full workflow from schematic to Gerber, but unguided models routinely make "rookie mistakes": placing decoupling capacitors far from IC pins, omitting ground shielding around crystals, leaving USB differential pairs length-mismatched, using insufficient power trace widths, or selecting parts without LCSC/JLCPCB part numbers.

The core idea of this project is: **convert PCB design guidelines into retrievable, injectable, and verifiable knowledge for AI**. Design constraints are injected before each design, a verification checklist is injected after artifact generation, and A/B controlled experiments (same model, same prompt) quantify the reduction in rule violations brought by the knowledge base.

## 2. Goals and Acceptance Criteria

| ID | Goal | Verification Method |
|---|---|---|
| G1 | Build structured PCB design knowledge base v1 (Power / MCU minimum system / USB interface protection) | ≥ 30 entries; each includes Rule, Good Example, Bad Example, and Verification Method |
| G2 | Complete 3 runnable test cases (LDO power supply, MCU minimum system, USB interface) | Generate schematic & PCB from a single-sentence requirement; DRC = 0 errors; every BOM item has an LCSC part number |
| G3 | Set up a control group ("same model, same requirement, knowledge base disabled") for each case | Knowledge-base group reduces rule violations by ≥ 50% compared to control; checklist items are verifiable |
| G4 | Pass real-world testing on at least 2 LLM providers | Same codebase version + same test suite; record model name/version, access method, commands run, expected vs. actual results |
| G5 | Deliver open-source materials | Public GitHub repository (Chinese README, goal acceptance table, setup & reproduction instructions) + demo video |

### Scope Boundaries (Current Phase)

- No high-speed board SI/PI or thermal simulation;
- No automated closed-loop SPICE simulation (simulation is manual demo only);
- No model training or fine-tuning — Retrieval-Augmented Generation (RAG) only;
- AI-generated netlists retain a manual review step; fully autonomous error-free output is not claimed.

## 3. Repository Structure

```
pcb-knowledge-agent/
├── README.md                 # Original Chinese README
├── README_EN.md              # English README (human-readable localization)
├── LICENSE
├── agent/                    # Agent core program, prompt templates, CLI wrapper
│   └── recipes/              # invoke board-building scripts (JS, executed in editor command space)
├── knowledge/                # Original Chinese knowledge base entries (Markdown + YAML front matter)
│   ├── _template.md          # Rule entry template
│   ├── power/
│   ├── mcu/
│   └── usb/
├── cases/                    # 3 test cases (prompts, BOM, expected results, reports, run logs)
│   ├── case1-ldo/
│   ├── case2-mcu/
│   └── case3-usb/
├── reports/                  # A/B comparison reports
├── docs/                     # Acceptance table, model validation logs, limitations
├── locales/en/               # Parallel English translation (docs, knowledge, cases)
└── scripts/                  # One-click runner scripts
```

By convention, each case directory contains: `prompt.md` (input prompt), `expected.md` (expected results and checklist), `bom.json` (parts and nets for `invoke` board building), `ab-report.md` (A/B comparison), `runs/` (LLM run logs), and `invoke-runs/` (real client board-building logs).

## 4. Environment Requirements

| Category | Requirement |
|---|---|
| Software | EasyEDA Pro (JLCEDA Pro) 4.1.70+ desktop client (includes `lceda-pro` CLI) |
| Runtime | Python 3.10+ (Agent scripts) |
| Accounts | JLCEDA / EasyEDA account, GitHub account |
| APIs | DeepSeek, MiniMax (and optionally Anthropic Claude) API keys |

API keys must always be injected via environment variables and **never written into the repository or project files**:

```powershell
$env:DEEPSEEK_API_KEY = "<your-key>"
$env:MINIMAX_API_KEY  = "<your-key>"
```

## 5. Quick Start

> Depends only on the Python standard library; no `pip install` needed. If `lceda-pro` is not in `PATH`, specify its path via the `LCEDA_PRO_EXE` environment variable.

1. Launch and log in to EasyEDA Pro (JLCEDA Pro), then verify the endpoint is healthy:

```powershell
python -m agent doctor
```

2. Validate the knowledge base structure:

```powershell
python -m agent selfcheck
```

3. Retrieve rules to inject for a case and generate a design prompt:

```powershell
python -m agent retrieve --case cases/case1-ldo
python -m agent prompt --case cases/case1-ldo --out cases/case1-ldo/runs/prompt.md
```

4. Run an A/B comparison (requires `DEEPSEEK_API_KEY`):

```powershell
python -m agent run --case cases/case1-ldo --knowledge off --model deepseek
python -m agent run --case cases/case1-ldo --knowledge on  --model deepseek
python -m agent audit --case cases/case1-ldo --model deepseek --a <A>.json --b <B>.json --b-rules <rule-ids...>
```

5. Have the Agent build the board in the real client (requires an active logged-in client):

```powershell
python -m agent build --case cases/case1-ldo --dry-run   # Inspect plan without touching client
python -m agent build --case cases/case1-ldo             # Execute in a new headless session
```

`build` executes sequentially: `ensure_project → ensure_schematic → place_parts → wire_nets → verify_netlist → sync_pcb → board_outline → stackup → layout_route → drc`. Each step is a real call from `agent/recipes/*.js` in the editor command space, and results are written to `cases/<case>/invoke-runs/<timestamp>/`:

- `plan.md`: steps, BOM list, netlist;
- `results.json`: raw `invoke` responses per step;
- `run-log.md`: fact verification and uncovered items.

`agent/recipes/` also includes `probe.js` (read-only inspection of the current session's project and documents) and `open_project.js` (reopen by project UUID) for troubleshooting.

Inputs are described by `cases/<case>/bom.json` (designators, LCSC part numbers, coordinates, nets and pins, board outline rectangle, copper layer count). Latest real test ([run-log](cases/case1-ldo/invoke-runs/20261211-165815/run-log.md)): 7 parts placed successfully, 24 pin-net checks with 0 mismatches, copper layers 2→4 (Inner1/Inner2 enabled and routable), auto-placement 7/7, auto-routing 5/5 nets routed, **DRC `passed=true` with 0 violations**. Physical stackup parameters and Gerber/BOM/pick-and-place exports are not yet completed; see [locales/en/docs/limitations.md](locales/en/docs/limitations.md).

## 6. Knowledge Base Format

Each rule is a single file using "Markdown + YAML front matter"; see the template at [locales/en/knowledge/_template.md](locales/en/knowledge/_template.md) (and the original Chinese README at [locales/en/knowledge/README.md](locales/en/knowledge/README.md)).

Field conventions: `id`, `scene` (`power` / `mcu` / `usb`), `tags`, `priority`, `source`. The body has four fixed sections — Rule, Good Example, Bad Example, Verification Method — plus a Prompt Injection Snippet.

Retrieval strategy (MVP): rule-based matching by `scene` + `tags`, injecting the top 5–8 most relevant rules at once; vector retrieval may be introduced in later phases.

## 7. Test Cases

| Case | Requirement Summary | Verification Focus |
|---|---|---|
| case1-ldo | 4-layer LDO power board with USB-C 5V input and 3.3V/500mA output; all BOM parts in stock at LCSC SMT library | Decoupling placement, input/output caps, feedback trace, thermal pad, trace width matching, DRC = 0 |
| case2-mcu | CH32V203C8T6 minimum system board with 12MHz crystal, SWD, reset & BOOT buttons, USB-C power | Crystal ground guard, reset circuit, power decoupling, SWD header, unused pins, DRC = 0 |
| case3-usb | USB-C device interface board with ESD protection, CC resistors, VBUS protection, header to host MCU | Differential pair length matching, close ESD placement, CC resistors, VBUS protection, grounding, DRC = 0 |

## 8. Model Compatibility

Planned integrations include DeepSeek, MiniMax (baseline verification), and Anthropic Claude (extended verification). Validation records and compatibility notes are written to `docs/` (and mirrored in [`locales/en/docs/`](locales/en/docs/)) after multi-model testing; failures are recorded honestly without fabricated results.

## 9. License

This project is licensed under the [MIT License](LICENSE).
