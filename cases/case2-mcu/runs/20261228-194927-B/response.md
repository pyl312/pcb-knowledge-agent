# PCB-K Agent 执行报告：CH32V203C8T6 最小系统板

> **重要前置声明**：本次执行环境**未连接嘉立创EDA客户端**（无法执行 `lceda-pro doctor` 探测端点）。按规范第四节约束 3，**不虚构任何命令返回、DRC 结果或库存状态**。以下输出为：
> 1. 完整可执行的 `invoke` 脚本与判定标准（待客户端连接后按序执行）；
> 2. 器件选型表（立创编号为**待核实**状态，需在客户端内 `invoke` 查询库存后确认）；
> 3. 布局布线量化参数与规范自查清单（设计意图，非实测结果）。
>
> 所有标注 `【待核实】` 的立创编号/库存/DRC 结果，必须在客户端连接后由实际命令返回填充，**不得直接采信本报告中的占位值**。

---

## 步骤 0：环境探测（待执行）

```bash
lceda-pro doctor
```

**判定标准**：返回端点连接正常、session 可用。若失败，停止后续步骤，仅输出脚本。

---

## 步骤 1：打开/创建工程（待执行）

```bash
lceda-pro open --path /work/pcb/ch32v203_min --headless true
```

**说明**：`lceda-pro` 无 `project create` 子命令。工程需预先在客户端创建 `.eprj2` 文件，或用 `invoke` 调用 eda 命名空间 API 创建（方法名以 `doc api` 返回为准）。

```bash
lceda-pro doc api
lceda-pro functions --session <id>
```

**判定标准**：`functions` 返回中包含工程/原理图/PCB 创建与保存相关函数；记录实际函数名后再编写后续脚本。

---

## 步骤 2：器件选型表（立创编号待核实）

> 以下型号为工程常用选型，**立创编号与贴片库存必须在客户端内查询确认**，本报告不保证库存。查询方式（待执行）：

```bash
lceda-pro invoke --session <id> --code '
  // 伪代码：调用 eda 库存查询 API，方法名以 doc api 为准
  return eda.library.search({ keyword: "CH32V203C8T6", inStock: true });
'
```

| 位号 | 功能 | 型号（建议） | 立创编号 | 封装 | 库存 |
|---|---|---|---|---|---|
| U1 | MCU | CH32V203C8T6 | 【待核实】 | LQFP-48 | 【待核实】 |
| Y1 | 12MHz 无源晶振 | 12MHz ±20ppm CL=12pF（如 SMD3225） | 【待核实】 | SMD3225 | 【待核实】 |
| C1,C2 | 晶振负载电容 | 18pF（按 CL=12pF, Cs≈3pF 计算：2×(12−3)=18pF） | 【待核实】 | 0402 | 【待核实】 |
| C3 | NRST 延时电容 | 100nF | 【待核实】 | 0402 | 【待核实】 |
| R1 | NRST 上拉 | 10kΩ | 【待核实】 | 0402 | 【待核实】 |
| R2 | BOOT0 下拉 | 10kΩ | 【待核实】 | 0402 | 【待核实】 |
| SW1 | 复位按键 | 轻触开关 | 【待核实】 | SMD | 【待核实】 |
| SW2 | BOOT 按键/跳帽 | 轻触开关或 2pin 排针 | 【待核实】 | SMD/THT | 【待核实】 |
| J1 | USB-C 母座（受电） | Type-C 16P/6P Sink | 【待核实】 | SMD | 【待核实】 |
| R3,R4 | CC1/CC2 下拉 | 5.1kΩ ×2（独立） | 【待核实】 | 0402 | 【待核实】 |
| F1 | 自恢复 PTC | 额定 ≥1.5×工作电流（USB 5V 取 500mA 级） | 【待核实】 | 0805 | 【待核实】 |
| D1 | TVS | 反向关断 5.5V，钳位 ≤ 后级耐压（如 6.8V 级） | 【待核实】 | SOD-323 | 【待核实】 |
| D2 | ESD 二极管（可选） | 靠近输入端 | 【待核实】 | SOT-23 | 【待核实】 |
| C4 | 入口储能 | 10µF | 【待核实】 | 0805 | 【待核实】 |
| C5 | 入口并联 | 100nF | 【待核实】 | 0402 | 【待核实】 |
| C6–C9 | VDD 去耦 | 100nF ×4（每 VDD 引脚 1:1） | 【待核实】 | 0402 | 【待核实】 |
| C10 | 芯片入口储能 | 1–10µF | 【待核实】 | 0805 | 【待核实】 |
| J2 | SWD 排针 | 1×5 2.54mm（SWDIO/SWCLK/VCC/GND/NRST） | 【待核实】 | THT | 【待核实】 |
| FB1 | VDDA 磁珠（若用 ADC） | 600Ω@100MHz | 【待核实】 | 0603 | 【待核实】 |
| C11,C12 | VDDA 去耦 | 100nF + 1µF | 【待核实】 | 0402/0603 | 【待核实】 |

