---
id: mcu-power-decoupling-001
scene: mcu
tags: [去耦电容, ESD, 电源输入]
priority: high
source: 资料提炼：esp32c3-pcb-layout-excerpt.md（20261222-015737，deepseek-chat）
citation: Place them close to the power input. Add a 10 µF capacitor before the power trace enters the chip. You can also add a 0.1 µF or 1 µF capacitor in parallel. After that, the power trace can branch out in a star-shaped layout to reduce coupling between different power pins.
---

## 规则

ESD 保护二极管必须靠近电源输入端放置；电源走线进入芯片前必须添加 10 µF 电容，并可并联 0.1 µF 或 1 µF 电容，之后电源走线以星形布局分支以减小不同电源引脚间的耦合；其余电源引脚应放置合适的去耦电容，并在电容地焊盘附近添加地过孔以保证短回流路径。

## 正例

电源入口处紧邻放置 ESD 二极管，入口走线先经过 10 µF 电容（可并联 0.1 µF/1 µF），再以星形分支到各电源引脚；各电源引脚旁放置去耦电容，电容地焊盘旁打地过孔。

## 反例

ESD 二极管远离电源入口；电源进入芯片前无 10 µF 电容或未做星形分支；去耦电容地焊盘附近无地过孔，导致回流路径长、耦合与瞬态干扰增大。

## 检查方法

检查 ESD 二极管与电源输入端的距离；确认电源入口至芯片间存在 10 µF 电容及可选并联电容；查看电源分支是否为星形；检查每个去耦电容地焊盘附近是否有地过孔。

## 注入提示词片段

电源入口：ESD 二极管靠近输入端；进芯片前加 10 µF 电容（可并 0.1 µF/1 µF），之后星形分支；其余电源引脚放去耦电容，电容地焊盘旁加地过孔保证短回流。

## 来源

> Place them close to the power input. Add a 10 µF capacitor before the power trace enters the chip. You can also add a 0.1 µF or 1 µF capacitor in parallel. After that, the power trace can branch out in a star-shaped layout to reduce coupling between different power pins.

出自 资料提炼：esp32c3-pcb-layout-excerpt.md（20261222-015737，deepseek-chat）；提炼记录：knowledge/_extract-runs/20261222-015737-mcu。
