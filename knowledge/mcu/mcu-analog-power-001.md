---
id: mcu-analog-power-001
scene: mcu
tags: [VDDA, 模拟电源, 磁珠, 滤波]
priority: medium
source: 通用硬件设计规范（整理）
---

## 规则

使用 MCU 内部 ADC/DAC 时，模拟电源 VDDA/VREF 应与数字 VDD 隔离滤波：经磁珠（如 600Ω@100MHz）或 0Ω 电阻从 VDD 引入，就近接 100nF 与 1μF 去耦到地；模拟地与数字地在芯片附近单点相连。禁止 VDDA 直接挂在噪声大的数字电源上而不做滤波。

## 正例

VDD 经磁珠 BLM18 到 VDDA，VDDA 就近接 100nF+1μF，AGND 与 GND 在芯片下方单点共地，ADC 采样稳定、噪声小。

## 反例

VDDA 直接连到带开关纹波的数字 3.3V 且无磁珠无去耦，ADC 读数跳动大、精度严重下降。

## 检查方法

确认 VDDA 与 VDD 之间有磁珠/0Ω 及 100nF+1μF 去耦；检查模拟地与数字地的单点连接；实测 ADC 噪声是否符合要求。

## 注入提示词片段

用 ADC/DAC 时 VDDA 经磁珠/0Ω 从 VDD 引入并就近 100nF+1μF 去耦；模拟地与数字地单点共地；禁止 VDDA 直接挂数字电源不滤波。
