"""提示词组装：设计前注入约束，产物后注入复核清单。"""

from __future__ import annotations

from .knowledge import Rule

EXECUTION_STAGES = (
    "lceda-pro doctor 确认端点连接正常",
    "创建或打开工程（纯英文短路径目录）",
    "生成原理图并完成器件选型，全部核对立创编号与贴片库库存",
    "创建 PCB、导入变更、完成布局布线",
    "运行 DRC 直至 0 错误",
    "导出 Gerber、BOM、坐标文件",
    "对照规范清单逐项自查，输出规范符合度报告",
    "保存会话记录与命令日志，用于复现与对照",
)


def _render_rule_card(rule: Rule) -> str:
    lines = [f"### {rule.id}（优先级 {rule.priority}）"]
    lines.append(f"- 规则：{rule.section('规则')}")
    lines.append(f"- 检查方法：{rule.section('检查方法')}")
    return "\n".join(lines)


def _render_constraints(rule: Rule) -> str:
    return f"- [{rule.id}] {rule.inject_text}"


TOOL_CAPABILITIES = """## 四、工具真实能力（必读，禁止编造）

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
3. 无法访问客户端时，只输出"待执行"的 invoke 脚本与判定标准，不得虚构命令返回、DRC 结果或库存状态。"""


def build_design_prompt(requirement: str, rules: list[Rule], scene: str | None) -> str:
    parts = [
        "# PCB 设计任务（PCB-K Agent）",
        "",
        "## 一、需求",
        "",
        requirement.strip(),
        "",
    ]

    if scene:
        parts += [f"场景识别：{scene}", ""]

    if rules:
        parts += [
            f"## 二、必须遵守的规范（共 {len(rules)} 条，来自项目知识库）",
            "",
            "以下每一条都是硬约束，违反任意一条即视为设计不合格：",
            "",
            "\n".join(_render_constraints(rule) for rule in rules),
            "",
            "## 三、规范详情（含正例、反例与检查方法）",
            "",
            "\n\n".join(_render_rule_card(rule) for rule in rules),
            "",
        ]
    else:
        parts += ["## 二、知识库", "", "本次不注入知识库（A 组基线设置）。", ""]

    stages = "\n".join(f"{index}. {stage}" for index, stage in enumerate(EXECUTION_STAGES, start=1))
    parts += [
        TOOL_CAPABILITIES,
        "",
        "## 五、执行流程（按序完成，每步保留命令与结果）",
        "",
        stages,
        "",
        "## 六、输出要求",
        "",
        "- 每完成一步输出：命令、关键返回、产物路径；",
        "- 器件必须提供立创编号，并确认贴片库有库存；",
        "- 最终给出 DRC 结果与 BOM 摘要。",
    ]
    return "\n".join(parts)


def build_review_prompt(rules: list[Rule]) -> str:
    rows = [
        "| 编号 | 检查项 | 判定标准 |",
        "|---|---|---|",
    ]
    for index, rule in enumerate(rules, start=1):
        standard = rule.section("检查方法").replace("\n", " ")
        rows.append(f"| K{index} | {rule.id} | {standard} |")

    return "\n".join(
        [
            "# 产物规范复核（PCB-K Agent）",
            "",
            "对照下列清单逐项检查已生成的原理图与 PCB 产物。",
            "每项判定为：符合 / 不符合 / 不适用；不符合项必须给出证据（截图、测量值或命令输出），",
            "并给出修正动作。",
            "",
            *rows,
            "",
            "## 输出格式",
            "",
            "```json",
            '{"K1": {"verdict": "符合", "evidence": "…"}, "K2": {"verdict": "不符合", "evidence": "…", "fix": "…"}}',
            "```",
            "",
            "判定完成后，对不符合项执行修正，并重新复核一次。",
        ]
    )


def build_prompt(mode: str, requirement: str, rules: list[Rule], scene: str | None) -> str:
    if mode == "design":
        return build_design_prompt(requirement, rules, scene)
    if mode == "review":
        return build_review_prompt(rules)
    raise ValueError(f"未知模式：{mode}")
