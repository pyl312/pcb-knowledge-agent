# 规范提炼任务（PCB-K Agent）

## 一、原始资料

来源文件名：esp32c3-pcb-layout-excerpt.md

<<<资料开始>>>
<!--
来源：Espressif — ESP32-C3 Hardware Design Guidelines（PCB Layout Design）
URL：https://docs.espressif.com/projects/esp-hardware-design-guidelines/en/latest/esp32c3/pcb-layout-design.html
抓取日期：2026-12-21
说明：以下为原文摘录（逐字复制），仅供 PCB-K Agent「AI 提炼」功能实测使用。
-->

# Power Supply — Four-Layer PCB Design

- A four-layer PCB design is recommended. Whenever possible, route the power traces on the inner layers (not the ground layer) and connect them to the chip pins through vias. There should be at least two vias if the main power traces need to cross layers. The drill diameter on other power traces should be no smaller than the width of the power traces.

- The width of the main power traces should be no less than 25 mil. The width of VDD3P3 power traces should be no less than 20 mil. The recommended width of other power traces is 10 mil. Ensure the power traces are surrounded by ground copper.

- The red circles in the figure show ESD protection diodes. Place them close to the power input. Add a 10 µF capacitor before the power trace enters the chip. You can also add a 0.1 µF or 1 µF capacitor in parallel. After that, the power trace can branch out in a star-shaped layout to reduce coupling between different power pins.

- Place appropriate decoupling capacitors at the rest of the power pins. Ground vias should be added close to the capacitor's ground pad to ensure a short return path.

- The ground pad at the bottom of the chip should be connected to the ground plane through at least nine ground vias.

- The ground pads of the chip and surrounding circuit components should make full contact with the ground copper pour rather than being connected via traces.

# Crystal

The layout of the crystal should follow the guidelines below:

- Ensure a complete GND plane for the RF, crystal, and chip.

- The crystal should be placed far from the clock pin to avoid interference on the chip. The gap should be at least 2.0 mm. It is good practice to add high-density ground vias stitching around the clock trace for better isolation.

- There should be no vias for the clock input and output traces.

- Components in series to the crystal trace should be placed close to the chip side.

- The external matching capacitors should be placed on the two sides of the crystal, preferably at the end of the clock trace, but not connected directly to the series components. This is to make sure the ground pad of the capacitor is close to that of the crystal.

- Do not route high-frequency digital signal traces under the crystal. It is best not to route any signal trace under the crystal. The vias on the power traces on both sides of the crystal clock trace should be placed as far away from the clock trace as possible, and the two sides of the clock trace should be surrounded by ground copper.

- As the crystal is a sensitive component, do not place any magnetic components nearby that may cause interference, for example large inductance component, and ensure that there is a clean large-area ground plane around the crystal.
<<<资料结束>>>

## 二、目标

从上方资料中提炼最多 5 条可执行的 PCB 设计规范，归属场景：`mcu`。
资料只能支撑 1 条就只输出 1 条，不要凑数。

## 三、条目格式参考（模板）

---
id: scene-topic-001          # 唯一标识：场景-主题-序号
scene: power                 # power / mcu / usb
tags: [标签1, 标签2]          # 用于规则匹配检索
priority: high               # high / medium / low
source: 通用硬件设计规范（整理）
---

## 规则

用一句可执行的约束描述"必须/禁止"什么，包含可量化的阈值（距离、线宽、数量等）。

## 正例

描述符合规则的具体做法，尽量包含器件相对位置、走线、过孔等可观察细节。

## 反例

描述常见的违规做法及其后果，便于复核时识别。

## 检查方法

给出可操作的检查步骤：测量哪两个点、查看哪个层、统计什么数量。

## 注入提示词片段

供 Agent 在对应设计阶段直接拼接进提示词的精简约束文本。

## 四、禁止事项

- 只能依据资料原文提炼，资料没有写的数值不得臆造；无具体数值时写定性约束并注明「以芯片手册/标准为准」；
- id 必须形如 `mcu-主题-序号`（小写字母、数字、连字符，末尾三位数字），且不得与已有 id 重复；
- 已有 id：mcu-analog-power-001、mcu-boot-001、mcu-crystal-001、mcu-crystal-load-001、mcu-decoupling-001、mcu-reset-001、mcu-swd-001、mcu-unused-pin-001、power-creepage-001、power-dcdc-loop-001、power-decoupling-001、power-enable-pin-001、power-feedback-001、power-ground-plane-001、power-inductor-rating-001、power-input-protection-001、power-ldo-io-cap-001、power-output-cap-esr-001、power-reverse-polarity-001、power-thermal-pad-001、power-trace-width-001、power-via-current-001、usb-cc-resistor-001、usb-common-mode-001、usb-diff-impedance-001、usb-diff-length-001、usb-diff-routing-001、usb-esd-001、usb-shield-ground-001、usb-vbus-cap-001
- priority 只能是 high / medium / low；tags 为 2–4 个关键词；
- citation 必须逐字摘自资料原文的一句关键句（用于追溯，不得改写）；

## 五、输出格式（只输出一个 JSON 对象）

```json
{
  "entries": [
    {
      "id": "mcu-example-001",
      "scene": "mcu",
      "tags": ["关键词1", "关键词2"],
      "priority": "high",
      "rule": "必须/禁止……（含阈值）",
      "example": "正例描述",
      "counter": "反例描述",
      "check": "检查方法",
      "inject": "注入提示词片段",
      "citation": "资料原文中的一句关键句"
    }
  ]
}
```
