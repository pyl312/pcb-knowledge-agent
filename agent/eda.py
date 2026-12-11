"""基于 lceda-pro invoke 的真实建板链路（方案 B）。

每一步都通过 agent/recipes 下的 JS 脚本在编辑器命令空间里执行，返回值为
客户端真实回包；脚本自身用 throw 表达“业务失败”，避免把 ok:true（代码跑通）
误当成操作成功。
"""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path

from . import lceda
from .config import resolve_case

RECIPES_DIR = Path(__file__).parent / "recipes"


@dataclass
class Step:
    name: str
    recipe: str
    args: dict
    ok: bool = False
    value: dict = field(default_factory=dict)
    error: str | None = None

    def as_dict(self) -> dict:
        return {
            "step": self.name,
            "recipe": self.recipe,
            "args": self.args,
            "ok": self.ok,
            "value": self.value,
            "error": self.error,
        }


def recipe_path(name: str) -> Path:
    path = RECIPES_DIR / f"{name}.js"
    if not path.exists():
        raise FileNotFoundError(f"缺少 invoke 脚本：{path}")
    return path


def call(session: str, recipe: str, args: dict | None = None, timeout: int = 180) -> Step:
    step = Step(name=recipe, recipe=recipe, args=args or {})
    result = lceda.invoke(
        session,
        code_file=recipe_path(recipe),
        args=args or None,
        timeout=timeout,
    )
    if not result.ok:
        step.error = result.error or "invoke 调用失败"
        return step

    value = result.value
    step.value = value
    step.ok = bool(value.get("ok", True))
    if not step.ok:
        step.error = json.dumps(value, ensure_ascii=False)[:400]
    return step


def open_session(headless: bool = True) -> tuple[str | None, str | None]:
    """打开一个空白编辑器会话，返回 (sessionId, 错误信息)。"""
    args = ["open"]
    if headless:
        args += ["--headless", "true"]
    result = lceda.run(args, timeout=300)
    if not result.ok:
        return None, result.error or "打开会话失败"
    session = result.value.get("sessionId")
    if not session:
        return None, f"返回里没有 sessionId：{result.summary()[:200]}"
    return str(session), None


def load_bom(path: Path) -> dict:
    data = json.loads(path.read_text(encoding="utf-8-sig"))
    if not data.get("parts"):
        raise SystemExit(f"{path} 里没有 parts 列表")
    return data


def _render_plan(bom: dict, steps: list[Step], session: str | None) -> str:
    lines = [
        "# invoke 建板计划",
        "",
        f"- 工程友好名：{bom['project'].get('friendlyName')}",
        f"- 工程名：{bom['project'].get('projectName')}",
        f"- 会话：{session or '（未创建）'}",
        f"- 器件数：{len(bom['parts'])}",
        "",
        "| 步骤 | 脚本 | 结果 |",
        "|---|---|---|",
    ]
    for step in steps:
        if step.ok:
            verdict = "通过"
        elif step.error:
            verdict = f"失败（{step.error}）"
        else:
            verdict = "待执行"
        lines.append(f"| {step.name} | {step.recipe}.js | {verdict} |")
    lines += [
        "",
        "## 器件清单",
        "",
        "| 位号 | 立创编号 | X | Y |",
        "|---|---|---|---|",
    ]
    for part in bom["parts"]:
        lines.append(
            f"| {part.get('designator', '')} | {part['lcsc']} | {part.get('x')} | {part.get('y')} |"
        )
    lines += ["", "## 网络清单", "", "| 网络 | 引脚 |", "|---|---|"]
    for net in bom.get("nets", []):
        pins = "、".join(f"{ref[0]}.{ref[1]}" for ref in net.get("pins", []))
        lines.append(f"| {net['net']} | {pins} |")
    if not bom.get("nets"):
        lines.append("| 无 | 未定义连线 |")
    lines.append("")
    return "\n".join(lines)


