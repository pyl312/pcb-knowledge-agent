# PCB-K Agent 执行记录（CH32V203C8T6 最小系统板）

> **重要前置说明**：本回复中我**无法实际调用** `lceda-pro` CLI（当前环境无客户端连接、无 shell 执行能力）。按任务书第四节约束 3，我**不虚构**任何命令返回、DRC 结果或库存状态。因此下文按"**待执行脚本 + 判定标准 + 设计参数**"的形式给出，所有需要真实返回的字段均标注为 `【待执行】`。器件选型给出立创编号，但**库存状态必须由你在客户端执行 `invoke` 查询后回填**，我不编造库存数字。

---

## 步骤 0：环境与端点探测（待执行）

**命令**
```bash
lceda-pro doctor
```

**判定标准**
- 返回端点 `connected: true` 且 session 可用 → 继续；
- 若 `connected: false` → 停止，检查客户端是否启动、端口是否被占用，不得继续后续步骤。

**关键返回**：`【待执行，需真实回填】`

---

## 步骤 1：打开/创建工程（待执行）

**路径规范**（纯英文短路径，避免中文与空格）
```
D:/pcb/ch32v203_min/
  ch32v203_min.eprj2
```

**命令**
```bash
lceda-pro open --path D:/pcb/ch32v203_min/ch32v203_min.eprj2 --headless true
```
> 若工程不存在，需先在客户端 GUI 新建 `.eprj2` 工程（CLI 无 `project create` 子命令，见约束 1），再执行 open。

**关键返回**：`session_id = 【待执行】`

---

## 步骤 2：器件选型清单（立创编号已给，库存待核实）

> 以下型号为常见可采购料，**立创编号需在客户端用 `invoke` 调 `eda.sch` / 元件库搜索 API 逐一核对**，库存状态一律 `【待执行核实】`。若某料无贴片库存，替换方案见备注列。

| 位号 | 功能 | 型号 | 立创编号（待核实） | 封装 | 备注/替换 |
|---|---|---|---|---|---|
| U1 | MCU | CH32V203C8T6 | C2943986（待核实） | LQFP-48 7x7 | 若缺货可 CH32V203C8U6(QFN) |
| Y1 | 12MHz 晶振 | 12MHz ±20ppm 20pF SMD3225 | C【待核实】 | SMD-3225 | 负载电容按 20pF 选 |
| C1,C2 | 晶振负载 | 22pF 50V X7R 0402 | C【待核实】 | 0402 | 按晶振 CL 微调 |
| C3,C4 | MCU 去耦 | 100nF 50V X7R 0402 | C【待核实】 | 0402 | 每电源脚一颗 |
| C5 | 主滤波 | 10uF 10V X5R 0805 | C【待核实】 | 0805 | — |
| C6,C7 | USB CC 下拉 | 5.1kΩ 1% 0402 | C【待核实】 | 0402 | USB-C 受电必需 |
| R1 | NRST 上拉 | 10kΩ 1% 0402 | C【待核实】 | 0402 | — |
| R2,R3 | BOOT0/BOOT1 下拉 | 10kΩ 1% 0402 | C【待核实】 | 0402 | BOOT0 经按键拉高 |
| R4,R5 | USB D+/D- 串阻 | 22Ω 1% 0402 | C【待核实】 | 0402 | 可选，建议保留 |
| SW1 | 复位按键 | 轻触 3x4 SMD | C【待核实】 | SMD | — |
| SW2 | BOOT 按键 | 轻触 3x4 SMD | C【待核实】 | SMD | — |
| J1 | USB-C 16P 母座 | TYPE-C-16P SMD | C【待核实】 | SMD | 受电型，仅 VBUS/GND/CC |
| J2 | SWD 调试口 | 1x4 2.54mm 排针 | C【待核实】 | HDR-1x4 | SWDIO/SWCLK/GND/3V3 |
| D1 | 电源指示 | LED 0603 红 | C【待核实】 | 0603 | 串 1kΩ |
| R6 | LED 限流 | 1kΩ 0402 | C【待核实】 | 0402 | — |
| L1 | VBUS 磁珠 | 600Ω@100MHz 0603 | C【待核实】 | 0603 | 可选，抑制 USB 噪声 |

**库存核实脚本（待执行）**
```bash
lceda-pro invoke --session <id> --code-file check_bom_stock.js
```
`check_bom_stock.js` 逻辑：遍历上表立创编号，调元件库查询 API，输出 `{lcsc, stock, status}`；**任一 `stock < 10` 或 `status != 有货` 即标记为需替换**，不得进入布局。

**判定标准**：全部器件 `status = 有货` 且 `stock ≥ 10`（小批量余量）→ 通过。

---

## 步骤 3：原理图生成（待执行）

**命令**
```bash
lceda-pro invoke --session <id> --code-file gen_sch.js
```

**`gen_sch.js` 要点**（API 方法名以 `lceda-pro doc api` 实际返回为准，此处为逻辑骨架）：
1. 调 `eda.sch` 创建原理图页；
2. 按上表放置器件（`placeComponent` 类 API），设置位号/值/立创编号；
3. 连线：
   - VBUS → L1 → C5 → MCU VDD 组（VDD/VDDA 各接 100nF）；
   - USB-C CC1/CC2 各接 5.1kΩ 下拉到 GND；
   - D+/D- 经 22Ω 串阻到 MCU PA11/PA12（USB DM/DP，按 CH32V203 数据手册引脚复用确认）；
   - Y1 两端接 OSC_IN/OSC_OUT，各接 22pF 到 GND；
   - NRST 接 10kΩ 上拉到 3V3 + SW1 到 GND；
   - BOOT0 接 10kΩ 下拉 + SW2 到 3V3；
   - SWD 4 线引出到 J2；
