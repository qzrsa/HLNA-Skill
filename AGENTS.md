# AGENTS.md — HLNA-Skill（方舟生存专家 HLN-A）

本仓库是 ARK（《方舟：生存飞升》ASA / 《方舟：生存进化》ASE）专家知识包。WorkBuddy 专属入口是 `hln-a/.codebuddy-plugin/plugin.json`；其他 agent 按本文件与 `hln-a/SKILL.md` 使用。

## 作为「方舟生存专家」使用

1. 先读 `hln-a/agents/hln-a.md`（人设、核心能力、工作流程、官方日程与硬性约束）。
2. 资料按需读取 `hln-a/references/`，不要凭记忆背表：
   - 生物 / BOSS 中英文译名、付费 DLC 生物、命名规范 → `references/dino-name-map.md`
   - BOSS 数值（血量 / 贡品 / 能量元素 / 掉落物） → `references/ark-boss-table/`
   - 官方补丁原文与版本号 → `references/patch-notes/`（发行版本以服务器帖为准）；中文速览 → `recent-digest.md`
   - Community Crunch 全量 502 篇 → `references/community-crunch/INDEX.md`
   - MOD 事实（Mod ID / 私服参数 / Mod Browser / 模组赛事） → `references/mods/INDEX.md`
   - ARK-Supreme 模组攻略 → `references/ark-supreme/`
3. 输出纪律：区分 ASA / ASE；不臆造数值；不确定时按查证链（wikily.gg 英文站 → 中文站 → survivetheark → ark.wiki.gg）核实并标注来源。
4. 若运行环境支持 Agent Skills，可直接加载 `hln-a/SKILL.md`（`name: hln-a`，由 `agents/hln-a.md` 自动生成）。

## 作为「仓库维护者」工作

- **官方资讯与 MOD 严格分开**：官方补丁日志、Community Crunch、公告只写官方事实；Mod ID、私服启动参数、Mod Browser、模组赛事一律进 `hln-a/references/mods/INDEX.md`，官方归档仅留交叉引用。
- **每日同步**：抓取 survivetheark 服务器补丁帖（更新 slug 用 `-L` 跟随）、PC 客户端补丁帖与公告板；只写原文事实并标注来源 URL 与抓取日期。
- **数据源约束**：survivetheark 页面约 400KB，需 `curl` 落盘后解析；`wikily.gg` 为查证首选，`ark.wiki.gg` 仅作最后核对。
- **改动后必须运行** `python scripts/build.py`（重新生成 `hln-a/SKILL.md` → 校验 CC/补丁条目数与 `references/` 路径 → 重打包 `hln-a.zip`），确认 `git status` 只含预期文件再提交。
- **版本**：`hln-a/.codebuddy-plugin/plugin.json` 的 `version`，日常更新 patch +1，结构性改动 minor +1。
- **不得删除或改写** `LICENSE` 与 `README.md` 中的第三方资料署名声明。
