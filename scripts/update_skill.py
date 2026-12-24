#!/usr/bin/env python3
"""从权威源拉取并自更新 mastergao-skills-usage-guide Skill。

典型用法:
    python3 update_skill.py                    # 检查并更新（首次安装同样适用）
    python3 update_skill.py --check            # 只检查版本，不改动
    python3 update_skill.py --target <dir>     # 装/更新到指定 Skills 根目录
    python3 update_skill.py --source <path>    # 从本地 tarball/目录更新（离线/测试）

仅使用 Python 标准库。任何校验失败都不会破坏现有本地 Skill。
"""

import argparse
import datetime
import io
import json
import os
import re
import shutil
import subprocess
import sys
import tarfile
import tempfile
import urllib.request
from pathlib import Path

SKILL_NAME = "mastergao-skills-usage-guide"
DEFAULT_REPO = "glax95/mastergao-skills-usage-guide"
TARBALL_URL = f"https://api.github.com/repos/{DEFAULT_REPO}/tarball/main"
UA = "MasterGaoSkillsGuide-Updater/1.0"
ALLOWED_TOP = {"SKILL.md", "README.md", "LICENSE", "VERSION", "CHANGELOG.md", "scripts", "references", "assets"}
MAX_FILE_BYTES = 5 * 1024 * 1024


def http_get(url: str, timeout: int = 60) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/vnd.github+json"})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return resp.read()


def read_version(text: str) -> str:
    return (text or "").strip().splitlines()[0].strip() if (text or "").strip() else "0.0.0"


def check_skill_dir(skill_dir: Path) -> str:
    """校验解压后的 Skill 目录，返回版本号；失败抛 ValueError。"""
    p = skill_dir / "SKILL.md"
    if not p.is_file():
        raise ValueError("缺少 SKILL.md")
    raw = p.read_text(encoding="utf-8")
    m = re.match(r"^---\s*\n(.*?)\n---", raw, re.S)
    if not m:
        raise ValueError("SKILL.md 缺少 YAML frontmatter")
    nm = re.search(r"^name:\s*(.+)$", m.group(1), re.M)
    if not nm or nm.group(1).strip().strip("\"'") != SKILL_NAME:
        raise ValueError(f"SKILL.md 的 name 字段不匹配: {nm.group(1) if nm else 'None'}")
    for item in skill_dir.rglob("*"):
        if item.is_symlink():
            raise ValueError(f"包含符号链接: {item.name}")
        if item.is_file() and item.stat().st_size > MAX_FILE_BYTES:
            raise ValueError(f"文件过大: {item.name}")
    vp = skill_dir / "VERSION"
    return read_version(vp.read_text(encoding="utf-8")) if vp.is_file() else "0.0.0"


def extract_tarball(data: bytes, dest: Path) -> Path:
    """安全解压 GitHub tarball：剥离首层目录、校验路径穿越、只保留白名单顶层项。"""
    with tarfile.open(fileobj=io.BytesIO(data), mode="r:gz") as tf:
        members = [m for m in tf.getmembers() if m.isfile() or m.isdir()]
        if not members:
            raise ValueError("空 tarball")
        first = members[0].name.split("/")[0]
        top_names = {m.name.split("/")[1] for m in members if "/" in m.name and m.name.startswith(first + "/")}
        if "SKILL.md" not in top_names:
            raise ValueError("tarball 根层缺少 SKILL.md")
        for m in members:
            rel = m.name
            if rel == first or rel.startswith(first + "/"):
                rel = rel[len(first):].lstrip("/")
            if not rel:
                continue
            parts = Path(rel).parts
            if ".." in parts or Path(rel).is_absolute():
                raise ValueError(f"路径穿越: {m.name}")
            if parts[0] not in ALLOWED_TOP:
                continue
            if m.issym() or m.islnk():
                raise ValueError(f"包含链接成员: {m.name}")
            target = dest / rel
            if m.isdir():
                target.mkdir(parents=True, exist_ok=True)
            else:
                target.parent.mkdir(parents=True, exist_ok=True)
                src = tf.extractfile(m)
                if src is None:
                    continue
                body = src.read(MAX_FILE_BYTES + 1)
                if len(body) > MAX_FILE_BYTES:
                    raise ValueError(f"文件过大: {rel}")
                target.write_bytes(body)
    return dest


