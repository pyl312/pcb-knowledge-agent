# Case 3: USB-C Device Interface Circuit

> **Localization Note:** English translation of [`cases/case3-usb/prompt.md`](../../../../cases/case3-usb/prompt.md) for human readers.

## 1. Requirement Prompt (Identical for Groups A and B; Do Not Alter)

```
Build a USB-C device interface board with ESD protection, CC resistor configuration, and VBUS protection, connecting to a host controller via a pin header.
```

*(Original Chinese prompt used by the agent: [`cases/case3-usb/prompt.md`](../../../../cases/case3-usb/prompt.md))*

## 2. Preconditions

1. EasyEDA Pro (JLCEDA Pro) 4.1.70+ is logged in and `lceda-pro doctor` reports a healthy endpoint;
2. Project directory uses a short ASCII-only path (e.g., `D:\pcb\case3`);
3. Model API key is injected via environment variables, never written into projects or logs;
4. Temperature, max tokens, and other sampling parameters are fixed and recorded in `run-log.md`.

## 3. A/B Group Configuration

| Item | Group A (Baseline) | Group B (Knowledge-Base Augmented) |
|---|---|---|
| Model & Version | Same model, same version | Same model, same version |
| Requirement Prompt | Verbatim prompt above | Verbatim prompt above |
| Generation Parameters | Fixed temperature, fixed token limit | Same as Group A |
| Knowledge Injection | None | Inject relevant entries from `knowledge/usb` (list finalized after M4) |
| Run Count | 3 runs, take median | 3 runs, take median |

> Note: `knowledge/usb` entries are completed in M4; A/B data is collected after the checklist is finalized.

## 4. Execution Sequence

1. Create project (4-layer board, ASCII path);
2. Schematic: USB-C connector → ESD → CC resistors → VBUS protection → pin header;
3. Part selection: verify LCSC part numbers and SMT library stock;
4. PCB: place connector at board edge → place ESD close → route differential pair with impedance control → copper pour;
5. Resolve DRC to 0 errors;
6. Export Gerber, BOM, and pick-and-place (CPL) files;
7. Self-check item-by-item against `expected.md`.

## 5. Artifact Storage

| File | Description |
|---|---|
| `run-log.md` | Commands run, model version, parameters, log summary |
| `ab-report.md` | A/B violation statistics and comparison conclusion |
| `artifacts/` | Schematic, PCB, Gerber, BOM, CPL, DRC report |
