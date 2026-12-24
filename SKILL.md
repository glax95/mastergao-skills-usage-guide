---
name: mastergao-skills-usage-guide
description: "MasterGao 全量 Skill 索引与自更新协议。当用户问加载哪个 Skill、要本机路径、查安装来源、更新本索引 Skill 或说「同步指南」时触发，自动拉取权威源更新。不用于执行目标 Skill 业务，也不用于新建、评审或发现单个 Skill。"
---

# MasterGao Skill 使用规范与自更新协议

> 版本：**1.1.1** ｜ 权威源：`https://github.com/glax95/mastergao-skills-usage-guide`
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
| 「更新这个 skill」「我要更新 mastergao-skills-usage-guide」「同步最新版 Skill 指南」 | `python3 "$HOME/.workbuddy/skills/mastergao-skills-usage-guide/scripts/update_skill.py"` |
| 「检查是不是最新版」 | `python3 "$HOME/.workbuddy/skills/mastergao-skills-usage-guide/scripts/update_skill.py" --check` |
| 「回滚上一次更新」 | `python3 "$HOME/.workbuddy/skills/mastergao-skills-usage-guide/scripts/update_skill.py" --rollback` |
| 「本机装了哪些 skill」「给我本机路径」 | `python3 "$HOME/.workbuddy/skills/mastergao-skills-usage-guide/scripts/local_paths.py" --json` |
| 「给另一台机器装这套 skill」 | 按 [references/remote-mode.md](references/remote-mode.md) 第 1 节 bootstrap，再按来源表安装 |

若本 Skill 装在自定义 Skills 根目录，把上面路径中的 `$HOME/.workbuddy/skills` 换成实际根；更新脚本默认按**脚本自身所在位置**推导目标根，无需传 `--target`。更新前后校验 `name`、`VERSION`、版本标记、符号链接与大小，先备份到同级隐藏目录（保留最近 3 份），再原子替换；默认拒绝降级，确认回退加 `--allow-downgrade`。**不会静默改写当前工作目录的镜像文件**，需同步时加 `--mirror <路径>` 或 `--sync-mirror`。

**唯一权威源**是上面的 GitHub 仓库 `main` 分支。任何 Agent 只要能访问该仓库，就能拿到与主目录完全一致的最新版 Skill——不需要用户手工转发文件，也不依赖某个会话的本地副本。

---

## 二、双模式：本机 / 跨设备

### 2.1 本机模式（Skill 已装齐，禁止重复下载）

- Skill 根目录：`<HOME>/.workbuddy/skills`（自定义 harness 可指向其实际根目录）。
- **禁止**：重新下载仓库、`npx skills add`、克隆、改全局配置或 MCP/hooks 设置。
- **加载方式**：按 `scripts/local_paths.py` 输出的绝对路径读取 `<name>/SKILL.md` 全文；宿主支持技能选择器时用名字触发，底层即该路径。
- **约束**：一次只加载一个主 Skill；用户显式点名 `@skill:X` 或 `$X` 时直接用 X，不做路由判断。

### 2.2 跨设备 / 新机器模式（先 bootstrap，再按来源表安装）

新机器尚无本脚本时，一条自包含命令完成首次安装（自动校验、备份、原子落盘）：

```bash
TMP=$(mktemp -d) && \
curl -fsSL https://api.github.com/repos/glax95/mastergao-skills-usage-guide/tarball/main | tar -xz -C "$TMP" --strip-components=1 && \
python3 "$TMP/scripts/update_skill.py" --source "$TMP" --target "$HOME/.workbuddy/skills"
```

之后日常更新只需 `python3 "$HOME/.workbuddy/skills/mastergao-skills-usage-guide/scripts/update_skill.py"`。
官方 `skills add` 不支持 WorkBuddy；其余 Skill 按「仓库 + 子路径」下载 tarball 装到 `<目标Skills根目录>/<skill-name>/`，非公开源清单与校验见 [references/remote-mode.md](references/remote-mode.md)。

### 2.3 宿主接法

| 宿主类型 | 用法 |
|---|---|
| 技能目录自动发现的会话 | 用名字触发或自然语言，宿主从 Skill 根目录读取，无需手动指路径 |
| 支持自定义 Skill 根目录的 harness | 把搜索根指向已安装目录；**源文件已在本地，不要重新下载**；运行本 Skill 的更新脚本会自动更新该根目录 |
| 只读脚本 / 程序 | 直接读取 `<绝对路径>/SKILL.md`，按 YAML frontmatter 的 `description` 判断是否加载，再读正文 |

> 注意：WorkBuddy 实际生效目录是 `~/.workbuddy/skills`，不是部分文档里写的 `.codebuddy/skills`；不要往后者写。

---

## 三、脚本工具

三个脚本均仅用 Python 标准库：

| 脚本 | 作用 |
|---|---|
| `scripts/update_skill.py` | 从权威源检查/拉取并原子更新本 Skill；支持 `--check`、`--target`、`--source`、`--mirror`、`--sync-mirror`、`--allow-downgrade`、`--rollback`、`--json`；首次安装同样适用 |
| `scripts/local_paths.py` | 扫描 Skill 根目录，输出绝对绝对路径、分组与 name 一致性校验；支持 `--json`、`--root`（根目录不存在返回退出码 2） |
| `scripts/build_mirror.py` | 把本 Skill 与全部 references 拼成一份完整阅读版镜像，供人阅读或交接；`--output` 指定路径 |

更新脚本仅写入目标 Skill 目录、同级隐藏备份与显式指定的镜像路径；带文件锁，拒绝符号链接，强制 HTTPS 与 GitHub 主机白名单，限制文件/总量/成员数。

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

---

## 五、详细参考

按读取时机组织，用到哪块读哪块：

- [references/usage-guide.md](references/usage-guide.md)：**合并后的完整指南**——各链完整路由、默认行为、第二批新增 14 个、优质替代 8 个、UI 改造 Skill 族边界、老项目保护原则。需要精确判断时读它。
- [references/remote-mode.md](references/remote-mode.md)：**跨设备安装清单**——全部公开仓库地址与子路径、非公开源清单、bootstrap、合集入口、安装后校验。换机器或补装时读它。
- [references/local-mode.md](references/local-mode.md)：**本机模式细则**——动态路径清单、三种宿主接法、冲突与启用提醒。给本机其他 harness 交接时读它。
- [references/changelog.md](references/changelog.md)：版本变更记录，核对更新内容时读它。
- [README.md](README.md)：概览、使用与边界说明。
