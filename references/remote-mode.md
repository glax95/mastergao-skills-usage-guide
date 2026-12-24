# 跨设备 / 新机器安装清单

> 用于换机器、给其他 Agent 交接、或补装缺失 Skill。本机已装齐时**不要重复下载**，看 [local-mode.md](local-mode.md)。

## 目录

- [1. 安装方式](#1-安装方式)
- [2. 来源与子路径总表](#2-来源与子路径总表)
- [3. 合集入口](#3-合集入口)
- [4. 最小安装提示词](#4-最小安装提示词)
- [5. 安装后校验](#5-安装后校验)

---

## 1. 安装方式

多数 Skill 不在同名独立仓库里，而是随合集仓库分发。安装时按「仓库 + 子路径」取源码，把子路径下的内容作为 Skill 根目录。

官方 `npx skills add <repo>` 不支持 WorkBuddy，需下载仓库 tarball 后把对应子目录装到 `<SKILLS_ROOT>/<skill-name>/`。其中 `<SKILLS_ROOT>` 默认为 `~/.workbuddy/skills`；其他 harness 可指定自己的 Skill 根目录。

**先装本索引 Skill**（新机器只需一条命令，自动从权威源拉取最新版）：

```bash
python3 scripts/update_skill.py --target "$HOME/.workbuddy/skills"
```

---

## 2. 来源与子路径总表

| Skill | GitHub 仓库 | 子路径 | 备注 |
|---|---|---|---|
| oil-explore | https://github.com/oil-oil/oil-dev-skills | `skills/oil-explore` | 研发链 7 个同仓库 |
| oil-research | https://github.com/oil-oil/oil-dev-skills | `skills/oil-research` | |
| oil-plan | https://github.com/oil-oil/oil-dev-skills | `skills/oil-plan` | |
| oil-bug-fix | https://github.com/oil-oil/oil-dev-skills | `skills/oil-bug-fix` | |
| oil-code-review | https://github.com/oil-oil/oil-dev-skills | `skills/oil-code-review` | |
| oil-govern | https://github.com/oil-oil/oil-dev-skills | `skills/oil-govern` | |
| oil-delegate | https://github.com/oil-oil/oil-dev-skills | `skills/oil-delegate` | |
| oil-refactor | https://github.com/oil-oil/oil-dev-skills | `skills/oil-refactor` | 结构重构（行为不变） |
| oil-ui | https://github.com/oil-oil/oil-ui | 仓库根 | |
| oil-motion-effect | https://github.com/oil-oil/oil-ui | `skills/oil-motion-effect` | **不是** `oil-motion` 仓库；随 oil-ui 分发 |
| oil-skill-creator | https://github.com/oil-oil/oil-skill-creator | 仓库根 | |
| oil-tone | https://github.com/oil-oil/oil-tone | `skills/oil-tone` | |
| oil-slide | https://github.com/oil-oil/oil-slide | `oil-slide` | 同名仓库内有同名子目录 |
| oil-visual | https://github.com/oil-oil/oil-visual | 仓库根 | |
| screen-studio-editor | https://github.com/oil-oil/screen-studio-editor | 仓库根 | |
| video-editor | https://github.com/oil-oil/video-editor | 仓库根 | |
| oil-subtitle | https://github.com/oil-oil/oil-subtitle | 仓库根 | |
| oil-cover | https://github.com/oil-oil/oil-cover | 仓库根 | |
| video-publisher | https://github.com/oil-oil/video-publisher-skill | `video-publisher` | **仓库名不同**：-skill 后缀 |
| draw-ui | https://github.com/oil-oil/draw-ui | 仓库根 | oil-ui 的前身，偏出图与还原 |
| hypit | https://github.com/hypit-ai/hypit | 仓库根 | 另有 npm 包 `@hypit/hypit` |
| find-skills | https://github.com/oil-oil/skills | `skills/find-skills` | 发现并安装 Agent Skill |
| oil-motion | https://github.com/oil-oil/oil-motion | 仓库根 | 视频/序列帧→网页动画；与 oil-motion-effect 不同 |
| oil-video-article | https://github.com/oil-oil/oil-video-article | 仓库根 | 视频+字幕→公众号 Markdown |
| qwen-subtitle | https://github.com/oil-oil/qwen_subtitle | 仓库根 | 字幕纠错/配音；普通中文优先 oil-subtitle |
| oil-diff | https://github.com/oil-oil/oil-diff | 仓库根 | git diff→可视化 HTML 汇报页 |
| oil-html | https://github.com/oil-oil/oil-html | 仓库根 | 个人专用 HTML 分享文档；**显式点名才触发** |
| oil-icon | https://github.com/oil-oil/oil-icon | 仓库根 | 成套自定义图标 |
| guizang-ppt-skill | https://github.com/oil-oil/guizang-ppt-skill | 仓库根 | ⚠️ 上游硬编码作者个人路径 |
| explore | https://github.com/oil-oil/codex-explore-skill | 仓库根 | 只读子 Agent 探索；与 oil-explore 二选一 |
| grok-designer | https://github.com/oil-oil/grok-designer | 仓库根 | **显式选择才触发、可能收费** |
| codebase-to-course | https://github.com/oil-oil/codebase-to-course | 仓库根 | 代码库→交互式单页 HTML 课程 |
| frontend-slides | https://github.com/zarazhangrui/frontend-slides | 仓库根 | 本机实装的是此版（非 oil-oil 同名仓库） |
| html-doc | https://github.com/oil-oil/html-doc | 仓库根 | Markdown→可阅读 HTML 文档 |
| ui-refit-workflow | 本机原创整合（非克隆） | — | 整合 better-design / ui-refit-skill / oil-ui 三方 MIT 方法，含 DESIGN.md 模板与两张清单，随权威源分发 |
| mastergao-skills-usage-guide | https://github.com/glax95/mastergao-skills-usage-guide | 仓库根 | 本索引 Skill，唯一权威源 |
| docx / pdf / pptx / xlsx | https://github.com/anthropics/skills | `skills/<name>` | Anthropic 官方文档四件套（Apache-2.0） |
| ui-ux-pro-max | https://github.com/nextlevelbuilder/ui-ux-pro-max-skill | `.claude/skills/ui-ux-pro-max` | 设计决策数据库 |
| ppt-master | https://github.com/hugohe3/ppt-master | `skills/ppt-master` | 原生 PPTX 生成（MIT） |
| systematic-debugging / verification-before-completion | https://github.com/obra/superpowers | `skills/<name>` | Superpowers 单项，不整套加载 |

## 3. 合集入口

- 自媒体链来源映射：https://github.com/oil-oil/oil-media-skills （`sources.yaml`）
- 研发链总仓库：https://github.com/oil-oil/oil-dev-skills
- 全部 oil 仓库导航：https://github.com/oil-oil/oil-oil

## 4. 最小安装提示词

可直接发给另一个 Agent：

```text
请安装这些 Skill（官方 skills CLI 不支持 WorkBuddy，请下载仓库 tarball 后按指定子目录装到 <SKILLS_ROOT>/<skill-name>/）：
- <skill-name>: <仓库 URL> 的子路径 <path>
（逐一列出上表条目；仓库根的写「仓库根」）
先装 mastergao-skills-usage-guide（https://github.com/glax95/mastergao-skills-usage-guide 仓库根），
装完运行它的 scripts/local_paths.py 检查 SKILL.md 的 name 字段与目录名一致、文件数与源一致。
```

## 5. 安装后校验

```bash
python3 scripts/local_paths.py --root "$HOME/.workbuddy/skills"
```

预期输出 `异常 0 个`。若有异常，先读对应 SKILL.md 排查，不要重新下载覆盖。
