"""项目路径与可调参数。"""

from __future__ import annotations

import os
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
KNOWLEDGE_DIR = REPO_ROOT / "knowledge"
CASES_DIR = REPO_ROOT / "cases"
REPORTS_DIR = REPO_ROOT / "reports"

SCENE_DIRS = ("power", "mcu", "usb")

DEFAULT_LCEDA_PATH = r"C:\Program Files\lceda-pro\lceda-pro.exe"
LCEDA_ENV = "LCEDA_PRO_EXE"


def lceda_executable() -> Path:
    """优先读环境变量，其次用默认安装路径。"""
    return Path(os.environ.get(LCEDA_ENV) or DEFAULT_LCEDA_PATH)


def resolve_case(name: str) -> Path:
    """支持 cases/case1-ldo 与 case1-ldo 两种写法。"""
    path = Path(name)
    if path.is_absolute() and path.exists():
        return path
    for candidate in (REPO_ROOT / name, CASES_DIR / name):
        if candidate.exists():
            return candidate
    raise FileNotFoundError(f"找不到案例目录：{name}")
