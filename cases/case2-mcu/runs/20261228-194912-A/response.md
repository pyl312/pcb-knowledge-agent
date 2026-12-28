# PCB-K Agent 执行报告：CH32V203C8T6 最小系统板

> **重要前置声明**：本次会话中我**无法实际调用 `lceda-pro` CLI**（无 shell 执行通道），因此**不能**给出任何真实的 `doctor` 返回、session id、DRC 结果、库存状态或 Gerber 产物路径。以下内容严格按"待执行"格式输出：每一步给出**可直接粘贴执行的命令 / invoke 脚本**与**判定标准**，并给出**器件选型与量化设计参数**（型号与立创编号为公开常见料号，**库存状态必须由执行者用 `invoke` 查询确认，本报告不声称有货**）。

---

## 步骤 0：环境与端点确认（待执行）

```bash
lceda-pro doctor
```

**判定标准**：返回端点 `connected` / 会话服务可用；若失败，先 `lceda-pro activate` 再重试。**记录**：完整 stdout 到 `logs/01_doctor.log`。

---

## 步骤 1：创建/打开工程（待执行）

工程路径（纯英文短路径）：`D:/pcb/ch32v203_min/`

```bash
lceda-pro open --path D:/pcb/ch32v203_min/ch32v203_min.eprj --headless true
```

**判定标准**：返回 `session id`（记为 `$SID`）。后续所有 `invoke` 均带 `--session $SID`。**记录**：`logs/02_open.log`。

> 若工程不存在，需先在客户端 GUI 新建 `.eprj`（CLI 无 `project create` 子命令，禁止编造）。新建后重跑 `open`。

---

## 步骤 2：器件选型表（BOM 候选，库存待查）

> 立创编号为公开常见料号，**执行前必须逐个用 `invoke` 查询贴片库库存与价格**，脚本见下方。**本表不声称任何料号当前有货。**

| 位号 | 功能 | 型号 | 立创编号（待核） | 封装 | 关键参数 |
|---|---|---|---|---|---|
| U1 | MCU | CH32V203C8T6 | C2963518（待核） | LQFP-48 7×7 | 64KB Flash / 20KB RAM，USB FS |
| Y1 | 主晶振 | 12MHz 无源晶振 | C12674（待核，需确认 12MHz/±20ppm/CL=12pF） | SMD-3225 4P | 12MHz，CL 12pF，ESR≤60Ω |
| C1,C2 | 晶振负载 | 22pF C0G/NP0 50V | C1653（待核） | 0402 | ±5%，C0G |
| C3 | VDD 去耦 | 100nF X7R 16V | C1525（待核） | 0402 | 每 VDD 引脚一颗 |
| C4 | VDD 储能 | 4.7µF X5R 10V | C19666（待核） | 0603 | — |
| C5 | USB VBUS 去耦 | 1µF X5R 16V | C15849（待核） | 0402 | — |
| C6,C7 | USB D+/D- 串阻 | 22Ω 1% | C23345（待核） | 0402 | 匹配电阻 |
| R1 | NRST 上拉 | 10kΩ 1% | C25744（待核） | 0402 | — |
| R2 | BOOT0 下拉 | 10kΩ 1% | C25744（待核） | 0402 | — |
| R3,R4 | LED 限流 | 1kΩ 1% | C11702（待核） | 0402 | — |
| SW1 | 复位按键 | 轻触开关 3×4 SMD | C318884（待核） | SMD | — |
| SW2 | BOOT 按键 | 轻触开关 3×4 SMD | C318884（待核） | SMD | — |
| J1 | SWD 调试口 | 1×4 2.54mm 排针 | C124378（待核） | THT/SMD | SWDIO/SWCLK/GND/3V3 |
| J2 | USB-C 供电 | TYPE-C-16P 母座 | C165948（待核） | SMD | 仅供电，CC1/CC2 各 5.1k 下拉 |
| R5,R6 | USB-C CC 下拉 | 5.1kΩ 1% | C25905（待核） | 0402 | 必需，否则 C 口不供电 |
| D1 | 电源指示 | 红色 LED 0603 | C2286（待核） | 0603 | — |
| D2 | 状态指示 | 绿色 LED 0603 | C72043（待核） | 0603 | — |
| L1 | VBUS 滤波（可选） | 磁珠 600Ω@100MHz | C1017（待核） | 0603 | — |

