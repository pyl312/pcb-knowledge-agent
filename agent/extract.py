"""AI 提炼：从原始资料文本中抽取规范条目，写入知识库并落盘来源记录。"""

from __future__ import annotations

import hashlib
import json
import re
from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path

from . import llm
from .config import KNOWLEDGE_DIR, SCENE_DIRS
from .knowledge import VALID_PRIORITY, Rule, load_rules, parse_entry, validate
from .retrieval import detect_scene

EXTRACT_SYSTEM_PROMPT = (
    "你是资深 PCB 硬件工程师，负责从原始资料中提炼可执行的 PCB 设计规范条目。"
    "只输出 JSON，不要输出解释。只提炼资料中有依据的内容，不编造资料里没有的数值或结论；"
    "资料未给出具体阈值时用定性约束，并注明「以芯片手册/标准为准」。"
)

# JSON 字段 → 条目章节名
FIELD_SECTIONS = (
    ("规则", "rule"),
    ("正例", "example"),
    ("反例", "counter"),
    ("检查方法", "check"),
    ("注入提示词片段", "inject"),
)

_ID_PATTERN = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*-\d{3}$")


@dataclass
class ExtractResult:
    out_dir: Path
    entries: list[dict] = field(default_factory=list)
    skipped: list[dict] = field(default_factory=list)
    dry_run: bool = False


def _single_line(text: object) -> str:
    return re.sub(r"\s+", " ", str(text or "")).strip()


def _fm_value(text: object) -> str:
    """前置元数据只能放单行值，且现有解析器会在 # 处截断。"""
    value = _single_line(text).replace("#", "＃")
    if value[:1] in "[{":
        value = "「" + value[1:]
    return value or "未注明"


def _normalize_tags(raw: object) -> list[str]:
    if isinstance(raw, str):
        parts = re.split(r"[,，、;；]", raw)
    elif isinstance(raw, list):
        parts = [str(item) for item in raw]
    else:
        parts = []
    tags: list[str] = []
    for part in parts:
        tag = part.strip().strip("\"'")
        if tag and tag not in tags:
            tags.append(tag)
    return tags[:4]


def _normalize_id(raw_id: object, scene: str, taken: set[str]) -> str:
    base = re.sub(r"[^a-z0-9-]+", "-", str(raw_id or "").strip().lower())
    base = re.sub(r"-+", "-", base).strip("-")
    if not base:
        base = f"{scene}-rule"
    if not base.startswith(scene + "-"):
        base = f"{scene}-{base}"
    match = re.match(r"^(.*)-(\d{3})$", base)
    if match:
        stem, number = match.group(1), int(match.group(2))
    else:
        stem, number = base, 1
    while f"{stem}-{number:03d}" in taken:
        number += 1
    return f"{stem}-{number:03d}"


def build_extract_prompt(
    source_text: str,
    scene: str,
    existing_ids: list[str],
    max_entries: int,
    source_name: str,
) -> str:
    template = (KNOWLEDGE_DIR / "_template.md").read_text(encoding="utf-8").strip()
    existing_block = "、".join(sorted(existing_ids)) or "（无）"

    return "\n".join(
        [
            "# 规范提炼任务（PCB-K Agent）",
            "",
            "## 一、原始资料",
            "",
            f"来源文件名：{source_name}",
            "",
            "<<<资料开始>>>",
            source_text.strip(),
            "<<<资料结束>>>",
            "",
            "## 二、目标",
            "",
            f"从上方资料中提炼最多 {max_entries} 条可执行的 PCB 设计规范，归属场景：`{scene}`。",
            "资料只能支撑 1 条就只输出 1 条，不要凑数。",
            "",
            "## 三、条目格式参考（模板）",
            "",
            template,
            "",
            "## 四、禁止事项",
            "",
            "- 只能依据资料原文提炼，资料没有写的数值不得臆造；无具体数值时写定性约束并注明「以芯片手册/标准为准」；",
            f"- id 必须形如 `{scene}-主题-序号`（小写字母、数字、连字符，末尾三位数字），且不得与已有 id 重复；",
            f"- 已有 id：{existing_block}",
            "- priority 只能是 high / medium / low；tags 为 2–4 个关键词；",
            "- citation 必须逐字摘自资料原文的一句关键句（用于追溯，不得改写）；",
            "",
            "## 五、输出格式（只输出一个 JSON 对象）",
            "",
            "```json",
            "{",
            '  "entries": [',
            "    {",
            f'      "id": "{scene}-example-001",',
            f'      "scene": "{scene}",',
            '      "tags": ["关键词1", "关键词2"],',
            '      "priority": "high",',
            '      "rule": "必须/禁止……（含阈值）",',
            '      "example": "正例描述",',
            '      "counter": "反例描述",',
            '      "check": "检查方法",',
            '      "inject": "注入提示词片段",',
            '      "citation": "资料原文中的一句关键句"',
            "    }",
            "  ]",
            "}",
            "```",
        ]
    )


