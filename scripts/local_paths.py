#!/usr/bin/env python3
"""输出本机已安装 Skill 的绝对路径清单与 name 一致性校验（只读）。

用法:
    python3 local_paths.py                  # 人类可读分组表
    python3 local_paths.py --json           # 机器可读 JSON
    python3 local_paths.py --root <dir>     # 指定其他 Skill 根目录
"""

import argparse
import json
import os
import re
import sys
from pathlib import Path

GROUPS = {
    "研发工程链": [
        "oil-explore", "oil-research", "oil-plan", "oil-bug-fix", "oil-code-review",
        "oil-govern", "oil-delegate", "oil-refactor", "explore",
        "systematic-debugging", "verification-before-completion",
    ],
    "UI / 视觉 / 设计链": [
        "oil-ui", "ui-ux-mastery", "ui-ux-pro-max", "draw-ui", "oil-motion-effect",
        "oil-motion", "oil-visual", "ui-refit-workflow", "ui-ux-retrofit",
        "grok-designer", "web-app-branding", "impeccable-design-guide",
        "website-ui-designer",
    ],
    "知识 / 个人空间": ["moyu-agent"],
    "演示 / 文档 / 课程": [
        "oil-slide", "frontend-slides", "guizang-ppt-skill", "ppt-master",
        "docx", "pdf", "pptx", "xlsx", "html-doc", "oil-html", "codebase-to-course",
    ],
    "视频 / 自媒体链": [
        "oil-tone", "copywriting-science", "screen-studio-editor", "video-editor",
        "oil-subtitle", "qwen-subtitle", "oil-cover", "video-publisher", "hypit",
        "oil-video-article", "oil-diff", "oil-icon", "natural-tts",
    ],
    "Skill 工程": [
        "oil-skill-creator", "find-skills", "mastergao-skills-usage-guide",
    ],
    "产品 / 交付 / 运营": [
        "ai-product-architect", "ai-textbook-to-course", "app-dev-standards",
        "product-analysis", "product-report-html", "productpilot-sync",
        "section-report", "booklens-remote-split", "book-to-checklists",
        "mastergao-app-onboard", "mastergao-iteration", "workbuddy-to-windows-handover",
        "agent-handoff", "agent-relay", "cloud-auth-sync", "humanizer",
        "life-tool-webapp", "market-researcher", "obsidian", "obsidian-memory-sync",
        "vibehub",
    ],
}

