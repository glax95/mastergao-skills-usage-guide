# MasterGao Skill 使用规范（完整合并版）

> 本文件由 `mastergao-skills-usage-guide` Skill 自动生成，合并了原「跨设备/来源版」与「本机路径版」。
> **分发服务器**：https://skills.mastergao.top ｜ **代码权威源**：https://github.com/glax95/mastergao-skills-usage-guide
> 安装或更新：`curl -fsSL https://skills.mastergao.top/install.sh | bash`；也可对任何 Agent 说「我要更新这个 skill」。请勿手工编辑本文件。

## 目录

1. 总览与更新契约
2. 完整路由与规则
3. 跨设备 / 新机器安装清单
4. 本机模式细则
5. 版本变更记录

---

## 1. 总览与更新契约

> 版本：**1.3.0** ｜ 分发服务器：`https://skills.mastergao.top` ｜ 代码权威源：`https://github.com/glax95/mastergao-skills-usage-guide`
> 本 Skill 是「有哪些 Skill、怎么装、何时用哪个、如何保持全员同版」的**唯一权威入口**。
> 合并了原 `oil-skills-usage-guide.md`（跨设备/来源版）与 `oil-skills-usage-guide-local.md`（本机路径版），两者不再单独维护。

---

### 一、一句话触发契约

任何 Agent 听到下面这些话，**直接执行对应命令，不要重新调研、不要猜来源、不要重新下载已有 Skill**：

| 用户说 | 你执行 |
|---|---|
| 「安装这个 skill」「更新这个 skill」「同步最新版 Skill 指南」 | `curl -fsSL https://skills.mastergao.top/install.sh \| bash` |
| 「检查是不是最新版」 | `python3 "$HOME/.workbuddy/skills/mastergao-skills-usage-guide/scripts/update_skill.py" --check` |
| 「回滚上一次更新」 | `python3 "$HOME/.workbuddy/skills/mastergao-skills-usage-guide/scripts/update_skill.py" --rollback` |
| 「本机装了哪些 skill」「给我本机路径」 | `python3 "$HOME/.workbuddy/skills/mastergao-skills-usage-guide/scripts/local_paths.py" --json` |
| 「给另一台机器装这套 skill」 | 先跑上面的一句安装命令，再按 第 3 节「跨设备 / 新机器安装清单」 第 2 节来源表安装其余 Skill |

**一句安装命令幂等**：未装则安装，已装则更新到最新版；会自动探测本机已装该 Skill 的根目录，也可用 `MG_SKILLS_ROOT=/path/to/skills` 指定其他 harness 的根目录。分发服务器 `https://skills.mastergao.top` 与代码权威源 GitHub 仓库 `main` 分支内容同步；日常也可直接跑 `python3 "$HOME/.workbuddy/skills/mastergao-skills-usage-guide/scripts/update_skill.py"`（默认从分发服务器拉取，可用 `--source` 指向 GitHub tarball 或本地包）。

更新前后校验 `name`、`VERSION`、版本标记、符号链接、大小与 tarball SHA256，先备份到同级隐藏目录（保留最近 3 份），再原子替换；默认拒绝降级，确认回退加 `--allow-downgrade`。**不会静默改写当前工作目录的镜像文件**，需同步时加 `--mirror <路径>` 或 `--sync-mirror`。

任何 Agent 只要拿到上面这条命令，就能与主目录完全一致的最新版对齐——不需要用户手工转发文件，也不依赖某个会话的本地副本。

---

### 二、双模式：本机 / 跨设备

#### 2.1 本机模式（Skill 已装齐，禁止重复下载）

- Skill 根目录：`<HOME>/.workbuddy/skills`（自定义 harness 可指向其实际根目录）。
- **禁止**：重新下载仓库、`npx skills add`、克隆、改全局配置或 MCP/hooks 设置。
- **加载方式**：按 `scripts/local_paths.py` 输出的绝对路径读取 `<name>/SKILL.md` 全文；宿主支持技能选择器时用名字触发，底层即该路径。
- **约束**：一次只加载一个主 Skill；用户显式点名 `@skill:X` 或 `$X` 时直接用 X，不做路由判断。

#### 2.2 跨设备 / 新机器模式（一句命令安装或更新）

新机器把下面这句发给任意 Agent 即可，首次安装与后续更新都走它（自动 SHA256 校验、备份、原子落盘）：

```bash
curl -fsSL https://skills.mastergao.top/install.sh | bash
```

装到其他 harness 的 Skills 根目录：`MG_SKILLS_ROOT=/path/to/skills curl -fsSL https://skills.mastergao.top/install.sh | bash`。
装好后也可直接运行 `python3 "$HOME/.workbuddy/skills/mastergao-skills-usage-guide/scripts/update_skill.py"` 更新。官方 `skills add` 不支持 WorkBuddy；其余 Skill 按「仓库 + 子路径」下载 tarball 装到 `<目标Skills根目录>/<skill-name>/`，非公开源清单与校验见 第 3 节「跨设备 / 新机器安装清单」。

#### 2.3 宿主接法

| 宿主类型 | 用法 |
|---|---|
| 技能目录自动发现的会话 | 用名字触发或自然语言，宿主从 Skill 根目录读取，无需手动指路径 |
| 支持自定义 Skill 根目录的 harness | 把搜索根指向已安装目录；**源文件已在本地，不要重新下载**；运行本 Skill 的更新脚本会自动更新该根目录 |
| 只读脚本 / 程序 | 直接读取 `<绝对路径>/SKILL.md`，按 YAML frontmatter 的 `description` 判断是否加载，再读正文 |

> 注意：WorkBuddy 实际生效目录是 `~/.workbuddy/skills`，不是部分文档里写的 `.codebuddy/skills`；不要往后者写。

---

### 三、脚本工具

三个 Python 脚本仅用标准库，另有服务器分发入口 `install.sh`：