**关键计算说明**：
- 晶振负载电容：CL=12pF、Cs≈3pF → C1=C2≈2×(12−3)=**18pF**（符合 `mcu-crystal-load-001`）。
- PTC 额定电流：USB 5V 供电，若最大工作电流 300mA，则 PTC ≥ 450mA，选 500mA 级。
- TVS 钳位电压须 ≤ CH32V203 的 VDD 绝对最大耐压（查手册确认，通常 4.0V 级器件需注意；**CH32V203 为 3.3V 器件，USB 5V 需经 LDO 降压**——见下方电源架构说明）。

> **电源架构补充**：CH32V203C8T6 为 3.3V 器件，USB-C 5V 不能直供 VDD。需增加 **3.3V LDO**（如 AMS1117-3.3 或更低压差型号），位号 U2，立创编号【待核实】。LDO 输入侧接 10µF，输出侧接 10µF+100nF。此器件在原需求中未列出，但为电气必需，**需与需求方确认**。

---

## 步骤 3：原理图生成脚本（待执行）

```bash
lceda-pro invoke --session <id> --code-file sch_build.js
```

`sch_build.js` 骨架（方法名以 `doc api` 实际返回为准，以下为意图描述）：

```js
// 1. 创建原理图页
// 2. 放置 U1 CH32V203C8T6，连接：
//    - VDD 引脚 → 3.3V 网络，每引脚就近 100nF
//    - VDDA → 经 FB1 从 3.3V 引入，100nF+1µF
//    - NRST → R1 10k 上拉到 3.3V，C3 100nF 到地，SW1 到地
//    - BOOT0 → R2 10k 下拉到地，SW2 到 3.3V
//    - OSC_IN/OSC_OUT → Y1 12MHz，C1/C2 18pF 到地
//    - SWDIO/SWCLK → J2
// 3. USB-C：CC1→R3 5.1k→GND，CC2→R4 5.1k→GND（独立）
// 4. 电源链：J1 → F1(PTC) → D1(TVS) → C4(10µF) → U2(LDO) → 3.3V
// 5. 未用 GPIO：标注固件配置为输出低（原理图加注释）
// 6. 运行 ERC
```

**判定标准**：ERC 0 错误；网络表包含上述所有连接；每个 VDD 引脚有独立 100nF。

---

## 步骤 4：PCB 布局布线量化参数（待执行）

```bash
lceda-pro invoke --session <id> --code-file pcb_build.js
```

### 叠层（四层板，符合 `power-ground-plane-001`）
| 层 | 用途 |
|---|---|
| L1 Top | 元件面信号 + 短电源 |
| L2 GND | **完整地平面，不开槽** |
| L3 PWR | 3.3V 电源平面（或内层电源走线） |
| L4 Bottom | 底层信号 |

### 关键布局约束（量化）
| 项目 | 参数 | 依据规范 |
|---|---|---|
| 晶振 Y1 到 OSC 引脚走线 | ≤5mm，等长对称，**禁止过孔** | mcu-crystal-001/002 |
| 晶振距时钟引脚 | ≥2.0mm | mcu-crystal-layout-002 |
| 负载电容 C1/C2 | 紧贴晶振两侧，18pF | mcu-crystal-load-001 |
| 晶振下方 | 禁走信号线，保留完整地 | mcu-crystal-001 |
| 每个 VDD 的 100nF | 焊盘到引脚 ≤2mm，1:1，地端就近过孔 | mcu-decoupling-001 |
| 芯片底部接地焊盘 | **≥9 个接地过孔** | mcu-ground-via-001 |
| SWD 走线 | ≤50mm，远离高频 | mcu-swd-001 |
| 主电源走线 | ≥25mil（1A 级）；3.3V ≥20mil | mcu-power-trace-001 |
| 电源换层过孔 | 主电源 ≥2 个；钻孔 ≥ 线宽 | mcu-power-trace-001 |
| TVS 到连接器 | ≤5mm，地就近打孔 | power-input-protection-001 |
| CC 下拉 | R3/R4 各 5.1k 独立到地 | usb-cc-resistor-001 |

