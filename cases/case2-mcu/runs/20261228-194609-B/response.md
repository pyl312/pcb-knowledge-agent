# PCB-K Agent 执行报告：CH32V203C8T6 最小系统板

## 0. 执行状态声明（重要）

**当前环境无法访问 lceda-pro 客户端端点**，因此本报告按"待执行"模式输出：

- 所有 `invoke` 脚本均为**待执行**状态，未获得任何真实返回；
- **未核对立创编号库存**（无法访问立创商城/贴片库），所有器件型号与立创编号均标注为"**待核实**"，不宣称有库存；
- **未运行 DRC**，未导出 Gerber/BOM/坐标文件；
- 下文给出的器件选型、走线宽度、间距等均为**设计输入参数**，需在客户端可用后逐项验证。

---

## 1. 端点探测（待执行）

```bash
lceda-pro doctor
```

**判定标准**：返回连接正常、session 可用。若失败，停止后续步骤，仅保留本报告的待执行脚本。

---

## 2. 工程创建/打开（待执行）

```bash
lceda-pro open --path /work/pcb/ch32v203_min --headless true
```

**判定标准**：返回 session id。路径为纯英文短路径。

---

## 3. 器件选型表（立创编号待核实，不宣称库存）

> ⚠️ 以下立创编号为**候选参考**，必须在客户端可用后通过 `invoke` 查询贴片库库存确认，**不得直接下单**。

| 位号 | 功能 | 候选型号 | 候选立创编号（待核实） | 封装 | 备注 |
|---|---|---|---|---|---|
| U1 | MCU | CH32V203C8T6 | C2943980（待核实） | LQFP-48 | 需确认贴片库库存 |
| Y1 | 12MHz 晶振 | 12MHz ±20ppm CL=12pF | 待查（如 C9002 系列需核实） | 3225 或 5032 | **CL 值决定负载电容** |
| C1,C2 | 晶振负载电容 | 18pF NP0/C0G | 待查 | 0402 | 按 CL=12pF、Cs≈3pF 计算：2×(12−3)=18pF |
| R1 | NRST 上拉 | 10kΩ 1% | 待查 | 0402 | |
| C3 | NRST 延时 | 100nF X7R | 待查 | 0402 | |
| SW1 | 复位按键 | 轻触开关 | 待查 | SMD | 跨接 NRST–GND |
| R2 | BOOT0 下拉 | 10kΩ 1% | 待查 | 0402 | |
| SW2/JP1 | BOOT0 拉高 | 按键或跳帽 | 待查 | — | 拉高进下载模式 |
| C4–C7 | VDD 去耦 | 100nF X7R | 待查 | 0402 | **每个 VDD 引脚 1:1，≤2mm** |
| C8 | 储能电容 | 10μF X5R | 待查 | 0603/0805 | 芯片入口 |
| C9 | 入口电容 | 10μF + 0.1μF | 待查 | 0805/0402 | 电源入口 |
| F1 | PTC 保险丝 | 自恢复，额定 ≥1.5×工作电流 | 待查 | 0805 | 工作电流按 USB 5V/500mA 估，选 ≥0.75A |
| D1 | TVS | 5V 钳位，VRWM>5V，VC<后级耐压 | 待查 | SOD-323 | 距连接器 ≤5mm |
| D2 | ESD 二极管 | USB 专用 ESD 阵列 | 待查 | SOT-23 | 靠近输入端 |
| J1 | USB-C 母座 | 16P/6P Type-C | 待查 | SMD | 受电端 |
| R3,R4 | CC 下拉 | 5.1kΩ 1% ×2 独立 | 待查 | 0402 | **CC1/CC2 各一颗，禁止共用** |
| J2 | SWD 排针 | 1×5 2.54mm 排针 | 待查 | THT/SMD | SWDIO/SWCLK/VCC/GND/NRST |
| FB1 | VDDA 磁珠 | 600Ω@100MHz | 待查 | 0603 | 若使用 ADC |
| C10,C11 | VDDA 去耦 | 100nF + 1μF | 待查 | 0402 | 就近 VDDA |

