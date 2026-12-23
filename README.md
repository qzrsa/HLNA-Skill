# HLNA-Skill · 方舟生存专家（WorkBuddy 专家包）

> **English summary:** **HLN-A**, an expert knowledge package for ARK: Survival Ascended (ASA) and ARK: Survival Evolved (ASE). WorkBuddy entry: expert package (`.codebuddy-plugin/plugin.json`). Portable entries for other agents: `hln-a/SKILL.md` (Agent Skills format — Claude Code, Cursor, Codex, Gemini CLI, …) and the root `AGENTS.md` (Codex, Cursor, Zed, …). See [安装](#安装) and [在其他 Agent 中使用](#在其他-agent-中使用非-workbuddy).

**HLN-A** 是覆盖《方舟：生存飞升》与《方舟：生存进化》全领域的 AI 专家：生物驯服与繁育、建筑与部落经营、地图探索、装备科技、版本更新查证、官方服务器倍率、服务器状态查询，以及 ASE / ASA 双版本 BOSS 完整数值表。遇到不确定内容时按优先级查证权威资料（wikily.gg 英文站 → wikily.gg 中文站 → survivetheark 官方论坛 → ark.wiki.gg）。

---

## ⚠️ 先读：这是什么、不是什么

| | 说明 |
|---|---|
| **是** | 以 **WorkBuddy 专家包**（`expertType: agent`）为主的方舟专家知识包；同时提供 **Agent Skills**（`hln-a/SKILL.md`）与 **AGENTS.md** 两种可移植入口 |
| **WorkBuddy 专属** | `.codebuddy-plugin/plugin.json` 注册、头像、`displayName` / `profession` / `maxTurns` 字段与注册脚本，只在 WorkBuddy 桌面端生效 |
| **其他 Agent 可用** | `hln-a/SKILL.md` 可被 Claude Code、Cursor、Codex、Gemini CLI 等按 Agent Skills 读取；仓库根 `AGENTS.md` 供 Codex / Cursor / Zed 等读取（详见「在其他 Agent 中使用」） |
| **不是** | MCP server、ChatGPT GPTs |
| **能用的人** | 安装了 **WorkBuddy 桌面端**的用户走完整专家流程；其他 agent 用户见下方可移植入口 |
| **别人要做的** | WorkBuddy：下载 → 把 `hln-a/` 放进专家目录 → 运行注册脚本 → 在「专家中心 → 我的专家」开启对话。其他 agent：见「在其他 Agent 中使用」 |

也就是说：**传到 GitHub ≠ 开箱即用**。WorkBuddy 端仍需 3 步手动操作；其他 agent 需要按其约定把 `hln-a/` 放到 skills / 项目目录。仓库名沿用 `HLNA-Skill`，请不要因名称误判为纯 WorkBuddy 专用。

---

## 前置条件

- WorkBuddy 桌面端（Windows / macOS）
- Python 3（用于运行注册脚本；脚本随 WorkBuddy 安装，完整路径见下方「方式 C」）

---

## 安装

`~` 代表你的用户主目录（Windows 为 `C:\Users\<你的用户名>`）。

### 方式 A：从仓库克隆（推荐）

```bash
git clone https://github.com/qzrsa/HLNA-Skill.git
```

然后把专家包目录**整体复制**到 WorkBuddy 专家目录：

```bash
# Windows 示例（PowerShell）
Copy-Item -Recurse .\HLNA-Skill\hln-a "$env:USERPROFILE\.workbuddy\plugins\marketplaces\my-experts\plugins\hln-a"

# macOS / Linux 示例
cp -r ./HLNA-Skill/hln-a ~/.workbuddy/plugins/marketplaces/my-experts/plugins/hln-a
```

### 方式 B：直接下载 zip

下载仓库中的 **`hln-a.zip`**（分享包，与 `hln-a/` 内容一致），解压到同一专家目录。

### 方式 C：从专家包源码自行校验注册

脚本位于 WorkBuddy 内置的 `expert-manager` 技能目录中。**优先使用 `marketplaces` 下的稳定路径**，不要使用带版本哈希的旧 `cache` 路径（升级后经常失效）：

```bash
# macOS / Linux
EXPERT=~/.workbuddy/plugins/marketplaces/my-experts/plugins/hln-a
SCRIPTS=~/.workbuddy/plugins/marketplaces/workbuddy-builtin/skills/expert-manager/scripts
python3 "$SCRIPTS/validate_expert.py" "$EXPERT"
python3 "$SCRIPTS/register_expert.py" "$EXPERT"
```

```powershell
# Windows（PowerShell；Windows 通常用 python 而非 python3）
$EXPERT  = "$env:USERPROFILE\.workbuddy\plugins\marketplaces\my-experts\plugins\hln-a"
$SCRIPTS = "$env:USERPROFILE\.workbuddy\plugins\marketplaces\workbuddy-builtin\skills\expert-manager\scripts"
python "$SCRIPTS\validate_expert.py" "$EXPERT"
python "$SCRIPTS\register_expert.py" "$EXPERT"
```

> 若 `marketplaces/workbuddy-builtin` 下找不到脚本，可到 `~/.workbuddy/plugins/cache/workbuddy-builtin/skill-expert-manager/<最新版本目录>/scripts/` 中查找，选择版本号最新的那个目录。

`validate_expert.py` 会检查结构是否合规，`register_expert.py` 会把专家写入 `my-experts/.codebuddy-plugin/marketplace.json`。注册成功后重启或刷新 WorkBuddy，在「专家中心 → 我的专家」即可看到 **HLN-A（方舟生存专家）**。

> 目录必须是 `.../marketplaces/my-experts/plugins/hln-a/`，放到别处不会被检测到。若目录里已有同名专家，直接覆盖即可，然后**务必重新注册一次**。

---

## 在其他 Agent 中使用（非 WorkBuddy）

知识库本体是纯 Markdown + 相对路径引用，与运行时无关。同一个 `hln-a/` 目录可直接被以下两类通用机制加载：

### 1) Agent Skills（`hln-a/SKILL.md`）

`hln-a/SKILL.md` 由 `scripts/build.py` 从 `hln-a/agents/hln-a.md` 自动生成，frontmatter 仅含 `name: hln-a` 与 `description`，正文即完整指令，`references/...` 相对路径在 skill 目录内可直接解析。

- **Claude Code**：把 `hln-a/` 整个复制到 `~/.claude/skills/hln-a/`（项目级则放 `.claude/skills/hln-a/`），重启后即可按技能调用。
- **Cursor / Codex / Gemini CLI / VS Code Copilot / OpenCode** 等支持 Agent Skills（SKILL.md）的客户端：把 `hln-a/` 放到其约定的 skills 目录即可。

### 2) AGENTS.md（仓库根）

Codex、Cursor、Zed、Windsurf 等会自动读取仓库根 `AGENTS.md`。该文件指向 `hln-a/agents/hln-a.md` 与 `references/` 索引，并写明维护规则。

### 差异说明

- WorkBuddy 专属部分（`.codebuddy-plugin/plugin.json`、头像、`displayName` / `profession` / `maxTurns`、注册脚本）在其他 agent 中会被忽略或不适用，不影响使用。
- 指令中的联网工具写作「WebFetch / 浏览器工具 / web_search 等」，按宿主实际可用工具替换即可；离线资料（CC 归档、补丁快照、BOSS 表）不依赖联网。

---

## 目录结构

```
HLNA-Skill/
├── README.md                  ← 本文件
├── LICENSE                    ← 原创部分许可与第三方资料边界
├── AGENTS.md                  ← 通用 agent 入口（Codex / Cursor / Zed 等）
├── .gitignore
├── scripts/build.py           ← 生成 SKILL.md + 校验计数/路径 + 重打包 hln-a.zip
├── hln-a/                     ← 专家包本体（安装时用这个目录）
│   ├── .codebuddy-plugin/plugin.json
│   ├── SKILL.md               ← Agent Skills 入口（由 build.py 从 agents/hln-a.md 生成）
│   ├── agents/hln-a.md        ← 专家人设、能力、工作流程、时效与资料索引（主文件）
│   ├── avatars/expert.png     ← HLN-A 官方形象图
│   ├── README.md
│   └── references/
│       ├── ark-boss-table/    ← BOSS 详情表（ASE 63 行 + ASA 60 行 + 数据 + 口径）
│       ├── ark-supreme/       ← ARK-Supreme 模组攻略与生成代码
│       ├── community-crunch/  ← 官方社区简报全量归档（2015–2026，502 篇结构化摘要，按年份分卷 + 总索引）
│       ├── dino-name-map.md   ← 生物 / 付费 DLC 生物中英文对照 + BOSS 阵容 + 术语规范（从主文件拆分）
│       ├── mods/              ← MOD 分类（Mod ID / Mod Browser / 官方模组赛事；与官方资讯严格分开）
│       └── patch-notes/       ← 官方补丁日志快照（服务器帖 + PC 客户端帖）＋ recent-digest.md（近期版本中文速览）
└── hln-a.zip                  ← 与 hln-a/ 等价的分享包（由 scripts/build.py 打包）
```

---

## 专家能力概览

- **生物对照**：原版生物（按官方地图归类）+ 官方付费 DLC 生物（Fantastic Tames / ARK: Dragontopia）+ 模组生物（ARK-Supreme），三类分开，避免混淆。
- **版本更新**：内置至 **2026-12-23** 的更新记录（每日自动核对）——服务器版本基线 **v104.5（2026-12-22，服务器 + 客户端大版本，Steam 客户端侧 v104.3；PS / Xbox 客户端帖按 2026-12-19 复核为 v103.3）**；**ARK: Dragontopia 与 ARK: Galaxy Wars 的上线大版本为 v101.8**（太平洋时间 2026-12-10 上线，含 Pyraxus / Nanuqo / Khoron / Qilin / Silvanor / Vitryon / Xeranox / Zuffin / Drathorak 九只新龙、天空平台与飞艇、药水台、炼金盾与龙火发射器、Dropship 等），并收录 v101.19（Drathorak 弱点伤害 +25%、奖励概率 25/50/75/100%）、v101.16（`-DisableHexagonStore` 命令行、Dragontopia 官服禁放 Marketplace）、v102.5（龙冲刺默认解锁、虚空刷怪减半、金岛刷新与采金翻倍等）、v103.5（元素龙驯服起手回满血、Nanuqo 冻结时长上调、元素龙/Khoron/Xeranox 每级近战 +20%、瞭望塔解锁水晶 100→50 等）、v104.5（Winter Wonderland 上线、Xeranox 治疗冷却上调至 45 秒、Drathorak 击杀新增旗帜与奖杯、元素岛停机间隔 5→3 日并新增 `ElementalIslandShutdown*` 私服参数、多项 Dragontopia 修复）逐条原文；另含 v97 南巨「巅峰挑战 Apex Challenge」驯服重做（**仅 ASA 生效，ASE 仍为传统击晕驯服**）、Enigmasaur 上线、UE 5.8 升级、v98.2 的南巨 Wounded Fury 调整，以及 2026 Extra Life TLC 得主（雷龙 / 滑齿龙 / 沧龙 / 异特龙 / **泰坦龙**——第 5 只（最终）得主由 CC#536 于 2026-12-19 公布）等社区动态；并收录 2026-12-17 官方公告预告、CC#536 再次确认的 **12-22 Splinterstone Watchtower 调整**（PvE 新增禁建区、PvP 指定区域建筑 12 倍伤害，**v104.5 条目内无对应改动，是否落地仍待确认**）；同时收录 CC#536 公布的 **Winter Wonderland 冬季活动（2026-12-22 至 2027-01-11，已随 v104.5 上线，含 Jolly Stone Army Ship、7 款新 Chibi、Gingerbread 建筑组，MOD 启用方式见 `references/mods/`）**、**Genesis Part 2 社区生物投稿日程（12-28 开放，2027-01-29 公布得主）** 与 ARKpocalypse 下次清档（2027-01-08）；防止沿用旧版攻略，并对官方 Wiki 信息卡滞后于补丁的情况做出标注。
- **官方补丁入口**：内置 survivetheark 的 ASA 公告区、服务器补丁、PC / PS / Xbox 客户端补丁四个专用长期帖链接，判断发行版本号以服务器补丁帖为准（客户端帖常滞后）。
- **社区简报全量速查**：`references/community-crunch/` 收录 **2015–2026 全部 502 篇**官方 Community Crunch 的结构化摘要（要点 + 关键原句 + 原文链接，按年份分卷、带主题标签与总索引）。查「某期简报说了什么 / 某生物或 DLC 何时首次公布 / 历次活动与 TLC 沿革」时先本地检索，无需每次联网；具体数值仍按链接回原文核实。
- **官方补丁日志**：`references/patch-notes/` 收录服务器补丁帖（发行版本以此为准）与 PC 客户端补丁帖的正文快照，含历次版本条目原文；随每次专家包更新同步至最新。查版本号与补丁改动原文时先读此目录。
- **MOD 分类（与官方资讯分开）**：`references/mods/` 只收 MOD 相关事实（Mod ID 与私服启用参数、游戏内 Mod Browser、官方模组创作赛、模组专属操作说明）；官方补丁日志与 Community Crunch 归档只保留官方资讯本身，MOD 细节一律进 mods 目录、官方段落仅留交叉引用，两者不混放。大型 overhaul 模组 ARK-Supreme 另有 `references/ark-supreme/`。
- **BOSS 详情速查**：ASE 12 图 / 25 BOSS / 63 行，ASA 10 图 / 22 BOSS / 60 行，双版本独立、禁止跨版本套用；含血量、准入等级、神器/战利品贡品、贡品数量、γ/β/α 能量元素、泰克印痕解锁、掉落物。**2026-11-15 版已补齐全部组合 BOSS 的能量元素合计值**，并统一泰克物品命名与方舟术语（羽暴龙肺、袋狮钩爪、六角币等）。
- **名称与术语规范**：`references/dino-name-map.md` 收录原版 / 付费 DLC 生物中英文对照、BOSS 阵容与泰克 / 神器 / 贡品译名规范，供回答前对齐名称。
- **工程化校验**：`python scripts/build.py` 重新生成 `hln-a/SKILL.md`、校验 Community Crunch 与补丁条目数、文档内 `references/` 路径存在性，并重打包 `hln-a.zip`。
- **查证链**：wikily.gg 英文站（首选，词条最全、更新最快）→ wikily.gg 中文站（取中文译名，滞后时以英文站为准）→ survivetheark 官方论坛（含 ASA 公告 / 服务器补丁 / 客户端补丁专用入口）→ ark.wiki.gg（信息卡常滞后，放最后）；官方服倍率另查 wikily.gg/rates 与 dododex；服务器状态查 ark.fusey.gg / BattleMetrics / arkstatus。

试试这样问：

- 帮我查询《方舟：生存飞升》里南巨（Giganotosaurus）的驯服方法与注意事项
- ASA 育母蜘蛛 α 困难给多少能量元素？需要哪些贡品？
- 最新版本方舟更新了哪些内容？帮我查证 wikily.gg 上的更新日志

---

## 数据来源与许可（重要）

本仓库**混合了原创内容与第三方资料**，请区别对待：

| 内容 | 来源 | 说明 |
|---|---|---|
| 专家配置、`agents/hln-a.md`、README、`.gitignore` | 本仓库原创 | 原创部分按 `LICENSE`（MIT）授权 |
| BOSS 详情表（`references/ark-boss-table/`） | [Wikily ASA](https://wikily.gg/ark-survival-ascended)、[Wikily ASE](https://wikily.gg/ark-survival-evolved)、[ARK Official Community Wiki](https://ark.wiki.gg/)、[Teandy / 听宇网](http://www.teandy.com/boss.html) | 结构化整理与转录；数据文件内保留「数据来源由曲終人散的智能体HLN-A生成 仅供参考」及四个来源署名，**转载时请勿删除** |
| ARK-Supreme 资料（`references/ark-supreme/`） | 社区粉丝站 [rokiarknet](https://rokiarknet.github.io/ark-supreme.html)（非官方）；官方以 CurseForge + Discord 为准 | 攻略正文为中文翻译，含 544 条生物生成码、761 条物品生成码；第三方内容，权利归原作者 |
| 头像 `avatars/expert.png` | [ark.wiki.gg](https://ark.wiki.gg/) 的 HLN-A 官方形象图 | 游戏官方素材，仅作专家标识用 |

**转载边界**：`LICENSE` 仅覆盖本仓库原创部分，不覆盖上述第三方 Wiki 数据、粉丝站翻译、Teandy 数据与游戏官方素材。再分发时请保留各来源署名，并遵守来源站点的使用条款。若你是权利方且不希望相关内容出现在本仓库，请通过 GitHub Issue 联系，我会及时处理。

**准确性说明**：BOSS 表的血量、准入等级、能量元素、贡品数量已核对；神器贡品、战利品贡品、泰克印痕等长文本为转录，用于严肃攻略前建议对照 wikily.gg 或 ark.wiki.gg 复核。ARK-Supreme 数值基于 150 级、无增益、无服务器倍率，模组持续更新，最新机制以官方 Discord 为准。本资料**仅供参考，不构成官方攻略**。

---

## 免责声明

本仓库与 Studio Wildcard / ARK 官方、Wikily、ark.wiki.gg、Teandy、rokiarknet 均无隶属或授权关系。所有商标、游戏名称与素材归各自权利人所有。专家给出的数值与建议由 AI 生成，可能存在过时或误差，请以游戏内实际情况与官方资料为准。