def _net_args(bom: dict, placement: Step) -> list[dict]:
    """把 BOM 里的位号/引脚映射成源数据图元 ID。"""
    primitive_ids = {
        item.get("designator"): item.get("primitiveId")
        for item in placement.value.get("results", [])
        if item.get("ok")
    }
    nets = []
    for net in bom.get("nets", []):
        pins = []
        for ref in net.get("pins", []):
            designator, pin = ref[0], ref[1]
            pins.append(
                {
                    "designator": designator,
                    "pin": pin,
                    "primitiveId": primitive_ids.get(designator) or "",
                }
            )
        nets.append({"net": net["net"], "pins": pins})
    return nets


def _compare_netlist(bom: dict, netlist: Step) -> tuple[int, list[dict]]:
    """逐引脚比对期望网络与客户端网表。"""
    actual = netlist.value.get("pins", {}) if netlist.ok else {}
    checked = 0
    mismatches = []
    for net in bom.get("nets", []):
        for ref in net.get("pins", []):
            designator, pin = ref[0], ref[1]
            checked += 1
            value = (actual.get(designator) or {}).get(pin)
            if not value or value.upper() != net["net"].upper():
                mismatches.append(
                    {
                        "designator": designator,
                        "pin": pin,
                        "expected": net["net"],
                        "actual": value or "（无）",
                    }
                )
    return checked, mismatches


