# PCB 设计任务（PCB-K Agent）

## 一、需求

做一块 USB-C 5V 输入、3.3V/500mA 输出的 LDO 电源板，四层板，BOM 全部使用立创贴片库有货器件。

场景识别：power

## 二、知识库

本次不注入知识库（A 组基线设置）。

## 四、工具真实能力（必读，禁止编造）

`lceda-pro` 实际可用的命令只有：

- `doctor`：探测端点与连接状态；
- `open --path <工程> [--headless true]`：打开 .eprj/.eprj2/.eprj3 工程并返回 session id；
- `session list|close|abort`：会话管理；
- `invoke --session <id> (--code <js> | --code-file <file>) [--args <json>]`：在编辑器命令空间执行 JS；
- `functions`：列出会话已注册的扩展函数；
- `doc api|external|format`：查询编辑器 API 文档；
- `format validate <file>`：校验 .esch2/.epcb2 等格式数据；
- `mode query|switch`、`stop`、`activate`。

约束：

1. 不存在 `project create`、`pcb route`、`export gerber` 之类子命令，禁止编造；完整帮助见 `agent/cli_reference.md`。
2. 原理图与 PCB 的创建、修改、DRC、导出都必须通过 `invoke` 调用 eda 命名空间 API；方法名不确定时先查 `doc api`。
3. 无法访问客户端时，只输出"待执行"的 invoke 脚本与判定标准，不得虚构命令返回、DRC 结果或库存状态。

## 五、执行流程（按序完成，每步保留命令与结果）

1. lceda-pro doctor 确认端点连接正常
2. 创建或打开工程（纯英文短路径目录）
3. 生成原理图并完成器件选型，全部核对立创编号与贴片库库存
4. 创建 PCB、导入变更、完成布局布线
5. 运行 DRC 直至 0 错误
6. 导出 Gerber、BOM、坐标文件
7. 对照规范清单逐项自查，输出规范符合度报告
8. 保存会话记录与命令日志，用于复现与对照

## 六、输出要求

- 每完成一步输出：命令、关键返回、产物路径；
- 器件必须提供立创编号，并确认贴片库有库存；
- 最终给出 DRC 结果与 BOM 摘要。
