# PCB-K Agent — 知识库增强的 PCB 设计 Agent

> 赛事：「AI 驱动硬件开发 — 工具生态热身赛」
> 赛道：AI Agent 赛道 / 独立 Agent
> 统一话题：`#嘉立创EDA AI生态热身赛`

> 当前状态：**立项与基建阶段（M1）**。仓库骨架已建立，知识库与测试结果尚未产出，README 中的验收数据将在对应里程碑完成后的实测中填写，不作预先宣称。

## 一、项目简介

通用大模型配合 `lceda-pro` CLI 已能完成从原理图到 Gerber 的完整流程，但裸模型画板时普遍出现"外行错误"：去耦电容远离芯片引脚、晶振未包地、USB 差分线不等长、电源线宽不足、选型无立创编号等。

本项目的核心思路是：**把 PCB 设计规范转化为 AI 可检索、可注入、可核验的知识**，在每次设计前注入约束规则、产物生成后注入复核清单，并通过同模型、同需求的 A/B 对照实验，量化知识库对规范类错误的改善幅度。

## 二、目标与验收指标

| 编号 | 目标 | 验收方式 |
|---|---|---|
| G1 | 建成结构化 PCB 设计知识库 v1（电源 / MCU 最小系统 / USB 接口防护） | 条目数 ≥ 30，每条含规则、正例、反例、检查方法 |
| G2 | 完成 3 个可运行测试案例（LDO 电源、MCU 最小系统、USB 接口） | 一句需求出发生成原理图与 PCB；DRC = 0 错误；BOM 每颗料含立创编号 |
| G3 | 每案例设置"同模型、同需求、不启用知识库"对照组 | 知识库组规范违反项较对照组下降 ≥ 50%，检查项可复核 |
| G4 | 至少在 2 家模型厂商实测通过 | 同一作品版本 + 同一组样例；记录模型名称/版本、接入方式、运行命令、预期与实际结果 |
| G5 | 交付开源材料 | GitHub 公开仓库（中文 README、目标验收表、安装与复现说明）+ 演示视频 |

### 本期边界

- 不做高速板 SI/PI 与热仿真；
- 不做 SPICE 仿真自动闭环（仿真仅作手动演示）；
- 不训练/微调模型，只做检索增强（RAG）；
- AI 生成的网表保留人工复核环节，不宣称全自动无误。

## 三、仓库结构

```
pcb-knowledge-agent/
├── README.md
├── LICENSE
├── agent/                # Agent 主程序、提示词模板、CLI 封装
├── knowledge/            # 知识库条目（Markdown + YAML 前置元数据）
│   ├── _template.md      # 规范条目模板
│   ├── power/
│   ├── mcu/
│   └── usb/
├── cases/                # 3 个测试案例（输入、预期、对比报告、运行日志）
│   ├── case1-ldo/
│   ├── case2-mcu/
│   └── case3-usb/
├── reports/              # A/B 对比报告
├── docs/                 # 目标验收表、模型验证记录、兼容性说明
└── scripts/              # 一键运行脚本
```

每个案例目录约定包含：`prompt.md`（输入提示词）、`expected.md`（预期结果与检查清单）、`ab-report.md`（A/B 对比）、`run-log.md`（运行命令与日志）。

## 四、环境要求

| 类别 | 要求 |
|---|---|
| 软件 | 嘉立创EDA专业版 4.1.70+ 客户端（内含 `lceda-pro` CLI） |
| 运行时 | Python 3.10+（Agent 脚本） |
| 账号 | 嘉立创账号、GitHub 账号 |
| API | DeepSeek、MiniMax（及可选的 Anthropic Claude）API Key |

API Key 一律通过环境变量注入，**不得写入仓库或工程文件**：

```powershell
$env:DEEPSEEK_API_KEY = "<your-key>"
$env:MINIMAX_API_KEY  = "<your-key>"
```

## 五、快速开始

> Agent 主程序与一键脚本尚未实现（计划 M2 完成），以下为规划中的步骤，实现后本节将补全为可执行命令。

1. 安装并登录嘉立创EDA专业版，确认 `lceda-pro doctor` 端点连接正常；
2. 克隆本仓库并安装 Python 依赖；
3. 配置模型 API Key 环境变量；
4. 进入 `cases/caseX-*`，按 `prompt.md` 运行 Agent，产物与日志写入案例目录；
5. 对照 `expected.md` 的检查清单生成 `ab-report.md`。

## 六、知识库格式

每条规范为「Markdown + YAML 前置元数据」的单文件，模板见 [knowledge/_template.md](knowledge/_template.md)。

字段约定：`id`、`scene`（power / mcu / usb）、`tags`、`priority`、`source`；正文固定四段：规则、正例、反例、检查方法，另附注入提示词片段。

检索策略（MVP）：按 `scene` + `tags` 规则匹配，一次注入 5–8 条最相关规范；进阶阶段再引入向量检索。

## 七、测试案例

| 案例 | 需求要点 | 验收重点 |
|---|---|---|
| case1-ldo | USB-C 5V 输入、3.3V/500mA 输出的四层 LDO 电源板，BOM 全部使用立创贴片库有货器件 | 去耦位置、输入输出电容、反馈走线、散热焊盘、线宽匹配、DRC = 0 |
| case2-mcu | CH32V203C8T6 最小系统板，12MHz 晶振、SWD、复位与 BOOT 按键、USB-C 供电 | 晶振包地、复位电路、电源去耦、SWD 接口、未用引脚、DRC = 0 |
| case3-usb | USB-C 设备接口板，含 ESD 防护、CC 电阻、VBUS 保护，经排针连接主控 | 差分对等长、ESD 就近、CC 电阻、VBUS 保护、接地处理、DRC = 0 |

## 八、模型兼容性

计划接入 DeepSeek、MiniMax（保底验证）与 Anthropic Claude（扩展验证）。验证记录表与兼容性限制说明将在多模型实测完成后写入 `docs/`，未通过的厂商如实记录，不虚构结果。

## 九、许可

本项目使用 [MIT License](LICENSE)。
