# MasterGao Skill 使用规范与自更新协议

一套覆盖全部已装 Skill 的**唯一权威索引**：回答「该加载哪一个」「本机路径在哪」「从哪个仓库装」「怎么保持所有 Agent 同版」。它把原来分散的跨设备版与本机版合并为一份，通过自有分发服务器与 GitHub 代码权威源自动更新，避免多份文档漂移。

## 价值

- 一张路由表决定每个阶段加载哪个 Skill，避免多套标准同时生效。
- 本机路径由脚本运行时解析，不写死具体用户目录，换机换用户直接可用。
- 一句话拉取权威源更新并原子替换，保证不同机器、不同 Agent 使用同一最新版。

## 使用

触发本 Skill 后，按用户意图执行（脚本目录默认为 `$HOME/.workbuddy/skills/mastergao-skills-usage-guide/scripts`，装在自定义根时替换为实际路径）：

- **更新**：`python3 scripts/update_skill.py`（说「更新这个 skill」「同步最新版」时直接跑，不重新调研、不猜来源）
- **查版本**：`python3 scripts/update_skill.py --check --json`
- **回滚**：`python3 scripts/update_skill.py --rollback`（从最近隐藏备份恢复）
- **本机路径**：`python3 scripts/local_paths.py`（或 `--json` 供程序消费）
- **新机器安装 / 更新（一句命令）**：`curl -fsSL https://skills.mastergao.top/install.sh | bash`
- **刷新阅读版镜像**：`python3 scripts/update_skill.py --mirror <文件路径>` 或 `python3 scripts/build_mirror.py --output <文件路径>`
- **路由判断**：读 `references/usage-guide.md`；来源与安装读 `references/remote-mode.md`；本机细则读 `references/local-mode.md`

分发服务器：`https://skills.mastergao.top`；代码权威源：`https://github.com/glax95/mastergao-skills-usage-guide`（`main` 分支），两者同步。

## 兼容性与依赖

- 运行环境：Python 3.8+ 标准库即可，无第三方依赖、无需 API Key。
- 适用目录：默认按脚本自身位置推导 Skills 根目录，可用 `--target` 覆盖；macOS / Linux / Windows 均可解析 `Path.home()`。
- 默认从 `https://skills.mastergao.top` 拉取更新，GitHub 仓库作代码权威源与备用源；离线时可用 `--source <本地tarball或目录>` 更新。
- 更新带文件锁，同一根目录并发执行会串行化。

## 边界与安全

- 本 Skill **不执行**目标 Skill 的业务任务；新建/评审单个 Skill 用 `oil-skill-creator`；发现新 Skill 用 `find-skills`。
- 本机已装齐时**禁止重复下载仓库**、不 `npx skills add`、不克隆、不改全局配置或 MCP/hooks。
- 更新脚本只写入目标 Skill 目录、同级隐藏备份（保留最近 3 份）与显式指定的镜像路径；不会静默覆盖当前工作目录同名文件。
- 校验包括：tarball SHA256、路径穿越、拒绝符号链接（tarball 与本地源）、HTTPS + 主机白名单（分发服务器与 GitHub）、单文件/总量/响应体/成员数上限、`SKILL.md` 的 `name`/版本标记与 `VERSION` 一致；失败自动恢复旧版，校验失败不动本地文件。
- 文档与脚本不含任何 API Key、令牌或个人绝对路径；凭据由各 Skill 自行存系统凭据库。

## 许可

原创整合文档，MIT。上游 Skill 的许可证归各自作者所有，见 `references/remote-mode.md` 的来源清单。
