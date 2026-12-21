---
id: mcu-crystal-layout-002
scene: mcu
tags: [晶振, 时钟走线, 地平面]
priority: high
source: 资料提炼：esp32c3-pcb-layout-excerpt.md（20261222-015737，deepseek-chat）
citation: The crystal should be placed far from the clock pin to avoid interference on the chip. The gap should be at least 2.0 mm.
---

## 规则

晶振必须远离时钟引脚放置，间距至少 2.0 mm；时钟输入/输出走线禁止打过孔；与晶振串联的元件应靠近芯片侧放置，外部匹配电容应放在晶振两侧（优选时钟走线末端）且不直接连接串联元件；晶振下方禁止走高频数字信号线（最好不走任何信号线），晶振周围应保证完整、干净的大面积地平面，并远离大电感等磁性元件。

## 正例

晶振与时钟引脚间距 ≥2.0 mm，时钟走线全程无过孔；串联元件紧靠芯片侧，匹配电容置于晶振两侧且地焊盘靠近晶振地焊盘；晶振下方无信号走线，周围铺完整地铜并远离大电感。

## 反例

晶振距时钟引脚小于 2.0 mm；时钟走线打过孔换层；晶振下方走高频数字信号线；晶振附近放置大电感等磁性元件或地平面不完整，导致时钟干扰与射频性能下降。

## 检查方法

测量晶振与时钟引脚间距是否 ≥2.0 mm；检查时钟输入/输出走线是否有过孔；查看晶振下方及周围是否有信号走线、地平面是否完整；确认晶振附近无大电感等磁性元件。

## 注入提示词片段

晶振距时钟引脚 ≥2.0 mm；时钟走线禁止过孔；串联元件靠芯片侧，匹配电容放晶振两侧且不直连串联元件；晶振下方禁走高频数字线（最好无信号线），周围完整地平面并远离磁性元件。

## 来源

> The crystal should be placed far from the clock pin to avoid interference on the chip. The gap should be at least 2.0 mm.

出自 资料提炼：esp32c3-pcb-layout-excerpt.md（20261222-015737，deepseek-chat）；提炼记录：knowledge/_extract-runs/20261222-015737-mcu。