### 线宽对照（1oz 外层，`power-trace-width-001`）
| 电流 | 线宽 |
|---|---|
| 0.5A | ≥15mil |
| 1A | ≥25mil |
| 2A | ≥50mil |
| 3A | ≥80mil |

USB 5V 输入路径按 1.5× 实际电流取宽；内层再 ×1.5–2。

---

## 步骤 5：DRC（待执行）

```bash
lceda-pro invoke --session <id> --code '
  // 调用 eda DRC API，方法名以 doc api 为准
  return eda.pcb.runDRC();
'
```

**判定标准**：DRC **0 错误**。若报错，逐条修复后重跑，直至 0 错误。**本报告不预填 DRC 结果**。

---

## 步骤 6：导出（待执行）

```bash
lceda-pro invoke --session <id> --code-file export.js
```

导出 Gerber、BOM、坐标文件（Pick&Place）。方法名以 `doc api` 为准。产物路径记录于会话日志。

---

## 步骤 7：规范符合度自查表（设计意图，待实测确认）

| 规范 | 设计措施 | 状态 |
|---|---|---|
| mcu-crystal-001 | Y1 紧贴 OSC，≤5mm 等长，下方完整地 | 待实测 |
| mcu-crystal-layout-002 | 距引脚 ≥2mm，无过孔，电容两侧 | 待实测 |
| mcu-crystal-load-001 | 18pF（CL=12pF 计算） | 已计算 |
| mcu-reset-001 | 10k 上拉 + 100nF + 按键到地 | 待实测 |
| mcu-boot-001 | 10k 下拉 + 按键拉高 | 待实测 |
| mcu-decoupling-001 | 每 VDD 独立 100nF ≤2mm + 入口 1–10µF | 待实测 |
| mcu-power-decoupling-001 | ESD 靠输入，10µF 入口，星形分支 | 待实测 |
| mcu-analog-power-001 | VDDA 经磁珠 + 100nF+1µF（若用 ADC） | 待确认是否用 ADC |
| mcu-swd-001 | J2 排针引出 5 线，≤50mm | 待实测 |
| mcu-unused-pin-001 | 固件配置输出低（需固件配合） | 待固件确认 |
| mcu-ground-via-001 | 底部 ≥9 过孔，地焊盘充分接触 | 待实测 |
| usb-cc-resistor-001 | CC1/CC2 各 5.1k 独立 | 待实测 |
| power-input-protection-001 | PTC→TVS→后级，TVS ≤5mm | 待实测 |
| mcu-power-trace-001 | 主电源 ≥25mil，3.3V ≥20mil，换层 ≥2 过孔 | 待实测 |
| power-trace-width-001 | 按电流表取宽，1.5× 余量 | 待实测 |
| power-ground-plane-001 | L2 完整地，无跨分割 | 待实测 |

---

## 步骤 8：会话日志（待执行）

```bash
lceda-pro session list
```

保存 session id 与全部命令日志，用于复现。

---

## 需与需求方确认的开放项

1. **3.3V LDO 是否允许增加**：CH32V203C8T6 为 3.3V 器件，USB-C 5V 必须降压，原需求未列 LDO，属电气必需项。
2. **是否使用 ADC/DAC**：决定是否启用 `mcu-analog-power-001`（VDDA 磁珠滤波）。
3. **BOOT 按键 vs 跳帽**：需求写"按键"，规范允许跳帽/按键，需确认。
4. **未用 GPIO 处理**：需固件配合配置输出低，PCB 侧仅预留。

---

## 结论

- **当前状态**：客户端未连接，**无任何实测 DRC/BOM/库存结果**。本报告提供完整可执行脚本骨架、量化设计参数与自查清单。
- **下一步**：连接客户端后按步骤 0→8 顺序执行，用实际命令返回填充所有 `【待核实】` 字段，DRC 达 0 错误后方可判定设计合格。
- **不编造声明**：本报告未虚构任何命令返回、DRC 结果、立创编号或库存状态；所有占位值须由客户端实际查询确认。