def load_source(source: str, dest: Path) -> None:
    if source.startswith("http://") or source.startswith("https://"):
        extract_tarball(http_get(source), dest)
    else:
        p = Path(source).expanduser().resolve()
        if not p.exists():
            raise ValueError(f"本地源不存在: {p}")
        if p.is_dir():
            for item in p.iterdir():
                if item.name in ALLOWED_TOP:
                    d = dest / item.name
                    if item.is_dir():
                        shutil.copytree(item, d, symlinks=False)
                    else:
                        shutil.copy2(item, d)
        elif p.suffix == ".gz" or str(p).endswith(".tar.gz"):
            extract_tarball(p.read_bytes(), dest)
        else:
            raise ValueError(f"不支持的本地源格式: {p}")


def main():
    ap = argparse.ArgumentParser(description="从权威源更新 MasterGao Skill")
    ap.add_argument("--check", action="store_true", help="只检查远端版本，不改动本地")
    ap.add_argument("--target", default=str(Path.home() / ".workbuddy" / "skills"), help="目标 Skills 根目录")
    ap.add_argument("--source", default=TARBALL_URL, help="权威源 tarball URL 或本地 tarball/目录")
    ap.add_argument("--mirror", default=None, help="额外同步完整指南的镜像文件路径")
    ap.add_argument("--json", action="store_true", help="JSON 输出")
    args = ap.parse_args()

    root = Path(args.target).expanduser()
    local = root / SKILL_NAME
    local_version = read_version((local / "VERSION").read_text(encoding="utf-8")) if (local / "VERSION").is_file() else "未安装"

    with tempfile.TemporaryDirectory(prefix="mastergao-guide-") as td:
        staged = Path(td) / SKILL_NAME
        staged.mkdir(parents=True, exist_ok=True)
        try:
            load_source(args.source, staged)
            remote_version = check_skill_dir(staged)
        except Exception as e:
            print(f"更新失败（本地未受影响）: {e}", file=sys.stderr)
            return 2

        if args.check:
            result = {
                "local": local_version,
                "remote": remote_version,
                "up_to_date": local_version == remote_version,
                "source": args.source,
            }
            if args.json:
                print(json.dumps(result, ensure_ascii=False, indent=2))
            else:
                print(f"本地版本: {local_version} ｜ 权威源版本: {remote_version} ｜ "
                      f"{'已是最新' if result['up_to_date'] else '需要更新'}")
            return 0

        if local_version == remote_version and local.is_dir():
            print(f"已是最新版 {remote_version}，无需更新。")
            return 0

        # 校验通过后才备份并替换
        backup = None
        if local.is_dir():
            ts = datetime.datetime.now().strftime("%Y%m%d-%H%M%S")
            backup = root / f".{SKILL_NAME}.backup.{ts}"
            shutil.copytree(local, backup, symlinks=False)
            shutil.rmtree(local)

        local.parent.mkdir(parents=True, exist_ok=True)
        shutil.copytree(staged, local, symlinks=False)
        check_skill_dir(local)

        # 同步工作区镜像（显式 --mirror，或当前目录下已有同名文件）
        mirrors = []
        mirror_candidates = []
        if args.mirror:
            mirror_candidates.append(Path(args.mirror).expanduser())
        else:
            cwd_candidate = Path.cwd() / f"{SKILL_NAME}.md"
            if cwd_candidate.is_file():
                mirror_candidates.append(cwd_candidate)
        builder = staged / "scripts" / "build_mirror.py"
        if builder.is_file():
            for m in mirror_candidates:
                m.parent.mkdir(parents=True, exist_ok=True)
                r = subprocess.run(
                    [sys.executable, str(builder), "--output", str(m)],
                    capture_output=True, text=True,
                )
                if r.returncode == 0:
                    mirrors.append(str(m))

        msg = (f"更新完成: {local_version} → {remote_version} ｜ "
               f"目标: {local} ｜ 备份: {backup if backup else '首次安装，无备份'}")
        if mirrors:
            msg += " ｜ 同步镜像: " + ", ".join(mirrors)
        print(msg)
        return 0


if __name__ == "__main__":
    sys.exit(main())