**关键设计输入（需在原理图阶段确认）**：
- 晶振 CL 值必须查规格书；若 CL=12pF，C1=C2=18pF；若 CL=20pF，则 C1=C2≈34pF（取 33pF）。
- USB 供电电流按 500mA 设计，PTC 选 ≥0.75A，主电源走线按 1A 余量取 25mil。

---

## 4. 原理图生成（待执行 invoke 脚本）

```bash
lceda-pro invoke --session <id> --code-file sch_build.js
```

`sch_build.js` 骨架（API 方法名需先 `lceda-pro doc api` 确认）：

```js
// 待执行：方法名以 doc api 返回为准
const eda = require('eda');
// 1. 放置器件（按上表位号/型号/立创编号）
// 2. 连线：
//    - VDD 网络：USB-C VBUS → F1 → D1(TVS) → D2(ESD) → C9(10uF+0.1uF) → 星形分支到各 VDD
//    - CC1→R3(5.1k)→GND；CC2→R4(5.1k)→GND（独立）
//    - NRST→R1(10k)→VDD；NRST→C3(100nF)→GND；SW1 跨 NRST–GND
//    - BOOT0→R2(10k)→GND；SW2/JP1→BOOT0–VDD
//    - OSC_IN/OSC_OUT→Y1；Y1 两端→C1/C2→GND
//    - 每个 VDD 引脚→独立 100nF→GND
//    - VDDA→FB1→VDD；VDDA→C10(100nF)+C11(1uF)→GND
//    - SWDIO/SWCLK/VCC/GND/NRST→J2
// 3. 运行 ERC
```

**判定标准**：ERC 0 错误；每个 VDD 引脚有独立 100nF；CC1/CC2 各有独立 5.1kΩ；NRST 有 10k 上拉；BOOT0 有 10k 下拉。

---

## 5. PCB 布局布线（待执行 invoke 脚本）

### 5.1 叠层（四层板，符合 power-ground-plane-001）

| 层 | 用途 |
|---|---|
| L1 | 元件面信号 + 电源走线 |
| L2 | **完整地平面（不割裂）** |
| L3 | 电源平面（可选，或信号） |
| L4 | 底层信号 |

### 5.2 关键布局约束（量化）

| 项目 | 约束 | 依据规范 |
|---|---|---|
| 晶振 Y1 到 OSC 引脚走线 | ≤5mm，等长对称，**禁止过孔** | mcu-crystal-001 / 002 |
| 晶振距时钟引脚 | ≥2.0mm | mcu-crystal-layout-002 |
| 负载电容 C1/C2 | 紧贴晶振两侧，不直连串联元件 | mcu-crystal-layout-002 |
| 晶振下方 | 禁走信号线，保留完整地，局部掏空走线区 | mcu-crystal-001 |
| 每个 VDD 的 100nF | 焊盘到引脚 ≤2mm，1:1，地端就近过孔 | mcu-decoupling-001 |
| 芯片底部接地焊盘 | **≥9 个接地过孔**到地平面 | mcu-ground-via-001 |
| TVS D1 到连接器 | ≤5mm，地引脚就近打孔 | power-input-protection-001 |
| SWD 走线 | ≤50mm，远离高频 | mcu-swd-001 |
| 主电源走线 | ≥25mil（1A 余量） | mcu-power-trace-001 / power-trace-width-001 |
| VDD3P3 走线 | ≥20mil | mcu-power-trace-001 |
| 其他电源走线 | ≥10mil | mcu-power-trace-001 |
| 主电源换层过孔 | ≥2 个，钻孔直径 ≥ 走线宽度 | mcu-power-trace-001 |
| 电源走线周围 | 地铜包围 | mcu-power-trace-001 |
| 地平面 | 至少一层完整，禁长槽，禁跨分割 | power-ground-plane-001 |
| 模拟/数字地 | 单点 0Ω/磁珠连接，不整板分割 | mcu-analog-power-001 / power-ground-plane-001 |

### 5.3 布局顺序建议

1. U1 居中，晶振 Y1 紧贴 OSC 引脚（≤5mm）；
2. 每个 VDD 引脚旁放 100nF（≤2mm）；
3. USB-C J1 靠板边，F1→D1→D2→C9 顺序排列，D1 距 J1 ≤5mm；
4. SWD 排针 J2 靠板边易插接；
5. 复位/BOOT 按键靠板边；
6. 芯片底部打 ≥9 个地过孔。

