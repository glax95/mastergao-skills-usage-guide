#!/usr/bin/env python3
"""把 Skill 的 SKILL.md 与全部 references 拼成一份完整阅读版镜像。

用法:
    python3 build_mirror.py --output <文件路径>
    python3 build_mirror.py            # 默认输出到当前目录 mastergao-skills-usage-guide.md

镜像由权威源自动生成，不要手工修改；更新 Skill 时可用 --mirror 显式刷新。
"""

import argparse
import re
from pathlib import Path

SKILL_DIR = Path(__file__).resolve().parent.parent
PARTS = [
    ("SKILL.md", "总览与更新契约"),
    ("references/usage-guide.md", "完整路由与规则"),
    ("references/remote-mode.md", "跨设备 / 新机器安装清单"),
    ("references/local-mode.md", "本机模式细则"),
    ("references/changelog.md", "版本变更记录"),
]
REF_TO_SECTION = {
    "usage-guide.md": "第 2 节「完整路由与规则」",
    "remote-mode.md": "第 3 节「跨设备 / 新机器安装清单」",
    "local-mode.md": "第 4 节「本机模式细则」",
    "changelog.md": "第 5 节「版本变更记录」",
    "README.md": "仓库 README",
}


def strip_inner_toc(text: str) -> str:
    """移除各分节自带的「## 目录」小节，只保留镜像顶部的统一目录。"""
    out, skipping = [], False
    for ln in text.splitlines():
        if re.match(r"^##\s+目录\s*$", ln.strip()):
            skipping = True
            continue
        if skipping:
            if re.match(r"^#{1,3}\s+", ln) or ln.strip() == "---":
                skipping = False
            else:
                continue
        out.append(ln)
    return "\n".join(out)


def demote_headings(text: str) -> str:
    """把分节内部标题整体降一级，避免与镜像顶部的 1..5 编号冲突。"""
    return "\n".join(
        "#" + ln if re.match(r"^#{1,5}\s+", ln) else ln
        for ln in text.splitlines()
    )


def clean(text: str, strip_frontmatter: bool = False) -> str:
    if strip_frontmatter:
        text = re.sub(r"^---\s*\n.*?\n---\s*\n", "", text, count=1, flags=re.S)
    text = strip_inner_toc(text)
    # 去掉指向 Skill 内部文件的相对链接，避免拼装后失效
    text = re.sub(r"\[([^\]]+)\]\((?:references/)?(?:usage-guide|remote-mode|local-mode|changelog)\.md\)", r"\1", text)
    text = re.sub(r"\[([^\]]+)\]\(README\.md\)", r"\1", text)
    # 去掉残留的裸文件名引用（含 references/ 前缀），替换为镜像内对应章节
    text = re.sub(
        r"(?<![\w.-])(?:references/)?(usage-guide|remote-mode|local-mode|changelog|README)\.md(?![\w.-])",
        lambda m: REF_TO_SECTION[m.group(1) + ".md"],
        text,
    )
    return text.strip()


def main():
    ap = argparse.ArgumentParser(description="生成完整阅读版镜像")
    ap.add_argument("--output", default="mastergao-skills-usage-guide.md")
    args = ap.parse_args()

    chunks = [
        "# MasterGao Skill 使用规范（完整合并版）",
        "",
        "> 本文件由 `mastergao-skills-usage-guide` Skill 自动生成，合并了原「跨设备/来源版」与「本机路径版」。",
        "> **分发服务器**：https://skills.mastergao.top ｜ **代码权威源**：https://github.com/glax95/mastergao-skills-usage-guide",
        "> 安装或更新：`curl -fsSL https://skills.mastergao.top/install.sh | bash`；也可对任何 Agent 说「我要更新这个 skill」。请勿手工编辑本文件。",
        "",
        "## 目录",
        "",
    ]
    for i, (_, title) in enumerate(PARTS, 1):
        chunks.append(f"{i}. {title}")
    chunks.append("")

    for i, (rel, title) in enumerate(PARTS, 1):
        p = SKILL_DIR / rel
        if not p.is_file():
            continue
        body = clean(p.read_text(encoding="utf-8"), strip_frontmatter=(rel == "SKILL.md"))
        # 去掉各部分的一级标题，其余标题降级，统一挂到镜像目录
        body = re.sub(r"^#\s+.*?\n+", "", body, count=1)
        body = demote_headings(body)
        chunks.append(f"---\n\n## {i}. {title}\n")
        chunks.append(body)
        chunks.append("")

    out = Path(args.output).expanduser()
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(chunks), encoding="utf-8")
    print(f"镜像已生成: {out} ({len(out.read_text(encoding='utf-8').splitlines())} 行)")


if __name__ == "__main__":
    main()
