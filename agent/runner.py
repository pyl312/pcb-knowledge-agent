"""案例执行：选规则、组装提示词、调用模型并落盘运行记录。"""

from __future__ import annotations

import hashlib
from datetime import datetime
from pathlib import Path

from . import llm
from .config import resolve_case
from .knowledge import extract_requirement, extract_rule_ids, load_rules, Rule
from .prompt import build_prompt
from .retrieval import detect_scene, retrieve

SYSTEM_PROMPT = (
    "你是资深 PCB 设计工程师，熟悉嘉立创EDA 与量产规范。"
    "输出必须具体、可执行，给出器件型号、立创编号、走线宽度、间距等量化参数；"
    "不确定的地方明确说明，不编造型号与库存。"
)


def select_rules(case: str, k: int = 8) -> tuple[list[Rule], str | None, str]:
    """案例声明了规则 id 就按声明顺序取，否则按场景检索。"""
    case_dir = resolve_case(case)
    prompt_path = case_dir / "prompt.md"
    requirement = extract_requirement(prompt_path)
    rules = load_rules()

    declared = extract_rule_ids(prompt_path.read_text(encoding="utf-8-sig"))
    if declared:
        by_id = {rule.id: rule for rule in rules}
        missing = [rule_id for rule_id in declared if rule_id not in by_id]
        if missing:
            raise SystemExit(f"案例声明的规则不存在：{', '.join(missing)}")
        return [by_id[rule_id] for rule_id in declared], detect_scene(requirement), requirement

    scene = detect_scene(requirement)
    if scene is None:
        raise SystemExit("无法从需求中识别场景，请补充案例 prompt.md 或改用 --scene")
    return retrieve(rules, scene, requirement, k=k), scene, requirement


def build_case_prompt(case: str, mode: str = "design", knowledge: str = "on", k: int = 8) -> tuple[str, list[Rule], str | None, str]:
    if knowledge == "off":
        requirement = extract_requirement(resolve_case(case) / "prompt.md")
        scene = detect_scene(requirement)
        return build_prompt(mode, requirement, [], scene), [], scene, requirement
    rules, scene, requirement = select_rules(case, k=k)
    return build_prompt(mode, requirement, rules, scene), rules, scene, requirement


def run_case(
    case: str,
    provider: str = "deepseek",
    knowledge: str = "on",
    mode: str = "design",
    k: int = 8,
    dry_run: bool = False,
) -> Path:
    case_dir = resolve_case(case)
    text, rules, scene, requirement = build_case_prompt(case, mode=mode, knowledge=knowledge, k=k)

    group = "B" if knowledge == "on" else "A"
    stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    out_dir = case_dir / "runs" / f"{stamp}-{group}"
    out_dir.mkdir(parents=True, exist_ok=False)

    (out_dir / "prompt.md").write_text(text + "\n", encoding="utf-8")
    digest = hashlib.sha1(text.encode("utf-8")).hexdigest()[:12]

    log_lines = [
        f"# 运行记录 {stamp}-{group}",
        "",
        f"- 案例：{case_dir.name}",
        f"- 分组：{group}（{'注入知识库' if knowledge == 'on' else '不注入知识库'}）",
        f"- 模式：{mode}",
        f"- 场景：{scene or '未识别'}",
        f"- 厂商/模型：{provider} / {llm.model_name(provider)}",
        f"- 温度：0.2，max_tokens：4096",
        f"- 提示词 SHA-1（前 12 位）：{digest}",
        f"- 注入规则：{', '.join(rule.id for rule in rules) or '无'}",
        f"- 时间：{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
        "",
    ]

    if dry_run:
        log_lines += ["## 状态", "", "dry-run：仅生成提示词，未调用模型。", ""]
    else:
        response = llm.chat(provider, SYSTEM_PROMPT, text)
        (out_dir / "response.md").write_text(response + "\n", encoding="utf-8")
        log_lines += [
            "## 调用",
            "",
            f"命令：python -m agent run --case {case_dir.name} --model {provider} --knowledge {knowledge} --mode {mode}",
            "",
            "## 结果",
            "",
            f"模型返回 {len(response)} 字符，已写入 response.md。",
            "",
        ]

    (out_dir / "run-log.md").write_text("\n".join(log_lines), encoding="utf-8")
    return out_dir
