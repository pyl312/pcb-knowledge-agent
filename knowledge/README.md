# 知识库说明

本目录存放结构化 PCB 设计规范，供 Agent 按场景检索并注入提示词，也是 A/B 对照实验中"规范检查清单"的来源。

## 一、目录与场景

| 目录 | 场景 | 目标条目数 | 当前 |
|---|---|---|---|
| `power/` | 电源：LDO/DC-DC 外围、去耦、载流、保护 | ≥12 | 14 |
| `mcu/` | MCU 最小系统：晶振、复位、BOOT、SWD、去耦 | ≥10 | 12 |
| `usb/` | USB 接口：差分对、ESD、CC 电阻、VBUS 保护 | ≥8 | 8 |

- `_sources/`：AI 提炼所用的原始资料摘录（含出处与抓取日期），不计入条目数；
- `_extract-runs/`：每次 `agent extract` 的提炼记录（提示词、资料快照、模型回复、写入清单、运行日志），不计入条目数。

## 二、条目格式

每个条目一个 Markdown 文件，参考 [_template.md](_template.md)：

```markdown
---
id: power-decoupling-001
scene: power
tags: [去耦电容, 电源完整性]
priority: high
source: 通用硬件设计规范（整理）
---

## 规则
## 正例
## 反例
## 检查方法
## 注入提示词片段
```

字段约定：

| 字段 | 说明 |
|---|---|
| `id` | 唯一标识，格式 `场景-主题-序号`，不可重复 |
| `scene` | 仅取 `power` / `mcu` / `usb`，与所在目录一致 |
| `tags` | 用于规则匹配检索，2–4 个中文关键词 |
| `priority` | `high` / `medium` / `low`，同分时优先注入 high |
| `source` | 规范来源；整理类写"通用硬件设计规范（整理）"，引用标准需写明标准号；提炼条目写"资料提炼：<资料文件名>（<时间>，<模型>）" |
| `citation` | 仅 `extract` 提炼条目：逐字摘自资料原文的一句关键句，供人工核对 |

正文要求：

- **规则**：一句可执行的"必须/禁止"，含可量化阈值（距离、线宽、数量）；
- **正例**：可观察的具体做法（位置、走线、过孔）；
- **反例**：常见违规做法及后果；
- **检查方法**：测量什么、看哪一层、统计什么；
- **注入提示词片段**：Agent 直接拼接进提示词的精简文本；
- **来源**（仅提炼条目）：原文引用 + 出处 + 提炼记录路径。

## 三、条目索引

### 电源场景（14 条）

| id | 主题 | 优先级 |
|---|---|---|
| power-ldo-io-cap-001 | LDO 输入/输出电容配置 | high |
| power-decoupling-001 | 芯片电源脚去耦与过孔顺序 | high |
| power-feedback-001 | 反馈采样点与走线 | high |
| power-thermal-pad-001 | 散热焊盘与铜皮 | high |
| power-trace-width-001 | 线宽与载流量 | high |
| power-ground-plane-001 | 地平面完整性与回流 | high |
| power-via-current-001 | 电源过孔载流 | medium |
| power-input-protection-001 | 输入保护（保险丝/TVS/防反接） | high |
| power-output-cap-esr-001 | 输出电容选型与降额 | medium |
| power-enable-pin-001 | EN 使能脚处理 | medium |
| power-dcdc-loop-001 | DC-DC 开关回路最小化 | high |
| power-reverse-polarity-001 | 输入防反接 | high |
| power-inductor-rating-001 | 电感额定电流与饱和 | high |
| power-creepage-001 | 爬电距离与电气间隙 | high |

### MCU 场景（12 条）

| id | 主题 | 优先级 |
|---|---|---|
| mcu-crystal-001 | 晶振布局与走线 | high |
| mcu-crystal-load-001 | 晶振负载电容计算 | medium |
| mcu-reset-001 | 复位电路上拉与按键 | high |
| mcu-swd-001 | SWD 调试接口引出 | high |
| mcu-decoupling-001 | VDD 去耦电容配置 | high |
| mcu-boot-001 | BOOT 启动电平配置 | high |
| mcu-analog-power-001 | VDDA 模拟电源滤波 | medium |
| mcu-unused-pin-001 | 未用引脚处理 | low |
| mcu-power-trace-001 | 电源走线线宽与过孔 | high |
| mcu-power-decoupling-001 | 电源入口电容与去耦过孔 | high |
| mcu-ground-via-001 | 芯片底部接地过孔数量 | high |
| mcu-crystal-layout-002 | 晶振间距与下方禁布线 | high |

后 4 条由 `python -m agent extract` 从 ESP32-C3 硬件设计指南原文提炼（2026-12-22），来源与 citation 见各条目，**未经人工审核**。

### USB 场景（8 条）

| id | 主题 | 优先级 |
|---|---|---|
| usb-diff-impedance-001 | 差分 90Ω 阻抗 | high |
| usb-diff-length-001 | 差分对内等长 | high |
| usb-esd-001 | ESD 防护器件 | high |
| usb-cc-resistor-001 | Type-C CC 下拉电阻 | high |
| usb-vbus-cap-001 | VBUS 输入电容 | high |
| usb-shield-ground-001 | 屏蔽壳接地 | medium |
| usb-diff-routing-001 | 差分对换层与拐弯 | medium |
| usb-common-mode-001 | 共模电感使用 | low |

合计 34 条（power 14 / mcu 12 / usb 8）。

## 四、检索与注入约定（MVP）

1. 按需求识别场景（power / mcu / usb），只检索对应目录；
2. 以 `tags` 命中数排序、`priority` 加权，取前 5–8 条注入，控制提示词长度；
3. 设计前注入"规则 + 注入提示词片段"；产物生成后注入"检查方法"作为自查清单；
4. 进阶阶段再引入向量检索，MVP 阶段不引入额外依赖。

## 五、新增条目流程

### 方式 A：AI 从资料提炼

```powershell
python -m agent extract --source knowledge/_sources/<资料摘录>.md --scene mcu --max 4
```

写入的条目自动带 `source`、`citation` 与「来源」章节，提炼记录保存在 `knowledge/_extract-runs/<时间>-<场景>/`。提炼后对照 `citation` 人工复核，再更新本文件索引。

### 方式 B：人工编写

1. 复制 [_template.md](_template.md)，按 `场景-主题-序号` 命名文件；
2. 填写 YAML 元数据，确保 `id` 唯一、`scene` 与目录一致；
3. 规则必须含量化阈值，检查方法必须可操作；
4. 更新本文件"条目索引"；
5. 单独提交：`feat(knowledge): add <id>`。
