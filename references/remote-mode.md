# 跨设备 / 新机器安装清单

> 用于换机器、给其他 Agent 交接、或补装缺失 Skill。本机已装齐时**不要重复下载**，看 [local-mode.md](local-mode.md)。

## 目录

- [1. 安装方式与 bootstrap](#1-安装方式与-bootstrap)
- [2. 公开来源与子路径总表](#2-公开来源与子路径总表)
- [2.1 非公开源 / 本机导入清单（29 个）](#21-非公开源--本机导入清单29-个)
- [3. 合集入口](#3-合集入口)
- [4. 最小安装提示词](#4-最小安装提示词)
- [5. 安装后校验](#5-安装后校验)

---

## 1. 安装方式与 bootstrap

多数 Skill 不在同名独立仓库里，而是随合集仓库分发。安装时按「仓库 + 子路径」取源码，把子路径下的内容作为 Skill 根目录。

官方 `npx skills add <repo>` 不支持 WorkBuddy，需下载仓库 tarball 后把对应子目录装到 `<SKILLS_ROOT>/<skill-name>/`。其中 `<SKILLS_ROOT>` 默认为 `~/.workbuddy/skills`；其他 harness 可指定自己的 Skill 根目录。

**安装或更新本索引 Skill（一句命令，幂等）**：把这句发给任何新 Agent，无需预装脚本、无需知道本机路径；自动校验 SHA256、备份、原子落盘，未装则安装、已装则更新：

```bash
curl -fsSL https://skills.mastergao.top/install.sh | bash
```

其他 harness 的自定义 Skills 根目录：`MG_SKILLS_ROOT=/path/to/skills curl -fsSL https://skills.mastergao.top/install.sh | bash`。
透传更新脚本参数：`curl -fsSL https://skills.mastergao.top/install.sh | bash -s -- --json`（或 `--check` / `--rollback`）。

**装好后日常更新**（脚本按自身位置推导目标根，默认从分发服务器拉取，自定义根目录无需传 `--target`）：

```bash
python3 "$HOME/.workbuddy/skills/mastergao-skills-usage-guide/scripts/update_skill.py"
```

离线或内网环境：先下载 `https://skills.mastergao.top/mastergao-skills-usage-guide.tar.gz` 或 GitHub tarball，再用 `--source <本地目录或.tar.gz>` 更新。

---

## 2. 公开来源与子路径总表

| Skill | GitHub 仓库 | 子路径 | 备注 |
|---|---|---|---|
| oil-explore | https://github.com/oil-oil/oil-dev-skills | `skills/oil-explore` | 研发链 8 个同仓库 |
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
| vibehub | https://github.com/oil-oil/vibe-hub-skill | `skills/vibehub` | Vibe Coding 术语补全层；见 `vibehub.config.json` |
| ui-refit-workflow | 本机原创整合（非克隆） | — | 整合 better-design / ui-refit-skill / oil-ui 三方 MIT 方法，含 DESIGN.md 模板与两张清单，**随权威源分发** |
| mastergao-skills-usage-guide | https://github.com/glax95/mastergao-skills-usage-guide | 仓库根 | 本索引 Skill，代码权威源；分发入口 `https://skills.mastergao.top/install.sh` |
| docx / pdf / pptx / xlsx | https://github.com/anthropics/skills | `skills/<name>` | Anthropic 官方文档四件套（Apache-2.0） |
| ui-ux-pro-max | https://github.com/nextlevelbuilder/ui-ux-pro-max-skill | `.claude/skills/ui-ux-pro-max` | 设计决策数据库 |
| ppt-master | https://github.com/hugohe3/ppt-master | `skills/ppt-master` | 原生 PPTX 生成（MIT） |
| systematic-debugging / verification-before-completion | https://github.com/obra/superpowers | `skills/<name>` | Superpowers 单项，不整套加载 |

### 2.1 非公开源 / 本机导入清单（29 个）

以下 Skill **没有可公开下载的 GitHub 仓库**，不要凭印象编造地址。换机时从原机 `<HOME>/.workbuddy/skills/` 拷贝对应目录，或从 Skill 市场重新安装。

| Skill | 真实来源 | 换机获取方式 / 备注 |
|---|---|---|
| `moyu-agent` | 自有服务 `https://notes-drive.mastergao.top/agent-import/skill.md` | 自带版本检测与自动同步；`source_url` 在其 frontmatter |
| `impeccable-design-guide` | WorkBuddy 市场 `skill_2117440823379566592` | 上游概念 `pbakaus/impeccable`；仅市场包可完整安装 |
| `humanizer` | WorkBuddy 市场 `skill_2053082097175687168` | 亦在个人归档 `skills.zip` 内 |
| `market-researcher` | WorkBuddy 市场 `skill_2053082339107885056` | 亦在个人归档 `skills.zip` 内 |
| `obsidian` | WorkBuddy 市场 `skill_2053082563940843521` | 亦在个人归档 `skills.zip` 内 |
| `website-ui-designer` | WorkBuddy 市场 `skill_2109489374743261184` | 亦在个人归档 `skills.zip` 内 |
| `agent-handoff` | 个人归档 `skills.zip`（58 个包内） | 拷贝本机目录；与 LEDGER 交接重叠 |
| `agent-relay` | 个人归档 `skills.zip` | 拷贝本机目录；与 LEDGER 冲突，**默认不用** |
| `book-to-checklists` | 个人归档 `skills.zip` | 拷贝本机目录 |
| `cloud-auth-sync` | 个人归档 `skills.zip` | 拷贝本机目录；与 Neon 基线需先对齐 |
| `life-tool-webapp` | 个人归档 `skills.zip` | 拷贝本机目录 |
| `mastergao-iteration` | 个人归档 `skills.zip` | 拷贝本机目录；需 `ORG_HANDOFF_TOKEN` |
| `natural-tts` | 个人归档 `skills.zip` | 拷贝本机目录；首次用前装 `edge-tts>=7.0` |
| `obsidian-memory-sync` | 个人归档 `skills.zip` | ⚠️ 写死 `E:\知识库\知识库`，使用前须改路径 |
| `ui-ux-retrofit` | 个人归档 `skills.zip` | 与 `ui-refit-workflow` 重叠，二选一默认后者 |
| `ai-product-architect` | 个人导入（`_user_meta.json` = `userImport`） | 拷贝本机目录 |
| `ai-textbook-to-course` | 个人导入（`userImport`） | 拷贝本机目录 |
| `app-dev-standards` | 个人导入（`userImport`） | 拷贝本机目录；Web 研发统一基线 |
| `booklens-remote-split` | 个人导入（`userImport`） | 拷贝本机目录 |
| `copywriting-science` | 个人导入（`userImport`） | 拷贝本机目录 |
| `mastergao-app-onboard` | 个人导入（`userImport`） | 拷贝本机目录 |
| `product-analysis` | 个人导入（`userImport`） | 拷贝本机目录 |
| `product-report-html` | 个人导入（`userImport`） | 拷贝本机目录 |
| `productpilot-sync` | 个人导入（`userImport`） | 拷贝本机目录 |
| `section-report` | 个人导入（`userImport`） | 拷贝本机目录 |
| `ui-ux-mastery` | 个人导入（`userImport`） | 拷贝本机目录；与 `oil-ui` 二选一 |
| `web-app-branding` | 个人导入（`userImport`） | 拷贝本机目录；`app-dev-standards` 已内置 |
| `workbuddy-to-windows-handover` | 个人导入（`userImport`） | 拷贝本机目录；先过 `app-dev-standards` 闸门 |

> 跨机整包迁移（含上述非公开源）可直接 `rsync -a "$HOME/.workbuddy/skills/" <目标机>:~/.workbuddy/skills/`，再用第 5 节校验；公开源不要重复克隆。

---

## 3. 合集入口

- 自媒体链来源映射：https://github.com/oil-oil/oil-media-skills （`sources.yaml`）
- 研发链总仓库：https://github.com/oil-oil/oil-dev-skills
- 全部 oil 仓库导航：https://github.com/oil-oil/oil-oil

## 4. 最小安装提示词

可直接发给另一个 Agent：

```text
请安装这些 Skill（官方 skills CLI 不支持 WorkBuddy，请下载仓库 tarball 后按指定子目录装到 <SKILLS_ROOT>/<skill-name>/）：
- 先执行一句命令安装或更新索引 Skill：curl -fsSL https://skills.mastergao.top/install.sh | bash
- 公开源：按 mastergao-skills-usage-guide 的 references/remote-mode.md 第 2 节逐条安装（仓库根写「仓库根」）。
- 非公开源：按第 2.1 节从原机拷贝或在工作Buddy 市场按 skillId 重装，不要编造仓库地址。
装完运行它的 scripts/local_paths.py --root <SKILLS_ROOT> --json 检查 SKILL.md 的 name 字段与目录名一致、
count 与预期一致（当前完整机为 73 个；以该 JSON 的 count 为唯一基准，不靠人工数文件）。
```

## 5. 安装后校验

```bash
python3 "$HOME/.workbuddy/skills/mastergao-skills-usage-guide/scripts/local_paths.py" --root "$HOME/.workbuddy/skills" --json
```

预期输出 `issues` 为空数组、`count` 与预期一致（当前本机完整安装为 **73** 个）。若异常，先读对应 SKILL.md 排查，**不要重新下载覆盖**；根目录不存在时脚本返回退出码 2。