def _render_log(
    case: str,
    bom: dict,
    steps: list[Step],
    session: str | None,
    stamp: str,
    dry_run: bool,
) -> str:
    by_name = {step.name: step for step in steps}
    project = by_name.get("ensure_project")
    schematic = by_name.get("ensure_schematic")
    placement = by_name.get("place_parts")
    wiring = by_name.get("wire_nets")
    netlist = by_name.get("verify_netlist")
    pcb = by_name.get("sync_pcb")
    outline = by_name.get("board_outline")
    stackup = by_name.get("stackup")
    layout_route = by_name.get("layout_route")
    drc = by_name.get("drc")

    lines = [
        f"# invoke 建板记录 {stamp}",
        "",
        f"- 案例：{case}",
        f"- 会话：{session or '（未创建）'}",
        f"- 时间：{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
        "- 模式：真实客户端调用，返回值为 lceda-pro invoke 原始回包",
        "",
        "## 步骤结果",
        "",
        "| 步骤 | 结果 | 关键返回 |",
        "|---|---|---|",
    ]

    for step in steps:
        if step.ok:
            key = json.dumps(step.value, ensure_ascii=False)
            lines.append(f"| {step.name} | 通过 | {key[:220]} |")
        else:
            lines.append(f"| {step.name} | 失败 | {(step.error or '未执行')[:220]} |")

    lines += ["", "## 事实核对", ""]

    if project and project.ok:
        lines.append(f"- 工程 UUID：{project.value.get('projectId')}，新建：{project.value.get('created')}")
    if schematic and schematic.ok:
        lines.append(
            f"- 原理图：{schematic.value.get('schematicName')} / 图页 {schematic.value.get('pageName')}"
        )
    if placement and placement.ok:
        lines.append(
            f"- 器件放置：{placement.value.get('placed')}/{placement.value.get('total')} 个成功"
        )
        for item in placement.value.get("results", []):
            if item.get("ok"):
                lines.append(
                    f"  - {item.get('designator')}（{item.get('lcsc')}）→ {item.get('libraryName')}"
                    f"，图元 {item.get('primitiveId')}"
                )
            else:
                lines.append(f"  - {item.get('lcsc')} 失败：{item.get('error')}")
    if pcb and pcb.ok:
        lines.append(
            f"- PCB：{pcb.value.get('pcbName')}（{pcb.value.get('pcbUuid')}），"
            f"导入变更 {pcb.value.get('imported')}，板内位号 {', '.join(pcb.value.get('designators') or []) or '无'}"
        )
    if outline and outline.ok:
        rect = outline.value.get("rect") or {}
        lines.append(
            f"- 板框：起点 ({rect.get('x')}, {rect.get('y')})，尺寸 {rect.get('width')}×{rect.get('height')}（10mil），"
            f"图元 {outline.value.get('primitiveId')}"
        )
    if stackup and stackup.ok:
        names = "、".join(layer.get("name") for layer in stackup.value.get("enabledCopperLayers", []))
        lines.append(
            f"- 铜箔层数：{stackup.value.get('beforeCount')} → {stackup.value.get('afterCount')}，"
            f"启用层：{names}"
        )
        physical = stackup.value.get("physical")
        if isinstance(physical, dict):
            lines.append(
                f"  - 物理叠层（getStackup）：{', '.join(physical.get('copper', []))}，"
                f"板厚 {physical.get('totalThickness')} {physical.get('unit')}"
            )
    if layout_route and layout_route.ok:
        layout = layout_route.value.get("layout") or {}
        routing = layout_route.value.get("routing") or {}
        lines.append(f"- 自动布局：成功 {layout.get('placed')} 个，失败 {len(layout.get('failed') or [])} 个")
        retried = layout_route.value.get("retried")
        first_errors = layout_route.value.get("connectionErrorsAfterFirstRoute")
        retry_note = ""
        if retried:
            retry_note = f"（首布后 Connection Error {first_errors} 项，已清线重布）"
        lines.append(
            f"- 自动布线：布通 {routing.get('routedNets')}/{routing.get('totalNets')} 个网络，"
            f"未布通 {', '.join(routing.get('failedNets') or []) or '无'}{retry_note}"
        )
    if drc and drc.ok:
        passed = bool(drc.value.get("passed"))
        lines.append(
            f"- DRC：passed={passed}，类别 {drc.value.get('categoryCount')}，"
            f"违规 {drc.value.get('violationCount')}"
        )
        for item in drc.value.get("categories", []):
            lines.append(f"  - {item.get('category')}：{item.get('count')} 项")
        if not passed:
            lines.append("- DRC 未通过：PCB 尚未布线，连接错误属于已知缺口，不得写成通过。")
    elif drc:
        lines.append(f"- DRC：未完成（{drc.error}）")

    if wiring and wiring.ok:
        lines.append(
            f"- 连线：{wiring.value.get('wired')}/{wiring.value.get('total')} 个引脚引出短线成功"
        )
        for item in wiring.value.get("results", []):
            if not item.get("ok"):
                lines.append(
                    f"  - {item.get('designator')}.{item.get('pin')}（{item.get('net')}）失败：{item.get('error')}"
                )

    if netlist and netlist.ok and bom.get("nets"):
        checked, mismatches = _compare_netlist(bom, netlist)
        lines.append(
            f"- 网表比对：检查 {checked} 个引脚，不符合 {len(mismatches)} 个"
        )
        for item in mismatches:
            lines.append(
                f"  - {item['designator']}.{item['pin']} 期望 {item['expected']}，实际 {item['actual']}"
            )

    lines += [
        "",
        "## 未覆盖项（不得视为已完成）",
        "",
        "- 原理图只画了 40mil 引出短线并按网络名连通，未按信号流向布局，未做完整走线；",
        "- 铜箔层数已设为 4（Top/Bottom/Inner1/Inner2 启用且可布线），自动布线使用 layers 1/2/15/16 含内层；但物理叠层参数（板厚/介质/阻抗）写入接口 savePhysicalStackingConfiguration 为 alpha 且返回 false，getStackup 仍显示 2 铜层，即叠层的物理参数未落实；",
        "- 自动布局与自动布线结果未经人工评审，线宽/间距只达到 DRC 默认规则；",
        "- 未导出 Gerber/BOM/坐标文件：`sys_FileSystem.saveFile` 会弹保存对话框，无头会话无法交互；",
        "- DRC 结果按客户端回包原样记录，未通过项就是未通过，不得改写成通过。",
        "",
    ]
    return "\n".join(lines)


