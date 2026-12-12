# Compatibility Limitations and Known Boundaries

> **Localization Note:** English translation of [`docs/limitations.md`](../../../docs/limitations.md) for human readers.

> Honest record of failing items and project capability boundaries. This document is continuously updated during real-world testing without hiding failures.

## 1. Explicitly Out of Scope (Current Phase)

| Item | Description |
|---|---|
| High-speed SI/PI simulation | No impedance sweeps, eye diagrams, or power-noise simulation |
| Thermal simulation | No junction-temperature simulation; thermal pads and copper pours are checked by heuristic rules only |
| Closed-loop SPICE simulation | Not yet supported by CLI; simulation is manual demo only and not part of the automated loop |
| Model training / fine-tuning | Retrieval-Augmented Generation (RAG) only; model weights are unmodified |
| Fully autonomous delivery | AI-generated netlists retain a manual review step; zero-defect full automation is not claimed |

## 2. Model Compatibility Limitations

> To be filled in per provider after multi-model testing. Any failure must specify the exact step and error message.

| Provider | Verdict | Limitation Notes | Test Date |
|---|---|---|---|
| DeepSeek | Pending |  |  |
| MiniMax | Pending |  |  |
| Claude | Pending |  |  |

## 3. Other Known Limitations

1. **CLI session stability**: Long `lceda-pro` sessions may disconnect; step-by-step command scripts must be preserved and remain re-entrant;
2. **Project paths**: Only short ASCII-only paths are supported; Chinese paths or deeply nested directories cause command failures;
3. **Knowledge base coverage**: v1 covers only 3 scenes (Power, MCU minimum system, USB interface); other domains (RF, motor drivers, high-speed buses) have no injected rules and performance is not guaranteed;
4. **Knowledge base has not undergone third-party engineering review**: All 30 rules list `source: General Hardware Design Guidelines (compiled)`—20 drafted by AI and 10 compiled earlier—and none have been reviewed item-by-item by a third-party hardware engineer. Do not claim them as "reviewed/certified" until human review is completed;
5. **Component availability**: LCSC SMT inventory fluctuates over time and region; BOM orderability reflects stock lookup on the test date;
6. **Control-group comparability**: LLM outputs are stochastic; repeated runs of the same prompt differ. Medians across 3 runs are used, though variance may remain;
7. **Models hallucinate CLI subcommands**: In testing without a command reference, DeepSeek emitted nonexistent commands such as `lceda-pro project create` and `pcb route`. The real CLI only provides `open / session / invoke / doc / format validate / doctor`, etc. Mitigated by injecting `--help` verbatim into prompts and requiring all operations to go through `invoke`. **Implemented (2026-12-11)**: command snapshot is in [`agent/cli_reference.md`](../../../agent/cli_reference.md); after re-running, neither group fabricated subcommands. Re-capture after client upgrades;
8. **Design text ≠ board artifact**: Current A/B comparisons first evaluate whether the "design plan covers guidelines", which is not equivalent to PCB artifact acceptance; final G3 metrics must be re-evaluated on real `.eprj3` projects.

## 4. `invoke` Board-Building Pipeline (Tested 2026-12-11)

`python -m agent build --case cases/case1-ldo` ran end-to-end on the real client: create project → create schematic → place 7 parts → stub-wire 24 pins → read back and verify netlist → import changes to PCB → create board outline → auto-place 7/7 → auto-route 5/5 → DRC `passed=true` (0 violations). The following limitations come directly from raw test responses and must not be omitted:

1. **Online mode only**: `lceda-pro mode query` returned `ONLINE` on the test machine, and online mode cannot be switched; projects are created in the account cloud with no local `.eprj3` directory generated, so the repository stores raw `invoke` responses and `invoke-runs/<timestamp>/` logs rather than directly openable project files;
2. **Project names must be unique**: `dmt_Project.createProject` returns an empty UUID with no error when a project with the same name exists (silent failure). `build` appends a timestamp to the friendly name to avoid collisions, though cleaning up duplicate cloud projects remains manual;
3. **New sessions need warmup**: Calling `createProject` immediately after `open` returns repeated empty UUIDs; the script resolves this with a 2s warmup plus up to 4 retries;
4. **Wiring is net-name connectivity only**: `sch_SourcePrimitiveWire.add` draws only 40mil stubs, relying on matching net names for electrical connectivity; parts are not arranged by signal flow and full point-to-point schematic wires are not drawn—netlist verification only proves pins belong to expected nets;
5. **Layout/routing hangs without a board outline**: Calling `pcb_Document.autoLayout()` / `autoRouting()` without a board outline hung for 120–600s without returning; after drawing a closed rectangle on the board-outline layer (11) with `pcb_PrimitivePolyline.create`, auto-placement finished in 2.5s and auto-routing in 17s (7 parts, 5/5 nets). `layout_route` now checks for a board outline before running;
6. **4-layer copper enabled, physical stackup parameters cannot be written**: `pcb_Layer.setTheNumberOfCopperLayers(4)` enables Top/Bottom/Inner1(15)/Inner2(16) and inner layers accept traces (auto-routing uses `layers:[1,2,15,16]`), but `savePhysicalStackingConfiguration` is `@alpha` and returns `false`, and `getStackup()` continues to report 2 copper layers—board thickness, dielectric, and impedance cannot be configured via API. Note that the layer list always returns all 32 layers and must be filtered by `layerStatus===1` to find active copper layers;
7. **Initial auto-route leaves opens; clear and re-route required**: First `autoRouting` returns success while DRC still reports Connection Errors (observed 2 disconnected VIN pads); **re-routing without clearing fails** (`successNetsCount=0` because the router treats the board as routed), so `pcb_Document.clearRouting()` must be called before re-routing. `layout_route` includes a "route → DRC check → clear & re-route" loop. Also, `layers` on 4-layer boards must include inner layers—`[1,2]` alone fails to complete;
8. **Exports blocked by system dialog**: `sys_FileSystem.saveFile` opens an OS save dialog that headless sessions cannot interact with, so Gerber/BOM/pick-and-place files are not exported (`pcb_ManufactureData.getGerberFile` returns a file object, but saving to disk hits the same block);
9. **Library existence ≠ in stock**: `lib_Device.getByLcscIds` confirms only that an LCSC part number and footprint exist in the library, without returning stock or price; "in stock at LCSC SMT library" must be verified manually on the LCSC website;
10. **Sessions accumulate**: Each `build` opens a new headless session (`origin=cli`) by default; clean up with `lceda-pro session close --session <id>` or reuse `--session` when needed. Sessions stuck in routing must be discarded rather than reused.
