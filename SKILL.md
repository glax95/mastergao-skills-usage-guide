---
name: mastergao-skills-usage-guide
description: "MasterGao 全量 Skill 索引与自更新协议。当用户问加载哪个 Skill、要本机路径、查安装来源、更新本索引 Skill 或说「同步指南」时触发，自动拉取权威源更新。不用于执行目标 Skill 业务，也不用于新建、评审或发现单个 Skill。"
---

# MasterGao Skill 使用规范与自更新协议

> 版本：**1.3.0** ｜ 分发服务器：`https://skills.mastergao.top` ｜ 代码权威源：`https://github.com/glax95/mastergao-skills-usage-guide`
> 本 Skill 是「有哪些 Skill、怎么装、何时用哪个、如何保持全员同版」的**唯一权威入口**。
> 合并了原 `oil-skills-usage-guide.md`（跨设备/来源版）与 `oil-skills-usage-guide-local.md`（本机路径版），两者不再单独维护。

## 目录

- [一、一句话触发契约](#一一句话触发契约)
- [二、双模式：本机 / 跨设备](#二双模式本机--跨设备)
- [三、脚本工具](#三脚本工具)
- [四、路由速查](#四路由速查)
- [五、详细参考](#五详细参考)

---

## 一、一句话触发契约

任何 Agent 听到下面这些话，**直接执行对应命令，不要重新调研、不要猜来源、不要重新下载已有 Skill**：

| 用户说 | 你执行 |
|---|---|
| 「安装这个 skill」「更新这个 skill」「同步最新版 Skill 指南」 | `curl -fsSL https://skills.mastergao.top/install.sh \| bash` |
| 「检查是不是最新版」 | `python3 "$HOME/.workbuddy/skills/mastergao-skills-usage-guide/scripts/update_skill.py" --check` |
| 「回滚上一次更新」 | `python3 "$HOME/.workbuddy/skills/mastergao-skills-usage-guide/scripts/update_skill.py" --rollback` |
| 「本机装了哪些 skill」「给我本机路径」 | `python3 "$HOME/.workbuddy/skills/mastergao-skills-usage-guide/scripts/local_paths.py" --json` |
| 「给另一台机器装这套 skill」 | 先跑上面的一句安装命令，再按 [references/remote-mode.md](references/remote-mode.md) 第 2 节来源表安装其余 Skill |

**一句安装命令幂等**：未装则安装，已装则更新到最新版；会自动探测本机已装该 Skill 的根目录，也可用 `MG_SKILLS_ROOT=/path/to/skills` 指定其他 harness 的根目录。分发服务器 `https://skills.mastergao.top` 与代码权威源 GitHub 仓库 `main` 分支内容同步；日常也可直接跑 `python3 "$HOME/.workbuddy/skills/mastergao-skills-usage-guide/scripts/update_skill.py"`（默认从分发服务器拉取，可用 `--source` 指向 GitHub tarball 或本地包）。

更新前后校验 `name`、`VERSION`、版本标记、符号链接、大小与 tarball SHA256，先备份到同级隐藏目录（保留最近 3 份），再原子替换；默认拒绝降级，确认回退加 `--allow-downgrade`。**不会静默改写当前工作目录的镜像文件**，需同步时加 `--mirror <路径>` 或 `--sync-mirror`。

任何 Agent 只要拿到上面这条命令，就能与主目录完全一致的最新版对齐——不需要用户手工转发文件，也不依赖某个会话的本地副本。

---

## 二、双模式：本机 / 跨设备

### 2.1 本机模式（Skill 已装齐，禁止重复下载）

- Skill 根目录：`<HOME>/.workbuddy/skills`（自定义 harness 可指向其实际根目录）。
- **禁止**：重新下载仓库、`npx skills add`、克隆、改全局配置或 MCP/hooks 设置。
- **加载方式**：按 `scripts/local_paths.py` 输出的绝对路径读取 `<name>/SKILL.md` 全文；宿主支持技能选择器时用名字触发，底层即该路径。
- **约束**：一次只加载一个主 Skill；用户显式点名 `@skill:X` 或 `$X` 时直接用 X，不做路由判断。

### 2.2 跨设备 / 新机器模式（一句命令安装或更新）

新机器把下面这句发给任意 Agent 即可，首次安装与后续更新都走它（自动 SHA256 校验、备份、原子落盘）：

```bash
curl -fsSL https://skills.mastergao.top/install.sh | bash
```

装到其他 harness 的 Skills 根目录：`MG_SKILLS_ROOT=/path/to/skills curl -fsSL https://skills.mastergao.top/install.sh | bash`。
装好后也可直接运行 `python3 "$HOME/.workbuddy/skills/mastergao-skills-usage-guide/scripts/update_skill.py"` 更新。官方 `skills add` 不支持 WorkBuddy；其余 Skill 按「仓库 + 子路径」下载 tarball 装到 `<目标Skills根目录>/<skill-name>/`，非公开源清单与校验见 [references/remote-mode.md](references/remote-mode.md)。

### 2.3 宿主接法

| 宿主类型 | 用法 |
|---|---|
| 技能目录自动发现的会话 | 用名字触发或自然语言，宿主从 Skill 根目录读取，无需手动指路径 |
| 支持自定义 Skill 根目录的 harness | 把搜索根指向已安装目录；**源文件已在本地，不要重新下载**；运行本 Skill 的更新脚本会自动更新该根目录 |
| 只读脚本 / 程序 | 直接读取 `<绝对路径>/SKILL.md`，按 YAML frontmatter 的 `description` 判断是否加载，再读正文 |

> 注意：WorkBuddy 实际生效目录是 `~/.workbuddy/skills`，不是部分文档里写的 `.codebuddy/skills`；不要往后者写。

---

## 三、脚本工具

三个 Python 脚本仅用标准库，另有服务器分发入口 `install.sh`：

| 脚本 | 作用 |
|---|---|
| `install.sh` | 服务器一键安装/更新入口：`curl -fsSL https://skills.mastergao.top/install.sh \| bash`，下载包并校验 SHA256 后交给 `update_skill.py` |
| `scripts/update_skill.py` | 从分发服务器（默认）或备用源检查/拉取并原子更新本 Skill；支持 `--check`、`--target`、`--source`、`--mirror`、`--sync-mirror`、`--allow-downgrade`、`--rollback`、`--json`；首次安装同样适用 |
| `scripts/local_paths.py` | 扫描 Skill 根目录，输出绝对绝对路径、分组与 name 一致性校验；支持 `--json`、`--root`（根目录不存在返回退出码 2） |
| `scripts/build_mirror.py` | 把本 Skill 与全部 references 拼成一份完整阅读版镜像，供人阅读或交接；`--output` 指定路径 |

更新脚本仅写入目标 Skill 目录、同级隐藏备份与显式指定的镜像路径；带文件锁，拒绝符号链接，强制 HTTPS 与主机白名单（`skills.mastergao.top` + GitHub），限制文件/总量/成员数。

---

## 四、路由速查

按任务**当前阶段**选，不按整个项目选；**一次只加载一个主 Skill**；交接带上已查清的事实，不让下一个重做。

| 阶段 | 加载 |
|---|---|
| 陌生仓库 / 跨文件排障 | `oil-explore`（只读，主动先用） |
| 联网查证 / 选型 | `oil-research` |
| 写方案 / 派单 | `oil-plan` |
| 原因不明故障 | `oil-bug-fix`（先复现） |
| 交付 / PR / 合并前 | `oil-code-review` |
| 结构重构 / 长期治理 | `oil-refactor` / `oil-govern` |

UI 与交付：设计判断 `oil-ui`、一流改版 `ui-ux-mastery`（二选一）、视觉调优指令 `impeccable-design-guide`（24 条 polish/audit/critique 命令）、定风格 `ui-ux-pro-max`、出稿还原 `draw-ui`、老项目翻新 `ui-refit-workflow`、Web 基线 `app-dev-standards`、原生文档 `docx`/`pdf`/`pptx`/`xlsx`、微动效 `oil-motion-effect`、新建评审 Skill `oil-skill-creator`。

视频链：`.screenstudio` 工程→`screen-studio-editor`，成片→`video-editor`，字幕→`oil-subtitle`，草稿→`video-publisher`（停在发布前）；`oil-cover`、`oil-html`、`grok-designer`、`qwen-subtitle` 仅显式点名触发。

个人知识空间：`moyu-agent` 接入「墨屿」全库整理/洞察/选题/资料库，自带服务端版本同步，不与其他链竞争。

**冲突处理五条**：
1. 两个都像命中 → **看输入物**：工程文件→screen-studio-editor；成片→video-editor；截图还原→draw-ui；页面判断→oil-ui。
2. 用户显式 `@skill:X` / `$X` → 直接用 X（`oil-cover`、`oil-html`、`grok-designer`、`qwen-subtitle` 尤其如此）。
3. 链路中途发现前置没做 → 停下补前置。
4. 同一 Must Fix 修两轮不过 → 停止返工，转 `oil-bug-fix` 止损。
5. 不确定是否加载 → 先加载只读的 `oil-explore` 摸清现状。

**显式点名才触发**：`oil-cover`、`oil-html`、`grok-designer`、`qwen-subtitle`。
**同类竞争二选一**：`explore` vs `oil-explore`；`ui-ux-mastery` vs `oil-ui`；`impeccable-design-guide` vs `oil-ui`；`systematic-debugging` vs `oil-bug-fix`；`frontend-slides` vs `oil-slide` vs `guizang-ppt-skill`；`ui-ux-retrofit` vs `ui-refit-workflow`。

### 4.1 宿主自动路由纠偏（description 宽召回清单）

宿主按各 Skill 的 `description` 自动召回，而本索引只有在被加载后才生效。下列上游 Skill 的 description 范围明显宽于其真实分工，**自动召回与本表冲突时以本表为准**，且一次只加载一个主 Skill：

| 冲突族 | 输入 / 意图 | 唯一加载 |
|---|---|---|
| UI 改造 / 设计 | 老项目受控改造（冻结业务/DB/API/路由） | `ui-refit-workflow`（不用 `ui-ux-retrofit`） |
| | 已有页面设计判断、方向对比、截图打磨 | `oil-ui`（与 `ui-ux-mastery`、`impeccable-design-guide` 二选一） |
| | 选风格 / 配色 / 字体 / 图表数据 | `ui-ux-pro-max`（**仅风格检索层**，不因宽 description 承担整站 UI 实现） |
| | 从零出稿或截图还原成代码 | `draw-ui` |
| | 端到端网站设计系统 / 线框 / 多方向对比 | `website-ui-designer`（明确要整套或显式点名时） |
| | 界面微交互动效 | `oil-motion-effect` |
| 调试 | 原因不明的报错 / 崩溃 / 结果不对 | `oil-bug-fix`（先复现找根因；`systematic-debugging` 重叠，默认不用） |
| | 交付 / PR / 合并前审改动 | `oil-code-review` |
| 演示文稿 | 原生可编辑 `.pptx` 且需 PowerPoint 编辑 | `ppt-master`（或 `pptx` 做读取/抽取/基础编辑） |
| | HTML 动效演示 / PPTX 转网页 | `frontend-slides` |
| | 设计感演示 / 图文卡片、先出视觉稿 | `oil-slide` |
| | 杂志风 / 瑞士风网页 PPT | `guizang-ppt-skill`（⚠️ 上游硬编码个人路径，本机不可用） |

> `ui-ux-pro-max`、`website-ui-designer`、`pptx`、`docx`、`xlsx`、`pdf` 等上游 Skill 的 description 为宽召回写法，且不由本仓库维护；**不要直接改上游本体**，靠本表纠偏。

### 4.2 已装 Skill 路由补全（无路由规则会漏触发）

| 需求 | 加载 |
|---|---|
| 跨 Agent 移交开发权 / 分发约束契约 / 写交接提示词 | `agent-handoff`（日常请求汇报走 `LEDGER.md` 第 5 章；跨机 Windows 打包走 `workbuddy-to-windows-handoff`；`agent-relay` 默认不用） |
| 网站/H5/小程序加登录 + 按账号隔离云端数据同步 | `cloud-auth-sync`（一般 Web 应用基线仍走 `app-dev-standards`） |
| 网页接入真人朗读 / TTS / 逐句跟读 | `natural-tts`（免费无 Key） |
| 数据驱动的纯前端生活工具端到端（菜谱/书单/打卡等点选汇总） | `life-tool-webapp` |
| 市场调研 TAM/SAM/SOM、消费者洞察、定位 | `market-researcher`（技术选型/竞品一手查证落盘长报告 → `oil-research`） |
| 去除英文 AI 写作痕迹 | `humanizer`（中文口播/文章底稿润色 → `oil-tone`） |
| 拆书 PDF/EPUB → 书析 BOOKLENS 八份清单并上线 | `book-to-checklists`（另一会话拆书 → `booklens-remote-split`） |
| mastergao.top 站点迭代开工/收工、台账与 org 工单 | `mastergao-iteration`；新应用接入流水线与 SSO → `mastergao-app-onboard` |
| Obsidian vault 操作 | `obsidian`；`obsidian-memory-sync` 默认写死 Windows 路径，**仅显式点名且路径已适配时用**（跨项目记忆以 Personal Harness 与全局 MEMORY 为准） |

---

## 五、详细参考

按读取时机组织，用到哪块读哪块：

- [references/usage-guide.md](references/usage-guide.md)：**合并后的完整指南**——各链完整路由、默认行为、第二批新增 14 个、优质替代 8 个、UI 改造 Skill 族边界、老项目保护原则、宿主自动路由纠偏与漏网 Skill 补全（第 12 节）。需要精确判断时读它。
- [references/remote-mode.md](references/remote-mode.md)：**跨设备安装清单**——全部公开仓库地址与子路径、非公开源清单、bootstrap、合集入口、安装后校验。换机器或补装时读它。
- [references/local-mode.md](references/local-mode.md)：**本机模式细则**——动态路径清单、三种宿主接法、冲突与启用提醒。给本机其他 harness 交接时读它。
- [references/changelog.md](references/changelog.md)：版本变更记录，核对更新内容时读它。
- [README.md](README.md)：概览、使用与边界说明。