| 脚本 | 作用 |
|---|---|
| `install.sh` | 服务器一键安装/更新入口：`curl -fsSL https://skills.mastergao.top/install.sh \| bash`，下载包并校验 SHA256 后交给 `update_skill.py` |
| `scripts/update_skill.py` | 从分发服务器（默认）或备用源检查/拉取并原子更新本 Skill；支持 `--check`、`--target`、`--source`、`--mirror`、`--sync-mirror`、`--allow-downgrade`、`--rollback`、`--json`；首次安装同样适用 |
| `scripts/local_paths.py` | 扫描 Skill 根目录，输出绝对绝对路径、分组与 name 一致性校验；支持 `--json`、`--root`（根目录不存在返回退出码 2） |
| `scripts/build_mirror.py` | 把本 Skill 与全部 references 拼成一份完整阅读版镜像，供人阅读或交接；`--output` 指定路径 |

更新脚本仅写入目标 Skill 目录、同级隐藏备份与显式指定的镜像路径；带文件锁，拒绝符号链接，强制 HTTPS 与主机白名单（`skills.mastergao.top` + GitHub），限制文件/总量/成员数。

---

### 四、路由速查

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

#### 4.1 宿主自动路由纠偏（description 宽召回清单）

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

#### 4.2 已装 Skill 路由补全（无路由规则会漏触发）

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

### 五、详细参考

按读取时机组织，用到哪块读哪块：

- 第 2 节「完整路由与规则」：**合并后的完整指南**——各链完整路由、默认行为、第二批新增 14 个、优质替代 8 个、UI 改造 Skill 族边界、老项目保护原则、宿主自动路由纠偏与漏网 Skill 补全（第 12 节）。需要精确判断时读它。
- 第 3 节「跨设备 / 新机器安装清单」：**跨设备安装清单**——全部公开仓库地址与子路径、非公开源清单、bootstrap、合集入口、安装后校验。换机器或补装时读它。
- 第 4 节「本机模式细则」：**本机模式细则**——动态路径清单、三种宿主接法、冲突与启用提醒。给本机其他 harness 交接时读它。
- 第 5 节「版本变更记录」：版本变更记录，核对更新内容时读它。
- 仓库 README：概览、使用与边界说明。

---

## 2. 完整路由与规则

> 本文件是原「跨设备/来源版」与「本机路径版」合并后的唯一正文，随 `mastergao-skills-usage-guide` Skill 从权威源自动更新。
> 仓库地址与安装子路径见 第 3 节「跨设备 / 新机器安装清单」；本机路径清单与宿主接法见 第 4 节「本机模式细则」。

---

### 0. 三条总原则

1. **按任务当前阶段选，不按整个项目选**。先摸底 → 写方案 → 实现 → 审查 → 交付治理，每步加载不同的一个。
2. **一次只加载一个主 Skill**，读完它的边界再决定是否交接。交接时带上已查清的事实（file:line、报告路径、契约），不让下一个重做。
3. **Skill 之间的交接关系是双向陈述过的**，不是临时 guess：下面每一条都能在对应 SKILL.md 的「输出与后续衔接」或 description 里找到原文依据。

---

### 1. 研发工程链（最常用）

```
接手陌生仓库 ──> oil-explore（只读摸底）
                      │
需要外部事实 ──> oil-research（联网查证）
                      │
                      v
                 oil-plan（写方案 / 派发契约 / 合并清单）
                      │
              ┌───────┴────────┐
        实现/派发          oil-delegate（委托 CLI Agent）
              │
              v
    原因不明故障? ──是──> oil-bug-fix（先复现，找根因）
              │                │
              └─否──────────────┤
                                v
                     oil-code-review（审已写改动，默认只读）
                                │
                    ┌───────────┼────────────┐
              Must Fix       修两轮不过      重复踩坑规则
              delegate 修     oil-bug-fix    oil-govern 固化检查
                    │
                    v
              oil-plan 收尾（合并门禁）
                    │
                    v
              oil-govern（合并后清理 worktree / 长期治理）
```

| Skill | 什么时候加载 | 明确不用于 |
|---|---|---|
| `oil-explore` | 接手陌生仓库、多模块规划/重构前、跨文件排障与性能问题、预计要连续读十几个文件——**主动先用** | 改代码、联网调研、审已写 diff |
| `oil-research` | 技术选型、竞品/市场评估、一手资料提炼、外部方案拆解、可行性判断；要落盘长报告 | 仓内代码盘点、写方案、单句常识问答 |
| `oil-plan` | 写/审开发方案、评估开工就绪、多 Worktree 派单、开子 Agent 模式；L1/L2/L3 分级 | 只读找代码、审已写完的代码 |
| `oil-bug-fix` | 报错、崩溃、结果不对、偶发失败且**原因不明**；先复现再找根因，在坏数据源头修 | 原因明确的小修补（→ oil-plan）、新功能、审已写修复 |
| `oil-code-review` | 功能实现/重构/缺陷修复后，准备交付、提交、PR、合并前——**主动使用**；用户说 review 或查隐患 | 审方案（→ oil-plan）、单文件几行极小改动 |
| `oil-govern` | 长期项目文档与 AGENTS.md 治理、快慢测试分层、文件膨胀与静态检查、Worktree 盘点与分支看板 | 单次方案、代码审查、排错 |
| `oil-delegate` | 明确要求把边界清楚的任务交给 cc/wb/agy/codex/cursor/opencode/dsh/grok/kimi 等 CLI | 普通问答、显式 `/codex` |

**常被忽略的前置规则**：`oil-plan` 进入 L2/L3 前，若尚未掌握调用链/可复用组件/局部快测命令，**默认先加载 `oil-explore`**；写方案前需要外部事实时**先 `oil-research`**。不要在主线程硬翻十几个文件代替它。

---

### 2. UI / 视觉 / 设计链

