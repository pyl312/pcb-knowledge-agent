---
id: mcu-swd-001
scene: mcu
tags: [SWD, 调试, 接口, 下载]
priority: high
source: 通用硬件设计规范（整理）
---

## 规则

调试/量产阶段必须引出 SWD（SWDIO、SWCLK）以及 VCC、GND，建议同时引出 NRST；这些信号应连到易插接的排针或测试点，禁止只留焊盘在板子内部难以接触的位置。SWD 走线不宜过长（≤50mm），避免与高频干扰源长距离平行走线。

## 正例

板边放 4Pin 2.54mm 排针引出 3.3V、GND、SWDIO、SWCLK，NRST 留测试点，下载器可方便插接，烧录与在线调试正常。

## 反例

SWD 只在芯片下方留了两个孤立焊盘，烧录需飞线；或 SWD 走线绕板一周长达 100mm 且紧贴开关电源，下载经常失败。

## 检查方法

确认 SWDIO/SWCLK/VCC/GND 已引出到可插接接口或测试点；测量 SWD 走线长度是否 ≤50mm；实际用下载器连接烧录一次验证。

## 注入提示词片段

引出 SWDIO/SWCLK/VCC/GND（建议加 NRST）到易插接排针或测试点；SWD 走线 ≤50mm，远离高频干扰；禁止把 SWD 留在难以接触的位置。