def parse_response(raw: str) -> list[dict]:
    """从模型回复中取出 entries 数组。"""
    body = raw.strip()
    fenced = re.search(r"```(?:json)?\s*(.*?)```", body, re.S)
    if fenced:
        body = fenced.group(1).strip()
    try:
        parsed = json.loads(body)
    except json.JSONDecodeError:
        start, end = body.find("{"), body.rfind("}")
        if start == -1 or end <= start:
            raise ValueError("模型回复中没有可解析的 JSON 对象")
        parsed = json.loads(body[start:end + 1])

    entries = parsed.get("entries") if isinstance(parsed, dict) else parsed
    if not isinstance(entries, list):
        raise ValueError("模型回复的 JSON 缺少 entries 数组")
    return [item for item in entries if isinstance(item, dict)]


def render_entry(
    entry: dict,
    scene: str,
    source_label: str,
    citation: str,
    run_label: str,
) -> str:
    lines = [
        "---",
        f"id: {entry['id']}",
        f"scene: {scene}",
        f"tags: [{', '.join(entry['tags'])}]",
        f"priority: {entry['priority']}",
        f"source: {_fm_value(source_label)}",
        f"citation: {_fm_value(citation)}",
        "---",
        "",
    ]
    for section, key in FIELD_SECTIONS:
        lines += [f"## {section}", "", entry[key].strip(), ""]
    lines += [
        "## 来源",
        "",
        f"> {citation}",
        "",
        f"出自 {source_label}；提炼记录：{run_label}。",
        "",
    ]
    return "\n".join(lines)


def _prepare_entry(
    raw: dict,
    scene: str,
    taken: set[str],
    source_norm: str,
    source_label: str,
    run_label: str,
    target_dir: Path,
    knowledge_dir: Path,
) -> tuple[dict, bool]:
    """校验并规整单条，返回 (entry, citation_verified)；不合规抛 ValueError。"""
    entry: dict = {}
    for section, key in FIELD_SECTIONS:
        value = _single_line(raw.get(key))
        if not value:
            raise ValueError(f"缺少字段 {key}（{section}）")
        entry[key] = value

    priority = _single_line(raw.get("priority")).lower()
    if priority not in VALID_PRIORITY:
        raise ValueError(f"priority 非法：{raw.get('priority')!r}")
    entry["priority"] = priority

    tags = _normalize_tags(raw.get("tags"))
    if not tags:
        raise ValueError("缺少 tags")
    entry["tags"] = tags

    citation = _single_line(raw.get("citation"))
    if len(citation) < 6:
        raise ValueError("缺少 citation 或过短")
    entry["citation"] = citation
    citation_verified = citation.lower() in source_norm

    entry["id"] = _normalize_id(raw.get("id"), scene, taken)

    text = render_entry(entry, scene, source_label, citation, run_label)
    meta, sections = parse_entry(text)
    reconstructed = Rule(
        id=str(meta.get("id", "")),
        scene=str(meta.get("scene", "")),
        tags=[str(tag) for tag in (meta.get("tags") or [])] if isinstance(meta.get("tags"), list) else [str(meta.get("tags"))],
        priority=str(meta.get("priority", "")),
        source=str(meta.get("source", "")),
        path=target_dir / f"{entry['id']}.md",
        sections=sections,
    )
    issues = validate([reconstructed], knowledge_dir)
    if issues:
        raise ValueError("；".join(issues))

    return entry, citation_verified


