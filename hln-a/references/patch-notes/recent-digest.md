# 官方版本更新记录·近期速览（v97 – v104.5）

> 由 `agents/hln-a.md` 拆分外置（2026-12-22），按需读取。官方补丁原文以 `asa-server-patch-notes.md`（服务器帖，**发行版本以此为准**）与 `asa-pc-patch-notes.md`（PC 客户端帖）为准；本文件是中文要点速览，随每日同步更新。
> 最近复核：2026-12-23（服务器 **v104.5** / Steam 客户端 **v104.3**，均 2026-12-22 发布，两帖各新增 1 条）。

## 版本条目速览（近期）

> 数据优先级同查证链：survivetheark 官方 Community Crunch（补丁原文最权威）→ wikily.gg 英文站 → wikily.gg 中文站 → ark.wiki.gg（信息卡常滞后，最后参考）。以下均为**已上线**的官方改动；回答版本、驯服、平衡相关问题时以此为准，**切勿沿用旧版本机制**。服务器发行版本基线为 **v104.5（2026-12-22，Steam 客户端侧 v104.3）**；Dragontopia + Galaxy Wars 的上线大版本已在补丁帖中确认为 **v101.8**（此前 12-10 当日版本号未定，现已明确）。**2026-12-23 复核：两帖各新增 1 条（35 / 250），v104.5 条目首行明示 Winter Wonderland 已上线；12-22 的 Splinterstone Watchtower 调整在该条目中未见对应改动，仍属未落地，见 `../../agents/hln-a.md` 的「官方日程 / 时效提示」。**

### v104.5 / 2026-12-22（服务器 + 客户端大版本，Steam 客户端侧 v104.3）
来源：survivetheark 服务器补丁帖（抓取 2026-12-23）。条目首行明示 **Winter Wonderland is now live!**（冬季活动随本版上线）。以 Dragontopia 平衡微调与 Bug 修复为主，无新地图/新生物。

**主要改动（Changes）**
- **Xeranox 治疗技能（C 键）冷却上调至 45 秒**。
- 击败 **Drathorak** 现在为每位符合条件的玩家发放**可放置旗帜**，并在 BOSS 战利品箱中添加**奖杯**。
- **Bob’s Tall Tales Piano 新增 Dragontopia 曲目**。
- **元素岛（Elemental Island）默认停机间隔由 5 个游戏日缩短至 3 个游戏日**。
- **元素岛停机参数（新增，写入 `[ServerSettings]` / GameUserSettings.ini）**：
  - `ElementalIslandShutdownFrequencyMultiplier=1.66667`（默认 1，与官服一致）——控制停机发生频率，设为 **0** 则岛屿永久停机并安全。
  - `ElementalIslandShutdownDurationMultiplier=1`（默认 1）——控制单次停机时长，设为 **2** 则时长翻倍（半天 → 一天）；设为 **0** 则岛屿永久充能且危险。

**主要 Bug 修复**
- Dragontopia 骑飞行生物时可能被传送出洞穴；生物风增益（wind boosts）导致的服务器卡死。
- Dragontopia 虚空死亡时快捷栏物品丢失；**Vitryon 水晶采集里程碑**无法完成。
- 单个龙蛋周围刷新过多巨龙；Dragontopia 世界边界附近使用 Ping Tracker 环形菜单导致多人断连。
- **Steampunk Forge 重启后无法熔炼 Dragontopia Gold**；多人下飞艇（Airships）与运输艇（Dropships）碰撞问题。
- 官方 Dragontopia 服务器生物刷新率提升；**Gene Scanner** 在官方 Dragontopia 服务器功能异常。
- Dragontopia 部分模型破洞（mesh holes）；另有若干漏洞（exploits）修复。

### v103.5 / 2026-12-18（服务器 + 客户端大版本，客户端侧 v103.3）
来源：survivetheark 服务器补丁帖（抓取 2026-12-19）。以 Dragontopia 平衡微调与大批 Bug 修复为主，无新地图/新生物。