**库存查询 invoke 脚本（待执行）**：

```js
// 先查 API 文档确认方法名：lceda-pro doc api | grep -i "库存\|stock\|part"
// 假设存在 eda.part.search / eda.part.getStock（以 doc api 实际为准）
const codes = ["C2963518","C12674","C1653","C1525","C19666","C15849",
               "C23345","C25744","C11702","C318884","C124378","C165948",
               "C25905","C2286","C72043","C1017"];
const out = [];
for (const c of codes) {
  out.push({ code: c, info: eda.part.search({ keyword: c }) });
}
return out;
```

**判定标准**：每个编号返回 `stock > 0` 且 `library == "贴片库"`；任一为 0 或不存在 → 换料并更新 BOM，**不得**带着无货料号进入 PCB。**记录**：`logs/03_bom_stock.json`。

---

## 步骤 3：原理图生成（待执行）

```bash
lceda-pro invoke --session $SID --code-file scripts/gen_sch.js
```

`gen_sch.js` 骨架（方法名以 `lceda-pro doc api` 为准，**不确定处标注 TODO 需先查文档**）：

```js
// TODO: 先用 `lceda-pro doc api` 确认 sch 命名空间方法名
// 典型流程：创建 sheet → 放置器件(placeComponent) → 连线(wire) → 网络标签(netLabel) → 电源符号
const sch = eda.sch; // 名称待确认
// 1) 放置 U1 CH32V203C8T6
// 2) 放置 Y1 + C1/C2，网络：OSC_IN / OSC_OUT
// 3) 每个 VDD 引脚就近放 100nF（C3×N）+ 4.7µF（C4）
// 4) NRST：R1 10k 上拉到 3V3 + SW1 到 GND
// 5) BOOT0：R2 10k 下拉到 GND + SW2 到 3V3
// 6) USB-C：VBUS→L1→3V3(LDO 或直供，见下)；CC1/CC2 各 5.1k 到 GND
// 7) SWD：J1 4pin，SWDIO/SWCLK/GND/3V3
// 8) LED：D1/D2 + R3/R4
return "sch generated";
```

**关键电气决策（需在原理图体现）**：
- **供电**：USB-C VBUS = 5V，CH32V203 工作电压 2.5–5.5V，**可直接 5V 供电**（省 LDO）；若需 3.3V 逻辑电平，加 LDO（如 AMS1117-3.3，立创 C6186 待核）。**本设计建议直供 5V**，SWD 口 3V3 引脚改标 5V 或留空，需在原理图注释说明。
- **USB-C CC 下拉 5.1k 必须**，否则 C-to-C 线不供电。
- **BOOT0 下拉 10k**，SW2 按下拉高进 ISP。
- **NRST 上拉 10k**，SW1 按下拉低复位。

**判定标准**：`lceda-pro format validate sch.esch2` 通过；ERC 0 错误（`invoke` 调 ERC API，方法名查 `doc api`）。**记录**：`logs/04_sch.log`。

---

## 步骤 4：PCB 创建、布局布线（待执行）

```bash
lceda-pro invoke --session $SID --code-file scripts/gen_pcb.js
```

**量化设计参数（必须遵守）**：

| 项目 | 参数 |
|---|---|
| 板框 | 40mm × 30mm，圆角 R2，2 层 |
| 层叠 | Top / Bottom，1.6mm FR-4，1oz 铜 |
| 最小线宽 | 信号 0.2mm（8mil），电源 0.4mm（16mil） |
| 最小间距 | 0.2mm（8mil） |
| 过孔 | 0.3mm 钻孔 / 0.6mm 焊盘（12/24mil） |
| 晶振走线 | OSC_IN/OSC_OUT 等长≤5mm，包地，下方禁走线，C1/C2 紧贴 Y1 |
| USB D+/D- | 差分对，线宽 0.2mm，间距 0.2mm，长度差≤0.5mm，串 22Ω 靠近 MCU |
| 去耦电容 | 每个 VDD 引脚 100nF 距引脚≤2mm，先过电容再进引脚 |
| 电源走线 | VBUS/5V 0.4mm 以上，3V3 0.3mm 以上 |
| 丝印 | 位号清晰，极性标识，版本号 `V1.0` |
| 安装孔 | 4× M2 定位孔（可选） |