def build(
    case: str,
    bom_path: str | None = None,
    session: str | None = None,
    headless: bool = True,
    dry_run: bool = False,
) -> Path:
    case_dir = resolve_case(case)
    bom_file = Path(bom_path) if bom_path else case_dir / "bom.json"
    if not bom_file.exists():
        raise SystemExit(f"找不到 BOM 文件：{bom_file}")
    bom = load_bom(bom_file)

    stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    out_dir = case_dir / "invoke-runs" / stamp
    out_dir.mkdir(parents=True, exist_ok=False)

    project_args = {
        "friendlyName": f"{bom['project'].get('friendlyName') or f'PCB-K {case_dir.name}'} {stamp}",
        "projectName": bom["project"].get("projectName") or f"pcb-k-{case_dir.name}-{stamp}",
    }
    bom["project"].update(project_args)

    steps: list[Step] = []
    board_name = bom.get("boardName")

    if dry_run:
        planned = [
            Step("ensure_project", "ensure_project", project_args),
            Step("ensure_schematic", "ensure_schematic", {"boardName": board_name}),
            Step("place_parts", "place_parts", {"boardName": board_name, "parts": bom["parts"]}),
            Step("wire_nets", "wire_nets", {"nets": "（按放置结果映射图元 ID）"}),
            Step("verify_netlist", "verify_netlist", {"schematicUuid": "（来自 ensure_schematic）"}),
            Step("sync_pcb", "sync_pcb", {"boardName": board_name}),
            Step("board_outline", "board_outline", {"rect": bom.get("board") or "（BOM 未定义 board）"}),
            Step("stackup", "stackup", {"copperLayers": (bom.get("board") or {}).get("copperLayers")}),
            Step("layout_route", "layout_route", {"layers": (bom.get("board") or {}).get("layers", [1, 2])}),
            Step("drc", "drc", {"pcbUuid": "（来自 sync_pcb）"}),
        ]
        (out_dir / "plan.md").write_text(_render_plan(bom, planned, session) + "\n", encoding="utf-8")
        return out_dir

    if not session:
        session, error = open_session(headless=headless)
        if not session:
            raise SystemExit(f"打开会话失败：{error}")

    def run(name: str, args: dict, timeout: int = 240) -> Step:
        step = call(session, name, args, timeout=timeout)
        steps.append(step)
        return step

    project_step = run("ensure_project", project_args)
    schematic_step = run("ensure_schematic", {"boardName": board_name}) if project_step.ok else None
    placement_step = (
        run("place_parts", {"boardName": board_name, "parts": bom["parts"]}, timeout=600)
        if schematic_step and schematic_step.ok
        else None
    )

    wiring_step = None
    if placement_step:
        wiring_step = run("wire_nets", {"nets": _net_args(bom, placement_step)}, timeout=600)
        if wiring_step.ok and schematic_step:
            run(
                "verify_netlist",
                {"schematicUuid": schematic_step.value.get("schematicUuid")},
                timeout=240,
            )

    pcb_step = run("sync_pcb", {"boardName": board_name}, timeout=600) if placement_step else None

    if pcb_step and pcb_step.ok and bom.get("board"):
        board = bom["board"]
        run(
            "board_outline",
            {
                "pcbUuid": pcb_step.value.get("pcbUuid"),
                "x": board["x"],
                "y": board["y"],
                "width": board["width"],
                "height": board["height"],
            },
            timeout=180,
        )
        if board.get("copperLayers"):
            run(
                "stackup",
                {
                    "pcbUuid": pcb_step.value.get("pcbUuid"),
                    "copperLayers": board["copperLayers"],
                },
                timeout=120,
            )
        run(
            "layout_route",
            {
                "pcbUuid": pcb_step.value.get("pcbUuid"),
                "layers": board.get("layers", [1, 2]),
            },
            timeout=600,
        )

    if pcb_step and pcb_step.ok:
        run("drc", {"pcbUuid": pcb_step.value.get("pcbUuid")}, timeout=900)
    else:
        skipped = Step("drc", "drc", {"pcbUuid": None})
        skipped.error = "PCB 未就绪，跳过 DRC"
        steps.append(skipped)

    (out_dir / "plan.md").write_text(_render_plan(bom, steps, session) + "\n", encoding="utf-8")
    (out_dir / "results.json").write_text(
        json.dumps([step.as_dict() for step in steps], ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    (out_dir / "run-log.md").write_text(
        _render_log(case_dir.name, bom, steps, session, stamp, dry_run) + "\n",
        encoding="utf-8",
    )
    return out_dir
