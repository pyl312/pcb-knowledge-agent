"""模型接入：OpenAI 兼容的 Chat Completions，只用标准库。"""

from __future__ import annotations

import json
import os
import urllib.error
import urllib.request
from pathlib import Path

from .config import REPO_ROOT

PROVIDERS = {
    "deepseek": {
        "url": "https://api.deepseek.com/chat/completions",
        "env": "DEEPSEEK_API_KEY",
        "model": "deepseek-chat",
    },
    "minimax": {
        "url": "https://api.minimax.chat/v1/text/chatcompletion_v2",
        "env": "MINIMAX_API_KEY",
        "model": "MiniMax-Text-01",
    },
}


def _load_dotenv() -> None:
    env_file = REPO_ROOT / ".env"
    if not env_file.exists():
        return
    for line in env_file.read_text(encoding="utf-8-sig").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, _, value = line.partition("=")
        os.environ.setdefault(key.strip(), value.strip().strip("\"'"))


def api_key(provider: str) -> str | None:
    _load_dotenv()
    env_name = PROVIDERS.get(provider, {}).get("env")
    if not env_name:
        raise ValueError(f"未知厂商：{provider}")
    return os.environ.get(env_name) or None


def chat(
    provider: str,
    system: str,
    user: str,
    temperature: float = 0.2,
    max_tokens: int = 4096,
    timeout: int = 300,
) -> str:
    config = PROVIDERS.get(provider)
    if config is None:
        raise ValueError(f"未知厂商：{provider}")

    key = api_key(provider)
    if not key:
        raise RuntimeError(
            f"缺少 API Key：请设置环境变量 {config['env']}，或在仓库根目录的 .env 中写入 {config['env']}=..."
        )

    payload = {
        "model": config["model"],
        "messages": [
            {"role": "system", "content": system},
            {"role": "user", "content": user},
        ],
        "temperature": temperature,
        "max_tokens": max_tokens,
        "stream": False,
    }
    request = urllib.request.Request(
        config["url"],
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Bearer {key}",
        },
        method="POST",
    )

    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            body = json.loads(response.read().decode("utf-8", errors="replace"))
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace")[:500]
        raise RuntimeError(f"{provider} 返回 HTTP {exc.code}：{detail}") from exc
    except urllib.error.URLError as exc:
        raise RuntimeError(f"{provider} 网络不可达：{exc.reason}") from exc

    choices = body.get("choices") or []
    if not choices:
        raise RuntimeError(f"{provider} 返回无 choices：{json.dumps(body, ensure_ascii=False)[:400]}")
    message = choices[0].get("message") or {}
    content = message.get("content")
    if not content:
        raise RuntimeError(f"{provider} 返回空内容：{json.dumps(body, ensure_ascii=False)[:400]}")
    return content


def model_name(provider: str) -> str:
    return PROVIDERS.get(provider, {}).get("model", provider)
