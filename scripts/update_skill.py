#!/usr/bin/env python3
"""从权威源拉取并自更新 mastergao-skills-usage-guide Skill。

典型用法:
    python3 update_skill.py                    # 检查并更新（首次安装同样适用）
    python3 update_skill.py --check            # 只检查版本，不改动
    python3 update_skill.py --target <dir>     # 装/更新到指定 Skills 根目录
    python3 update_skill.py --source <path>    # 从本地 tarball/目录更新（离线/测试）
    python3 update_skill.py --mirror <file>    # 显式刷新指定阅读版镜像
    python3 update_skill.py --rollback         # 从最近一次隐藏备份恢复

仅使用 Python 标准库。任何校验失败都不会破坏现有本地 Skill。
"""

import argparse
import contextlib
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
import urllib.parse
import urllib.request
from pathlib import Path

SKILL_NAME = "mastergao-skills-usage-guide"
SERVER_BASE = "https://skills.mastergao.top"
DEFAULT_REPO = "glax95/mastergao-skills-usage-guide"
TARBALL_URL = f"{SERVER_BASE}/{SKILL_NAME}.tar.gz"
FALLBACK_TARBALL_URL = f"https://api.github.com/repos/{DEFAULT_REPO}/tarball/main"
UA = "MasterGaoSkillsGuide-Updater/1.2"
ALLOWED_HOSTS = {"skills.mastergao.top", "api.github.com", "raw.githubusercontent.com", "github.com"}
ALLOWED_TOP = {"SKILL.md", "README.md", "LICENSE", "VERSION", "CHANGELOG.md", "scripts", "references", "assets"}
MAX_FILE_BYTES = 5 * 1024 * 1024
MAX_TOTAL_BYTES = 30 * 1024 * 1024
MAX_TARBALL_BYTES = 40 * 1024 * 1024
MAX_MEMBERS = 2000
KEEP_BACKUPS = 3


def http_get(url: str, timeout: int = 60) -> bytes:
    u = urllib.parse.urlparse(url)
    if u.scheme != "https":
        raise ValueError("仅允许 HTTPS 源（禁止明文 http://）")
    if u.hostname not in ALLOWED_HOSTS:
        raise ValueError(f"不允许的源主机: {u.hostname}")
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/vnd.github+json"})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        chunks, total = [], 0
        while True:
            chunk = resp.read(65536)
            if not chunk:
                break
            total += len(chunk)
            if total > MAX_TARBALL_BYTES:
                raise ValueError(f"远端响应超过 {MAX_TARBALL_BYTES // 1024 // 1024}MB 上限")
            chunks.append(chunk)
        return b"".join(chunks)


def read_version(text: str) -> str:
    return (text or "").strip().splitlines()[0].strip() if (text or "").strip() else "0.0.0"


def parse_version(text: str):
    m = re.match(r"^v?(\d+)\.(\d+)\.(\d+)(?:[-+].*)?$", (text or "").strip())
    return tuple(int(x) for x in m.groups()) if m else None


def version_tuple(text: str):
    return parse_version(text) or (0, 0, 0)


def default_target() -> Path:
    """默认目标根 = 本脚本所在 Skill 目录的上两级（自适应任意自定义 Skills 根目录）。"""
    me = Path(__file__).resolve()
    if me.parent.name == "scripts" and me.parent.parent.name == SKILL_NAME:
        return me.parent.parent.parent
    return Path.home() / ".workbuddy" / "skills"


