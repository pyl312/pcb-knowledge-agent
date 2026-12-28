# PCB-K Agent — 知识库增强的 PCB 设计 Agent

参赛话题：#嘉立创EDA AI生态热身赛

> 赛事：「AI 驱动硬件开发 — 工具生态热身赛」
> 赛道：AI Agent 赛道 / 独立 Agent
> 上方话题为赛事统一参赛话题，按提交要求完整保留，请勿删改。

> 当前状态：**三个案例均已真机建板并完成 A/B 评估**。知识库 34 条（power 14 / mcu 12 / usb 8，含 4 条由 `agent extract` 从公开资料提炼并带 citation 的条目）；案例 1、案例 2 均已通过 `lceda-pro invoke` 真实建板并 DRC 0 违规（案例 2：22 器件、71 引脚网表 0 不符、12/12 网络布通）；文本级 A/B：案例 1 下降 100%，案例 2 共 4 轮（首轮 top-8 为 25% 仅验证流程；第 2–4 轮按声明 16 条规则注入，同口径 3 次中位 A 9 项/B 2 项不符合，下降 77.8%），案例 3（USB-C 接口板）同口径 3 轮中位 A 9/B 4，下降 55.6%，均达 50% 线；案例 3 已真机建板（9 器件、网表 0 不符、7/7 网络布通、DRC 0 违规，未铺铜）。剩余共性缺口：参数定值（晶振 CL、工作电流）、立创编号/库存核验、排针针序丝印、物理叠层参数、Gerber/BOM 导出、人工复核与演示视频尚未完成，详见 [docs/limitations.md](docs/limitations.md) 与 [docs/acceptance.md](docs/acceptance.md)。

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
│   └── recipes/          # invoke 建板脚本（JS，在编辑器命令空间执行）
├── knowledge/            # 知识库条目（Markdown + YAML 前置元数据）
│   ├── _template.md      # 规范条目模板
│   ├── _sources/         # AI 提炼所用的原始资料摘录（含出处）
│   ├── _extract-runs/    # 提炼记录（提示词、模型回复、写入清单）
│   ├── power/
│   ├── mcu/
│   └── usb/
├── cases/                # 3 个测试案例（输入、BOM、预期、对比报告、运行日志）
│   ├── case1-ldo/
│   ├── case2-mcu/
│   └── case3-usb/
├── reports/              # A/B 对比报告
├── docs/                 # 目标验收表、模型验证记录、兼容性说明
└── scripts/              # 一键运行脚本
```

每个案例目录约定包含：`prompt.md`（输入提示词）、`expected.md`（预期结果与检查清单）、`bom.json`（invoke 建板的器件与网络）、`ab-report.md`（A/B 对比）、`runs/`（模型运行记录）、`invoke-runs/`（真实客户端建板记录）。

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

> 依赖 Python 标准库，无需 `pip install`。`lceda-pro` 不在 PATH 时，用环境变量 `LCEDA_PRO_EXE` 指定路径。

1. 启动并登录嘉立创EDA专业版，确认端点正常：

```powershell
python -m agent doctor
```

2. 校验知识库结构：

```powershell
python -m agent selfcheck
```

3. 检索某个案例要注入的规范，并生成设计提示词：

```powershell
python -m agent retrieve --case cases/case1-ldo
python -m agent prompt --case cases/case1-ldo --out cases/case1-ldo/runs/prompt.md
```

4. 跑一次 A/B 对照（需要 `DEEPSEEK_API_KEY`）：

```powershell
python -m agent run --case cases/case1-ldo --knowledge off --model deepseek
python -m agent run --case cases/case1-ldo --knowledge on  --model deepseek
python -m agent audit --case cases/case1-ldo --model deepseek --a <A>.json --b <B>.json --b-rules <规则id...>
```

5. 从资料文本用 AI 提炼新规范条目（需要模型 API Key）：

```powershell
python -m agent extract --source knowledge/_sources/esp32c3-pcb-layout-excerpt.md --scene mcu --dry-run  # 先看提炼提示词
python -m agent extract --source knowledge/_sources/esp32c3-pcb-layout-excerpt.md --scene mcu --max 4     # 真实调用模型
```

`extract` 把模型回复解析为条目、按模板渲染后用现有校验器回读检查，合规的写入 `knowledge/<scene>/`；每条写入 `source`（资料文件名 + 时间 + 模型）与 `citation`（逐字原文引用），并核查 citation 是否真的出现在资料原文里（结果记入 `knowledge/_extract-runs/<时间>/run-log.md`）。重复 id 自动加序号，不合规条目丢弃并记录原因。加 `--from-response <文件>` 可回放已保存的模型回复而不调用模型。

6. 让 Agent 在真实客户端里建板（需要客户端已登录）：

```powershell
python -m agent build --case cases/case1-ldo --dry-run   # 先看计划，不动客户端
python -m agent build --case cases/case1-ldo             # 新开无头会话真实执行
```

`build` 依次执行 `ensure_project → ensure_schematic → place_parts → wire_nets → verify_netlist → sync_pcb → board_outline → stackup → layout_route → drc`，每一步都是 `agent/recipes/*.js` 在编辑器命令空间里的真实调用；结果写入 `cases/<案例>/invoke-runs/<时间>/`：

- `plan.md`：步骤、器件清单、网络清单；
- `results.json`：每步 invoke 原始回包；
- `run-log.md`：事实核对与"未覆盖项"。

`agent/recipes/` 里另有 `probe.js`（只读探查当前会话的工程与文档）和 `open_project.js`（按工程 UUID 重新打开），用于排障。

输入由 `cases/<案例>/bom.json` 描述（位号、立创编号、坐标、网络与引脚、板框矩形、铜箔层数）。案例 1 实测（[run-log](cases/case1-ldo/invoke-runs/20261211-165815/run-log.md)）：7 器件、24 引脚网络比对 0 不符、自动布局 7/7、布线 5/5、DRC 0 违规；案例 2 实测（[run-log](cases/case2-mcu/invoke-runs/20261228-193206/run-log.md)）：22 器件（CH32V203C8T6 等，编号均经立创库核实）、71 引脚 0 不符、自动布局 22/22、布线 12/12、DRC 0 违规。两案例物理叠层参数、Gerber/BOM/坐标文件导出仍未完成；案例 2 尚未做铺铜与晶振区物理约束，详见 [docs/limitations.md](docs/limitations.md)。

## 六、知识库格式

每条规范为「Markdown + YAML 前置元数据」的单文件，模板见 [knowledge/_template.md](knowledge/_template.md)。

字段约定：`id`、`scene`（power / mcu / usb）、`tags`、`priority`、`source`；正文固定四段：规则、正例、反例、检查方法，另附注入提示词片段。经 `extract` 提炼的条目另含 `citation`（原文引用）与「来源」章节，便于人工复核。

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
