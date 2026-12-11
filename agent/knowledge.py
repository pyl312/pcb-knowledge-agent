"""知识库条目解析与校验：Markdown + YAML 前置元数据，只用标准库。"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from .config import KNOWLEDGE_DIR, SCENE_DIRS

REQUIRED_SECTIONS = ("规则", "正例", "反例", "检查方法", "注入提示词片段")
VALID_PRIORITY = ("high", "medium", "low")


@dataclass
class Rule:
    id: str
    scene: str
    tags: list[str]
    priority: str
    source: str
    path: Path
    sections: dict[str, str]

    def section(self, name: str) -> str:
        return self.sections.get(name, "").strip()

    @property
    def inject_text(self) -> str:
        return self.section("注入提示词片段") or self.section("规则")


def _parse_value(raw: str):
    value = raw.strip()
    if "#" in value and not value.startswith("["):
        value = value.split("#", 1)[0].strip()
    if value.startswith("[") and value.endswith("]"):
        inner = value[1:-1].strip()
        if not inner:
            return []
        return [
            item.strip().strip("\"'")
            for item in inner.split(",")
            if item.strip()
        ]
    return value.strip("\"'")


def parse_entry(text: str) -> tuple[dict, dict[str, str]]:
    """返回 (元数据, 章节字典)。章节以二级标题切分。"""
    lines = text.lstrip("\ufeff").splitlines()
    if not lines or lines[0].strip() != "---":
        raise ValueError("缺少 YAML 前置元数据（首行应为 ---）")

    try:
        end = next(i for i, line in enumerate(lines[1:], start=1) if line.strip() == "---")
    except StopIteration:
        raise ValueError("YAML 前置元数据未闭合")

    meta: dict = {}
    for line in lines[1:end]:
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        key, sep, value = line.partition(":")
        if not sep:
            continue
        meta[key.strip()] = _parse_value(value)

    sections: dict[str, str] = {}
    current = None
    buffer: list[str] = []
    for line in lines[end + 1:]:
        if line.startswith("## "):
            if current is not None:
                sections[current] = "\n".join(buffer).strip()
            current = line[3:].strip()
            buffer = []
        elif current is not None:
            buffer.append(line)
    if current is not None:
        sections[current] = "\n".join(buffer).strip()

    return meta, sections


def load_rule(path: Path) -> Rule:
    meta, sections = parse_entry(path.read_text(encoding="utf-8"))
    tags = meta.get("tags") or []
    if isinstance(tags, str):
        tags = [tags]
    return Rule(
        id=str(meta.get("id", "")).strip(),
        scene=str(meta.get("scene", "")).strip(),
        tags=[str(tag) for tag in tags],
        priority=str(meta.get("priority", "")).strip(),
        source=str(meta.get("source", "")).strip(),
        path=path,
        sections=sections,
    )


def load_rules(knowledge_dir: Path = KNOWLEDGE_DIR) -> list[Rule]:
    rules: list[Rule] = []
    for scene in SCENE_DIRS:
        for path in sorted((knowledge_dir / scene).glob("*.md")):
            rules.append(load_rule(path))
    return rules


def validate(rules: list[Rule], knowledge_dir: Path = KNOWLEDGE_DIR) -> list[str]:
    """返回问题列表，空列表表示通过。"""
    issues: list[str] = []
    seen: dict[str, Path] = {}

    for rule in rules:
        label = f"{rule.path.relative_to(knowledge_dir.parent)}"

        if not rule.id:
            issues.append(f"{label}: 缺少 id")
        elif rule.id in seen:
            issues.append(f"{label}: id 与 {seen[rule.id]} 重复（{rule.id}）")
        else:
            seen[rule.id] = rule.path

        if rule.scene not in SCENE_DIRS:
            issues.append(f"{label}: scene 非法（{rule.scene!r}）")
        elif rule.path.parent.name != rule.scene:
            issues.append(f"{label}: scene 与目录不一致（{rule.scene} vs {rule.path.parent.name}）")

        if rule.priority not in VALID_PRIORITY:
            issues.append(f"{label}: priority 非法（{rule.priority!r}）")

        if rule.path.stem != rule.id:
            issues.append(f"{label}: 文件名应与 id 一致（{rule.path.stem} vs {rule.id}）")

        for section in REQUIRED_SECTIONS:
            if not rule.section(section):
                issues.append(f"{label}: 缺少或为空章节「{section}」")

    return issues


def extract_rule_ids(text: str) -> list[str]:
    """提取文本中被反引号或纯文本引用的规则 id。"""
    import re

    pattern = re.compile(r"\b(?:power|mcu|usb)-[a-z0-9]+(?:-[a-z0-9]+)*-\d{3}\b")
    return list(dict.fromkeys(pattern.findall(text)))


def extract_requirement(prompt_md: Path) -> str:
    """取 prompt.md 中第一个 ``` 代码块作为原始需求。"""
    text = prompt_md.read_text(encoding="utf-8")
    start = text.find("```")
    if start == -1:
        return ""
    end = text.find("```", start + 3)
    if end == -1:
        return ""
    return text[start + 3:end].strip()
