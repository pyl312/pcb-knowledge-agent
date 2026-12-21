"""命令行入口。"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from . import audit, eda, extract as extract_mod, lceda, runner
from .config import SCENE_DIRS
from .knowledge import load_rules, validate
from .retrieval import detect_scene, retrieve


def _console() -> None:
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, ValueError):
        pass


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
    if args.case:
        selected, scene, _ = runner.select_rules(args.case, k=args.k)
    else:
        requirement = args.text or ""
        scene = args.scene or detect_scene(requirement)
        if scene is None:
            print("无法识别场景，请用 --scene 指定，或补充 --text")
            return 1
        selected = retrieve(load_rules(), scene, requirement, k=args.k)

    print(f"场景：{scene}")
    print(f"命中规则：{len(selected)} 条")
    for index, rule in enumerate(selected, start=1):
        print(f"{index}. {rule.id}（{rule.priority}）{'/'.join(rule.tags)}")
        print(f"   {rule.section('规则')[:110]}")
    return 0


def cmd_prompt(args) -> int:
    text, rules, scene, _ = runner.build_case_prompt(
        args.case, mode=args.mode, knowledge=args.knowledge, k=args.k
    )

    if args.out:
        target = Path(args.out)
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text + "\n", encoding="utf-8")
        print(f"已写入：{target}（{len(rules)} 条规则）")
    else:
        print(text)
    return 0


def cmd_run(args) -> int:
    out_dir = runner.run_case(
        case=args.case,
        provider=args.model,
        knowledge=args.knowledge,
        mode=args.mode,
        k=args.k,
        dry_run=args.dry_run,
    )
    print(f"输出目录：{out_dir}")
    if args.dry_run:
        print("dry-run：已生成提示词与运行记录，未调用模型。")
    else:
        print("已调用模型，回复写入 response.md，记录写入 run-log.md。")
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
        note=args.note,
    )
    a_stat, b_stat = audit.summarize(a_results), audit.summarize(b_results)
    ratio = audit.decline_ratio(a_results, b_results)
    print(f"A 组不符合 {a_stat['不符合']} 项，B 组不符合 {b_stat['不符合']} 项")
    print(f"下降比例：{'无法计算' if ratio is None else f'{ratio:.1f}%'}")
    print(f"报告已写入：{path}")
    return 0


def cmd_build(args) -> int:
    out_dir = eda.build(
        case=args.case,
        bom_path=args.bom,
        session=args.session,
        headless=not args.visible,
        dry_run=args.dry_run,
    )
    print(f"输出目录：{out_dir}")
    if args.dry_run:
        print("dry-run：只生成计划，未调用客户端。")
        return 0

    results = out_dir / "results.json"
    if not results.exists():
        return 1

    steps = json.loads(results.read_text(encoding="utf-8"))
    for step in steps:
        verdict = "通过" if step["ok"] else f"失败（{step['error']}）"
        print(f"{step['step']:<18}{verdict}")

    drc = next((step for step in steps if step["step"] == "drc" and step["ok"]), None)
    if drc:
        value = drc["value"]
        if value.get("passed"):
            print("DRC：无违规")
        else:
            print(f"DRC：未通过（{value.get('violationCount')} 项，多为未布线导致）")
    return 0 if all(step["ok"] for step in steps) else 1


def cmd_extract(args) -> int:
    try:
        result = extract_mod.extract(
            source_path=args.source,
            scene=args.scene,
            provider=args.model,
            max_entries=args.max,
            dry_run=args.dry_run,
            from_response=args.from_response,
        )
    except (OSError, ValueError, RuntimeError) as exc:
        print(f"提炼失败：{exc}")
        return 1
    print(f"输出目录：{result.out_dir}")
    if result.dry_run:
        print("dry-run：已生成提炼提示词与来源快照，未调用模型，未写入知识库。")
        return 0

    if result.entries:
        print(f"已写入 {len(result.entries)} 条：")
        for item in result.entries:
            flag = "citation 已匹配原文" if item["citationVerified"] else "citation 未匹配原文，需人工核对"
            print(f"- {item['id']}（{item['priority']}）→ {item['file']}；{flag}")
    else:
        print("没有条目通过校验，未写入知识库。")

    if result.skipped:
        print(f"丢弃 {len(result.skipped)} 条：")
        for item in result.skipped:
            print(f"- {item['id']}：{item['reason']}")

    print("提示：提炼条目未经人工审核，请用 python -m agent selfcheck 复核结构并对照原文核查 citation。")
    return 0 if result.entries else 1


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

    run_cmd = sub.add_parser("run", help="跑一个案例分组（A=不注入，B=注入）")
    run_cmd.add_argument("--case", required=True)
    run_cmd.add_argument("--model", choices=["deepseek", "minimax"], default="deepseek")
    run_cmd.add_argument("--knowledge", choices=["on", "off"], default="on")
    run_cmd.add_argument("--mode", choices=["design", "review"], default="design")
    run_cmd.add_argument("--k", type=int, default=8)
    run_cmd.add_argument("--dry-run", action="store_true")
    run_cmd.set_defaults(handler=cmd_run)

    audit_cmd = sub.add_parser("audit", help="生成 A/B 对比报告")
    audit_cmd.add_argument("--case", required=True)
    audit_cmd.add_argument("--model", required=True)
    audit_cmd.add_argument("--a", required=True, help="A 组判定结果 JSON")
    audit_cmd.add_argument("--b", required=True, help="B 组判定结果 JSON")
    audit_cmd.add_argument("--b-rules", nargs="*", default=[], help="B 组注入的规则 id")
    audit_cmd.add_argument("--note", help="评估范围说明（写入报告开头）")
    audit_cmd.add_argument("--out")
    audit_cmd.set_defaults(handler=cmd_audit)

    build_cmd = sub.add_parser("build", help="按 BOM 在真实客户端里建板（invoke 链路）")
    build_cmd.add_argument("--case", required=True)
    build_cmd.add_argument("--bom", help="BOM JSON 路径，默认 cases/<case>/bom.json")
    build_cmd.add_argument("--session", help="复用已有会话；省略则新开无头会话")
    build_cmd.add_argument("--visible", action="store_true", help="新开会话时显示窗口（默认无头）")
    build_cmd.add_argument("--dry-run", action="store_true")
    build_cmd.set_defaults(handler=cmd_build)

    extract_cmd = sub.add_parser("extract", help="从资料文本 AI 提炼规范条目并写入知识库")
    extract_cmd.add_argument("--source", required=True, help="资料文本文件（.txt/.md，UTF-8）")
    extract_cmd.add_argument("--scene", choices=SCENE_DIRS, help="目标场景；省略时按资料文本自动识别")
    extract_cmd.add_argument("--model", choices=["deepseek", "minimax"], default="deepseek")
    extract_cmd.add_argument("--max", type=int, default=5, help="最多提炼条数，默认 5")
    extract_cmd.add_argument("--dry-run", action="store_true", help="只生成提示词，不调用模型")
    extract_cmd.add_argument("--from-response", help="回放已保存的模型回复文件（不调用模型，用于复现）")
    extract_cmd.set_defaults(handler=cmd_extract)

    selfcheck = sub.add_parser("selfcheck", help="校验知识库结构与命名")
    selfcheck.set_defaults(handler=cmd_selfcheck)

    return parser


def main(argv: list[str] | None = None) -> int:
    _console()
    parser = build_parser()
    args = parser.parse_args(argv)
    return args.handler(args)