BRIEF = {
    "oil-explore": "只读摸底陌生仓库/调用链/快测入口，主动先用",
    "oil-research": "联网查证一手资料/竞品/选型并落盘长报告",
    "oil-plan": "开发方案/分级派发契约/合并清单；进 L2/L3 前先 oil-explore",
    "oil-bug-fix": "原因不明的报错/崩溃，先复现找根因、源头修",
    "oil-code-review": "改动后交付/PR/合并前主动审，风险分级只读",
    "oil-govern": "长期文档/AGENTS.md/快慢测试/Worktree 治理",
    "oil-delegate": "委托边界清楚的任务给外部 CLI；普通问答不用",
    "oil-refactor": "不改外部行为的结构重构并验证等价",
    "explore": "只读子 Agent 大范围探索；与 oil-explore 二选一",
    "systematic-debugging": "提修复前先做根因排查与防御；与 oil-bug-fix 二选一",
    "verification-before-completion": "声称完成/修好/通过前先跑验证拿证据",
    "oil-ui": "设计判断/方向探索/三方向对比/DESIGN.md/截图打磨",
    "ui-ux-mastery": "做到世界一流：量化诊断+评分卡一票否决；与 oil-ui 二选一",
    "ui-ux-pro-max": "选风格/配色/字体；与 oil-ui 正交互补可串联",
    "draw-ui": "从零出 UI 稿/截图还原 HTML/CSS/小程序",
    "oil-motion-effect": "界面微交互动效手感；静态排版不管",
    "oil-motion": "视频/序列帧→网页动画、绿幕抠色补帧",
    "oil-visual": "漫画墨线风格解释图与透明插画素材",
    "ui-refit-workflow": "老项目受控改造；冻结业务逻辑/DB/API/路由，审查只读",
    "ui-ux-retrofit": "与 ui-refit-workflow 几乎重叠，二选一默认保留后者",
    "grok-designer": "显式点名才用的外部设计顾问评审，可能收费",
    "web-app-branding": "logo/图标/manifest/SW/PWA；app-dev-standards 内置",
    "impeccable-design-guide": "视觉设计语言与 24 条调优指令；与 oil-ui 按输入物二选一",
    "website-ui-designer": "端到端网站 UI 设计；与 draw-ui/oil-ui 按输入物二选一",
    "oil-slide": "设计感演示/图文卡片，先视觉稿再核验，按需 PPTX",
    "frontend-slides": "动效丰富 HTML 演示 / PPTX 转网页",
    "guizang-ppt-skill": "杂志风/瑞士风网页 PPT；⚠️ 上游硬编码个人路径",
    "ppt-master": "原生可编辑 .pptx 生成/重建/模板填充",
    "docx": "原生 Word .docx/.dotx 读写编辑",
    "pdf": "PDF 读取/抽取/合并/拆分/旋转/水印/表单",
    "pptx": ".pptx/.potx 读、抽取、生成",
    "xlsx": ".xlsx/.xlsm/.csv/.tsv 读写、公式、图表",
    "html-doc": "Markdown/结构化组件→宽表/流程/证据板 HTML",
    "oil-html": "仅显式点名：个人风格单页 HTML 分享文档",
    "codebase-to-course": "代码库→面向非技术人的交互式单页 HTML 课程",
    "oil-tone": "中英文案润色；底稿是封闭事实源，不编造数据",
    "copywriting-science": "英文营销文案生成（说服研究依据）",
    "screen-studio-editor": ".screenstudio 工程剪辑；不烧录字幕",
    "video-editor": "现成 MP4/MOV/MKV 粗剪；不碰 screenstudio 工程",
    "oil-subtitle": "成片转录/校对/烧录中文字幕",
    "qwen-subtitle": "显式点名：纠错字幕/授权声音配音",
    "oil-cover": "仅显式点名：小红书/B站封面三画幅",
    "video-publisher": "多平台草稿准备/恢复上传，默认停在发布前",
    "hypit": "AI Agent 导演/制作视频、SVML/SVS 编排",
    "oil-video-article": "视频+字幕→公众号 Markdown 图文稿",
    "oil-diff": "git 改动→可视化 HTML 汇报页；不改代码",
    "oil-icon": "成套图标（宫格生图+切分+去背景透明 PNG）",
    "natural-tts": "网页接入真人朗读（edge-tts，免费无 Key）",
    "oil-skill-creator": "新建/评审/整改/发布 Skill；不执行目标 Skill 业务",
    "find-skills": "发现新 Skill；本机已装齐一般不需再用它安装",
    "mastergao-skills-usage-guide": "全量 Skill 索引与自更新协议；一句话拉取最新版",
    "ai-product-architect": "想法→可开工 AI 产品方案（问卷/PRD/架构/商业化）",
    "ai-textbook-to-course": "书/资料→完整可自学课程应用",
    "app-dev-standards": "Web 研发统一基线（内置 UI/动效/品牌），交付前自检",
    "product-analysis": "诊断产品六条线→交互式 HTML 迭代方案",
    "product-report-html": "迭代复盘/产品分析报告单文件 HTML",
    "productpilot-sync": "把真实进展同步进 ProductPilot / 查询产品库",
    "section-report": "剖面 SECTION 站点新增研究报告并接入上线",
    "booklens-remote-split": "另一会话把 PDF/EPUB 拆成 BOOKLENS 八份清单",
    "book-to-checklists": "书 PDF/EPUB→书析 BOOKLENS 八份清单并注册上线",
    "mastergao-app-onboard": "新应用接入 mastergao.top 自动部署流水线 + SSO",
    "mastergao-iteration": "mastergao.top 站点迭代开工/收工；需 ORG_HANDOFF_TOKEN",
    "workbuddy-to-windows-handover": "跨机 Windows 交接包；先过 app-dev-standards 闸门",
    "agent-handoff": "事实包+契约包+执行包交接；与 LEDGER 是两套机制",
    "agent-relay": "同机文件信箱传话；与 LEDGER 冲突，默认不用",
    "cloud-auth-sync": "WorkBuddy 云服务登录+数据隔离；需先对齐 Neon 基线",
    "humanizer": "去除 AI 写作痕迹（英文为主）",
    "life-tool-webapp": "数据驱动纯前端生活工具端到端流水线",
    "market-researcher": "市场调研 TAM/SAM/SOM、消费者洞察、定位",
    "obsidian": "操作 Obsidian vault / obsidian-cli",
    "obsidian-memory-sync": "Obsidian 库当永久记忆；⚠️ 默认写死 Windows 路径",
    "vibehub": "Vibe Coding 中口语→术语补全层，横跨所有编程任务",
    "moyu-agent": "「墨屿」个人知识与记录空间的外部 Agent 算力：AI 整理/洞察/选题/资料库；自带版本同步",
}