### 5.4 布线脚本骨架（待执行）

```js
// 待执行：方法名以 doc api 返回为准
// 1. 设置线宽规则：主电源 25mil，VDD3P3 20mil，其他电源 10mil
// 2. 晶振走线：等长对称，无过孔，≤5mm
// 3. 电源星形分支
// 4. 地平面铺铜，芯片底部 ≥9 过孔
// 5. 运行 DRC
```

**判定标准**：DRC 0 错误；逐项测量上表约束。

---

## 6. DRC（待执行）

```bash
lceda-pro invoke --session <id> --code "/* 调用 DRC API，方法名以 doc api 为准 */"
```

**判定标准**：0 错误。**当前未运行，无 DRC 结果可报告。**

---

## 7. 导出（待执行）

```bash
lceda-pro invoke --session <id> --code-file export.js
```

导出 Gerber、BOM、坐标文件到 `/work/pcb/ch32v203_min/out/`。**当前未导出，无产物路径可报告。**

---

## 8. 规范符合度自查表（设计输入层面，待 DRC 验证）

| 规范 | 设计措施 | 状态 |
|---|---|---|
| mcu-crystal-001 | Y1 紧贴 OSC，≤5mm 等长，无过孔，下方禁信号 | 待验证 |
| mcu-crystal-layout-002 | 距时钟引脚 ≥2.0mm，C1/C2 在晶振两侧 | 待验证 |
| mcu-crystal-load-001 | C1=C2=2×(CL−Cs)，CL 查规格书 | 待验证（依赖晶振 CL） |
| mcu-reset-001 | NRST 10k 上拉 + 100nF + 按键跨 NRST–GND | 待验证 |
| mcu-boot-001 | BOOT0 10k 下拉 + 按键/跳帽拉高 | 待验证 |
| mcu-decoupling-001 | 每 VDD 独立 100nF ≤2mm + 入口 10μF | 待验证 |
| mcu-power-decoupling-001 | ESD 靠入口，10μF+0.1μF，星形分支，地过孔 | 待验证 |
| mcu-analog-power-001 | VDDA 经 FB1 + 100nF+1μF，单点共地 | 待验证（若用 ADC） |
| mcu-swd-001 | SWDIO/SWCLK/VCC/GND/NRST 到排针，≤50mm | 待验证 |
| mcu-unused-pin-001 | 固件配置未用 GPIO 为输出低/上下拉 | 待固件确认 |
| mcu-ground-via-001 | 芯片底部 ≥9 地过孔，地焊盘充分接触铜皮 | 待验证 |
| usb-cc-resistor-001 | CC1/CC2 各独立 5.1kΩ 下拉 | 待验证 |
| power-input-protection-001 | J1→F1→D1(TVS)→D2(ESD)→后级，D1≤5mm | 待验证 |
| mcu-power-trace-001 | 主电源 ≥25mil，VDD3P3 ≥20mil，换层 ≥2 过孔 | 待验证 |
| power-trace-width-001 | 按 1A→25mil，1.5 倍余量 | 待验证 |
| power-ground-plane-001 | 四层，L2 完整地，禁跨分割 | 待验证 |

---

## 9. 会话记录与日志（待执行）

```bash
lceda-pro session list
lceda-pro session close --session <id>
```

日志保存到 `/work/pcb/ch32v203_min/logs/`。**当前无会话可记录。**

---

## 10. 结论与阻塞项

**阻塞项（必须解决后才能继续）**：
1. lceda-pro 客户端端点不可达 → 无法执行任何 invoke；
2. 无法查询立创贴片库库存 → 所有立创编号"待核实"，**不得宣称有库存**；
3. 晶振 CL 值未确认 → 负载电容容值待定；
4. 未运行 DRC → 无 DRC 结果；
5. 未导出 → 无 Gerber/BOM/坐标文件。

**下一步**：在客户端可用环境执行第 1 步 `doctor`，确认连接后按第 2–9 步顺序执行，并将每步真实返回填入本报告对应"待执行"位置。