| Skill | 什么时候加载 | 明确不用于 / 优先级 |
|---|---|---|
| `oil-ui` | UI/UX 设计判断、设计方向探索、按需三方向同屏对比、DESIGN.md 冲突排查、基于真实截图打磨视觉层级与轻量 UX 评审 | 静态排版；若将来装了 `oil-ui-pro` 则让它优先。任务由 `app-dev-standards` / `ai-product-architect` / `ai-textbook-to-course` 承接时，直接用它们内置版本，**不转交本 Skill** |
| `impeccable-design-guide` | 已有前端界面的精细化审美调优（24 条 polish / audit / critique / bolder / quieter 指令），消除同质化 AI 设计痕迹 | 与 `oil-ui` 属同类竞争，二选一，不要同时加载；不负责出设计稿或像素还原（→ `draw-ui`） |
| `oil-motion-effect` | 界面动效：按下与开关反馈、状态切换、弹层与页面转场、一镜到底、首屏出场、列表增删、数字变化、滚动与指针编排；先改廉价写法，再脚本体检+逐帧截图 | 静态排版（→ oil-ui）、需要 AI 生成视频的动画（→ hypit） |
| `draw-ui` | 从零出 UI 设计稿（含完整官网落地页）、把截图/设计稿还原成 HTML/CSS、现有前端项目或微信小程序 | 插画/海报/故事板/纯图片编辑、无设计任务的业务代码。与 oil-ui 重叠时：**要设计判断与迭代打磨用 oil-ui，要出稿与像素级还原用 draw-ui**；draw-ui 交付时只推荐一次 oil-ui，不自动加载 |
| `oil-visual` | 统一漫画墨线风格的解释图与透明插画：概念/机制/流程/对比的完整画面，或可复用排版素材 | 普通代码图表、照片处理、无关品牌视觉 |
| `oil-slide` | 汇报/答辩/课件/口播配图/发布会/小红书图文、翻新旧 PPT；按需原生 PPTX 交付 | 官网、普通文档、就地修补原 PPTX 母版 |

**UI 三兄弟一句话区分**：`oil-ui` 管"该长什么样、哪里不对"；`draw-ui` 管"把它画出来/按 screenshot 还原成代码"；`oil-motion-effect` 管"动起来手感对不对"。

**与 app-dev-standards 的关系**：品牌资产（logo / apple-touch-icon / manifest / Service Worker / PWA）按长期记忆走 `app-dev-standards` 内置的 `web-app-branding`，不再单独加载品牌 Skill。

---

### 3. 视频 / 自媒体链

```
oil-tone 写稿 ──> oil-slide / oil-visual 配画面
      │
      v
录屏工程(.screenstudio) ──> screen-studio-editor
现成视频(MP4/MOV/MKV)  ──> video-editor   （两者互斥，看输入是工程还是成片）
      │
      v
oil-subtitle（字幕）  +  oil-cover（封面，仅显式点名）
      │
      v
video-publisher（多平台草稿，默认停在最终发布前）
```

| Skill | 什么时候加载 | 关键边界 |
|---|---|---|
| `oil-tone` | 起草/改写/润色文章、口播、演讲稿、PPT 文案、网站与产品介绍、简介、公众号与社交帖子 | 纯查资料、不涉及表达的事实或技术修改 |
| `screen-studio-editor` | 用户提供 `.screenstudio` 路径，要清停顿/误讲/重复录制/空片段、合并补录、把屏幕轨换成对齐的 PPT | **不烧录导出 MP4 的字幕**（→ oil-subtitle）；普通 MP4 粗剪不要用（→ video-editor） |
| `video-editor` | 现成 MP4/MOV/MKV 自动粗剪、压缩口播节奏、导出剪辑时间线 | Screen Studio 原生工程（→ screen-studio-editor）、字幕（→ oil-subtitle） |
| `oil-subtitle` | 成片视频转录、校对、预览、烧录中文字幕，或生成 SRT/ASS/进度条、英文字幕 | 不改 `.screenstudio` 工程时间线；英文只在明确要求时从已审校中文 SRT 翻译 |
| `oil-cover` | 小红书与 B 站 AI 工具实操视频封面、三画幅输出 | **仅用户明确点名 `oil-cover` / `$oil-cover` 时才触发** |
| `video-publisher` | 准备/管理小红书、抖音、B站、视频号、YouTube 草稿；恢复上传与草稿检查 | 默认停在最终发布按钮前；不做剪辑/封面/公众号长文 |
| `hypit` | 用 AI Agent 导演/制作视频、把参考视频克隆成可编辑工作流、SVML/SVS 编排 | 静态界面动效（→ oil-motion-effect） |

#### 3.1 关键默认行为（避免凭印象操作）

| Skill | 必须记住的默认值 |
|---|---|
| `oil-tone` | 底稿是**封闭事实源**：只清口语水词/错别字/叙述顺序，不跨来源混入细节，不编造案例数据；信息缺口向作者追问。表格与列表不双写复述 |
| `oil-slide` | 常规演示默认 `16:9`；小红书/手机竖屏说"4:3"默认按 `3:4` 并简短确认；`3:4/9:16/1:1` 默认只导图片（`dist/images/`），要可编辑才转 HTML/PPTX。先出视觉稿确认再量测核验 |
| `screen-studio-editor` | 只动 `.screenstudio` 工程时间线与工程内屏幕素材；不烧录导出 MP4 的字幕，不做普通视频粗剪 |
| `video-editor` | 默认重编码，禁止覆盖源片；`--fast-copy` 只作近似预览。超过 2.5s 的局部口误删除默认拒绝。只有 ASR 需要 DashScope Key |
| `oil-subtitle` | 默认只做中文字幕；英文只在明确要求时从**已审校中文 SRT**翻译。字幕默认不显示标点；中英文/数字边界补半角空格；超过 3 分钟默认加宽粒度章节进度条 |
| `oil-cover` | **仅显式点名触发**。默认脚本模式（generate_oil_cover.py + ffmpeg + Pillow + ZenMux Key），封面主标题由 Agent 跑脚本**之前**自己提炼 |
| `video-publisher` | 默认停在最终发布按钮前。已 `READY` 的 Job 默认拒绝再建草稿；重发要新 Job + `--operation repost --confirm-new-copy` |

**凭据统一原则**：视频链需外部服务时，复用各 Skill 随附的本机配置页面把 Key 存系统凭据库；**不在聊天或命令参数里传 Key**，不把 Key 或个人绝对路径写进 Skill 仓库。纯本地流程不需要 Key。

---

### 4. Skill 工程

