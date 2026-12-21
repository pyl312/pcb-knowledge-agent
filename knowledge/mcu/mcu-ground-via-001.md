---
id: mcu-ground-via-001
scene: mcu
tags: [接地过孔, 地平面, 芯片底部焊盘]
priority: high
source: 资料提炼：esp32c3-pcb-layout-excerpt.md（20261222-015737，deepseek-chat）
citation: The ground pad at the bottom of the chip should be connected to the ground plane through at least nine ground vias.
---

## 规则

芯片底部接地焊盘必须通过至少 9 个接地过孔连接到地平面；芯片及周围电路元件的地焊盘必须与地铜皮充分接触，禁止仅通过走线连接。

## 正例

芯片底部接地焊盘下方布置 ≥9 个接地过孔直连地平面；芯片与周边元件地焊盘直接与大面积地铜皮铺铜接触。

## 反例

芯片底部接地焊盘接地过孔少于 9 个；地焊盘仅用细走线连接到地网络而未与地铜皮充分接触，导致接地阻抗高、散热与回流变差。

## 检查方法

统计芯片底部接地焊盘上的接地过孔数量是否 ≥9；检查芯片及周边元件地焊盘与地铜皮的接触方式，确认非走线连接。

## 注入提示词片段

芯片底部接地焊盘至少 9 个接地过孔连到地平面；芯片及周边元件地焊盘必须与地铜皮充分接触，不得仅用走线连接。

## 来源

> The ground pad at the bottom of the chip should be connected to the ground plane through at least nine ground vias.

出自 资料提炼：esp32c3-pcb-layout-excerpt.md（20261222-015737，deepseek-chat）；提炼记录：knowledge/_extract-runs/20261222-015737-mcu。
