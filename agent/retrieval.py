"""MVP 检索：按场景过滤 + 标签命中打分，不引入向量库。"""

from __future__ import annotations

from .knowledge import Rule

SCENE_KEYWORDS = {
    "power": ("电源", "ldo", "dc-dc", "dcdc", "降压", "升压", "供电", "vbus", "3.3v", "5v", "电流"),
    "mcu": ("mcu", "单片机", "最小系统", "晶振", "ch32", "stm32", "复位", "swd", "boot"),
    "usb": ("usb", "type-c", "typec", "差分", "esd", "cc 电阻", "cc电阻", "接口"),
}

PRIORITY_WEIGHT = {"high": 3, "medium": 2, "low": 1}

TAG_HIT_SCORE = 4


def detect_scene(text: str) -> str | None:
    lowered = text.lower()
    best_scene, best_hits = None, 0
    for scene, keywords in SCENE_KEYWORDS.items():
        hits = sum(1 for keyword in keywords if keyword.lower() in lowered)
        if hits > best_hits:
            best_scene, best_hits = scene, hits
    return best_scene


def score(rule: Rule, text: str) -> int:
    lowered = text.lower()
    tag_hits = sum(1 for tag in rule.tags if tag.lower() in lowered)
    return tag_hits * TAG_HIT_SCORE + PRIORITY_WEIGHT.get(rule.priority, 0)


def retrieve(rules: list[Rule], scene: str | None, text: str, k: int = 8) -> list[Rule]:
    candidates = [rule for rule in rules if scene is None or rule.scene == scene]
    scored = sorted(
        candidates,
        key=lambda rule: (-score(rule, text), -PRIORITY_WEIGHT.get(rule.priority, 0), rule.id),
    )
    return scored[:k]
