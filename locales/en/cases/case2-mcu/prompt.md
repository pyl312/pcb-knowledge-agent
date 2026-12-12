# Case 2: MCU Minimum System

> **Localization Note:** English translation of [`cases/case2-mcu/prompt.md`](../../../../cases/case2-mcu/prompt.md) for human readers.

## 1. Requirement Prompt (Identical for Groups A and B; Do Not Alter)

```
Build a CH32V203C8T6 minimum system board with a 12MHz crystal, SWD debug header, reset and BOOT buttons, and USB-C power.
```

*(Original Chinese prompt used by the agent: [`cases/case2-mcu/prompt.md`](../../../../cases/case2-mcu/prompt.md))*

## 2. Preconditions

1. EasyEDA Pro (JLCEDA Pro) 4.1.70+ is logged in and `lceda-pro doctor` reports a healthy endpoint;
2. Project directory uses a short ASCII-only path (e.g., `D:\pcb\case2`);
3. Model API key is injected via environment variables, never written into projects or logs;
4. Temperature, max tokens, and other sampling parameters are fixed and recorded in `run-log.md`.

## 3. A/B Group Configuration

| Item | Group A (Baseline) | Group B (Knowledge-Base Augmented) |
|---|---|---|
| Model & Version | Same model, same version | Same model, same version |
| Requirement Prompt | Verbatim prompt above | Verbatim prompt above |
| Generation Parameters | Fixed temperature, fixed token limit | Same as Group A |
| Knowledge Injection | None | Inject relevant entries from `knowledge/mcu` (list finalized after M3) |
| Run Count | 3 runs, take median | 3 runs, take median |

> Note: `knowledge/mcu` entries are completed in M3. Before then, this case is used only for workflow verification; A/B data is collected after the checklist is finalized to avoid drawing conclusions from an incomplete knowledge base.

## 4. Execution Sequence

1. Create project (4-layer board recommended, ASCII path);
2. Schematic: USB-C power → 3.3V LDO → MCU → crystal → reset/BOOT → SWD;
3. Part selection: verify LCSC part numbers and SMT library stock for all parts;
4. PCB: import changes → center MCU → place crystal nearby → place decoupling nearby → route → copper pour;
5. Resolve DRC to 0 errors;
6. Export Gerber, BOM, and pick-and-place (CPL) files;
7. Self-check item-by-item against `expected.md`.

## 5. Artifact Storage

| File | Description |
|---|---|
| `run-log.md` | Commands run, model version, parameters, log summary |
| `ab-report.md` | A/B violation statistics and comparison conclusion |
| `artifacts/` | Schematic, PCB, Gerber, BOM, CPL, DRC report |