| Skill | 什么时候加载 | 不用于 |
|---|---|---|
| `oil-skill-creator` | 新建 Skill、评审/整改现有 Skill 质量与触发边界、商业化规划与收费交付设计 | **不执行目标 Skill 本身的业务任务**；不因普通编码/设计/写作请求触发 |
| `mastergao-skills-usage-guide` | 查询全量 Skill 路由、本机路径、安装来源、更新本索引 Skill | 不执行目标 Skill 的业务任务；新建/评审单个 Skill 归 `oil-skill-creator`；发现新 Skill 归 `find-skills` |

评审模式只读不改；整改前备份；报告写在 Skill 目录外，避免评审历史进 Skill。

本索引 Skill 的更新默认拒绝降级、原子替换并保留最近 3 份隐藏备份；回滚用 `update_skill.py --rollback`。新机器尚无脚本时按 `第 3 节「跨设备 / 新机器安装清单」` 第 1 节 bootstrap；非公开源清单见第 2.1 节。

---

### 5. 冲突与歧义处理

1. **两个 Skill 都像命中**：看输入物。输入是工程文件 → screen-studio-editor；输入是成片 → video-editor；输入是截图要还原 → draw-ui；输入是页面要判断与迭代 → oil-ui。
2. **用户显式写 `@skill:X` 或 `$X`**：直接用 X，不做路由判断（`oil-cover` 尤其如此）。
3. **链路中途发现前置没做**：停下来补前置。例：`oil-plan` 写到一半发现调用链没摸清 → 先 `oil-explore`。
4. **同一条 Must Fix 修两轮不过**：停止返工，转 `oil-bug-fix` 止损。
5. **不确定是否要加载**：加载只读的 `oil-explore` 摸清现状，再决定后续。

---

### 6. 与其他长期记忆的衔接

- 多 Agent 协作一律走项目根 `LEDGER.md` 第 5 章（见用户长期记忆「多 Agent 沟通」）。`agent-relay` 的 `.relay/` 信箱是另一套通道，**默认不用**。
- 交接打包（`workbuddy-to-windows-handover`）前必须先过 `app-dev-standards` 闸门（0 FAIL 或用户逐项批准豁免）。
- 已上线应用迭代完自动部署，不逐轮询问。
- 技术基线：Next.js 前后端一体 + Neon Serverless PostgreSQL + Auth.js + Drizzle。
- 凭据不在聊天/命令参数里传，用各 Skill 随附的本机配置页存系统凭据库。

---

### 7. 第二批新增 14 个的路由（2026-12-10 补装）

| 新 Skill | 何时用它 | 与已有 Skill 的区别 |
|---|---|---|
| `oil-refactor` | **不改外部行为**的结构重构：拆大文件、解耦、清重复实现并验证等价 | 功能变更 → oil-plan；体检 → oil-govern；排错 → oil-bug-fix；审改动 → oil-code-review |
| `find-skills` | 用户问"有没有做 X 的 skill / 帮我找个 skill" | 是 Skill 发现器，不执行具体业务 |
| `oil-motion` | 把**视频/序列帧**变成随滚动/指针/音频变化的网页动画、绿幕抠色补帧 | 与 `oil-motion-effect` 完全不同：后者是界面微交互动效手感 |
| `oil-video-article` | 视频 + 字幕 → 公众号 Markdown 图文稿、补配图 | 默认搭配 oil-tone 润色 |
| `qwen-subtitle` | **用户明确点名**要模型自动纠错字幕、多语言克隆配音 | 普通中文成片字幕优先 `oil-subtitle` |
| `oil-diff` | 把 git 改动做成可视化 HTML 汇报页 | 不做缺陷审计、不改代码 |
| `oil-html` | **仅显式点名**，做 oil 个人专用 HTML 分享文档 | 普通"帮我做 HTML/介绍页"不自动触发 |
| `oil-icon` | 需要**成套**自定义图标（宫格生图+切分+去背景透明 PNG） | 单个简单矢量图标不用 |
| `guizang-ppt-skill` | 明确要"杂志风/瑞士国际主义风"网页 PPT | ⚠️ 上游硬编码作者个人路径，本机不可用需替换 |
| `explore` | 用**只读子 Agent** 大范围探索陌生代码库 | 与 oil-explore 同源不同实现；二选一 |
| `grok-designer` | **用户明确选择**外部设计顾问评审 UI/UX 或生成草稿 | 可能调用收费服务 |
| `codebase-to-course` | 把代码库讲成面向非技术人的交互式单页 HTML 课程 | 与 ai-textbook-to-course 定位不同 |
| `frontend-slides` | 要动效丰富的 HTML 演示、把 PPTX 转网页 | 与 oil-slide、guizang-ppt-skill 三选一 |
| `html-doc` | Markdown/结构化组件 → 宽表、流程图、证据板、决策矩阵的 HTML 文档 | 不做完整业务应用、不用于短回答 |

**显式触发规则**：`oil-html`、`grok-designer`、`qwen-subtitle`、`oil-cover` 必须用户点名才加载。

---

### 8. 优质替代 8 个的路由（2026-12-10 补装）

选型依据见 `skill-alternatives-research-2026-12-10.md`。它们与 oil 系列是"换/补/留"关系，不是简单叠加。

| Skill | 何时用 | 与 oil 系列的边界 |
|---|---|---|
| `docx` / `xlsx` / `pdf` / `pptx` | 交付物是**原生 Office/PDF 文件** | **优先于** `html-doc`/`oil-html`（后者输出 HTML） |
| `ui-ux-pro-max` | 需要**选风格/配色/字体/图表**的设计决策（80 样式/194 配色/74 字体） | 与 `oil-ui` 正交互补：它管"选什么风格"，oil-ui 管"长什么样/验收" |
| `ppt-master` | 交付**原生 .pptx** 且需对方用 PowerPoint 编辑 | 替代 `guizang-ppt-skill` 的 PPTX 路线 |
| `systematic-debugging` | 遇到 bug/测试失败，**在提出修复前**先做根因排查与防御 | 与 `oil-bug-fix` 重叠：二选一，不要两个都跑 |
| `verification-before-completion` | 声称"完成/修好/通过"之前，先跑验证拿证据 | 通用轻量门禁，可与任何实现 Skill 配合 |

