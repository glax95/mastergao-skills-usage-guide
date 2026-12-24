# MasterGao Skill 完整使用指南

> 本文件是原「跨设备/来源版」与「本机路径版」合并后的唯一正文，随 `mastergao-skills-usage-guide` Skill 从权威源自动更新。
> 仓库地址与安装子路径见 [remote-mode.md](remote-mode.md)；本机路径清单与宿主接法见 [local-mode.md](local-mode.md)。

## 目录

- [0. 三条总原则](#0-三条总原则)
- [1. 研发工程链](#1-研发工程链)
- [2. UI / 视觉 / 设计链](#2-ui--视觉--设计链)
- [3. 视频 / 自媒体链](#3-视频--自媒体链)
- [4. Skill 工程](#4-skill-工程)
- [5. 冲突与歧义处理](#5-冲突与歧义处理)
- [6. 与其他长期记忆的衔接](#6-与其他长期记忆的衔接)
- [7. 第二批新增 14 个的路由](#7-第二批新增-14-个的路由)
- [8. 优质替代 8 个的路由](#8-优质替代-8-个的路由)
- [9. 产品 / 交付 / 运营链](#9-产品--交付--运营链)
- [10. UI 改造 Skill 族边界](#10-ui-改造-skill-族边界)
- [11. 老项目保护原则](#11-老项目保护原则)
- [12. 宿主自动路由纠偏与漏网 Skill 补全（1.3.0）](#12-宿主自动路由纠偏与漏网-skill-补全130)

---

## 0. 三条总原则

1. **按任务当前阶段选，不按整个项目选**。先摸底 → 写方案 → 实现 → 审查 → 交付治理，每步加载不同的一个。
2. **一次只加载一个主 Skill**，读完它的边界再决定是否交接。交接时带上已查清的事实（file:line、报告路径、契约），不让下一个重做。
3. **Skill 之间的交接关系是双向陈述过的**，不是临时 guess：下面每一条都能在对应 SKILL.md 的「输出与后续衔接」或 description 里找到原文依据。

---

## 1. 研发工程链（最常用）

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

## 2. UI / 视觉 / 设计链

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

## 3. 视频 / 自媒体链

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

### 3.1 关键默认行为（避免凭印象操作）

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

## 4. Skill 工程

| Skill | 什么时候加载 | 不用于 |
|---|---|---|
| `oil-skill-creator` | 新建 Skill、评审/整改现有 Skill 质量与触发边界、商业化规划与收费交付设计 | **不执行目标 Skill 本身的业务任务**；不因普通编码/设计/写作请求触发 |
| `mastergao-skills-usage-guide` | 查询全量 Skill 路由、本机路径、安装来源、更新本索引 Skill | 不执行目标 Skill 的业务任务；新建/评审单个 Skill 归 `oil-skill-creator`；发现新 Skill 归 `find-skills` |

评审模式只读不改；整改前备份；报告写在 Skill 目录外，避免评审历史进 Skill。

本索引 Skill 的更新默认拒绝降级、原子替换并保留最近 3 份隐藏备份；回滚用 `update_skill.py --rollback`。新机器尚无脚本时按 `remote-mode.md` 第 1 节 bootstrap；非公开源清单见第 2.1 节。

---

## 5. 冲突与歧义处理

1. **两个 Skill 都像命中**：看输入物。输入是工程文件 → screen-studio-editor；输入是成片 → video-editor；输入是截图要还原 → draw-ui；输入是页面要判断与迭代 → oil-ui。
2. **用户显式写 `@skill:X` 或 `$X`**：直接用 X，不做路由判断（`oil-cover` 尤其如此）。
3. **链路中途发现前置没做**：停下来补前置。例：`oil-plan` 写到一半发现调用链没摸清 → 先 `oil-explore`。
4. **同一条 Must Fix 修两轮不过**：停止返工，转 `oil-bug-fix` 止损。
5. **不确定是否要加载**：加载只读的 `oil-explore` 摸清现状，再决定后续。

---

## 6. 与其他长期记忆的衔接

- 多 Agent 协作一律走项目根 `LEDGER.md` 第 5 章（见用户长期记忆「多 Agent 沟通」）。`agent-relay` 的 `.relay/` 信箱是另一套通道，**默认不用**。
- 交接打包（`workbuddy-to-windows-handover`）前必须先过 `app-dev-standards` 闸门（0 FAIL 或用户逐项批准豁免）。
- 已上线应用迭代完自动部署，不逐轮询问。
- 技术基线：Next.js 前后端一体 + Neon Serverless PostgreSQL + Auth.js + Drizzle。
- 凭据不在聊天/命令参数里传，用各 Skill 随附的本机配置页存系统凭据库。

---

## 7. 第二批新增 14 个的路由（2026-12-10 补装）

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

## 8. 优质替代 8 个的路由（2026-12-10 补装）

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

## 9. 产品 / 交付 / 运营链（2026-12-14 补全）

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

### 9.1 个人知识空间（独立自更新）

| Skill | 何时加载 | 关键边界 |
|---|---|---|
| `moyu-agent` | 接入「墨屿（notes-drive）」个人知识库：AI 整理（全库授权 + Git 快照）、AI 洞察与定时脉搏接管、AI 选题与表达、AI 资料库（EPUB/PDF/音视频/网页入库与混合检索） | 自带服务端版本检测与同步，**不参与本索引 Skill 的自更新链路**；严格隔离 `aiLocked` 隐私锁内容 |

---

## 10. UI 改造 Skill 族边界（最容易混淆）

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

## 11. 老项目保护原则（ui-refit-workflow 硬约束）

- 默认保留现有业务逻辑；不随意改数据库结构、API 接口、路由/URL。
- 不删除现有功能，不随意替换技术栈，不为视觉效果引入不必要依赖。
- 改公共组件前先做影响范围分析；任何涉及业务逻辑的修改必须先说明理由、影响面、验证与回滚并获确认。
- 固定流程：**项目分析 → UI/UX 审查 → 设计方案 → 方案确认 → 分模块实施 → 浏览器验证 → 回归测试 → 改造报告**。
- **只审查就不许改代码**；小范围优化不许扩范围；方案未确认不许动手。
- 配套模板在 `ui-refit-workflow/assets/`：DESIGN.template.md、ui-ux-review-checklist.md、legacy-refit-acceptance-checklist.md、refit-report-template.md。

---

## 12. 宿主自动路由纠偏与漏网 Skill 补全（1.3.0）

### 12.1 根因与边界

宿主按各 Skill 的 frontmatter `description` 自动召回，本索引只有在被加载后才参与路由。体检发现两类问题：

1. **宽召回**：14 个 Skill 的 description 超过 400 字，其中 `ui-ux-pro-max`（"designing, building, reviewing, or fixing interfaces"）、`website-ui-designer`、`pptx`（"any time a .pptx or .potx file is involved in any way"）等写法远宽于真实分工，会与索引里的唯一加载判据打架。
2. **漏路由**：11 个已装 Skill 此前只出现在安装清单与 `local_paths.py` 分组中，在 `SKILL.md` 与本文档里没有任何路由规则，属于「装了但容易漏触发」。

这些上游 Skill 不属于本仓库维护，**不改其本体**（避免上游更新覆盖），以本表作为宿主自动召回的纠偏层。

### 12.2 高频冲突族唯一加载判据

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

### 12.3 11 个漏网 Skill 的完整路由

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
