"""lceda-pro CLI 封装：统一子进程调用、JSON 解析与错误处理。"""

from __future__ import annotations

import json
import subprocess
from dataclasses import dataclass
from pathlib import Path

from .config import lceda_executable


@dataclass
class CliResult:
    ok: bool
    returncode: int
    data: dict | None
    text: str
    error: str | None = None

    @property
    def value(self) -> dict:
        if not self.data:
            return {}
        value = self.data.get("value")
        return value if isinstance(value, dict) else {}

    def summary(self) -> str:
        if self.error:
            return f"失败：{self.error}"
        if self.data is None:
            return self.text.strip()[:400] or "无输出"
        return json.dumps(self.data, ensure_ascii=False)


def _parse_json(text: str) -> dict | None:
    stripped = text.strip()
    if not stripped:
        return None
    try:
        parsed = json.loads(stripped)
        return parsed if isinstance(parsed, dict) else None
    except json.JSONDecodeError:
        start, end = stripped.find("{"), stripped.rfind("}")
        if start == -1 or end <= start:
            return None
        try:
            parsed = json.loads(stripped[start:end + 1])
            return parsed if isinstance(parsed, dict) else None
        except json.JSONDecodeError:
            return None


def run(args: list[str], timeout: int = 180, dry_run: bool = False) -> CliResult:
    """调用 lceda-pro。dry_run 只回显命令，不真正执行。"""
    exe = lceda_executable()
    command = [str(exe), *args]

    if dry_run:
        return CliResult(ok=True, returncode=0, data=None, text="dry-run: " + " ".join(command))

    if not exe.exists():
        return CliResult(
            ok=False,
            returncode=-1,
            data=None,
            text="",
            error=f"找不到 lceda-pro 可执行文件：{exe}（可设置环境变量 LCEDA_PRO_EXE）",
        )

    try:
        completed = subprocess.run(
            command,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=timeout,
        )
    except subprocess.TimeoutExpired:
        return CliResult(ok=False, returncode=-1, data=None, text="", error=f"命令超时（{timeout}s）")
    except OSError as exc:
        return CliResult(ok=False, returncode=-1, data=None, text="", error=str(exc))

    data = _parse_json(completed.stdout)
    ok = completed.returncode == 0 and (data is None or data.get("ok", True) is not False)
    error = None
    if data is not None and data.get("ok") is False:
        error = str(data.get("error") or data.get("message") or "命令返回 ok=false")
    elif completed.returncode != 0:
        error = (completed.stderr or completed.stdout or "").strip()[:400] or f"退出码 {completed.returncode}"

    return CliResult(ok=ok, returncode=completed.returncode, data=data, text=completed.stdout, error=error)


def doctor(dry_run: bool = False) -> CliResult:
    return run(["doctor"], timeout=60, dry_run=dry_run)


def open_project(path: str | Path, headless: bool = False, dry_run: bool = False) -> CliResult:
    args = ["open", "--path", str(path)]
    if headless:
        args += ["--headless", "true"]
    return run(args, timeout=300, dry_run=dry_run)


def sessions(dry_run: bool = False) -> CliResult:
    return run(["session", "list"], timeout=60, dry_run=dry_run)


def invoke(
    session: str,
    code: str | None = None,
    code_file: str | Path | None = None,
    args: dict | None = None,
    timeout: int = 300,
    dry_run: bool = False,
) -> CliResult:
    """在会话的命令空间里执行 JS 代码片段。"""
    command = ["invoke", "--session", str(session)]
    if code_file is not None:
        command += ["--code-file", str(code_file)]
    elif code is not None:
        command += ["--code", code]
    else:
        raise ValueError("必须提供 code 或 code_file")
    if args is not None:
        command += ["--args", json.dumps(args, ensure_ascii=False)]
    # CLI 的 invoke 预算独立于子进程超时，默认只有 60s；不转发会让长步骤在 60s 被截断。
    # 留 2s 余量，让 CLI 自己的超时回包先返回，而不是被子进程强杀成无结构输出。
    budget_ms = max(1000, timeout * 1000 - 2000)
    command += ["--timeout", str(budget_ms)]
    return run(command, timeout=timeout, dry_run=dry_run)


def validate_format(path: str | Path, dry_run: bool = False) -> CliResult:
    return run(["format", "validate", str(path)], timeout=120, dry_run=dry_run)
