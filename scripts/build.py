#!/usr/bin/env python3
"""HLN-A 专家包构建脚本。

用法：
  python scripts/build.py          # 重新生成 SKILL.md → 校验 → 重打包 hln-a.zip
  python scripts/build.py --check  # 只校验，不写文件

校验项：
  1. plugin.json 版本可读
  2. Community Crunch 条目数 = INDEX 声明总数（502）
  3. 两份补丁快照的 `### ` 条目数 = 文件头声明的「收录版本条目」数
  4. 文档中反引号内的 `references/...` 路径存在
  5. SKILL.md 与 agents/hln-a.md 同步（由后者生成）
  6. hln-a.zip 与 hln-a/ 目录逐条目一致
"""
from __future__ import annotations

import json
import os
import re
import sys
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PKG = os.path.join(ROOT, "hln-a")
ZIP_PATH = os.path.join(ROOT, "hln-a.zip")

SKILL_DESCRIPTION = (
    "HLN-A: ARK: Survival Ascended (ASA) and ARK: Survival Evolved (ASE) expert. "
    "Covers taming and kibble, breeding and mutations, base building, maps, lore, "
    "official server rates, boss stats and tributes (ASE/ASA separate tables), "
    "official patch notes and Community Crunch archive, with mod facts kept in a "
    "separate category. Use when the user asks any ARK: Survival Ascended or "
    "ARK: Survival Evolved question."
)

SKILL_HEADER = (
    "<!-- 自动生成：由 scripts/build.py 从 agents/hln-a.md 生成，请勿手工编辑；"
    "修改指令请改 agents/hln-a.md 后运行 `python scripts/build.py`。 -->\n"
)

# 只校验这些文档里反引号包裹的 references/... 路径
LINK_FILES = [
    "README.md",
    "hln-a/README.md",
    "hln-a/agents/hln-a.md",
    "hln-a/SKILL.md",
    "hln-a/references/mods/INDEX.md",
    "hln-a/references/patch-notes/INDEX.md",
    "hln-a/references/patch-notes/recent-digest.md",
    "hln-a/references/community-crunch/INDEX.md",
]
LINK_RE = re.compile(r"`(references/[A-Za-z0-9_\-./]+)`")


def read(path: str) -> str:
    with open(path, encoding="utf-8") as f:
        return f.read()


def write(path: str, text: str) -> None:
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


def split_frontmatter(md: str):
    if md.startswith("---\n"):
        end = md.find("\n---\n", 4)
        if end != -1:
            return md[4:end], md[end + 5 :].lstrip("\n")
    return "", md


def build_skill() -> str:
    agent_md = read(os.path.join(PKG, "agents", "hln-a.md"))
    _, body = split_frontmatter(agent_md)
    front = (
        "---\n"
        "name: hln-a\n"
        f'description: "{SKILL_DESCRIPTION}"\n'
        "---\n\n"
    )
    return front + SKILL_HEADER + "\n" + body


def collect_files() -> list[str]:
    files = []
    for dp, dn, fn in os.walk(PKG):
        dn[:] = sorted(d for d in dn if d not in ("__pycache__", ".git"))
        for f in sorted(fn):
            rel = os.path.relpath(os.path.join(dp, f), ROOT).replace(os.sep, "/")
            files.append(rel)
    return sorted(files)


def pack_zip(files: list[str]) -> None:
    with zipfile.ZipFile(ZIP_PATH, "w", zipfile.ZIP_DEFLATED) as z:
        for rel in files:
            z.write(os.path.join(ROOT, rel), rel)


def check(zip_expected: bool = True) -> list[str]:
    errors: list[str] = []

    # 1. 版本
    try:
        meta = json.loads(read(os.path.join(PKG, ".codebuddy-plugin", "plugin.json")))
        version = meta.get("version", "")
        if not re.fullmatch(r"\d+\.\d+\.\d+", version):
            errors.append(f"plugin.json version 非法: {version!r}")
    except Exception as exc:  # pragma: no cover
        errors.append(f"plugin.json 无法解析: {exc}")
        version = "?"

    # 2. Community Crunch 条目数
    cc_idx = read(os.path.join(PKG, "references", "community-crunch", "INDEX.md"))
    m = re.search(r"收录总数：\*\*(\d+) 篇\*\*", cc_idx)
    declared_cc = int(m.group(1)) if m else -1
    actual_cc = 0
    cc_dir = os.path.join(PKG, "references", "community-crunch")
    for name in sorted(os.listdir(cc_dir)):
        if name.startswith("cc-") and name.endswith(".md"):
            actual_cc += len(re.findall(r"(?m)^## CC#", read(os.path.join(cc_dir, name))))
    if declared_cc != actual_cc:
        errors.append(f"Community Crunch 计数不一致：INDEX 声明 {declared_cc}，实际 {actual_cc}")

    # 3. 补丁快照条目数
    for fname in ("asa-server-patch-notes.md", "asa-pc-patch-notes.md"):
        text = read(os.path.join(PKG, "references", "patch-notes", fname))
        m = re.search(r"收录版本条目：(\d+)", text)
        declared = int(m.group(1)) if m else -1
        actual = len(re.findall(r"(?m)^### ", text))
        if declared != actual:
            errors.append(f"{fname} 条目数不一致：文件头声明 {declared}，实际 {actual}")

    # 4. references 路径
    for rel in LINK_FILES:
        fp = os.path.join(ROOT, rel)
        if not os.path.exists(fp):
            errors.append(f"缺少文件: {rel}")
            continue
        for token in LINK_RE.findall(read(fp)):
            target = os.path.join(ROOT, "hln-a", token)
            if not os.path.exists(target):
                errors.append(f"{rel} 指向不存在的路径: {token}")

    # 5. SKILL.md 同步
    expected_skill = build_skill()
    skill_path = os.path.join(PKG, "SKILL.md")
    if not os.path.exists(skill_path):
        errors.append("缺少 hln-a/SKILL.md（运行 python scripts/build.py 生成）")
    elif read(skill_path) != expected_skill:
        errors.append("hln-a/SKILL.md 与 agents/hln-a.md 不同步（运行 python scripts/build.py 重新生成）")

    # 6. zip 同步
    if zip_expected:
        files = collect_files()
        if not os.path.exists(ZIP_PATH):
            errors.append("缺少 hln-a.zip")
        else:
            with zipfile.ZipFile(ZIP_PATH) as z:
                names = sorted(z.namelist())
            if names != files:
                errors.append(
                    f"hln-a.zip 与 hln-a/ 不一致：zip {len(names)} 条目，目录 {len(files)} 条目"
                )
            else:
                for rel in files:
                    with zipfile.ZipFile(ZIP_PATH) as z:
                        if z.read(rel) != open(os.path.join(ROOT, rel), "rb").read():
                            errors.append(f"hln-a.zip 内容过期: {rel}")

    print(f"[check] plugin version = {version}")
    print(f"[check] CC entries = {actual_cc} (declared {declared_cc})")
    print(f"[check] files in hln-a/ = {len(collect_files())}")
    return errors


def main() -> int:
    only_check = "--check" in sys.argv[1:]

    if not only_check:
        write(os.path.join(PKG, "SKILL.md"), build_skill())
        print("[build] SKILL.md regenerated")
        files = collect_files()
        pack_zip(files)
        print(f"[build] hln-a.zip packed ({len(files)} entries)")

    errors = check(zip_expected=True)
    if errors:
        print("[FAIL]")
        for e in errors:
            print("  -", e)
        return 1
    print("[OK] all checks passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