**主要改动（Changes → Dragontopia）**
- **元素龙（Elemental Dragons）驯服开始时直接回满血**；Pyraxus 驯服小游戏部分要求上调。
- Electric Ruin Islands 敌对生物刷新减少；Dragontopia 生物 AI 新增**边缘坠落检测（ledge detection）**。
- Dragontopia **补给箱（Supply Crates）刷新率与同时存在上限提高**。
- **Shipyard / Air Shipyard 拾取计时器延长至与 Large Platform 一致**。
- 在 Dragontopia 受孕的 **Reaper 孕期**即使开启 `FreezeReaperPregnancy` 也可在地图内推进。
- **Nanuqo 基础冻结时长**：对玩家与敌方驯服生物 **3 → 6 秒**，对野生生物 **6 → 10 秒**。
- **Draconic Chestpiece 滑翔耐久损耗降低 50%**；**Alchemy Cannon 制作成本下调**；**Qilin 克隆成本下调**。
- **Fortress Assault 与 Dragon Prison Outposts 各难度奖励箱（reward cache）品质提升**。
- **所有元素龙、Khoron、Xeranox 每级近战伤害 +20%**；**元素龙每级生命 +20%，Khoron +8%**。
- **解锁 Watchtower 的 Alchemy Crystal 成本 100 → 50**。
- **Zuffin 驯服颜色序列上限压到 4 步**；屏幕闪光与蛋巢标记现在显示颜色名称。

**主要 Bug 修复**
- 药水配方（Potion Recipes）不掉落；Backpack Incubator 配方需 **Pyraxus Scale**；Drathorak 冰球弱点新增血条标记。
- 带同伴下龙卡住；虚空上掉落物品缓存误显装备槽；Qilin 骑乘经验里程碑重复弹出；Umbra / Lumina 滑翔音效过响且不停止。
- 架树平台的巨型红杉可被采集；下船后回弹到飞艇舵轮；敌方飞艇附近部分火炮失效；**Qilin 驯服现在正确需要 Rockarrot**。
- Zuffin 护盾误给 debuff 免疫（含 Bola）；Electric Ruins 水生生物无法上浮；补给空投生成在地形内；低/中画质下幼年 Xeranox 近景模型精度；手柄飞艇锚定。
- 飞艇首航音乐在停船时中断；**Alpha Classic Dragon Offering 现在同时计入 Gamma 与 Beta 里程碑**。
- 元素岛环境杂物外观；Stone Army 战斗音乐、飞艇上 Outpost 音乐不播放；**Dragontopia 龙里程碑与技能树进度在其他地图不计数**。
- 含蓝图 Library 的结构开箱卡顿；转移服务器时手柄光标起始位（现从 Join 按钮开始）；团队标记冷却提示时机；Alt 相机调整 UI 被遮挡。
- 单机存档重载后发光结构消失、火把出渲染距离后火焰特效丢失；服务器重启后 Shipyard 多生成 Portable Ladder；Cryopod 收放成瘾 Ferox 重置 Element 喂食需求。
- Genesis Part 1 火山洞 PvP 可建造点；Aberration / Ragnarok / Scorched Earth / The Island 多处模型漏洞（mesh holes）；纸桦树干外观；Federation Power Suit 脚步音量不随距离衰减；Enigmasaur 不响应口哨。
- 肩挂 Pyromane 变大体型时游戏卡死；Lost Colony Heavy Footed 特效重复播放；**修复若干漏洞（various exploits）**。

### v102.5 / 2026-12-15（服务器 + 客户端大版本）
来源：survivetheark 服务器补丁帖（抓取 2026-12-16）。改动集中在 Dragontopia 的龙与飞行体验、刷新与 BOSS 收尾修复。

**龙与飞行（Dragons & Flight）**
- 所有龙的 **Dragon Sprint 默认解锁**；**Dive 改为消耗 1 技能点**。
- 简化元素龙献祭任务（下调部分要求、移除部分要求）。
- **Xeranox's Hunt / Khoron's Petrify and Kill / Vitryon 的水晶击杀**驯服阶段计时 **3 分钟 → 6 分钟**；其中 Xeranox's Hunt 与 Vitryon 水晶击杀的驯服进度按目标体型缩放。
- **Xeranox's Hunt 不再选取 Stone Army（石像军团）目标**。
- 投掷 Alchemy Shield 更容易命中野生 Khoron；**Khoron 的 Quartz / Toxic Heavy Bites 现在两段咬击都造成伤害**。
- **Qilin 驯服所需行走距离增加**；**Qilin 飞行解锁降至 5 技能点（原 10）**。
- 已驯服 **Drathorak 的传送准备时间 60 秒 → 20 秒**。

**世界与遭遇（World & Encounters）**
- Scarlet Frostlands、Ashbloom Peaks 野生生物刷新量提高；**虚空（void）刷怪量减半**。
- Zuffin 刷新扩展至 Dragontopia 各生物群系；**Watchtower（瞭望塔）不再刷野怪**。
- 在既有 Magmasaur 刷新区域附近新增 **Magmasaur 巢与蛋**；**Golden Isle 刷新与采金产量翻倍**；**龙巢刷新减少**。
- Elder Tree 群系新增 Rockarrot；水晶仙人掌采集产出树液；更新 Dragontopia 全境音乐。

