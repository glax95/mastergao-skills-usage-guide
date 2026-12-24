# 更新日志

## 1.0.0 (2026-12-24)

- 将原 `oil-skills-usage-guide.md`（跨设备/来源版）与 `oil-skills-usage-guide-local.md`（本机路径版）合并为唯一权威指南，去掉 OIL 前缀，命名为 `mastergao-skills-usage-guide`。
- 封装为可自更新 Skill：内置 `scripts/update_skill.py`（拉取权威源、校验、备份、覆盖、同步镜像）与 `scripts/local_paths.py`（运行时生成本机绝对路径清单）。
- 本机路径改为运行时解析，不再在文档中硬编码个人目录，支持跨用户/跨机器复用。
- 新增 `scripts/build_mirror.py`，将 Skill 与三份 references 自动拼成一份完整阅读版镜像；更新脚本会自动刷新当前工作目录下同名镜像，保证零漂移。
- 公开权威源：`https://github.com/glax95/mastergao-skills-usage-guide`，所有 Agent 一句话即可与最新版对齐。

## 1.0.1 (2026-12-24)

- 修复镜像拼装时各分节自带目录重复出现的问题，合并阅读版只保留顶部统一目录。
