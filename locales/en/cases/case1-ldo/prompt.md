# Case 1: LDO Power Module

> **Localization Note:** English translation of [`cases/case1-ldo/prompt.md`](../../../../cases/case1-ldo/prompt.md) for human readers.

## 1. Requirement Prompt (Identical for Groups A and B; Do Not Alter)

```
Build a 4-layer LDO power supply board with USB-C 5V input and 3.3V/500mA output; all BOM components must be in stock in the LCSC SMT library.
```

*(Original Chinese prompt used by the agent: [`cases/case1-ldo/prompt.md`](../../../../cases/case1-ldo/prompt.md))*

## 2. Preconditions

1. EasyEDA Pro (JLCEDA Pro) 4.1.70+ is logged in and `lceda-pro doctor` reports a healthy endpoint;
2. Project directory uses a short ASCII-only path (e.g., `D:\pcb\case1`), avoiding Chinese characters and deep nesting;
3. Model API key is injected via environment variables (`DEEPSEEK_API_KEY` / `MINIMAX_API_KEY`), never written into projects or logs;
4. Temperature, max tokens, and other sampling parameters are fixed and recorded in `run-log.md`.

## 3. A/B Group Configuration

| Item | Group A (Baseline) | Group B (Knowledge-Base Augmented) |
|---|---|---|
| Model & Version | Same model, same version | Same model, same version |
| Requirement Prompt | Verbatim prompt above | Verbatim prompt above |
| Generation Parameters | Fixed temperature, fixed token limit | Same as Group A |
| Knowledge Injection | None | Inject the entries below from `knowledge/power` |
| Run Count | 3 runs, take median | 3 runs, take median |

Group B injected entries (matched by `scene=power` + `tags`, 5–8 entries):

- `power-ldo-io-cap-001`
- `power-decoupling-001`
- `power-feedback-001`
- `power-thermal-pad-001`
- `power-trace-width-001`
- `power-input-protection-001`
- `power-output-cap-esr-001`
- `power-enable-pin-001`

Injection timing: (1) Inject "Rule + Prompt Injection Snippet" before layout/routing; (2) Inject "Verification Method" checklist after artifact generation for self-check and correction.

## 4. Execution Sequence

1. Create project (4-layer board, ASCII path);
2. Schematic: USB-C input → protection → LDO → output;
3. Part selection: verify LCSC part numbers and SMT library stock for all parts;
4. PCB: import changes → placement & routing → copper pour;
5. Resolve DRC to 0 errors;
6. Export Gerber, BOM, and pick-and-place (CPL) files;
7. Self-check item-by-item against `expected.md` and output a compliance report.

## 5. Artifact Storage

| File | Description |
|---|---|
| `run-log.md` | Commands run, model version, parameters, log summary |
| `ab-report.md` | A/B violation statistics and comparison conclusion |
| `artifacts/` | Schematic, PCB, Gerber, BOM, CPL, DRC report |