**演示文稿三选一**：交付可编辑 `.pptx` → `ppt-master`（或 Anthropic `pptx`）；HTML 动效演示 / PPTX 转网页 → `frontend-slides`；杂志风/瑞士风网页 PPT → `guizang-ppt-skill`（⚠️ AGPL-3.0 + 硬编码路径，商用谨慎）。

**关于研发流程框架**：`systematic-debugging` / `verification-before-completion` 只借单项，**不要整套加载 Superpowers**——其强制 brainstorm/plan/TDD 门禁会与 `app-dev-standards` + LEDGER 台账纪律冲突。

---

### 9. 产品 / 交付 / 运营链（2026-12-14 补全）

这批相对独立，按需单独加载，不强行串成一条链。

| Skill | 何时加载 | 关键边界 / 衔接 |
|---|---|---|
| `ai-product-architect` | 把想法/痛点/业务流程系统性变成可开工的 AI 应用产品方案 | 从零定义产品；与 `product-analysis`（诊断已有产品）分工 |
| `ai-textbook-to-course` | 把教材/PDF/Word/EPUB/课件转成完整可自学课程应用 | 书本→课程；与 `codebase-to-course`（代码库→导览课）不同 |
| `app-dev-standards` | 新建/迭代 Web 应用、脚手架、代码审查、配库/密钥/CI、多 Agent 协作、UI 评审、动效、品牌/PWA 的统一基线 | 内置 UI/动效/品牌能力，加载它时不另起 UI/动效/品牌 Skill；小程序/桌面端不触发 |
| `product-analysis` | 诊断正在开发或已上线的产品：定位/体验/竞品/架构/增长/商业化六条线 | 产出交互式 HTML 报告；与 `product-report-html` 分工：先分析后成稿 |
| `product-report-html` | 一轮迭代上线后生成/更新「迭代复盘与产品分析报告」单文件 HTML | 内容写进 `report-data.json` 由脚本渲染 |
| `productpilot-sync` | 把真实进展同步进 ProductPilot 或查询产品库字段 | 遵循服务器权威、`npm run self:sync` / `release` 纪律 |
| `section-report` | 为「剖面 SECTION」研究档案站点生成新研究报告并接入上线 | 仅针对该特定站点体例 |
| `booklens-remote-split` | 在另一台电脑/会话里把 PDF/EPUB 书稿拆成 BOOKLENS 八份清单 | 不查本地书库、不移动源文件 |
| `mastergao-app-onboard` | 把新应用接入 mastergao.top 自动部署流水线与全站 SSO | 用于 onboarding、写/校验 `app.onboard.json`、注册 `deploy/deploy.json` |
| `workbuddy-to-windows-handover` | 把项目跨机交接给 Windows 上的 Agent | 先过 `app-dev-standards` 闸门，否则不出包 |
| `copywriting-science` | 写/审营销文案、广告、落地页、邮件、社媒、CTA | 英文为主、基于说服理论；与 `oil-tone`（封闭底稿润色）区分 |
| `vibehub` | Vibe Coding 中用户用口语描述效果/交互/状态时，自然补充对应术语与解释 | 横跨所有编程任务的术语补全层，不是独立执行 Skill |

#### 9.1 个人知识空间（独立自更新）

| Skill | 何时加载 | 关键边界 |
|---|---|---|
| `moyu-agent` | 接入「墨屿（notes-drive）」个人知识库：AI 整理（全库授权 + Git 快照）、AI 洞察与定时脉搏接管、AI 选题与表达、AI 资料库（EPUB/PDF/音视频/网页入库与混合检索） | 自带服务端版本检测与同步，**不参与本索引 Skill 的自更新链路**；严格隔离 `aiLocked` 隐私锁内容 |

---

### 10. UI 改造 Skill 族边界（最容易混淆）

| Skill | 输入物 → 产出 | 一句话定位 |
|---|---|---|
| `ui-refit-workflow` | **已有老项目** → 受控改造 | 管**老项目怎么安全地改**：冻结业务逻辑/DB/API/路由，公共组件改动前做影响分析 |
| `oil-ui` | **页面 / 设计稿** → 设计判断、三方向对比、截图打磨 | 管**该长什么样、哪里不对** |
| `ui-ux-mastery` | **产品视觉** → 世界一流 UI/UX 首次设计或改版 | 管**做到世界一流**；与 oil-ui 同类竞争，二选一 |
| `ui-ux-retrofit` | **已有老项目** → 安全改造 | 与 `ui-refit-workflow` 几乎完全重叠，**二选一，默认保留后者** |
| `draw-ui` | **零基础 / 截图** → 出设计稿或像素级还原成代码 | 管**画出来/按截图还原** |
| `ui-ux-pro-max` | **风格未知** → 检索样式/配色/字体 | 管**选什么风格**；与 oil-ui 正交互补，可串联 |

**典型组合**：老后台翻新 → `ui-refit-workflow` 全程；其中某页要定视觉方向 → 子步骤用 `ui-ux-pro-max` + `oil-ui`；要像素还原某张稿 → `draw-ui`。`app-dev-standards` 承接的任务用其内置 UI 能力，不转交上面任何一个。

---

### 11. 老项目保护原则（ui-refit-workflow 硬约束）

- 默认保留现有业务逻辑；不随意改数据库结构、API 接口、路由/URL。
- 不删除现有功能，不随意替换技术栈，不为视觉效果引入不必要依赖。
- 改公共组件前先做影响范围分析；任何涉及业务逻辑的修改必须先说明理由、影响面、验证与回滚并获确认。
- 固定流程：**项目分析 → UI/UX 审查 → 设计方案 → 方案确认 → 分模块实施 → 浏览器验证 → 回归测试 → 改造报告**。
- **只审查就不许改代码**；小范围优化不许扩范围；方案未确认不许动手。
- 配套模板在 `ui-refit-workflow/assets/`：DESIGN.template.md、ui-ux-review-checklist.md、legacy-refit-acceptance-checklist.md、refit-report-template.md。

