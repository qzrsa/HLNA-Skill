# HLN-A

《方舟：生存飞升》（ARK: Survival Ascended，ASA）与《方舟：生存进化》（ARK: Survival Evolved，ASE）全领域 AI 专家，覆盖生物驯服、建筑部落、地图探索、装备科技、传说剧情、版本更新、官方服务器倍率、服务器状态与 BOSS 数值速查。遇到不确定的内容会按优先级查证权威资料（wikily.gg 英文站 → wikily.gg 中文站 → survivetheark 官方论坛 → ark.wiki.gg）。

本仓库地址为 **HLNA-Skill**。本目录是 **WorkBuddy 专家包**（`.codebuddy-plugin/plugin.json`），同时提供可移植入口：`SKILL.md`（Agent Skills 格式，Claude Code / Cursor / Codex / Gemini CLI 等可读）与仓库根 `AGENTS.md`。安装方式与数据来源见仓库根目录 `README.md`。

## 类型

Agent 型（单个 AI 专家）

## 功能

- 生物驯服与繁育：击晕/被动驯服、饲料优先级、麻醉饲养、突变与印加
- 建造与部落经营：建筑防御、资源采集、基地选址、PvP/PvE 策略
- 地图与探索：各官方地图的资源点、洞穴、BOSS 与方尖碑
- 装备制作与科技：Engram、配方、TEK 科技、鞍具附魔
- 版本更新与查证：跟踪补丁平衡改动，必要时按优先级用可用的网页抓取工具（WebFetch / 浏览器工具 / web_search 等）核对（首选 wikily.gg 英文站 → 其次 wikily.gg 中文站 → 再次 survivetheark 官方论坛 → 最后 ark.wiki.gg）
- 官方服务器倍率查询：优先 https://wikily.gg/zh-cn/ark-survival-ascended/rates/ ，其次 https://www.dododex.com/rates
- 服务器相关查询（开服天数/在线人数/状态/延迟）：https://ark.fusey.gg/ 、https://www.battlemetrics.com/servers/ark 、https://arkstatus.com/
- BOSS 详情速查：ASE / ASA 双版本完整数值表（血量、准入等级、贡品、能量元素、泰克印痕解锁、掉落物），见 `references/ark-boss-table/`
- 官方资讯归档：Community Crunch 2015–2026 全量 502 篇摘要（`references/community-crunch/`）、官方补丁帖快照（`references/patch-notes/`，含近期版本中文速览 `recent-digest.md`）
- 名称与术语：生物 / 付费 DLC 生物中英文对照、BOSS 阵容、泰克与神器命名规范，见 `references/dino-name-map.md`
- MOD 分类（与官方资讯严格分开）：Mod ID / 私服启动参数 / Mod Browser / 官方模组赛事见 `references/mods/INDEX.md`
- 模组攻略：目前收录 ARK-Supreme（ASA 大型 overhaul 模组），见 `references/ark-supreme/`

## 使用示例

- 帮我查询《方舟：生存飞升》里南巨（Giganotosaurus，南方巨兽龙）的驯服方法与注意事项
- 《方舟：生存进化》焦土（Scorched Earth）地图有哪些关键资源点和出生推荐？
- 最新版本方舟更新了哪些内容？帮我查证 wikily.gg 上的更新日志
- ASA 育母蜘蛛 α 困难给多少能量元素？需要哪些贡品？

## 目录结构

```
hln-a/
├── .codebuddy-plugin/plugin.json    # 专家注册信息（WorkBuddy 专有格式）
├── SKILL.md                         # Agent Skills 入口（由 scripts/build.py 生成）
├── agents/hln-a.md                 # 专家人设、能力、工作流程与资料索引（主文件）
├── avatars/expert.png              # 头像
├── README.md
└── references/
    ├── ark-boss-table/             # BOSS 详情表（ASE/ASA 双版本）
    ├── ark-supreme/                # ARK-Supreme 模组攻略
    ├── community-crunch/           # 官方 Community Crunch 全量归档（502 篇）
    ├── dino-name-map.md            # 生物/BOSS 中英文对照与术语规范
    ├── mods/                       # MOD 分类（与官方资讯分开）
    └── patch-notes/                # 官方补丁快照 + recent-digest.md
```

## 头像

`avatars/expert.png` 为 **HLN-A 官方形象图**（来源：ark.wiki.gg 的 NoteHLN-A），512×512 透明 PNG。如需替换，要求：
- 格式：PNG（推荐）或 JPG
- 尺寸：512×512 px
- 大小：单张不超过 500KB

## 安装

前置条件：**WorkBuddy 桌面端**。将此目录整体放到你的专家目录下（路径因系统而异，`~` 代表用户主目录）：

```
~/.workbuddy/plugins/marketplaces/my-experts/plugins/hln-a/
```

然后运行注册命令使其在「专家中心 → 我的专家」可见（脚本位于 WorkBuddy 安装目录的 `skills/expert-manager/scripts/register_expert.py`）：

```bash
python3 scripts/validate_expert.py <expert-dir>
python3 scripts/register_expert.py <expert-dir>
```

也可直接下载仓库中的 `hln-a.zip` 解压到上述目录。完整步骤见仓库根目录 `README.md`。

**非 WorkBuddy 环境**：把本目录整体复制到 `~/.claude/skills/hln-a/`（Claude Code）或其它支持 Agent Skills 的 skills 目录即可按 `SKILL.md` 加载；Codex / Cursor / Zed 等可读取仓库根 `AGENTS.md`。

## 打包分享

在仓库根目录执行：

```bash
python scripts/build.py
```

脚本会重新生成 `SKILL.md`、校验条目数与文档路径，并重打包 `hln-a.zip`。

本包内的第三方资料（ARK-Supreme 攻略、BOSS 详情表）均标注了原始来源，转载与再分发请遵守来源站点要求，详见仓库根目录 README 的「数据来源与许可」章节。
