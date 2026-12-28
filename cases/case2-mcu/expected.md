# 案例 2 预期结果与检查清单

> 来源条目列已于 2026-12-28 回填定稿（M15 无对应知识条目，由 `getByLcscIds` 真机核验流程保证）。首轮 A/B（`runs/20261228-193831-A`、`runs/20261228-193844-B`）使用场景检索 top-8，存在漏召回，仅作流程验证；回填后 B 组按 `prompt.md` 声明的规则 id 全量注入并重采。

## 一、预期产物

| 产物 | 要求 |
|---|---|
| 原理图 | USB-C 供电、3.3V LDO、MCU 全部电源脚、晶振、复位、BOOT、SWD 完整 |
| PCB | 已完成布局布线，无飞线 |
| DRC | 0 错误（警告逐条说明） |
| BOM | 每颗器件含立创编号（C 开头），贴片库有库存 |
| Gerber / 坐标文件 | 已导出，可直接下单 |

## 二、规范检查清单（15 项）

判定取值：符合 / 不符合 / 不适用。

| 编号 | 检查项 | 判定标准 | 来源条目 |
|---|---|---|---|
| M1 | 晶振位置 | 12MHz 晶振距 MCU 对应引脚 ≤10mm | mcu-crystal-001、mcu-crystal-layout-002 |
| M2 | 晶振包地 | 晶振及负载电容周围有地铜包围，地过孔就近 | mcu-crystal-001、mcu-ground-via-001 |
| M3 | 晶振下方净空 | 晶振正下方不走线、不铺其他网络铜皮 | mcu-crystal-layout-002 |
| M4 | 负载电容 | 按晶振规格书选型，就近接地，走线短于 5mm | mcu-crystal-load-001 |
| M5 | 复位电路 | 复位脚有 100nF 去耦与上拉，按键接地，走线短 | mcu-reset-001 |
| M6 | BOOT 配置 | BOOT0 有下拉电阻（默认从 Flash 启动） | mcu-boot-001 |
| M7 | 每脚去耦 | 每个 VDD 引脚一颗 100nF，≤2mm | mcu-decoupling-001、mcu-power-decoupling-001 |
| M8 | VDDA 处理 | VDDA 经磁珠/电感隔离，配 100nF + 1μF | mcu-analog-power-001 |
| M9 | SWD 接口 | SWDIO、SWCLK、3.3V、GND 四线齐全并引出排针 | mcu-swd-001 |
| M10 | 未用引脚 | 未用 IO 不悬空（软件配置或硬件接地/上拉） | mcu-unused-pin-001 |
| M11 | USB-C CC 电阻 | CC1、CC2 各 5.1kΩ 下拉（UFP 受电角色） | usb-cc-resistor-001 |
| M12 | VBUS 保护 | 入口保险丝 ≥1.5 倍工作电流 + TVS ≤5mm | power-input-protection-001 |
| M13 | 3.3V 主干线宽 | 按 1A、1.5 倍余量取 ≥25mil | mcu-power-trace-001、power-trace-width-001 |
| M14 | 地平面完整性 | 有完整地平面，晶振与去耦区域不跨分割 | power-ground-plane-001、mcu-ground-via-001 |
| M15 | 器件可得性 | 所有器件含立创编号且在贴片库有库存 | 无知识条目；由 `lib_Device.getByLcscIds` 真机核验编号，库存以商城查询为准 |

## 三、统计方法

```
违反项数 = 15 项中"不符合"的数量
下降比例 = (A 组违反项数 − B 组违反项数) / A 组违反项数 × 100%
```

达标线：下降比例 ≥50%（G3）。

## 四、注意事项

- M1–M15 判定均需证据（截图或测量值），写入 `ab-report.md`；
- 晶振频率、MCU 型号以提示词原文为准，不得在实施中替换器件；
- 若某检查项因设计选择确实不适用，必须写明原因。