---

### 12. 宿主自动路由纠偏与漏网 Skill 补全（1.3.0）

#### 12.1 根因与边界

宿主按各 Skill 的 frontmatter `description` 自动召回，本索引只有在被加载后才参与路由。体检发现两类问题：

1. **宽召回**：14 个 Skill 的 description 超过 400 字，其中 `ui-ux-pro-max`（"designing, building, reviewing, or fixing interfaces"）、`website-ui-designer`、`pptx`（"any time a .pptx or .potx file is involved in any way"）等写法远宽于真实分工，会与索引里的唯一加载判据打架。
2. **漏路由**：11 个已装 Skill 此前只出现在安装清单与 `local_paths.py` 分组中，在 `SKILL.md` 与本文档里没有任何路由规则，属于「装了但容易漏触发」。

这些上游 Skill 不属于本仓库维护，**不改其本体**（避免上游更新覆盖），以本表作为宿主自动召回的纠偏层。

#### 12.2 高频冲突族唯一加载判据

| 冲突族 | 判据（按输入物与意图） | 唯一加载 | 排除 |
|---|---|---|---|
| UI 改造 / 设计 | 已有老项目，冻结业务/DB/API/路由下的受控改造 | `ui-refit-workflow` | `ui-ux-retrofit` 几乎完全重叠，默认不用 |
| | 已有页面/设计稿的设计判断、方向对比、真实截图打磨 | `oil-ui` | `ui-ux-mastery`、`impeccable-design-guide` 二选一，不同时加载 |
| | 风格/配色/字体/图表样式检索 | `ui-ux-pro-max` | 仅风格检索层，不单独承担整站 UI 实现或像素还原 |
| | 从零出设计稿或截图还原成 HTML/CSS/小程序 | `draw-ui` | 不做设计判断与验收 |
| | 端到端网站设计系统、线框、多方向风格对比 | `website-ui-designer` | 明确要整套或显式点名时；与 `draw-ui`/`oil-ui` 按输入物区分 |
| | 界面微交互动效手感 | `oil-motion-effect` | 静态排版、视频生成动画不归它 |
| | Web 应用研发基线（含内置 UI/动效/品牌） | `app-dev-standards` | 加载它时不另起 UI/动效/品牌 Skill |
| 调试 | 原因不明的报错/崩溃/结果不对/偶发失败 | `oil-bug-fix` | `systematic-debugging` 重叠，二选一默认前者；先复现找根因 |
| | 功能实现/重构/修复后，交付/提交/PR/合并前 | `oil-code-review` | 只读；审方案归 `oil-plan` |
| | 声称完成/修好/通过前的证据验证 | `verification-before-completion` | 通用门禁，可与实现 Skill 配合 |
| 演示文稿 | 原生可编辑 `.pptx` 且需 PowerPoint 编辑 | `ppt-master`（`pptx` 做读取/抽取/基础编辑） | `guizang-ppt-skill` PPTX 路线已被替代 |
| | HTML 动效演示 / PPTX 转网页 | `frontend-slides` | 与 `oil-slide`、`guizang-ppt-skill` 三选一 |
| | 设计感演示/图文卡片，先视觉稿再核验 | `oil-slide` | 官网、普通文档不归它 |
| | 杂志风/瑞士风网页 PPT | `guizang-ppt-skill` | ⚠️ AGPL-3.0 + 硬编码个人路径，本机不可用 |

#### 12.3 11 个漏网 Skill 的完整路由

| Skill | 何时加载 | 关键边界 / 衔接 |
|---|---|---|
| `agent-handoff` | 把模块/应用开发权移交给另一个 Agent、向多个开发 Agent 分发同一批约束、答复规范核对请求 | 产出事实包+契约包+执行包；与 `LEDGER.md` 第 5 章是两套机制，日常请求汇报走台账；跨机 Windows 打包走 `workbuddy-to-windows-handoff`；`agent-relay` 默认不用 |
| `book-to-checklists` | 提供书的 PDF/EPUB 并要求拆清单/拆书/生成读书清单 | 自动提取、按八类清单分析、生成书析 BOOKLENS 书页并注册上线；另一会话拆书走 `booklens-remote-split` |
| `cloud-auth-sync` | 给网站/H5/小程序加注册登录、账号体系、云端保存、多设备同步、按账号数据隔离 | 编排 WorkBuddy 云服务（SDK + Postgres + RLS）流水线；一般 Web 应用基线仍走 `app-dev-standards` |
| `humanizer` | 去除英文文本中的 AI 写作痕迹、让表达更自然 | 英文为主，与 `copywriting-science`（说服文案生成）不同；中文口播/文章底稿润色走 `oil-tone` |
| `life-tool-webapp` | 构建数据驱动的纯前端生活工具（菜谱/书单/旅行/健身/打卡等点选汇总） | 端到端流水线含登录/云端同步/收藏/品牌；一般 Web 应用走 `app-dev-standards` |
| `market-researcher` | 市场调研：TAM/SAM/SOM 测算、消费者行为洞察、市场机会与定位 | 与 `oil-research` 分工：前者市场与消费者，后者技术选型/竞品一手资料/落盘长报告 |
| `mastergao-iteration` | mastergao.top 多应用站点的迭代开工/收工、台账对齐、org 工单认领、发布与回写 | 新应用接入流水线与 SSO 走 `mastergao-app-onboard` |
| `natural-tts` | 网页/应用接入真人朗读、发音、TTS、逐句跟读与变速播放 | 基于 edge-tts，免费无 Key；区别浏览器 Web Speech API 兜底 |
| `obsidian` | 操作 Obsidian vault（纯 Markdown 笔记）与 obsidian-cli 自动化 | 仅 vault 文件操作 |
| `obsidian-memory-sync` | 把 Obsidian 库当跨项目永久记忆并每日增量同步/每周复盘 | ⚠️ 上游默认写死 Windows 路径，**仅显式点名且路径已适配时用**；跨项目记忆以 Personal Harness 与全局 MEMORY 为准 |
| `website-ui-designer` | 端到端网站 UI 设计：可运行 HTML/CSS、设计系统、线框、多方向风格对比 | 与 `draw-ui`（出稿/截图还原）、`oil-ui`（设计判断/验收）、`ui-ux-mastery`（世界一流改版）按输入物区分；见 12.2 |

