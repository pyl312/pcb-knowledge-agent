# 模型接入与兼容性验证记录

> 对应计划书第六章。同一作品版本、同一组测试样例跑所有厂商，不按厂商修改代码；只统计实测通过的厂商，同一家只计一次；未通过的厂商如实写入 [limitations.md](limitations.md)，不虚构、不冒报。

## 一、接入计划

| 厂商 | 模型 | 接入方式 | 角色 | 状态 |
|---|---|---|---|---|
| DeepSeek（深度求索） | `deepseek-chat` | 云端 API（OpenAI 兼容） | 保底验证 | 已接入：案例 1 A/B、资料提炼已实测；案例 2/3 与完整三案例验证未完成 |
| MiniMax | 以实测版本为准 | 云端 API | 保底验证 | 待接入 |
| Anthropic（Claude） | 以实测版本为准 | 云端 API / Agent 宿主 | 扩展验证 | 视预算 |

## 二、验证记录表

| 厂商 | 模型名称及版本 | 接入方式 | 测试样例 | 运行命令 | 预期结果 | 实际结果 | 是否通过 |
|---|---|---|---|---|---|---|---|
| DeepSeek | `deepseek-chat`（API 未返回更细版本号） | 云端 API（OpenAI 兼容） | 案例 1（文本级 A/B）+ ESP32-C3 资料提炼 | `python -m agent run --case cases/case1-ldo --model deepseek --knowledge off/on`；`python -m agent extract --source knowledge/_sources/esp32c3-pcb-layout-excerpt.md --scene mcu --max 4` | 方案覆盖规范、不编造子命令；提炼条目通过校验且 citation 匹配原文 | 案例 1 修复后 A 组不符合 6 项、B 组 0 项（见 `cases/case1-ldo/ab-report.md`）；提炼写入 4 条、citation 4/4 匹配（见 `knowledge/_extract-runs/20261222-015737-mcu/run-log.md`）；案例 2/3 未测 | 部分通过（案例 2/3 与 MiniMax/Claude 未测） |
| MiniMax |  |  | 案例 1/2/3 |  | DRC = 0、规范违反项 ≤5 |  |  |
| Claude |  |  | 案例 1/2/3 |  | DRC = 0、规范违反项 ≤5 |  |  |

## 三、填写要求

1. **模型名称及版本**：填 API 返回的实际模型标识（如 `deepseek-chat` 及调用日期），不写"最新版"这类模糊描述；
2. **运行命令**：可复制执行的完整命令，含工作目录与参数；
3. **预期结果**：与 `cases/caseX/expected.md` 一致的判定标准；
4. **实际结果**：DRC 错误数、规范违反项数量、失败项清单；
5. **是否通过**：通过 / 不通过（不通过需写明卡在哪一步、错误信息）；
6. 每次实测同时保存 `run-log.md` 与本表的对应行，保证可追溯。

## 四、纪律要求

- 不同厂商使用同一份代码、同一份知识库、同一组提示词；
- 温度、最大 token 等参数在测试期间固定并记录；
- 每案例每组跑 3 次取中位结果，差异写入报告；
- API Key 只通过环境变量注入，不写入仓库、日志或截图。
