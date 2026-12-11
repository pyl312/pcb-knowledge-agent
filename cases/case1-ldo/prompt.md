# 案例 1：LDO 电源模块

## 一、需求提示词（A/B 两组完全相同，不得改写）

```
做一块 USB-C 5V 输入、3.3V/500mA 输出的 LDO 电源板，四层板，BOM 全部使用立创贴片库有货器件。
```

## 二、运行前置条件

1. 嘉立创EDA 专业版 4.1.70+ 已登录，`lceda-pro doctor` 返回端点正常；
2. 工程目录使用纯英文短路径（如 `D:\pcb\case1`），避免中文与深层级；
3. 模型 API Key 已通过环境变量注入（`DEEPSEEK_API_KEY` / `MINIMAX_API_KEY`），不得写入工程或日志；
4. 温度、最大 token 等参数固定，记录在 `run-log.md`。

## 三、A/B 分组设置

| 项目 | A 组（基线） | B 组（知识库增强） |
|---|---|---|
| 模型与版本 | 同一模型、同一版本 | 同一模型、同一版本 |
| 需求提示词 | 上文原文 | 上文原文 |
| 生成参数 | 固定温度，固定 token 上限 | 同 A 组 |
| 知识库注入 | 不注入 | 注入 `knowledge/power` 中下列条目 |
| 运行次数 | 3 次取中位 | 3 次取中位 |

B 组注入条目（按 `scene=power` + `tags` 匹配，5–8 条）：

- `power-ldo-io-cap-001`
- `power-decoupling-001`
- `power-feedback-001`
- `power-thermal-pad-001`
- `power-trace-width-001`
- `power-input-protection-001`
- `power-output-cap-esr-001`
- `power-enable-pin-001`

注入时机：① 布局布线前注入"约束规则"；② 产物生成后注入"复核清单"要求自查并修正。

## 四、执行顺序

1. 创建工程（四层板，英文路径）；
2. 原理图：USB-C 入口 → 保护 → LDO → 输出；
3. 选型：全部核对立创编号与贴片库库存；
4. PCB：导入变更 → 布局布线 → 铺铜；
5. DRC 至 0 错误；
6. 导出 Gerber、BOM、坐标文件；
7. 按 `expected.md` 清单逐项自查，输出规范符合度报告。

## 五、产物存放

| 文件 | 说明 |
|---|---|
| `run-log.md` | 运行命令、模型版本、参数、日志摘要 |
| `ab-report.md` | A/B 违反项统计与对比结论 |
| `artifacts/` | 原理图、PCB、Gerber、BOM、坐标文件、DRC 报告 |
