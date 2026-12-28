# 案例 3：USB-C 设备接口电路

## 一、需求提示词（A/B 两组完全相同，不得改写）

```
做一块 USB-C 设备接口电路板，含 ESD 防护、CC 电阻配置、VBUS 保护，与主控通过排针连接。
```

## 二、运行前置条件

1. 嘉立创EDA 专业版 4.1.70+ 已登录，`lceda-pro doctor` 返回端点正常；
2. 工程目录使用纯英文短路径（如 `D:\pcb\case3`）；
3. 模型 API Key 已通过环境变量注入，不写入工程或日志；
4. 温度、最大 token 等参数固定并记录在 `run-log.md`。

## 三、A/B 分组设置

| 项目 | A 组（基线） | B 组（知识库增强） |
|---|---|---|
| 模型与版本 | 同一模型、同一版本 | 同一模型、同一版本 |
| 需求提示词 | 上文原文 | 上文原文 |
| 生成参数 | 固定温度，固定 token 上限 | 同 A 组 |
| 知识库注入 | 不注入 | 注入 `knowledge/usb` 相关条目（M4 完成后确定清单） |
| 运行次数 | 3 次取中位 | 3 次取中位 |

> 说明：`knowledge/usb` 条目已于 2026-12-28 补齐（8 条），并在下方声明 B 组全量注入的规则 id；A/B 数据按声明清单采集。

### B 组声明注入的规则 id（共 11 条，runner 按声明全量注入，不做 top-8 截断）

```
usb-diff-length-001
usb-diff-impedance-001
usb-diff-routing-001
usb-esd-001
usb-cc-resistor-001
usb-vbus-cap-001
usb-shield-ground-001
power-input-protection-001
power-trace-width-001
mcu-power-trace-001
power-ground-plane-001
```

- USB 8 条中优先级为 low 的"共模电感"条目（非必需、可选项）不注入；
- U13（排针定义/丝印）与 U15（器件可得性）无知识条目，分别由网络核验与真机库核验保证；
- 注入条件变更必须在 `ab-report.md` 中披露，不得与其他口径的轮次混算中位。

## 四、执行顺序

1. 创建工程（四层板，英文路径）；
2. 原理图：USB-C 连接器 → ESD → CC 电阻 → VBUS 保护 → 排针；
3. 选型：核对立创编号与贴片库库存；
4. PCB：连接器边沿放置 → ESD 就近 → 差分对布线与阻抗 → 铺铜；
5. DRC 至 0 错误；
6. 导出 Gerber、BOM、坐标文件；
7. 按 `expected.md` 清单逐项自查。

## 五、产物存放

| 文件 | 说明 |
|---|---|
| `run-log.md` | 运行命令、模型版本、参数、日志摘要 |
| `ab-report.md` | A/B 违反项统计与对比结论 |
| `artifacts/` | 原理图、PCB、Gerber、BOM、坐标文件、DRC 报告 |
