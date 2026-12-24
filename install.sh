#!/usr/bin/env bash
# MasterGao Skill 一键安装 / 更新入口（幂等，可反复执行）
#
# 安装或更新：
#   curl -fsSL https://skills.mastergao.top/install.sh | bash
# 装到其他 harness 的 Skills 根目录：
#   MG_SKILLS_ROOT=/path/to/skills curl -fsSL https://skills.mastergao.top/install.sh | bash
# 透传更新脚本参数（例如 --json / --check / --rollback）：
#   curl -fsSL https://skills.mastergao.top/install.sh | bash -s -- --json
#
# 仅使用系统自带 curl / python3 / tar；校验、备份、原子替换与降级保护由包内 update_skill.py 完成。
set -euo pipefail

BASE="${MG_SKILLS_BASE:-https://skills.mastergao.top}"
SKILL_NAME="mastergao-skills-usage-guide"
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT

for cmd in curl python3; do
    command -v "$cmd" >/dev/null 2>&1 || { echo "缺少必要命令: $cmd" >&2; exit 1; }
done

fetch() {
    curl -fsSL --retry 2 --retry-delay 1 --connect-timeout 10 --max-time 90 "$1" -o "$2"
}

fetch "$BASE/${SKILL_NAME}.tar.gz" "$TMP/${SKILL_NAME}.tar.gz"
fetch "$BASE/SHA256SUMS" "$TMP/SHA256SUMS"

# 传输完整性校验（失败即中止，本地已安装版本不受影响）
if command -v shasum >/dev/null 2>&1; then
    (cd "$TMP" && grep "  ${SKILL_NAME}.tar.gz\$" SHA256SUMS | shasum -a 256 -c -)
elif command -v sha256sum >/dev/null 2>&1; then
    (cd "$TMP" && grep "  ${SKILL_NAME}.tar.gz\$" SHA256SUMS | sha256sum -c -)
else
    echo "警告: 系统无 sha256 校验工具，跳过完整性校验" >&2
fi

python3 -c 'import sys,tarfile,pathlib,inspect; arc,dest=sys.argv[1],pathlib.Path(sys.argv[2]); tf=tarfile.open(arc,"r:gz"); ms=tf.getmembers(); assert all(not(m.issym() or m.islnk()) and ".." not in pathlib.Path(m.name).parts for m in ms), "unsafe tarball"; kw={"filter":"data"} if "filter" in inspect.signature(tarfile.TarFile.extractall).parameters else {}; tf.extractall(dest,**kw)' "$TMP/${SKILL_NAME}.tar.gz" "$TMP"
UPDATER="$TMP/${SKILL_NAME}/scripts/update_skill.py"
[ -f "$UPDATER" ] || { echo "安装包损坏: 缺少 scripts/update_skill.py" >&2; exit 1; }

# 目标根优先级：MG_SKILLS_ROOT > 本机已安装该 Skill 的根目录 > 默认 WorkBuddy 根
if [ -n "${MG_SKILLS_ROOT:-}" ]; then
    ROOT="$MG_SKILLS_ROOT"
else
    ROOT=""
    for candidate in \
        "$HOME/.workbuddy/skills" \
        "$HOME/.claude/skills" \
        "$HOME/.codex/skills" \
        "$HOME/.agents/skills"; do
        if [ -f "$candidate/$SKILL_NAME/SKILL.md" ]; then
            ROOT="$candidate"
            break
        fi
    done
    [ -n "$ROOT" ] || ROOT="$HOME/.workbuddy/skills"
fi

python3 "$UPDATER" --source "$TMP/${SKILL_NAME}.tar.gz" --target "$ROOT" "$@"