---

## 3. 跨设备 / 新机器安装清单

> 用于换机器、给其他 Agent 交接、或补装缺失 Skill。本机已装齐时**不要重复下载**，看 第 4 节「本机模式细则」。

---

### 1. 安装方式与 bootstrap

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

### 2. 公开来源与子路径总表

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

#### 2.1 非公开源 / 本机导入清单（29 个）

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

### 3. 合集入口

- 自媒体链来源映射：https://github.com/oil-oil/oil-media-skills （`sources.yaml`）
- 研发链总仓库：https://github.com/oil-oil/oil-dev-skills
- 全部 oil 仓库导航：https://github.com/oil-oil/oil-oil

### 4. 最小安装提示词

可直接发给另一个 Agent：

```text
请安装这些 Skill（官方 skills CLI 不支持 WorkBuddy，请下载仓库 tarball 后按指定子目录装到 <SKILLS_ROOT>/<skill-name>/）：
- 先执行一句命令安装或更新索引 Skill：curl -fsSL https://skills.mastergao.top/install.sh | bash
- 公开源：按 mastergao-skills-usage-guide 的 第 3 节「跨设备 / 新机器安装清单」 第 2 节逐条安装（仓库根写「仓库根」）。
- 非公开源：按第 2.1 节从原机拷贝或在工作Buddy 市场按 skillId 重装，不要编造仓库地址。
装完运行它的 scripts/local_paths.py --root <SKILLS_ROOT> --json 检查 SKILL.md 的 name 字段与目录名一致、
count 与预期一致（当前完整机为 73 个；以该 JSON 的 count 为唯一基准，不靠人工数文件）。
```

### 5. 安装后校验

```bash
python3 "$HOME/.workbuddy/skills/mastergao-skills-usage-guide/scripts/local_paths.py" --root "$HOME/.workbuddy/skills" --json
```

预期输出 `issues` 为空数组、`count` 与预期一致（当前本机完整安装为 **73** 个）。若异常，先读对应 SKILL.md 排查，**不要重新下载覆盖**；根目录不存在时脚本返回退出码 2。

---

## 4. 本机模式细则

> **本机已经装好全部 Skill，不要再下载、不要再 `npx skills add`、不要再克隆仓库、不要改全局配置。**
> 路径全部在运行时由 `<HOME>/.workbuddy/skills` 解析，本文件不写死任何具体用户目录，换用户/换机同样适用。

---

### 1. 最短加载指令

可直接复制给本机其他 Agent / harness：

```text
本机 $HOME/.workbuddy/skills/ 下已安装全部 Skill，SKILL.md 齐全。
禁止：下载仓库、npx skills add、克隆、修改全局配置或 MCP/hooks 设置。
加载方式：运行 <本Skill目录>/scripts/local_paths.py 取得绝对路径表，按路径读取 <name>/SKILL.md 全文，遵循其 frontmatter 的 description 与正文规则。
若你的宿主支持 @skill:<name> 或技能选择器，直接用名字触发，底层就是该路径。
约束：一次只加载一个主 Skill；用户显式点名 @skill:X 时直接用 X，不做路由判断。
```

> 注意：实际生效目录是 `~/.workbuddy/skills`，不是部分官方文档里的 `.codebuddy/skills`；不要往后者写。

#### 三种宿主怎么接

| 宿主类型 | 用法 |
|---|---|
| 自动发现 Skill 目录的会话 | 自然语言触发或 `@skill:<name>`，宿主自动读取，无需手动指路径 |
| 支持自定义 Skill 根目录的 harness | 把搜索根指向 `<HOME>/.workbuddy/skills`，或按需把单个 Skill 目录加入搜索路径。**源文件已在本地，不要重新下载** |
| 只读脚本 / 程序 | 直接 read `<绝对路径>/SKILL.md`，按 YAML frontmatter 的 `description` 判断是否加载，再读正文 |

---

### 2. 动态路径清单

本机路径**不再以静态表格写在文档里**（装新 Skill 就会过期），改为随时生成：

```bash
python3 "$HOME/.workbuddy/skills/mastergao-skills-usage-guide/scripts/local_paths.py"
```

- 默认输出：按链分组的「Skill 名｜绝对路径｜一句话用途」表 + 底部校验结果。
- `--json`：输出机器可读 JSON（含 `root`、`count`、`skills`、`issues`），供其他 harness 直接消费。
- `--root <dir>`：扫描其他 Skill 根目录（用于自定义目录或跨机验证）。

分组规则内嵌在脚本里，覆盖研发、UI、演示文档、视频自媒体、Skill 工程、产品交付、个人知识空间七条链；未归类的 Skill 会落在「其他」组，不会遗漏。输出的 `path` 全部为绝对路径；`--root` 不存在时返回退出码 2，不会静默报 0 个异常。

---

### 3. 已知冲突与启用提醒

这几个不是"装了就能无脑用"，启用前必须先处理：