@contextlib.contextmanager
def file_lock(root: Path):
    """同一 Skills 根目录的更新互斥锁，避免多 Agent 并发替换。"""
    root.mkdir(parents=True, exist_ok=True)
    lock_path = root / f".{SKILL_NAME}.lock"
    with open(lock_path, "a+") as fh:
        if os.name == "nt":
            import msvcrt
            fh.seek(0)
            msvcrt.locking(fh.fileno(), msvcrt.LK_LOCK, 1)
        else:
            import fcntl
            fcntl.flock(fh.fileno(), fcntl.LOCK_EX)
        try:
            yield
        finally:
            if os.name == "nt":
                fh.seek(0)
                msvcrt.locking(fh.fileno(), msvcrt.LK_UNLCK, 1)
            else:
                fcntl.flock(fh.fileno(), fcntl.LOCK_UN)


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
    total = 0
    for item in skill_dir.rglob("*"):
        if item.is_symlink():
            raise ValueError(f"包含符号链接: {item.name}")
        if item.is_file():
            size = item.stat().st_size
            if size > MAX_FILE_BYTES:
                raise ValueError(f"文件过大: {item.name}")
            total += size
    if total > MAX_TOTAL_BYTES:
        raise ValueError(f"目录总大小超过 {MAX_TOTAL_BYTES // 1024 // 1024}MB 上限")
    vp = skill_dir / "VERSION"
    version = read_version(vp.read_text(encoding="utf-8")) if vp.is_file() else "0.0.0"
    if parse_version(version) is None and version != "0.0.0":
        raise ValueError(f"非法 VERSION 格式: {version}")
    body_version = re.search(r"^>\s*版本：\*\*(.+?)\*\*", raw, re.M)
    if body_version and body_version.group(1).strip() != version:
        raise ValueError(f"SKILL.md 版本 {body_version.group(1).strip()} 与 VERSION {version} 不一致")
    return version


def extract_tarball(data: bytes, dest: Path) -> Path:
    """安全解压 GitHub tarball：剥离首层目录、拒绝链接与路径穿越、限制总量与白名单。"""
    if len(data) > MAX_TARBALL_BYTES:
        raise ValueError(f"tarball 超过 {MAX_TARBALL_BYTES // 1024 // 1024}MB 上限")
    with tarfile.open(fileobj=io.BytesIO(data), mode="r:gz") as tf:
        members = tf.getmembers()
        if not members:
            raise ValueError("空 tarball")
        if len(members) > MAX_MEMBERS:
            raise ValueError(f"成员数超过 {MAX_MEMBERS} 上限")
        first = members[0].name.split("/")[0]
        top_names = {m.name.split("/")[1] for m in members if "/" in m.name and m.name.startswith(first + "/")}
        if "SKILL.md" not in top_names:
            raise ValueError("tarball 根层缺少 SKILL.md")
        total = 0
        for m in members:
            rel = m.name
            if rel == first or rel.startswith(first + "/"):
                rel = rel[len(first):].lstrip("/")
            norm = rel.replace("\\", "/")
            parts = Path(norm).parts
            if not norm:
                if m.isdir():
                    continue
                raise ValueError(f"非法根成员: {m.name}")
            if ".." in parts or Path(norm).is_absolute() or norm.startswith("~"):
                raise ValueError(f"路径穿越: {m.name}")
            if m.issym() or m.islnk():
                raise ValueError(f"包含链接成员: {m.name}")
            if not (m.isfile() or m.isdir()):
                raise ValueError(f"不支持的成员类型: {m.name}")
            if parts[0] not in ALLOWED_TOP:
                continue
            target = dest / Path(norm)
            if target.is_symlink():
                raise ValueError(f"目标存在符号链接: {norm}")
            if m.isdir():
                target.mkdir(parents=True, exist_ok=True)
                continue
            src = tf.extractfile(m)
            if src is None:
                continue
            body = src.read(MAX_FILE_BYTES + 1)
            if len(body) > MAX_FILE_BYTES:
                raise ValueError(f"文件过大: {norm}")
            total += len(body)
            if total > MAX_TOTAL_BYTES:
                raise ValueError(f"解压总大小超过 {MAX_TOTAL_BYTES // 1024 // 1024}MB 上限")
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(body)
    return dest


def assert_no_symlinks(path: Path) -> None:
    for item in path.rglob("*"):
        if item.is_symlink():
            raise ValueError(f"本地源含符号链接，已拒绝: {item}")