**主要 Bug 修复**
- Dragontopia：飞行生物攻击/技能耗耐力过高、玩家炮塔锁定进入射程的飞艇过慢、在旋转船只上原地转圈、Fortress Assault 撤离警报过早、Drathorak 奖励箱悬空、未骑乘龙的弱点判定、Lumina Heavy Bite 冷却过长、虚空救援期间环境伤害、救援光环残留在飞行坐骑上、药水台酿造菜单手柄导航、Khoron 驯服占位穹顶特效、未受精 Zuffin 蛋图标缺失、Dragontopia 灯光误需 Lost Colony 所有权、**虚空系统相关服务器崩溃**。
- Galaxy Wars：Dropship 生物运输模式移除鞍具、Dropship 低温舱与舱内结构存取、身穿 Federation Power Suit 坐床姿势异常。
- 全地图：静滞中昏迷生物的眩晕/驯服进度不刷新、Astraeos BOSS 竞技场传送误触发反网格、Lost Colony 新单机存档野怪过量、Veilwyn 克隆向超重个体转移物品、多人装备音效缺失、Bloodstalker 碰撞检测优化、专用服务器上移动船只挂载结构的范围判定、若干漏洞。

### v101.19（服务器小版本）
来源：survivetheark 服务器补丁帖（抓取 2026-12-16）。
- **Alchemy Turret 拆除不再返还资源**；摧毁 Gold Catalyst Node 仅产出 **1 个** Gold Catalyst；研磨 Gold Catalyst 产出 **10 金（原 100）**。
- 优化 Qilin 驯服流程。
- **Drathorak 调整**：弱点伤害实际提高 **25%**（全部模式与难度）、**单机 50%**；Draconic Tek Sword 对 BOSS 石像小兵伤害下调（约需三击击杀）；BOSS 奖励生成概率 **Gamma 25% / Beta 50% / Alpha 75% / 单机 100%**；禁止竞技场网格外造成伤害；同步更新相关文本与 HUD 提示。
- 修复龙在**飞升（ascension）期间可被传送**的问题；修复保存时可能发生的崩溃。

### v101.16（服务器小版本）
来源：survivetheark 服务器补丁帖（抓取 2026-12-16）。
- 修复一处漏洞。
- **暂时禁止在 Dragontopia 官服放置 Marketplace**。
- 新增服务器命令行 **`-DisableHexagonStore`**（阻止六边形商店消耗/启用）；已在 Dragontopia 官服启用。

### v101.8 / Dragontopia + Galaxy Wars 上线大版本
来源：survivetheark 服务器补丁帖（抓取 2026-12-16；该条目标题未标注日期，上线公告见公告区 topic 774430「ARK: Dragontopia and ARK Galaxy Wars available now!」，仓库既有记录为太平洋时间 2026-12-10 上线）。
- **Dragontopia 新可驯服生物（9 只）**：Pyraxus（火山火翼）、Nanuqo（冰雨/冰刺冻结）、Khoron（石与毒双头）、Qilin（陆空高速、冲刺中格挡）、Silvanor（树皮荆棘守护者）、Vitryon（击碎水晶球夺取活水晶 + 追踪闪电）、Xeranox（元素圣所四翼狂战士）、Zuffin（背/手用刺龙，偷蛋、护盾、爆刺弹）、Drathorak（击败 Dragontopia 终极 BOSS 后解放的远古巨兽）。
- **新结构与载具**：Sky Platform / Sky Platform Generator（云上领空基地）、Air Shipyard、Flying Sloop / Flying Brigantine（可配置 Alchemy Cannon）、Potion Station（以水晶/龙鳞/金/催化剂酿造数十种药水）。
- **新武器与装备**：Draconic Armor、Alchemy Shield（格挡后投掷回旋）、Dragonfire Launcher（对空火箭）、Backpack Incubator（背负受精蛋、边做任务边孵化）。
- **新外观**：Draconic Tileset、Ranger Cosmetic Outfit。
- **Galaxy Wars Day One**（需购买 ARK: Galaxy Wars）：Federation Power Suit / Power Rifle 外观、Dropship 载具、Creature Recall Beacon 结构。
- 其它：**Umbra / Lumina / Gargantar 仅在 Dragontopia 刷新**；早期龙鞍与 Drake Claw 配方改为需要 Dragontopia 资源；Drake Claw 抓钩改进；结构放置新增 Quick Pickup 快捷键；Steam 可查看地图/DLC 版本匹配状态；新增 HDR 低/中/最高档；Xbox Series S 内存占用降低。
- Bug 修复：Craft All 在多人下的数量偏差、Rock Drake/Megalania 攀爬与 Magmasaur Searing Spit 的多人问题、Ferox 变身中受伤卡死与地面攻击速度、低温舱放出生物在低帧率下悬空、部分生物受击反应打断攻击、南巨游泳过低导致骑手溺水、南巨睡眠进食与镰刀龙跳跃动画恢复、Gargantar 驯服采木步骤、PS5 多人重命名与文件夹、Astraeos 多处穿插缝隙与 PS5/Xbox 木纹拉伸、Pyromane 小形态 HDR 与火焰特效、角色涂装预览笔刷位置、Cursed Tek Sword 图标、Lost Colony 图集指示牌贴图、跑跳橡皮筋、背包旋转与 Oasisaur 进视野的多人卡顿、模组下载缓存空间不足、若干客户端/服务器崩溃与漏洞。