def parse_name(path: Path):
    try:
        text = path.read_text(encoding="utf-8")
    except Exception:
        return None
    m = re.match(r"^---\s*\n(.*?)\n---", text, re.S)
    if not m:
        return None
    nm = re.search(r"^name:\s*(.+)$", m.group(1), re.M)
    return nm.group(1).strip().strip("\"'") if nm else None


def group_of(name: str) -> str:
    for label, members in GROUPS.items():
        if name in members:
            return label
    return "其他"


def main():
    ap = argparse.ArgumentParser(description="输出本机 Skill 绝对路径清单（只读）")
    ap.add_argument("--root", default=str(Path.home() / ".workbuddy" / "skills"))
    ap.add_argument("--json", action="store_true", help="输出 JSON")
    args = ap.parse_args()

    root = Path(args.root).expanduser().resolve()
    if not root.is_dir():
        print(f"错误：Skill 根目录不存在: {root}", file=sys.stderr)
        raise SystemExit(2)
    dirs = sorted(
        d for d in os.listdir(root)
        if os.path.isdir(root / d) and not d.startswith(".") and not d.endswith(".zip")
    ) if root.is_dir() else []

    skills, issues = [], []
    for d in dirs:
        p = root / d / "SKILL.md"
        if not p.is_file():
            issues.append({"skill": d, "issue": "SKILL.md 缺失"})
            continue
        name = parse_name(p)
        if name != d:
            issues.append({"skill": d, "issue": f"name 字段与目录名不一致: {name}"})
        skills.append({
            "name": d,
            "path": str(p),
            "group": group_of(d),
            "brief": BRIEF.get(d, ""),
        })

    if args.json:
        print(json.dumps({
            "root": str(root),
            "count": len(skills),
            "issues": issues,
            "skills": skills,
        }, ensure_ascii=False, indent=2))
        return

    print(f"ROOT = {root}")
    print(f"共 {len(skills)} 个 Skill，全部按下列绝对路径加载（禁止重复下载）：\n")
    for label in list(GROUPS) + ["其他"]:
        items = [s for s in skills if s["group"] == label]
        if not items:
            continue
        print(f"### {label}（{len(items)} 个）")
        for s in items:
            brief = f"  — {s['brief']}" if s["brief"] else ""
            print(f"- `{s['name']}` → `{s['path']}`{brief}")
        print()
    print(f"校验：已装 {len(skills)} 个，异常 {len(issues)} 个")
    for it in issues:
        print(f"  ! {it['skill']}: {it['issue']}")


if __name__ == "__main__":
    main()