def load_source(source: str, dest: Path) -> None:
    if source.startswith("http://") or source.startswith("https://"):
        extract_tarball(http_get(source), dest)
    else:
        p = Path(source).expanduser().resolve()
        if not p.exists():
            raise ValueError(f"本地源不存在: {p}")
        if p.is_dir():
            for item in p.iterdir():
                if item.name not in ALLOWED_TOP:
                    continue
                if item.is_symlink():
                    raise ValueError(f"本地源含符号链接，已拒绝: {item}")
                d = dest / item.name
                if item.is_dir():
                    assert_no_symlinks(item)
                    shutil.copytree(item, d, symlinks=False)
                else:
                    shutil.copy2(item, d)
        elif p.suffix == ".gz" or str(p).endswith(".tar.gz"):
            extract_tarball(p.read_bytes(), dest)
        else:
            raise ValueError(f"不支持的本地源格式: {p}")


def backups_of(root: Path):
    return sorted(
        p for p in root.iterdir()
        if p.is_dir() and p.name.startswith(f".{SKILL_NAME}.backup.")
    )


def prune_backups(root: Path, keep: int = KEEP_BACKUPS) -> None:
    for stale in backups_of(root)[:-keep]:
        shutil.rmtree(stale, ignore_errors=True)


def swap_in(src: Path, local: Path, root: Path, keep_backup: bool = True):
    """原子化把 src 装入 local；先备份旧版，任何失败都恢复旧版。返回备份路径。"""
    ts = datetime.datetime.now().strftime("%Y%m%d-%H%M%S-%f")
    backup, staging, old = None, root / f".{SKILL_NAME}.staging.{ts}", root / f".{SKILL_NAME}.old.{ts}"
    try:
        if local.is_dir() and keep_backup:
            backup = root / f".{SKILL_NAME}.backup.{ts}"
            shutil.copytree(local, backup, symlinks=False)
        shutil.copytree(src, staging, symlinks=False)
        check_skill_dir(staging)
        if local.is_dir():
            os.replace(local, old)
        try:
            os.replace(staging, local)
        except OSError:
            if old.exists() and not local.exists():
                os.replace(old, local)
            raise
        check_skill_dir(local)
        if old.exists():
            shutil.rmtree(old, ignore_errors=True)
        prune_backups(root)
        return backup
    except Exception:
        if staging.exists():
            shutil.rmtree(staging, ignore_errors=True)
        if old.exists() and not local.exists():
            os.replace(old, local)
        elif old.exists():
            shutil.rmtree(old, ignore_errors=True)
        if backup and backup.exists():
            shutil.rmtree(backup, ignore_errors=True)
        raise


def sync_mirrors(staged: Path, paths) -> list:
    builder = staged / "scripts" / "build_mirror.py"
    if not builder.is_file():
        return []
    done = []
    for m in paths:
        m.parent.mkdir(parents=True, exist_ok=True)
        r = subprocess.run(
            [sys.executable, str(builder), "--output", str(m)],
            capture_output=True, text=True,
        )
        if r.returncode == 0:
            done.append(str(m))
    return done


