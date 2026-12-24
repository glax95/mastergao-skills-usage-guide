# 本机模式细则（给本机其他 harness 用）

> **本机已经装好全部 Skill，不要再下载、不要再 `npx skills add`、不要再克隆仓库、不要改全局配置。**
> 路径全部在运行时由 `<HOME>/.workbuddy/skills` 解析，本文件不写死任何具体用户目录，换用户/换机同样适用。

## 目录

- [1. 最短加载指令](#1-最短加载指令)
- [2. 动态路径清单](#2-动态路径清单)
- [3. 已知冲突与启用提醒](#3-已知冲突与启用提醒)
- [4. 本机校验](#4-本机校验)

---

## 1. 最短加载指令

可直接复制给本机其他 Agent / harness：

```text
本机 $HOME/.workbuddy/skills/ 下已安装全部 Skill，SKILL.md 齐全。
禁止：下载仓库、npx skills add、克隆、修改全局配置或 MCP/hooks 设置。
加载方式：运行 <本Skill目录>/scripts/local_paths.py 取得绝对路径表，按路径读取 <name>/SKILL.md 全文，遵循其 frontmatter 的 description 与正文规则。
若你的宿主支持 @skill:<name> 或技能选择器，直接用名字触发，底层就是该路径。
约束：一次只加载一个主 Skill；用户显式点名 @skill:X 时直接用 X，不做路由判断。
```

> 注意：实际生效目录是 `~/.workbuddy/skills`，不是部分官方文档里的 `.codebuddy/skills`；不要往后者写。

### 三种宿主怎么接

| 宿主类型 | 用法 |
|---|---|
| 自动发现 Skill 目录的会话 | 自然语言触发或 `@skill:<name>`，宿主自动读取，无需手动指路径 |
| 支持自定义 Skill 根目录的 harness | 把搜索根指向 `<HOME>/.workbuddy/skills`，或按需把单个 Skill 目录加入搜索路径。**源文件已在本地，不要重新下载** |
| 只读脚本 / 程序 | 直接 read `<绝对路径>/SKILL.md`，按 YAML frontmatter 的 `description` 判断是否加载，再读正文 |

---

## 2. 动态路径清单

本机路径**不再以静态表格写在文档里**（装新 Skill 就会过期），改为随时生成：

```bash
python3 "$HOME/.workbuddy/skills/mastergao-skills-usage-guide/scripts/local_paths.py"
```

- 默认输出：按链分组的「Skill 名｜绝对路径｜一句话用途」表 + 底部校验结果。
- `--json`：输出机器可读 JSON（含 `root`、`count`、`skills`、`issues`），供其他 harness 直接消费。
- `--root <dir>`：扫描其他 Skill 根目录（用于自定义目录或跨机验证）。

分组规则内嵌在脚本里，覆盖研发、UI、演示文档、视频自媒体、Skill 工程、产品交付、个人知识空间七条链；未归类的 Skill 会落在「其他」组，不会遗漏。输出的 `path` 全部为绝对路径；`--root` 不存在时返回退出码 2，不会静默报 0 个异常。

---

## 3. 已知冲突与启用提醒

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

## 4. 本机校验

任何 harness 可跑下面命令自检——**只读，不改/装任何东西**：

```bash
python3 "$HOME/.workbuddy/skills/mastergao-skills-usage-guide/scripts/local_paths.py" --json
```

检查 `issues` 为空数组即可。若异常，先读对应 SKILL.md 排查，**不要重新下载覆盖**。