### v98.9 / 2026-11-18（服务器 + Steam 客户端小版本；其前有 v98.6）
- 官方服务器网络与 Steam 客户端同步的**小版本**：修复若干客户端与服务器崩溃、Bowman's Rhythm 未在服务器生效、装饰皮肤误加护甲值等；并封堵一处漏洞。
- v98.6（11-18 前）为服务器小版本，主要修复多处漏洞。
- **查证提示**：v98.9 曾为服务器补丁帖标注版本（2026-12-16 已升至 v102.5，2026-12-19 已升至 v103.5）。判断版本一律以服务器补丁 topic 的标题与正文最新条目为准；顶部「Current ARK Official Server Network Servers Version」一行偶有编辑遗留（如 12-15 快照仅剩字母 `v`，12-19 已恢复正常），不可单独依赖。

### v98.2 / 2026-11-13（服务器补丁帖，无 Community Crunch 专文）
**唯一的平衡改动是南巨 TLC 的后续修复**，另有一批 bug 修复；**Apex Challenge 驯服机制本版未改动**（仍按 v97 流程）。

**南巨 Giganotosaurus — Wounded Fury 改进（6 条）**
- 移除南巨**低血量耐力回复惩罚**。
- Wounded Fury 额外提供**随强度缩放的生命回复、耐力回复与移动速度**加成；**奔跑和攻击期间耐力回复仍然生效**。
- 成功完成 **Regain Control** 窗口后，南巨**耐力完全恢复**。
- Wounded Fury **盟友增益半径 30 米 → 50 米**。
- 新增的回复与移速加成**仅作用于南巨本体**；盟友仍只获得原有的伤害与伤害抗性加成。

**主要 bug 修复**：Gargantar 吸气技能与多项技能/倍率；Enigmasaur 变形相关 8 项（拟态低温症 buff 不持续、打断跟随、强制变回丢适应 buff、变形复制问题、岩石巨人/死神埋地生成、毒液适应不施加麻醉等）；Xbox 黑色染色错误；跨地图巢蛋不生成；快捷栏技能不刷新；击树时树桩可见；**Bloodstalker 无法驯服**；盟友可在船坞造船；Hoverskiff 下线后重生在世界原点；远景恐龙与植被光晕；非官方服务器转档逻辑（官方服行为不变）。

### v97 / 2026-11-06（官方 Community Crunch 531）
三项核心改动：**Enigmasaur 上线**、**Giganotosaurus（南巨）TLC 重做**、**引擎升级至 Unreal Engine 5.8**。

**1. 南巨 Giganotosaurus TLC**（免费，Extra Life 2025 玩家票选，第 3 次社区投票 TLC）——**驯服方式根本性改变，旧攻略已作废**：

> ⚠️ **仅 ASA 生效**：ASE（生存进化）的南巨未获此 TLC，仍是传统击晕驯服（首选 Exceptional Kibble，主食 Raw Mutton）。回答前必须先确认版本。

