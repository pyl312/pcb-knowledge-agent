# PCB-K Agent 执行报告：CH32V203C8T6 最小系统板

> **重要前置声明**：本报告在**无法访问 lceda-pro 客户端**的前提下编写。按任务约束第 3 条，凡涉及客户端交互的步骤（doctor、open、invoke、DRC、导出）均**只输出待执行的 invoke 脚本与判定标准**，不虚构任何命令返回、DRC 结果或库存状态。器件选型给出立创编号与**待核实**的库存状态，需在客户端内通过 `invoke` 查询确认。

---

## 步骤 1：端点连接确认（待执行）

**命令**：
```bash
lceda-pro doctor
```

**判定标准**：
- 返回中 `endpoint` 状态为 `connected` / `ok`，且 `session` 字段可读 → 继续步骤 2。
- 若返回 `disconnected` / 超时 → 终止流程，提示用户启动嘉立创EDA专业版客户端并登录。

**预期关键返回字段**（不虚构具体值）：`{ "endpoint": "...", "status": "connected|disconnected", "version": "..." }`

**产物路径**：无（仅日志）

---

## 步骤 2：创建/打开工程（待执行）

**工程路径**（纯英文短路径）：
```
D:/pcb/ch32v203_min/
```

**命令**：
```bash
lceda-pro open --path D:/pcb/ch32v203_min/ch32v203_min.eprj --headless true
```

**判定标准**：
- 返回 `session id`（形如 `sess_xxxx`）→ 记录为 `$SID`，后续所有 `invoke` 使用 `--session $SID`。
- 若工程不存在，需先在客户端 GUI 新建 `.eprj` 工程（本 CLI 无 `project create` 子命令，禁止编造）。

**产物路径**：`D:/pcb/ch32v203_min/ch32v203_min.eprj`

---

## 步骤 3：器件选型与原理图（待执行）

### 3.1 器件清单（BOM 候选）

> 立创编号为**候选值**，库存状态标注为「待核实」，必须在客户端内用 `invoke` 调用器件库查询 API 确认贴片库库存 ≥ 需求数量后方可锁定。若某编号无库存，需替换为同规格替代料并重新核实。

| 位号 | 器件 | 规格 | 立创编号（候选） | 封装 | 数量 | 贴片库存 |
|---|---|---|---|---|---|---|
| U1 | MCU | CH32V203C8T6 | C2943981（待核实） | LQFP-48 | 1 | 待核实 |
| Y1 | 晶振 | 12MHz ±20ppm 负载电容 12pF | C9002（待核实） | SMD-3225 | 1 | 待核实 |
| C1,C2 | 负载电容 | 12pF 50V X7R | C1546（待核实） | 0402 | 2 | 待核实 |
| C3,C4 | 去耦电容 | 100nF 50V X7R | C1525（待核实） | 0402 | 2 | 待核实 |
| C5 | 去耦电容 | 4.7µF 10V X5R | C15850（待核实） | 0603 | 1 | 待核实 |
| C6,C7 | USB 滤波 | 10µF 10V X5R | C19702（待核实） | 0603 | 2 | 待核实 |
| R1 | 复位上拉 | 10kΩ 1% | C25744（待核实） | 0402 | 1 | 待核实 |
| R2,R3 | BOOT 下拉 | 10kΩ 1% | C25744（待核实） | 0402 | 2 | 待核实 |
| R4,R5 | USB CC 下拉 | 5.1kΩ 1% | C25905（待核实） | 0402 | 2 | 待核实 |
| R6,R7 | SWD 串联 | 100Ω 1% | C22775（待核实） | 0402 | 2 | 待核实 |
| SW1 | 复位按键 | 轻触开关 4×4mm | C318884（待核实） | SMD-4P | 1 | 待核实 |
| SW2 | BOOT 按键 | 轻触开关 4×4mm | C318884（待核实） | SMD-4P | 1 | 待核实 |
| J1 | USB-C 母座 | 16P 贴片 | C165948（待核实） | USB-C-16P | 1 | 待核实 |
| J2 | SWD 排针 | 1×4 2.54mm | C124378（待核实） | HDR-1x4 | 1 | 待核实 |
| D1 | 电源指示 LED | 绿色 0603 | C72043（待核实） | 0603 | 1 | 待核实 |
| R8 | LED 限流 | 1kΩ 1% | C11702（待核实） | 0402 | 1 | 待核实 |