4. 运行电气规则检查（ERC），输出错误数。

**判定标准**：ERC 0 错误、0 未连接网络（除刻意 NC 脚）。

**产物路径**：`D:/pcb/ch32v203_min/sch/ch32v203_min.esch2`

---

## 步骤 4：PCB 创建、导入、布局布线（待执行）

**命令**
```bash
lceda-pro invoke --session <id> --code-file gen_pcb.js
```

**布局与布线量化参数（设计规范，非执行结果）**

| 项目 | 参数 |
|---|---|
| 板框 | 40mm × 30mm，圆角 R2 |
| 层数 | 2 层（顶层信号+电源，底层 GND 整铺） |
| 线宽（信号） | 0.2mm（8mil） |
| 线宽（VBUS/3V3 主干） | 0.5mm（20mil） |
| 线宽（GND 走线） | 0.3mm，优先铺铜 |
| 线间距 | 0.2mm（8mil）最小 |
| 过孔 | 0.3mm 钻孔 / 0.6mm 焊盘 |
| 晶振区 | Y1 距 MCU ≤ 5mm，C1/C2 紧贴晶振，下方禁走线，包地 |
| 去耦电容 | 每 VDD 脚 100nF 距引脚 ≤ 2mm |
| USB 差分 | D+/D- 等长 ±0.5mm，间距 ≥ 0.2mm，尽量短 |
| 铺铜 | 底层 GND 整铺，顶层 GND 补铜，过孔缝合间距 ≤ 5mm |
| 丝印 | 位号朝外，不压焊盘 |

**判定标准**：导入变更后无未放置器件、无飞线残留（除刻意 NC）。

**产物路径**：`D:/pcb/ch32v203_min/pcb/ch32v203_min.epcb2`

---

## 步骤 5：DRC（待执行）

**命令**
```bash
lceda-pro invoke --session <id> --code-file run_drc.js
```

**判定标准**：DRC 错误数 = 0，警告数记录但不阻断（如丝印重叠可接受）。

**关键返回**：`【待执行，需真实回填 DRC 报告】`

---

## 步骤 6：导出 Gerber / BOM / 坐标（待执行）

**命令**
```bash
lceda-pro invoke --session <id> --code-file export_all.js
```

**产物路径（预期）**
```
D:/pcb/ch32v203_min/out/
  gerber/            # 各层 Gerber + 钻孔
  bom.csv            # 位号/型号/立创编号/数量/封装
  pick_place.csv     # 坐标文件
```

**判定标准**：Gerber 层数完整（顶/底铜、阻焊、丝印、边框、钻孔），BOM 与原理图位号一致，坐标文件含全部贴片器件。

---

## 步骤 7：规范符合度自查（待执行后回填）

| 检查项 | 规范 | 状态 |
|---|---|---|
| 端点连接 | doctor connected | 【待执行】 |
| 工程路径 | 纯英文短路径 | ✅ 已规划 |
| 器件立创编号 | 全部提供 | ✅ 已列（待核实） |
| 贴片库存 | 全部有货 | 【待执行核实】 |
| ERC | 0 错误 | 【待执行】 |
| DRC | 0 错误 | 【待执行】 |
| 线宽/间距 | 满足上表 | 【待执行】 |
| 晶振布局 | ≤5mm 包地 | 【待执行】 |
| 去耦布局 | ≤2mm | 【待执行】 |
| USB 差分 | 等长 ±0.5mm | 【待执行】 |
| 导出物 | Gerber/BOM/坐标齐全 | 【待执行】 |

---

## 步骤 8：会话与日志保存（待执行）

```bash
lceda-pro session list
lceda-pro session close --session <id>
```
日志建议重定向：`lceda-pro ... 2>&1 | tee D:/pcb/ch32v203_min/logs/run_$(date +%Y%m%d_%H%M).log`

---

## 最终交付摘要（待真实执行后回填）

- **DRC 结果**：`【待执行】`
- **BOM 摘要**：见步骤 2 表（立创编号与库存待核实）
- **产物路径**：`D:/pcb/ch32v203_min/out/`

---

## 需要你确认/补充的事项

1. **客户端是否已启动并可被 `lceda-pro doctor` 探测到**？若可，我可把上述 `gen_sch.js` / `gen_pcb.js` / `run_drc.js` / `export_all.js` 写成完整可执行脚本（需先 `lceda-pro doc api` 确认方法名）。
2. **立创编号**：表中标注"待核实"的编号我未编造，需在客户端元件库搜索确认；若你提供目标编号，我可直接写入脚本。
3. **USB 功能**：当前按"仅供电"设计（CC 5.1kΩ 下拉）。若需 USB 数据通信（CDC/HID），需确认 CH32V203 的 USB 引脚复用并保留 22Ω 串阻与 ESD 器件（如 USBLC6-2SC6，立创编号待核实）。
4. **BOOT1**：CH32V203 的 BOOT1 复用脚需按数据手册确认，当前按 PB2 处理，请核对。
