# 更新日志

## 1.3.0 (2026-12-24)

- 修复「装了但无路由规则」缺口：补齐 11 个已装 Skill 的路由判据（`agent-handoff`、`book-to-checklists`、`cloud-auth-sync`、`humanizer`、`life-tool-webapp`、`market-researcher`、`mastergao-iteration`、`natural-tts`、`obsidian`、`obsidian-memory-sync`、`website-ui-designer`），路由规则覆盖率从 62/73 提升到 73/73。
- 新增「宿主自动路由纠偏」：针对 14 个 description 超过 400 字的上游 Skill，给出 UI 改造/设计、调试、演示文稿三族的唯一加载判据；明确不改上游本体，以索引纠偏层覆盖宽召回。
- 标注 `obsidian-memory-sync` 默认写死 Windows 路径、`guizang-ppt-skill` 上游硬编码个人路径与 AGPL 风险；`ui-ux-retrofit` 默认不用、`systematic-debugging` 与 `oil-bug-fix` 默认取后者。

## 1.2.0 (2026-12-24)

- 新增自有服务器分发入口 `https://skills.mastergao.top/install.sh` 与完整 Skill 包 `mastergao-skills-usage-guide.tar.gz`、`SHA256SUMS`；一句 `curl -fsSL https://skills.mastergao.top/install.sh | bash` 幂等完成首次安装或后续更新，支持 `MG_SKILLS_ROOT` 指定其他 harness 根目录。
- `update_skill.py` 默认源改为自有分发服务器，GitHub 仓库保留为代码权威源与备用源；主机白名单同步扩展并新增 SHA256 传输校验。
- 安装脚本自动探测本机已装该 Skill 的根目录，不会在自定义根目录旁重复另装一份。

## 1.1.1 (2026-12-24)

- 修复真实 GitHub tarball 首层目录条目（`repo-sha/`）剥离后为空串被误判为路径穿越的问题；`--check` 与更新恢复正常。

## 1.1.0 (2026-12-24)

独立审查后全量整改，覆盖 17 类运行场景：

- **自更新定位**：`--target` 默认按脚本自身位置推导，自定义 Skills 根目录不再写错位置；提供新机器自包含 bootstrap 命令。
- **可靠性**：目录替换改为原子 `os.replace` + 失败自动恢复；隐藏备份保留最近 3 份并新增 `--rollback`；文件锁防止多 Agent 并发覆盖；语义化版本比较，默认拒绝降级（需 `--allow-downgrade`）。
- **副作用收敛**：镜像不再静默覆盖当前工作目录同名文件，改为显式 `--mirror` / `--sync-mirror`；`--json` 对所有动作生效。
- **安全加固**：拒绝 tarball 与本地源中的符号链接、强制 HTTPS 与 GitHub 主机白名单、单文件/总量/响应体/成员数上限；校验 `SKILL.md` 版本标记与 `VERSION` 一致。
- **清单与镜像**：`local_paths.py` 输出强制绝对路径、错误根目录退出码 2；补齐 `moyu-agent` 等 29 个非公开源 Skill 的来源说明与索引；`build_mirror.py` 修复重复编号、拼入 changelog、清理失效裸引用。

## 1.0.1 (2026-12-24)

- 修复镜像拼装时各分节自带目录重复出现的问题，合并阅读版只保留顶部统一目录。

## 1.0.0 (2026-12-24)

- 将原 `oil-skills-usage-guide.md`（跨设备/来源版）与 `oil-skills-usage-guide-local.md`（本机路径版）合并为唯一权威指南，去掉 OIL 前缀，命名为 `mastergao-skills-usage-guide`。
- 封装为可自更新 Skill：内置 `scripts/update_skill.py`（拉取权威源、校验、备份、覆盖、同步镜像）与 `scripts/local_paths.py`（运行时生成本机绝对路径清单）。
- 本机路径改为运行时解析，不再在文档中硬编码个人目录，支持跨用户/跨机器复用。
- 新增 `scripts/build_mirror.py`，将 Skill 与 references 自动拼成一份完整阅读版镜像。
- 公开权威源：`https://github.com/glax95/mastergao-skills-usage-guide`，所有 Agent 一句话即可与最新版对齐。