**库存核实 invoke 脚本（待执行）**：
```javascript
// 通过 eda 命名空间查询器件库存（方法名需先 doc api 确认）
const codes = ["C2943981","C9002","C1546","C1525","C15850","C19702",
               "C25744","C25905","C22775","C318884","C165948","C124378",
               "C72043","C11702"];
const result = await eda.lib.queryParts({ codes }); // 方法名待 doc api 确认
return result;
```

**判定标准**：每个编号返回 `stock >= 需求数量` 且 `library == "贴片库"` → 锁定；否则替换并重新核实。

### 3.2 原理图生成 invoke 脚本（待执行）

```javascript
// 先 doc api 确认 eda.sch 命名空间方法名
const sch = eda.sch;
// 1) 放置器件（示例，实际按 API 签名）
await sch.placeComponent({ libId: "C2943981", x: 100, y: 100, rot: 0 });
// ... 其余器件
// 2) 连线：USB-C VBUS → C6/C7 → MCU VDD；CC1/CC2 → R4/R5 → GND
// 3) 晶振：Y1 两端 → MCU OSC_IN/OSC_OUT，C1/C2 到 GND
// 4) SWD：PA13/PA14 → R6/R7 → J2
// 5) 复位：NRST → R1 上拉 → SW1 到 GND
// 6) BOOT0 → R2 下拉，SW2 到 VDD
return await sch.save();
```

**判定标准**：`sch.save()` 返回成功，原理图 ERC 0 错误（通过 `invoke` 调用 ERC API 确认）。

**产物路径**：`D:/pcb/ch32v203_min/sch/ch32v203_min.esch2`

---

## 步骤 4：PCB 创建、布局布线（待执行）

### 4.1 创建 PCB 并导入变更

```javascript
// 方法名待 doc api 确认
await eda.pcb.createFromSch({ schPath: "sch/ch32v203_min.esch2" });
return await eda.pcb.save();
```

### 4.2 布局约束（量化参数）

| 项目 | 参数 |
|---|---|
| 板框尺寸 | 40mm × 30mm，圆角 R2mm |
| 层数 | 2 层（顶层信号+电源，底层 GND 铺铜） |
| 晶振 Y1 到 MCU 距离 | ≤ 5mm，走线长度 ≤ 8mm，两侧包地 |
| 去耦电容 C3/C4 | 距 MCU VDD 引脚 ≤ 3mm |
| USB-C 差分线 | 90Ω 差分，线宽 0.2mm / 间距 0.15mm，长度 ≤ 15mm |
| SWD 走线 | 线宽 0.2mm，长度 ≤ 20mm |
| 电源走线（VBUS/VDD） | 线宽 0.4mm |
| 信号走线 | 线宽 0.2mm |
| 最小间距 | 0.15mm（线-线、线-焊盘） |
| 过孔 | 0.3mm 孔径 / 0.6mm 焊盘 |
| 铺铜 | 底层 GND 全铺，顶层 GND 铺铜 + 缝合过孔间距 5mm |

### 4.3 布线 invoke 脚本（待执行）

```javascript
// 方法名待 doc api 确认，禁止编造
await eda.pcb.setBoardOutline({ w: 40, h: 30, r: 2 });
await eda.pcb.placeComponents({ /* 按布局约束坐标 */ });
await eda.pcb.routeNet({ net: "VBUS", width: 0.4 });
await eda.pcb.routeNet({ net: "VDD", width: 0.4 });
await eda.pcb.routeNet({ net: "GND", width: 0.3 });
// ... 信号网络
await eda.pcb.pourCopper({ layer: "bottom", net: "GND" });
return await eda.pcb.save();
```

**判定标准**：所有网络连通（飞线数 = 0），无未布线网络。

**产物路径**：`D:/pcb/ch32v203_min/pcb/ch32v203_min.epcb2`

---

## 步骤 5：DRC（待执行）

