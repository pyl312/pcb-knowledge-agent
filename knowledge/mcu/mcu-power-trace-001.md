---
id: mcu-power-trace-001
scene: mcu
tags: [电源走线, 线宽, 四层板]
priority: high
source: 资料提炼：esp32c3-pcb-layout-excerpt.md（20261222-015737，deepseek-chat）
citation: The width of the main power traces should be no less than 25 mil. The width of VDD3P3 power traces should be no less than 20 mil. The recommended width of other power traces is 10 mil. Ensure the power traces are surrounded by ground copper.
---

## 规则

主电源走线宽度不得小于 25 mil，VDD3P3 电源走线宽度不得小于 20 mil，其他电源走线推荐宽度为 10 mil；电源走线应尽量布在内层（非地平面层）并通过过孔连接芯片引脚，主电源走线换层时至少使用 2 个过孔，其他电源走线过孔钻孔直径不得小于电源走线宽度，且电源走线周围应被地铜包围。

## 正例

四层板中，主电源走线在内层以 ≥25 mil 宽度布线，VDD3P3 走线 ≥20 mil，其他电源走线约 10 mil；换层处主电源使用 2 个以上过孔，过孔钻孔直径不小于对应走线宽度，走线两侧及周围铺满地铜。

## 反例

主电源走线宽度小于 25 mil 或 VDD3P3 小于 20 mil；电源走线换层仅用单个过孔或过孔钻孔直径小于走线宽度；电源走线周围无地铜包围，导致载流能力不足、压降增大或耦合干扰。

## 检查方法

在 PCB 工具中测量主电源走线、VDD3P3 走线及其他电源走线的实际宽度；统计主电源换层处的过孔数量并测量过孔钻孔直径；检查电源走线所在层及周围地铜包围情况。

## 注入提示词片段

电源走线：主电源 ≥25 mil，VDD3P3 ≥20 mil，其他电源推荐 10 mil；尽量走内层（非地层），换层主电源至少 2 个过孔，过孔钻孔直径 ≥ 走线宽度，电源走线周围用地铜包围。

## 来源

> The width of the main power traces should be no less than 25 mil. The width of VDD3P3 power traces should be no less than 20 mil. The recommended width of other power traces is 10 mil. Ensure the power traces are surrounded by ground copper.

出自 资料提炼：esp32c3-pcb-layout-excerpt.md（20261222-015737，deepseek-chat）；提炼记录：knowledge/_extract-runs/20261222-015737-mcu。
