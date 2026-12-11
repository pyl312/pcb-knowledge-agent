"""A/B 结果统计与报告生成。"""

from __future__ import annotations

import json
from datetime import datetime
from pathlib import Path

from .config import REPORTS_DIR

VERDICTS = ("符合", "不符合", "不适用")


def load_results(path: str | Path) -> dict[str, str]:
    """读取判定结果，支持 {"K1": "符合"} 与 {"K1": {"verdict": "符合"}} 两种写法。"""
    # Windows 记事本 / PowerShell 写出的 JSON 常带 BOM，用 utf-8-sig 兼容
    payload = json.loads(Path(path).read_text(encoding="utf-8-sig"))
    if isinstance(payload, dict) and isinstance(payload.get("results"), dict):
        payload = payload["results"]
    if not isinstance(payload, dict):
        raise ValueError("结果文件必须是 JSON 对象")

    results: dict[str, str] = {}
    for key, item in payload.items():
        if isinstance(item, str):
            verdict = item
        elif isinstance(item, dict):
            verdict = str(item.get("verdict", ""))
        else:
            raise ValueError(f"检查项 {key} 的判定格式无法识别")
        if verdict not in VERDICTS:
            raise ValueError(f"检查项 {key} 的判定非法：{verdict!r}（应为 符合/不符合/不适用）")
        results[str(key)] = verdict
    return results


def summarize(results: dict[str, str]) -> dict[str, int | float | None]:
    counts = {verdict: 0 for verdict in VERDICTS}
    for verdict in results.values():
        counts[verdict] += 1
    return {
        "符合": counts["符合"],
        "不符合": counts["不符合"],
        "不适用": counts["不适用"],
        "合计": len(results),
    }


def decline_ratio(a: dict[str, str], b: dict[str, str]) -> float | None:
    """违反项下降比例；A 组无违反项时返回 None（无法计算）。"""
    base = summarize(a)["不符合"]
    enhanced = summarize(b)["不符合"]
    if base == 0:
        return None
    return (base - enhanced) / base * 100


def render_report(
    case: str,
    model: str,
    a: dict[str, str],
    b: dict[str, str],
    b_rules: list[str] | None = None,
    out: Path | None = None,
    note: str | None = None,
) -> Path:
    a_stat, b_stat = summarize(a), summarize(b)
    ratio = decline_ratio(a, b)

    lines = [
        f"# {case} A/B 对比报告",
        "",
        f"- 模型：{model}",
        f"- 生成时间：{datetime.now().strftime('%Y-%m-%d %H:%M')}",
        "- A 组：不注入知识库（基线）",
        f"- B 组：注入知识库 {len(b_rules or [])} 条" + (f"（{', '.join(b_rules)}）" if b_rules else ""),
        "- 判定口径：符合 / 不符合 / 不适用；违反项数 = 不符合数量",
        "",
    ]

    if note:
        lines += [f"> 评估范围：{note}", ""]

    lines += [
        "## 一、统计",
        "",
        "| 指标 | A 组（基线） | B 组（知识库） |",
        "|---|---|---|",
        f"| 符合 | {a_stat['符合']} | {b_stat['符合']} |",
        f"| 不符合 | {a_stat['不符合']} | {b_stat['不符合']} |",
        f"| 不适用 | {a_stat['不适用']} | {b_stat['不适用']} |",
        f"| 检查项合计 | {a_stat['合计']} | {b_stat['合计']} |",
        "",
    ]

    if ratio is None:
        lines += [
            "下降比例：无法计算（A 组违反项为 0，缺少对比基线，需复核检查清单或重新采集数据）。",
            "",
        ]
    else:
        verdict = "达标" if ratio >= 50 else "未达标"
        lines += [
            f"下降比例 = ({a_stat['不符合']} − {b_stat['不符合']}) / {a_stat['不符合']} × 100% ≈ {ratio:.1f}%",
            "",
            f"达标线 ≥50%：**{verdict}**",
            "",
        ]

    keys = sorted(set(a) | set(b), key=lambda key: (len(key), key))
    lines += [
        "## 二、逐项明细",
        "",
        "| 检查项 | A 组 | B 组 |",
        "|---|---|---|",
    ]
    for key in keys:
        lines.append(f"| {key} | {a.get(key, '—')} | {b.get(key, '—')} |")

    content = "\n".join(lines) + "\n"
    target = Path(out) if out else REPORTS_DIR / f"{case}-ab.md"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(content, encoding="utf-8")
    return target