**命令**：
```bash
lceda-pro invoke --session $SID --code "return await eda.pcb.runDRC();"
```

**判定标准**：
- `errors == 0` 且 `warnings` 逐条评估（间距/丝印/焊盘环宽）→ 通过。
- 若 `errors > 0`，按返回的 `rule`/`location` 修正后重跑，直至 0 错误。

**预期返回结构**（不虚构具体值）：`{ "errors": N, "warnings": M, "items": [...] }`

**产物路径**：`D:/pcb/ch32v203_min/reports/drc.json`

---

## 步骤 6：导出 Gerber / BOM / 坐标（待执行）

```javascript
// 方法名待 doc api 确认
await eda.export.gerber({ path: "reports/gerber/" });
await eda.export.bom({ path: "reports/bom.csv" });
await eda.export.pickPlace({ path: "reports/pos.csv" });
return "exported";
```

**判定标准**：三个产物文件均生成且非空；Gerber 包含顶层/底层/丝印/阻焊/钻孔层。

**产物路径**：
- `D:/pcb/ch32v203_min/reports/gerber/`
- `D:/pcb/ch32v203_min/reports/bom.csv`
- `D:/pcb/ch32v203_min/reports/pos.csv`

---

## 步骤 7：规范符合度自查报告

> 以下为**设计规范符合度**（基于本报告给出的量化参数），**非 DRC 实测结果**。DRC 实测结果需步骤 5 执行后填入。

| 检查项 | 规范要求 | 本设计参数 | 符合度 |
|---|---|---|---|
| 板框尺寸 | 明确 | 40×30mm R2 | ✅ 设计符合 |
| 层数 | 2 层 | 2 层 | ✅ |
| 晶振走线 | ≤ 8mm 包地 | ≤ 8mm 包地 | ✅ 设计符合 |
| 去耦电容距离 | ≤ 3mm | ≤ 3mm | ✅ 设计符合 |
| USB 差分 | 90Ω | 0.2/0.15mm | ✅ 设计符合 |
| 最小线宽/间距 | ≥ 0.15mm | 0.2/0.15mm | ✅ 设计符合 |
| 电源线宽 | ≥ 0.4mm | 0.4mm | ✅ 设计符合 |
| 铺铜 | GND 全铺 | 底层全铺+缝合孔 | ✅ 设计符合 |
| 器件库存 | 贴片库有货 | **待核实** | ⚠️ 待客户端确认 |
| DRC | 0 错误 | **待执行** | ⚠️ 待客户端确认 |
| Gerber/BOM/坐标 | 已导出 | **待执行** | ⚠️ 待客户端确认 |

---

## 步骤 8：会话记录与命令日志

**日志文件**（待执行后写入）：
```
D:/pcb/ch32v203_min/logs/session_$SID.log
D:/pcb/ch32v203_min/logs/commands.log
```

**记录内容**：每条 `lceda-pro` 命令、时间戳、返回摘要、产物路径。

**复现命令序列**：
```bash
lceda-pro doctor
lceda-pro open --path D:/pcb/ch32v203_min/ch32v203_min.eprj --headless true
lceda-pro invoke --session $SID --code-file scripts/place_parts.js
lceda-pro invoke --session $SID --code-file scripts/route.js
lceda-pro invoke --session $SID --code "return await eda.pcb.runDRC();"
lceda-pro invoke --session $SID --code-file scripts/export.js
lceda-pro session close --session $SID
```

---

## 最终交付摘要

- **DRC 结果**：⚠️ **待执行**（需客户端连接后运行步骤 5，本报告不虚构结果）
- **BOM 摘要**：16 种器件、共 22 颗（U1×1, Y1×1, C×7, R×8, SW×2, J×2, D×1），立创编号见 3.1 表，**贴片库存全部待核实**
- **产物路径**：工程 `D:/pcb/ch32v203_min/`，原理图/PCB/报告/日志子目录见各步骤
- **阻塞项**：① 客户端未连接，所有 invoke 待执行；② 器件库存待核实；③ DRC 待实测

**下一步建议**：连接客户端后按步骤 1→8 顺序执行，将每步真实返回填入本报告对应「待执行」位置，替换 ⚠️ 标记。