def main():
    ap = argparse.ArgumentParser(description="从权威源更新 MasterGao Skill")
    ap.add_argument("--check", action="store_true", help="只检查远端版本，不改动")
    ap.add_argument("--target", default=None, help="目标 Skills 根目录（默认按本脚本所在位置推导）")
    ap.add_argument("--source", default=TARBALL_URL, help="权威源 tarball URL 或本地 tarball/目录")
    ap.add_argument("--mirror", action="append", default=[], help="显式刷新指定阅读版镜像路径，可重复")
    ap.add_argument("--sync-mirror", action="store_true", help="若当前工作目录已有同名镜像则刷新它")
    ap.add_argument("--allow-downgrade", action="store_true", help="允许从高版本回退到低版本")
    ap.add_argument("--rollback", action="store_true", help="从最近一次隐藏备份恢复")
    ap.add_argument("--json", action="store_true", help="JSON 输出")
    args = ap.parse_args()

    root = Path(args.target).expanduser() if args.target else default_target()
    local = root / SKILL_NAME
    local_version = read_version((local / "VERSION").read_text(encoding="utf-8")) if (local / "VERSION").is_file() else "未安装"

    def emit(result, code=0):
        if args.json:
            print(json.dumps(result, ensure_ascii=False, indent=2))
        else:
            if result.get("message"):
                print(result["message"])
            if "hint" in result:
                print(f"提示: {result['hint']}")
        return code

    try:
        with file_lock(root):
            if args.rollback:
                bks = backups_of(root)
                if not bks:
                    return emit({"action": "rollback", "error": "没有可回滚的隐藏备份"}, 2)
                chosen = bks[-1]
                check_skill_dir(chosen)
                ver = read_version((chosen / "VERSION").read_text(encoding="utf-8"))
                backup = swap_in(chosen, local, root)
                return emit({
                    "action": "rollback", "changed": True,
                    "from": local_version, "to": ver,
                    "restored_from": str(chosen), "backup": str(backup) if backup else None,
                    "message": f"回滚完成: {local_version} → {ver} ｜ 恢复自 {chosen}",
                })

            with tempfile.TemporaryDirectory(prefix="mastergao-guide-") as td:
                staged = Path(td) / SKILL_NAME
                staged.mkdir(parents=True, exist_ok=True)
                try:
                    load_source(args.source, staged)
                    remote_version = check_skill_dir(staged)
                except Exception as e:
                    return emit({"action": "check" if args.check else "update", "error": str(e),
                                 "message": f"更新失败（本地未受影响）: {e}"}, 2)

                local_tuple = parse_version(local_version)
                remote_tuple = parse_version(remote_version)
                downgrade = bool(local_tuple and remote_tuple and local_tuple > remote_tuple)
                up_to_date = local.is_dir() and local_version == remote_version

                if args.check:
                    return emit({
                        "action": "check", "installed": local.is_dir(),
                        "local": local_version, "remote": remote_version,
                        "up_to_date": up_to_date, "downgrade": downgrade,
                        "source": args.source,
                        "message": (f"本地版本: {local_version} ｜ 权威源版本: {remote_version} ｜ "
                                    f"{'已是最新' if up_to_date else ('本地高于权威源' if downgrade else '需要更新')}"),
                        "hint": "本地未安装，运行 update_skill.py 即可安装" if not local.is_dir() else None,
                    })

                if up_to_date:
                    cwd_mirror = Path.cwd() / f"{SKILL_NAME}.md"
                    hint = None
                    if cwd_mirror.is_file():
                        if args.mirror or args.sync_mirror:
                            sync_mirrors(staged, [Path(p).expanduser() for p in args.mirror] +
                                         ([cwd_mirror] if args.sync_mirror else []))
                        else:
                            hint = f"工作区镜像 {cwd_mirror.name} 未自动刷新；如需同步请加 --sync-mirror 或 --mirror <路径>"
                    return emit({
                        "action": "update", "changed": False, "installed": True,
                        "local": local_version, "remote": remote_version, "up_to_date": True,
                        "message": f"已是最新版 {remote_version}，无需更新。", "hint": hint,
                    })

                if downgrade and not args.allow_downgrade:
                    return emit({
                        "action": "update", "changed": False, "installed": True,
                        "local": local_version, "remote": remote_version, "downgrade": True,
                        "error": "downgrade_refused",
                        "message": f"拒绝降级: 本地 {local_version} 高于权威源 {remote_version}；确认回退请加 --allow-downgrade",
                    }, 3)

                backup = swap_in(staged, local, root)
                mirror_paths = [Path(p).expanduser() for p in args.mirror]
                if args.sync_mirror:
                    cwd_mirror = Path.cwd() / f"{SKILL_NAME}.md"
                    if cwd_mirror.is_file():
                        mirror_paths.append(cwd_mirror)
                mirrors = sync_mirrors(staged, mirror_paths)
                msg = (f"更新完成: {local_version} → {remote_version} ｜ "
                       f"目标: {local} ｜ 备份: {backup if backup else '首次安装，无备份'}")
                if mirrors:
                    msg += " ｜ 同步镜像: " + ", ".join(mirrors)
                return emit({
                    "action": "update", "changed": True, "installed": True,
                    "local": local_version, "remote": remote_version, "up_to_date": True,
                    "target": str(local), "backup": str(backup) if backup else None,
                    "mirrors": mirrors, "message": msg,
                })
    except Exception as e:
        return emit({"action": "error", "error": str(e), "message": f"操作失败（已尝试保持本地完整）: {e}"}, 2)


if __name__ == "__main__":
    sys.exit(main())