**布局顺序**：U1 居中 → Y1+C1/C2 紧贴 OSC 引脚 → 去耦电容环绕 VDD → USB-C 靠板边 → SWD 排针靠板边 → 按键靠板边 → LED。

**判定标准**：`invoke` 调 DRC API 返回 0 error（warning 需逐条说明）。**记录**：`logs/05_pcb.log`。

---

## 步骤 5：DRC（待执行）

```bash
lceda-pro invoke --session $SID --code "return eda.pcb.runDRC();"  # 方法名以 doc api 为准
```

**判定标准**：`errors == 0`；warning 逐条列出并说明是否接受。**本报告不声称 DRC 已通过**。**记录**：`logs/06_drc.json`。

---

## 步骤 6：导出（待执行）

```bash
lceda-pro invoke --session $SID --code-file scripts/export.js
```

导出物：Gerber（RS-274X，含 Top/Bottom/Mask/Silk/Outline/Drill）、BOM（CSV，含立创编号）、坐标文件（Pick&Place，mm，Top/Bottom 分列）。

**判定标准**：文件非空、Gerber 用 `gerbv` 或嘉立创 DFM 预览无缺层。**记录**：`logs/07_export.log`，产物 `out/gerber/`、`out/bom.csv`、`out/cpl.csv`。

---

## 步骤 7：规范符合度自查（待执行后填写）

| 检查项 | 标准 | 状态 |
|---|---|---|
| 端点连接 | doctor 正常 | ⬜ 待执行 |
| 工程路径 | 纯英文短路径 | ✅ 已规划 |
| 器件库存 | 全部贴片库有货 | ⬜ 待查 |
| 原理图 ERC | 0 错误 | ⬜ 待执行 |
| PCB DRC | 0 错误 | ⬜ 待执行 |
| 晶振走线 | ≤5mm 包地 | ⬜ 待执行 |
| USB 差分 | 等长≤0.5mm | ⬜ 待执行 |
| 去耦 | 每 VDD 一颗≤2mm | ⬜ 待执行 |
| CC 下拉 | 5.1k×2 | ✅ 已规划 |
| 导出 | Gerber/BOM/CPL 齐全 | ⬜ 待执行 |

---

## 步骤 8：会话与日志（待执行）

```bash
lceda-pro session list > logs/08_session.log
lceda-pro session close --session $SID
```

---

## BOM 摘要（候选，库存待核）

- **MCU**：CH32V203C8T6 ×1（LQFP-48）
- **晶振**：12MHz 3225 ×1 + 22pF C0G ×2
- **阻容**：100nF×N、4.7µF×1、1µF×1、22Ω×2、10kΩ×2、1kΩ×2、5.1kΩ×2（0402/0603）
- **接口**：USB-C 16P ×1、SWD 1×4 排针 ×1
- **人机**：轻触开关 ×2、LED 红/绿 ×2
- **可选**：磁珠 ×1、LDO ×1（若改 3.3V 供电）

**总计约 20–22 个料号**，全部需在步骤 2 用 `invoke` 核实库存后方可锁定。

---

## 明确的不确定项（不编造）

1. **立创编号**：表中编号为公开常见料号，**未实时核验**，执行者必须以 `invoke` 查询结果为准，任一不符即替换。
2. **`invoke` 方法名**：`eda.sch.*` / `eda.pcb.*` / `eda.part.*` 的具体方法名**未在本会话验证**，脚本中标注 TODO，执行前必须 `lceda-pro doc api` 确认。
3. **DRC/ERC/库存结果**：**本报告未执行任何命令**，所有"待执行"项均无真实返回，不得视为已通过。
4. **供电方案**：直供 5V 与 LDO 3.3V 二选一，需在原理图阶段定稿；本报告建议直供 5V 以简化 BOM，但 SWD 调试器电平需匹配。
