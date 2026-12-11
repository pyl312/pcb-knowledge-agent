# 兼容性限制与已知边界

> 如实记录未通过项与本项目的能力边界。本文件在实测推进过程中持续补充，不隐瞒失败项。

## 一、本期明确不做

| 项目 | 说明 |
|---|---|
| 高速板 SI/PI 仿真 | 不含阻抗扫描、眼图、电源噪声仿真 |
| 热仿真 | 不做结温仿真，仅按经验规则检查散热焊盘与铜皮 |
| SPICE 仿真闭环 | CLI 暂不支持，仿真仅作手动演示，不进入自动化流程 |
| 模型训练/微调 | 只做检索增强（RAG），不改动模型权重 |
| 全自动交付 | AI 生成的网表保留人工复核环节，不宣称全自动无误 |

## 二、模型兼容性限制

> 多模型实测后按厂商逐条填写。未通过的原因必须具体到步骤与报错。

| 厂商 | 结论 | 限制说明 | 实测日期 |
|---|---|---|---|
| DeepSeek | 待测 |  |  |
| MiniMax | 待测 |  |  |
| Claude | 待测 |  |  |

## 三、其他已知限制

1. **CLI 会话稳定性**：`lceda-pro` 长会话可能断开，需保留逐步命令脚本并可重入；
2. **工程路径**：仅支持纯英文短路径，中文路径或过深目录会导致命令失败；
3. **知识库覆盖**：v1 只覆盖电源、MCU 最小系统、USB 接口 3 类场景，其他场景（射频、电机驱动、高速总线）无规范注入，效果不保证；
4. **器件可得性**：立创贴片库库存随时间和地区变化，BOM 可下单性以实测当日的库存查询结果为准；
5. **对照组可比性**：LLM 输出存在随机性，同一提示词多次结果不同，统计采用 3 次取中位，仍可能存在偏差；
6. **模型会编造 CLI 子命令**：实测 DeepSeek 在未提供命令清单时，会输出 `lceda-pro project create`、`pcb route` 等不存在的子命令。真实 CLI 只提供 `open / session / invoke / doc / format validate / doctor` 等。缓解措施是在提示词中注入 `--help` 原文，并要求所有操作只通过 `invoke` 执行。**已实施（2026-12-11）**：命令快照见 `agent/cli_reference.md`，重跑后两组不再编造子命令；客户端升级后需重新采集该快照；
7. **方案文本 ≠ 产物**：当前 A/B 对照先评估"设计方案是否覆盖规范"，不等同于 PCB 产物验收；G3 的最终数据必须在真实 `.eprj3` 工程上重新判定。

## 四、invoke 建板链路（2026-12-11 实测）

`python -m agent build --case cases/case1-ldo` 已在真实客户端跑通：建工程 → 建原理图 → 放置 7 个器件 → 24 个引脚引出短线 → 回读网表比对 → PCB 导入变更 → 建板框 → 自动布局 7/7 → 自动布线 5/5 → DRC `passed=true`（0 违规）。以下限制均来自实测回包，不得省略：

1. **只能在线模式**：本机 `lceda-pro mode query` 返回 `ONLINE`，而在线模式不可切换；工程建在账号云端，不会生成本地 `.eprj3` 目录，因此仓库里只有 invoke 原始回包与 `invoke-runs/<时间>/` 记录，没有可直接打开的工程文件；
2. **工程名必须唯一**：`dmt_Project.createProject` 遇到同名工程直接返回空 UUID（不报错），表现为"静默失败"。`build` 会在友好名后追加时间戳规避，但重复清理工程仍需手动处理；
3. **新会话需预热**：`open` 返回后立即调用 `createProject` 会连续返回空 UUID，脚本里用 2 s 预热 + 最多 4 次重试解决；
4. **连线只是网络名连通**：`sch_SourcePrimitiveWire.add` 只画了 40mil 引出短线，靠同名网络完成电气连通；未按信号流向布局，未做完整走线，网表比对只证明引脚归属于预期网络；
5. **没有板框时布局/布线会挂起**：实测未建板框直接调 `pcb_Document.autoLayout()` / `autoRouting()`，120–600 s 均不返回；先在板框层（11）用 `pcb_PrimitivePolyline.create` 画闭合矩形后，布局 2.5 s、布线 17 s 完成（7 个器件、5/5 网络）。这是本次最关键的踩坑，`layout_route` 脚本会先检查板框再执行；
6. **四层只落实了图层，物理叠层参数写不进**：`pcb_Layer.setTheNumberOfCopperLayers(4)` 后 Top/Bottom/Inner1(15)/Inner2(16) 启用且内层可创建走线，自动布线用 `layers:[1,2,15,16]`；但物理叠层（板厚/介质/阻抗）写入接口 `savePhysicalStackingConfiguration` 是 @alpha、调用返回 false，`getStackup()` 始终只显示 2 铜层，板厚/介质/阻抗未能通过 API 配置。注意图层列表始终返回全部 32 层，须按 `layerStatus===1` 过滤才是真正的启用铜层；
7. **首次布线常留断连，须清线重布**：`autoRouting` 首次返回 success 但 DRC 仍报 Connection Error（实测 2 个 VIN 焊盘断连）；**不 clear 直接重布无效**（返回 `successNetsCount=0`，布线器认为已布通），必须 `pcb_Document.clearRouting()` 后重布才能消除。`layout_route` 已内置"布→DRC 复查→清线重布"闭环。另外四层板时 `layers` 必须包含内层，只用 `[1,2]` 容易布不通；
8. **导出被对话框阻断**：`sys_FileSystem.saveFile` 会弹系统保存对话框，无头会话无法交互，因此 Gerber/BOM/坐标文件均未导出；`pcb_ManufactureData.getGerberFile` 可拿到文件对象，但落盘仍卡在同一步；
9. **库存在性 ≠ 有货**：`lib_Device.getByLcscIds` 只能确认立创库里有该编号及封装，不返回库存与价格；"贴片库有货"必须在立创商城页面人工确认；
10. **会话会堆积**：每次 `build` 默认新开无头会话（`origin=cli`），需要时用 `lceda-pro session close --session <id>` 清理，或复用 `--session`；被布线任务卡住的会话必须丢弃，不能继续复用。