def extract(
    source_path: str | Path,
    scene: str | None = None,
    provider: str = "deepseek",
    max_entries: int = 5,
    dry_run: bool = False,
    out_dir: Path | None = None,
    knowledge_dir: Path = KNOWLEDGE_DIR,
    from_response: str | Path | None = None,
) -> ExtractResult:
    """从资料文本提炼规范条目。

    from_response 给定时不调用模型，直接回放该文件里的模型回复（用于复现与离线排障）。
    """
    source_path = Path(source_path)
    if not source_path.exists():
        raise FileNotFoundError(f"找不到资料文件：{source_path}")
    source_text = source_path.read_text(encoding="utf-8-sig")
    if not source_text.strip():
        raise ValueError(f"资料文件为空：{source_path}")

    if scene is None:
        scene = detect_scene(source_text)
        if scene is None:
            raise ValueError("无法从资料识别场景，请用 --scene 指定")
    if scene not in SCENE_DIRS:
        raise ValueError(f"未知场景：{scene}（可选：{', '.join(SCENE_DIRS)}）")

    existing_ids = [rule.id for rule in load_rules(knowledge_dir)]
    prompt = build_extract_prompt(source_text, scene, existing_ids, max_entries, source_path.name)

    stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    runs_dir = out_dir or (knowledge_dir / "_extract-runs" / f"{stamp}-{scene}")
    runs_dir.mkdir(parents=True, exist_ok=True)
    (runs_dir / "source.md").write_text(source_text + "\n", encoding="utf-8")
    (runs_dir / "prompt.md").write_text(prompt + "\n", encoding="utf-8")

    digest = hashlib.sha1(prompt.encode("utf-8")).hexdigest()[:12]
    model = llm.model_name(provider)
    run_label = f"knowledge/_extract-runs/{runs_dir.name}" if out_dir is None else str(runs_dir)
    source_label = f"资料提炼：{source_path.name}（{stamp}，{model}）"

    log_lines = [
        f"# 提炼记录 {runs_dir.name}",
        "",
        f"- 来源文件：{source_path.name}（{len(source_text)} 字符）",
        f"- 场景：{scene}",
        f"- 厂商/模型：{provider} / {model}",
        f"- 参数：temperature 0.2，max_tokens 4096，最多 {max_entries} 条",
        f"- 提示词 SHA-1（前 12 位）：{digest}",
        f"- 提炼前知识库条目数：{len(existing_ids)}",
        f"- 时间：{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
        "",
    ]

    result = ExtractResult(out_dir=runs_dir, dry_run=dry_run)
    if dry_run:
        log_lines += ["## 状态", "", "dry-run：仅生成提示词与来源快照，未调用模型，未写入知识库。", ""]
        (runs_dir / "run-log.md").write_text("\n".join(log_lines), encoding="utf-8")
        return result

    if from_response is not None:
        response_file = Path(from_response)
        if not response_file.exists():
            raise FileNotFoundError(f"找不到回放文件：{response_file}")
        response = response_file.read_text(encoding="utf-8-sig")
        (runs_dir / "response.md").write_text(response + "\n", encoding="utf-8")
        log_lines += [
            "## 调用",
            "",
            f"未调用模型：回放文件 {response_file}（{len(response)} 字符）。",
            "",
        ]
    else:
        response = llm.chat(provider, EXTRACT_SYSTEM_PROMPT, prompt)
        (runs_dir / "response.md").write_text(response + "\n", encoding="utf-8")
        log_lines += [
            "## 调用",
            "",
            f"命令：python -m agent extract --source {source_path} --scene {scene} --model {provider}",
            "",
            f"模型返回 {len(response)} 字符，已写入 response.md。",
            "",
        ]

    try:
        raw_entries = parse_response(response)
    except (ValueError, json.JSONDecodeError) as exc:
        log_lines += ["## 结果", "", f"解析失败：{exc}", "", "未写入任何条目。", ""]
        (runs_dir / "run-log.md").write_text("\n".join(log_lines), encoding="utf-8")
        return result

    source_norm = _single_line(source_text).lower()
    taken = set(existing_ids)
    target_dir = knowledge_dir / scene
    target_dir.mkdir(parents=True, exist_ok=True)

    for index, raw in enumerate(raw_entries, start=1):
        raw_id = str(raw.get("id") or f"第{index}条")
        try:
            entry, verified = _prepare_entry(
                raw, scene, taken, source_norm, source_label, run_label, target_dir, knowledge_dir
            )
        except ValueError as exc:
            result.skipped.append({"id": raw_id, "reason": str(exc)})
            continue

        taken.add(entry["id"])
        target = target_dir / f"{entry['id']}.md"
        text = render_entry(entry, scene, source_label, entry["citation"], run_label)
        target.write_text(text, encoding="utf-8")
        result.entries.append(
            {
                "id": entry["id"],
                "priority": entry["priority"],
                "tags": entry["tags"],
                "citationVerified": verified,
                "file": str(target.relative_to(knowledge_dir.parent)),
            }
        )

    manifest = {
        "source": source_path.name,
        "scene": scene,
        "provider": provider,
        "model": model,
        "replayed": from_response is not None,
        "time": stamp,
        "entries": result.entries,
        "skipped": result.skipped,
    }
    (runs_dir / "entries.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )

    log_lines += ["## 结果", ""]
    if result.entries:
        log_lines.append(f"写入 {len(result.entries)} 条：")
        log_lines.append("")
        for item in result.entries:
            verified = "citation 已在原文匹配" if item["citationVerified"] else "citation 未在原文匹配，需人工核对"
            log_lines.append(f"- `{item['id']}`（{item['priority']}）→ {item['file']}；{verified}")
    else:
        log_lines.append("没有条目通过校验，未写入知识库。")
    if result.skipped:
        log_lines += ["", f"丢弃 {len(result.skipped)} 条：", ""]
        for item in result.skipped:
            log_lines.append(f"- `{item['id']}`：{item['reason']}")
    log_lines += [
        "",
        "## 注意",
        "",
        "- 提炼条目为 AI 起草，未经人工审核，使用前请对照 `citation` 与资料原文复核；",
        "- 若 `citation` 未在原文匹配，说明模型引用不可信，应优先复核该条或删除；",
        "- 新增条目后请重新运行 `python -m agent selfcheck` 并更新 `knowledge/README.md` 索引。",
        "",
    ]
    (runs_dir / "run-log.md").write_text("\n".join(log_lines), encoding="utf-8")
    return result