**驯服新流程：巅峰挑战 Apex Challenge**
- ❌ 作废：标准麻醉击晕驯服（standard knockout）。
- ① 制作**巅峰贡品 Apex Offering**（官方中文报道亦译「巅峰献祭」），材料为 **Alpha 战利品（Alpha trophies）**。官方补丁未给数量；**wikily.gg 英文站记载为 3 个 Alpha 战利品**，社区实测用 3 个 Alpha 牙齿（Alpha Teeth），不限定具体战利品类型——以游戏内配方显示为准。
- ② 随身携带贡品**靠近野生南巨**即自动开启挑战。
- ③ 挑战中**南巨命中玩家**才增加**它自身**的昏迷度（Torpidity）：wikily.gg 英文站记载**每命中 +1,000**（南巨基础昏迷值 **10,000**，即每击约 +10%）；它同时在打你，需备高血量肉盾（社区实测高血剑龙）与高伤霰弹枪。
- ④ 昏迷度**初始上限锁 50%**（按 10,000 基础值算约 5 击触顶）。此时继续投麻醉无效，必须**激怒（Enrage）南巨并存活到狂暴结束**；wikily.gg 英文站记载**狂暴持续约 20 秒**，撑过即解除上限。
- ⑤ 昏迷度达 **100%** 后南巨昏迷，喂食完成驯服。**食物体系未变**：wikily.gg 英文站记载 **Exceptional Kibble（卓越饲料）最快，Raw Mutton（生羊肉）次之**（基础昏迷值 10,000、Affinity 5,000 起）。官方未给统一食物量；社区实测倒地后昏迷度掉得极快，需立刻投入大量麻醉药（约 100 支，非官方口径）并投喂。
- 陷阱/风筝思路不适用：进度依赖南巨**打到你**，把它卡在打不到人的位置，挑战不会推进。
- 社区实测补充（**非官方**，仅供排查）：150 级约需**两次狂暴**走完进程；挑战期间**不可让南巨脱离渲染距离**，否则狂暴进度中断；过程中南巨血量可能小幅回升。
- ⚠️ **ark.wiki.gg 该页信息卡明显滞后**（仍写 Taming Method: Knockout、Preferred Kibble: Exceptional Kibble、Raw Mutton），与 v97 补丁说明冲突。**驯服方式以补丁说明为准，食物以游戏内实际为准**，必要时主动向用户说明该冲突。
- 待核实：既有已驯服南巨是否受影响（补丁未说明；历史 TLC 惯例为保留既有驯服与属性）。

**驯服后能力**
- 新被动**负伤之怒 Wounded Fury**：血量低于 **75%** 起随失血增强，最高 **+50% 伤害、+30% 伤害抗性**；狂暴期间保持满值。附近**非南巨**盟友生物获得该加成的 **50%**（骑手可切换显示受增益目标）。
  - **v98.2（2026-11-13）后续调整**：移除低血量耐力回复惩罚；额外提供随强度缩放的**生命/耐力回复与移速**加成（奔跑与攻击时耐力回复仍生效）；成功完成 **Regain Control** 后耐力完全回复；盟友增益半径 **30m → 50m**；新增的回复/移速加成**仅限南巨本体**，盟友仍只拿原有伤害与减伤加成。
- 新技能**重击 / 尾击（Heavy Stomp / Tail Slam）**：方向性范围攻击，击退小型生物并短暂减速；向前或侧看 = 重击，向后看 = 尾击。
- 狂暴更新：新增骑手 Rage 条；霰弹等多段同步伤害不再瞬间触发狂暴；满 Rage 进入**重获控制 Regain Control** 窗口，命中攻击可降低/取消狂暴，失败则强制下骑并触发狂暴。模型/动画全面重做并新增一个颜色区域。

**2. Unreal Engine 5.8**：优化渲染降低 GPU 负载，全平台植被与远景改善；新增 **Nanite Voxels**（植被）、**Lumen Lite**（低端 PC 动态光照，目前仅部分 PC 图形设置启用，后续扩大支持）。PC 端新增游戏内 **Mod Browser**。

**3. Enigmasaur 上线**：Fantastic Tames Season 1 至此完结（Burrowbuck / Cerberax / Enigmasaur 三只齐，$9.99 季票包）。详见 `../dino-name-map.md` 的「官方付费 DLC 生物」。注意中文译名媒体报道不一致（「谜拟龙」与「幻隐龙」并用），回答时可两个都给。

**主要平衡调整（v97，与已收录生物相关）**：Umbra 等离子弹伤害 -30%、对玩家/驯服生物追踪 -50%，Umbra 与 Lumina 的 Projectile Burst -30%；Basilisk 吐息 -30%、Astrocetus 炸弹成长下调、Gloon 对玩家伤害 -50%、Karkinos 每级生命 -20%、Aureliax 基础及每级生命 -20%（官方服鞍甲上限 75）；Dreadnoughtus 炮弹 CD +50% 且受炮塔伤害 +50%。Gacha：单部落部署 >100 只触发喂食间隔惩罚（20–30 秒→60–90 秒），Game.ini 可配 `NumGachasPerTribeForPenalty=100`（=-1 关闭）、`GachasOverTribeLimitPenalty=3`。结构：官方服泰克克隆机限 1,000 米内 10 个 / 部落全服 50 个，平台鞍限 1 个泰克复制器，特斯拉线圈改用泰克结构伤害倍率。
