# 案例 2：MCU 最小系统

## 一、需求提示词（A/B 两组完全相同，不得改写）

```
做一块 CH32V203C8T6 最小系统板，12MHz 晶振、SWD 调试口、复位与 BOOT 按键，USB-C 供电。
```

## 二、运行前置条件

1. 嘉立创EDA 专业版 4.1.70+ 已登录，`lceda-pro doctor` 返回端点正常；
2. 工程目录使用纯英文短路径（如 `D:\pcb\case2`）；
3. 模型 API Key 已通过环境变量注入，不写入工程或日志；
4. 温度、最大 token 等参数固定并记录在 `run-log.md`。

## 三、A/B 分组设置

| 项目 | A 组（基线） | B 组（知识库增强） |
|---|---|---|
| 模型与版本 | 同一模型、同一版本 | 同一模型、同一版本 |
| 需求提示词 | 上文原文 | 上文原文 |
| 生成参数 | 固定温度，固定 token 上限 | 同 A 组 |
| 知识库注入 | 不注入 | 注入下列与 M1–M15 来源映射对应的条目（2026-12-28 定稿） |
| 运行次数 | 3 次取中位 | 3 次取中位 |

B 组注入条目（与 `expected.md` 来源列一一对应，按声明 id 全量注入，不再依赖 top-k 检索）：

- `mcu-crystal-001`
- `mcu-crystal-layout-002`
- `mcu-crystal-load-001`
- `mcu-reset-001`
- `mcu-boot-001`
- `mcu-decoupling-001`
- `mcu-power-decoupling-001`
- `mcu-analog-power-001`
- `mcu-swd-001`
- `mcu-unused-pin-001`
- `mcu-ground-via-001`
- `usb-cc-resistor-001`
- `power-input-protection-001`
- `mcu-power-trace-001`
- `power-trace-width-001`
- `power-ground-plane-001`

> 首轮（2026-12-28 19:38）使用场景检索 top-8，漏注入 VDDA/未用引脚/VBUS 保护/线宽/地平面条目，仅作流程验证；清单定稿后按上表声明 id 重采，最终统计以 3 次取中位为准。M15 无知识条目，靠真机库核验保证。

## 四、执行顺序

1. 创建工程（建议四层板，英文路径）；
2. 原理图：USB-C 供电 → 3.3V LDO → MCU → 晶振 → 复位/BOOT → SWD；
3. 选型：全部核对立创编号与贴片库库存；
4. PCB：导入变更 → MCU 居中布局 → 晶振就近 → 去耦就近 → 布线 → 铺铜；
5. DRC 至 0 错误；
6. 导出 Gerber、BOM、坐标文件；
7. 按 `expected.md` 清单逐项自查。

## 五、产物存放

| 文件 | 说明 |
|---|---|
| `run-log.md` | 运行命令、模型版本、参数、日志摘要 |
| `ab-report.md` | A/B 违反项统计与对比结论 |
| `artifacts/` | 原理图、PCB、Gerber、BOM、坐标文件、DRC 报告 |
