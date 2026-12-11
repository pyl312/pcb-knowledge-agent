"""命令行入口。"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from . import audit, lceda
from .config import SCENE_DIRS, resolve_case
from .knowledge import extract_requirement, extract_rule_ids, load_rules, validate
from .prompt import build_prompt
from .retrieval import detect_scene, retrieve


def _console() -> None:
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, ValueError):
        pass


def _select_rules(case: str, k: int) -> tuple[list, str, str]:
    case_dir = resolve_case(case)
    requirement = extract_requirement(case_dir / "prompt.md")
    rules = load_rules()

    declared = extract_rule_ids((case_dir / "prompt.md").read_text(encoding="utf-8"))
    if declared:
        by_id = {rule.id: rule for rule in rules}
        missing = [rule_id for rule_id in declared if rule_id not in by_id]
        if missing:
            raise SystemExit(f"案例声明的规则不存在：{', '.join(missing)}")
        return [by_id[rule_id] for rule_id in declared], detect_scene(requirement) or "", requirement

    scene = detect_scene(requirement)
    if scene is None:
        raise SystemExit("无法从需求中识别场景，请用 --scene 指定（power / mcu / usb）")
    return retrieve(rules, scene, requirement, k=k), scene, requirement


def cmd_doctor(args) -> int:
    result = lceda.doctor(dry_run=args.dry_run)
    if not result.ok:
        print(f"lceda-pro 调用失败：{result.error}")
        return 1

    value = result.value
    print(f"端点：{value.get('endpoint', '未知')}")
    print(f"可执行文件：{lceda.lceda_executable()}")
    if value.get("connected"):
        print(f"连接：已连接（bridge {value.get('bridgeVersion')}）")
        return 0

    print("连接：未连接")
    print("请启动嘉立创EDA 专业版并登录账号后重试；CLI 依赖客户端进程提供端点。")
    return 2


def cmd_retrieve(args) -> int:
    rules = load_rules()
    if args.case:
        selected, scene, requirement = _select_rules(args.case, args.k)
    else:
        requirement = args.text or ""
        scene = args.scene or detect_scene(requirement)
        if scene is None:
            print("无法识别场景，请用 --scene 指定，或补充 --text")
            return 1
        selected = retrieve(rules, scene, requirement, k=args.k)

    print(f"场景：{scene}")
    print(f"命中规则：{len(selected)} 条")
    for index, rule in enumerate(selected, start=1):
        rule_text = rule.section("规则")
        print(f"{index}. {rule.id}（{rule.priority}）{'/'.join(rule.tags)}")
        print(f"   {rule_text[:110]}")
    return 0


def cmd_prompt(args) -> int:
    if args.knowledge == "off":
        selected, scene, requirement = [], "", ""
        case_dir = resolve_case(args.case)
        requirement = extract_requirement(case_dir / "prompt.md")
        scene = detect_scene(requirement) or ""
    else:
        selected, scene, requirement = _select_rules(args.case, args.k)

    text = build_prompt(args.mode, requirement, selected, scene)

    if args.out:
        target = Path(args.out)
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text + "\n", encoding="utf-8")
        print(f"已写入：{target}（{len(selected)} 条规则）")
    else:
        print(text)
    return 0


def cmd_audit(args) -> int:
    a_results = audit.load_results(args.a)
    b_results = audit.load_results(args.b)
    path = audit.render_report(
        case=args.case,
        model=args.model,
        a=a_results,
        b=b_results,
        b_rules=args.b_rules or [],
        out=Path(args.out) if args.out else None,
    )
    a_stat, b_stat = audit.summarize(a_results), audit.summarize(b_results)
    ratio = audit.decline_ratio(a_results, b_results)
    print(f"A 组不符合 {a_stat['不符合']} 项，B 组不符合 {b_stat['不符合']} 项")
    print(f"下降比例：{'无法计算' if ratio is None else f'{ratio:.1f}%'}")
    print(f"报告已写入：{path}")
    return 0


def cmd_selfcheck(args) -> int:
    rules = load_rules()
    issues = validate(rules)

    for scene in SCENE_DIRS:
        count = sum(1 for rule in rules if rule.scene == scene)
        print(f"{scene:<6}{count} 条")
    print(f"合计：{len(rules)} 条")

    if not issues:
        print("校验通过：元数据、章节结构、命名与目录一致性均正常。")
        return 0

    print(f"发现 {len(issues)} 个问题：")
    for issue in issues:
        print(f"- {issue}")
    return 1


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="pcb-k-agent", description="知识库增强的 PCB 设计 Agent")
    sub = parser.add_subparsers(dest="command", required=True)

    doctor = sub.add_parser("doctor", help="检查 lceda-pro 端点连接")
    doctor.add_argument("--dry-run", action="store_true")
    doctor.set_defaults(handler=cmd_doctor)

    retrieve_cmd = sub.add_parser("retrieve", help="检索知识库条目")
    retrieve_cmd.add_argument("--case", help="案例目录，如 cases/case1-ldo")
    retrieve_cmd.add_argument("--scene", choices=SCENE_DIRS)
    retrieve_cmd.add_argument("--text", default="", help="需求文本（无案例时使用）")
    retrieve_cmd.add_argument("--k", type=int, default=8)
    retrieve_cmd.set_defaults(handler=cmd_retrieve)

    prompt_cmd = sub.add_parser("prompt", help="组装设计或复核提示词")
    prompt_cmd.add_argument("--case", required=True)
    prompt_cmd.add_argument("--mode", choices=["design", "review"], default="design")
    prompt_cmd.add_argument("--knowledge", choices=["on", "off"], default="on")
    prompt_cmd.add_argument("--k", type=int, default=8)
    prompt_cmd.add_argument("--out")
    prompt_cmd.set_defaults(handler=cmd_prompt)

    audit_cmd = sub.add_parser("audit", help="生成 A/B 对比报告")
    audit_cmd.add_argument("--case", required=True)
    audit_cmd.add_argument("--model", required=True)
    audit_cmd.add_argument("--a", required=True, help="A 组判定结果 JSON")
    audit_cmd.add_argument("--b", required=True, help="B 组判定结果 JSON")
    audit_cmd.add_argument("--b-rules", nargs="*", default=[], help="B 组注入的规则 id")
    audit_cmd.add_argument("--out")
    audit_cmd.set_defaults(handler=cmd_audit)

    selfcheck = sub.add_parser("selfcheck", help="校验知识库结构与命名")
    selfcheck.set_defaults(handler=cmd_selfcheck)

    return parser


def main(argv: list[str] | None = None) -> int:
    _console()
    parser = build_parser()
    args = parser.parse_args(argv)
    return args.handler(args)
