#!/usr/bin/env python3
"""从上游拉取 iPhone 16 上的三个 Surge 远程模块，生成自托管镜像。

Siri 大模型的远程脚本与图标改指向本仓库；其它模块原样保留。
只在内容有变化时写入文件，方便 GitHub Actions 只在有更新时提交。
"""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OWNER = "xia30365"
REPO = "surge-modules"
BRANCH = "main"
RAW_BASE = f"https://raw.githubusercontent.com/{OWNER}/{REPO}/{BRANCH}/"

UPSTREAM_SIRI = "https://raw.githubusercontent.com/githubdulong/Script/master/BabyBackup"
UPSTREAM_SKIP = "https://raw.githubusercontent.com/czy13724/Surge/main/backup/sgmodule/Skip_Proxy%26Real-IP_Lists.sgmodule"
UPSTREAM_HIDE = "https://raw.githubusercontent.com/Rabbit-Spec/Surge/Master/Module/Spec/Hide-VPN-Icon/Moore/Hide-VPN-Icon.sgmodule"

FILES = [
    ("SiriLLM.request.js", f"{UPSTREAM_SIRI}/siri-llm/dist/SiriLLM.request.js", "scripts/siri-llm/SiriLLM.request.js"),
    ("SiriLLM.web.js", f"{UPSTREAM_SIRI}/siri-llm/dist/SiriLLM.web.js", "scripts/siri-llm/SiriLLM.web.js"),
    ("SiriLLM.image.js", f"{UPSTREAM_SIRI}/siri-llm/dist/SiriLLM.image.js", "scripts/siri-llm/SiriLLM.image.js"),
    ("SiriLLM.account.js", f"{UPSTREAM_SIRI}/siri-llm/dist/SiriLLM.account.js", "scripts/siri-llm/SiriLLM.account.js"),
    ("SiriLLM.panel.js", f"{UPSTREAM_SIRI}/siri-llm/dist/SiriLLM.panel.js", "scripts/siri-llm/SiriLLM.panel.js"),
    ("siri-llm icon", f"{UPSTREAM_SIRI}/icons/siri-llm.png", "icons/siri-llm.png"),
    ("SiriLLM LICENSE", f"{UPSTREAM_SIRI}/siri-llm/LICENSE", "licenses/siri-llm/LICENSE"),
    ("SiriLLM NOTICE", f"{UPSTREAM_SIRI}/siri-llm/NOTICE", "licenses/siri-llm/NOTICE"),
]


def fetch(url: str) -> bytes:
    result = subprocess.run(
        ["curl", "-fsSL", "--retry", "3", "--max-time", "30", "-A", "surge-modules-sync/1.0", url],
        capture_output=True,
    )
    if result.returncode != 0 or not result.stdout:
        raise RuntimeError(f"拉取失败: {url}: {result.stderr.decode(errors='replace').strip()}")
    return result.stdout


def write_if_changed(relative: str, data: bytes) -> bool:
    path = ROOT / relative
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists() and path.read_bytes() == data:
        return False
    path.write_bytes(data)
    return True


def mirror_siri_module(raw: bytes) -> bytes:
    text = raw.decode("utf-8")
    script_prefix = f"{UPSTREAM_SIRI}/siri-llm/dist/"
    icon_url = f"{UPSTREAM_SIRI}/icons/siri-llm.png"
    assert text.count(script_prefix) == 5, f"Siri 模块脚本地址数量异常: {text.count(script_prefix)}"
    text = text.replace(script_prefix, f"{RAW_BASE}scripts/siri-llm/")
    assert icon_url in text, "未找到 Siri 模块图标地址"
    text = text.replace(icon_url, f"{RAW_BASE}icons/siri-llm.png")
    homepage = f"#!homepage = https://github.com/{OWNER}/{REPO}"
    if "#!homepage" not in text:
        text = text.replace("#!author = baby\n", f"#!author = baby\n{homepage}\n", 1)
    return text.encode("utf-8")


def main() -> int:
    changed = 0

    # 1. Siri 大模型：模块改指向本仓库的脚本与图标，其余内容保持原样。
    raw_module = fetch(f"{UPSTREAM_SIRI}/siri-llm/Siri.LLM.sgmodule")
    if write_if_changed("modules/Siri-LLM.sgmodule", mirror_siri_module(raw_module)):
        changed += 1

    # 2. 其余模块与脚本资源。
    for name, url, relative in FILES:
        if write_if_changed(relative, fetch(url)):
            changed += 1

    # 3. 没有远程脚本的两个配置型模块，原样镜像。
    if write_if_changed("modules/Skip-Proxy-And-Real-IP-Lists.sgmodule", fetch(UPSTREAM_SKIP)):
        changed += 1
    if write_if_changed("modules/Hide-VPN-Icon.sgmodule", fetch(UPSTREAM_HIDE)):
        changed += 1

    print(f"同步完成，更新 {changed} 个文件。")
    return 0


if __name__ == "__main__":
    sys.exit(main())