| 问题 | 事实 | 处理建议 |
|---|---|---|
| **`ui-ux-retrofit` 与 `ui-refit-workflow` 几乎完全重叠** | 两者都是老项目 UI/UX 安全改造：冻结业务逻辑/DB/API/路由、DESIGN.md、设计系统、布局、交互、响应式、截图对比、业务回归、改造报告，连"只评审不改码/小优化不扩范围"都一样 | **二选一，不要都加载**。默认继续用 `ui-refit-workflow`（已配模板与校验器），要切换请先明确拍板并更新本节 |
| **`agent-relay` 与 LEDGER 台账纪律冲突** | 长期记忆规定"多 Agent 沟通统一走项目根 `LEDGER.md` 第 5 章，agent-comm 已停用"；但 `agent-relay` 用 `<项目根>/.relay/` 文件信箱传话 | **默认不用**。除非明确要求启用信箱机制，否则所有派活/汇报/裁决仍走 LEDGER |
| **`agent-handoff` 与 LEDGER 交接重叠** | 它产出"事实包+契约包+执行包"文档，和台账交接是两套写法 | 可借其文档结构质量思路，但落盘位置仍按 LEDGER 纪律 |
| **`obsidian-memory-sync` 路径写死 Windows** | SKILL.md 多处硬编码 `E:\知识库\知识库`，写"路径解析失败时停止，不猜测新库" | 本机知识库实际在 Obsidian vault 根；要用必须先改成本机路径，且需与 Karpathy 架构（raw 只读、wiki LLM 写）对齐 |
| **`cloud-auth-sync` 与技术基线** | 它编排 WorkBuddy 云服务 SDK + Postgres + RLS | 长期记忆基线是 Next.js + Neon + Auth.js + Drizzle；加登录前先定哪套，不要混用 |
| **`natural-tts` 需装依赖** | 依赖 `edge-tts>=7.0`（免费无 Key），验证命令 `scripts/tts_smoke.py --list-voices` | 首次使用前按 SKILL.md 装依赖 |
| **`mastergao-iteration` 需令牌** | 需环境变量 `ORG_HANDOFF_TOKEN`（可写 `~/.workbuddy/org.env`） | 未配置令牌前不要触发；与 `mastergao-app-onboard`（新建接入）分工不同 |
| **`moyu-agent` 自带独立更新** | 从 `notes-drive.mastergao.top/agent-import/skill.md` 检测并同步版本 v4.82.0 | 不参与本索引 Skill 的 `--check`/`update_skill.py` 更新链路；严格隔离 `aiLocked` 内容 |

---

### 4. 本机校验

任何 harness 可跑下面命令自检——**只读，不改/装任何东西**：

```bash
python3 "$HOME/.workbuddy/skills/mastergao-skills-usage-guide/scripts/local_paths.py" --json
```

检查 `issues` 为空数组即可。若异常，先读对应 SKILL.md 排查，**不要重新下载覆盖**。

---

## 5. 版本变更记录

### 1.3.0 (2026-12-24)

- 修复「装了但无路由规则」缺口：补齐 11 个已装 Skill 的路由判据（`agent-handoff`、`book-to-checklists`、`cloud-auth-sync`、`humanizer`、`life-tool-webapp`、`market-researcher`、`mastergao-iteration`、`natural-tts`、`obsidian`、`obsidian-memory-sync`、`website-ui-designer`），路由规则覆盖率从 62/73 提升到 73/73。
- 新增「宿主自动路由纠偏」：针对 14 个 description 超过 400 字的上游 Skill，给出 UI 改造/设计、调试、演示文稿三族的唯一加载判据；明确不改上游本体，以索引纠偏层覆盖宽召回。
- 标注 `obsidian-memory-sync` 默认写死 Windows 路径、`guizang-ppt-skill` 上游硬编码个人路径与 AGPL 风险；`ui-ux-retrofit` 默认不用、`systematic-debugging` 与 `oil-bug-fix` 默认取后者。

### 1.2.0 (2026-12-24)

- 新增自有服务器分发入口 `https://skills.mastergao.top/install.sh` 与完整 Skill 包 `mastergao-skills-usage-guide.tar.gz`、`SHA256SUMS`；一句 `curl -fsSL https://skills.mastergao.top/install.sh | bash` 幂等完成首次安装或后续更新，支持 `MG_SKILLS_ROOT` 指定其他 harness 根目录。
- `update_skill.py` 默认源改为自有分发服务器，GitHub 仓库保留为代码权威源与备用源；主机白名单同步扩展并新增 SHA256 传输校验。
- 安装脚本自动探测本机已装该 Skill 的根目录，不会在自定义根目录旁重复另装一份。

### 1.1.1 (2026-12-24)

- 修复真实 GitHub tarball 首层目录条目（`repo-sha/`）剥离后为空串被误判为路径穿越的问题；`--check` 与更新恢复正常。

### 1.1.0 (2026-12-24)

独立审查后全量整改，覆盖 17 类运行场景：

- **自更新定位**：`--target` 默认按脚本自身位置推导，自定义 Skills 根目录不再写错位置；提供新机器自包含 bootstrap 命令。
- **可靠性**：目录替换改为原子 `os.replace` + 失败自动恢复；隐藏备份保留最近 3 份并新增 `--rollback`；文件锁防止多 Agent 并发覆盖；语义化版本比较，默认拒绝降级（需 `--allow-downgrade`）。
- **副作用收敛**：镜像不再静默覆盖当前工作目录同名文件，改为显式 `--mirror` / `--sync-mirror`；`--json` 对所有动作生效。
- **安全加固**：拒绝 tarball 与本地源中的符号链接、强制 HTTPS 与 GitHub 主机白名单、单文件/总量/响应体/成员数上限；校验 `SKILL.md` 版本标记与 `VERSION` 一致。
- **清单与镜像**：`local_paths.py` 输出强制绝对路径、错误根目录退出码 2；补齐 `moyu-agent` 等 29 个非公开源 Skill 的来源说明与索引；`build_mirror.py` 修复重复编号、拼入 changelog、清理失效裸引用。

### 1.0.1 (2026-12-24)

- 修复镜像拼装时各分节自带目录重复出现的问题，合并阅读版只保留顶部统一目录。

### 1.0.0 (2026-12-24)

- 将原 `oil-skills-usage-guide.md`（跨设备/来源版）与 `oil-skills-usage-guide-local.md`（本机路径版）合并为唯一权威指南，去掉 OIL 前缀，命名为 `mastergao-skills-usage-guide`。
- 封装为可自更新 Skill：内置 `scripts/update_skill.py`（拉取权威源、校验、备份、覆盖、同步镜像）与 `scripts/local_paths.py`（运行时生成本机绝对路径清单）。
- 本机路径改为运行时解析，不再在文档中硬编码个人目录，支持跨用户/跨机器复用。
- 新增 `scripts/build_mirror.py`，将 Skill 与 references 自动拼成一份完整阅读版镜像。
- 公开权威源：`https://github.com/glax95/mastergao-skills-usage-guide`，所有 Agent 一句话即可与最新版对齐。
