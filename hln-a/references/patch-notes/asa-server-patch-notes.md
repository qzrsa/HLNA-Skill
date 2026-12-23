# ASA 服务器补丁日志（Server Patch Notes）

- 官方原帖：https://survivetheark.com/index.php?/forums/topic/773786-asa-server-patch-notes-server-v1045-updated-12222026/
- 当前标注版本：**v104.5**（2026-12-22）
- 收录版本条目：35（v104.5 / v103.5 / v102.5 / v101.19 / v101.16 / v101.8 / v98.9 / v98.6 / 98.2 / v97…）
- 抓取日期：2026-12-23（UTC+8）；标题 `ASA Server Patch Notes: Server: v104.5 (Updated: 12/22/2026)`，正文最新条目 `v104.5 - Major version for Servers and Clients - 12/22/2026`，顶部「Current ARK Official Server Network Servers Version: v104.5」，三处一致；本次**新增 1 条**（34 → 35），无中间版本。slug 随版本变为 `...v1045-updated-12222026`，topic ID 773786 不变。
- 版本判定：标题、正文最新条目与顶部「Current ARK Official Server Network Servers Version」三处均为 v104.5。2026-12-15 快照中该行曾仅显示 `v`（官方编辑遗留），2026-12-19 复核时已恢复，此后每版一致。
- 说明：发行版本号以此帖顶部「Current ARK Official Server Network Servers Version」为准；长期帖，原帖内滚动更新，URL 里的版本号只是标题快照。
- 归档性质：官方补丁原文（更新日志），供 HLN-A 快速核对版本与改动；每次更新专家包时重新抓取以同步至最新。

---

Current ARK Official Server Network Servers Version: v104.5
You’ll also find these on our Official ARK Discord, along with smaller Live Ops updates that don’t warrant a forum post.
### v104.5 - Major version for Servers and Clients - 12/22/2026
Winter Wonderland is now live!
Full Winter Wonderland details here
Changes
- Increased the cooldown of Xeranox’s healing ability (C) to 45 seconds.
- Defeating Drathorak now awards a placeable flag to each eligible player and adds a trophy to the boss loot container.
- Added Dragontopia music to the Bob’s Tall Tales Piano.
- Reduced the default interval between Elemental Island shutdowns from 5 to 3 in-game days.
Elemental Island Shutdown Settings
Unofficial server owners and single-player hosts can adjust these settings under [ServerSettings] in GameUserSettings.ini. Both default to 1, which matches Official settings.
ElementalIslandShutdownFrequencyMultiplier=1.66667
ElementalIslandShutdownDurationMultiplier=1
ElementalIslandShutdownFrequencyMultiplier controls how often shutdowns occur. Set it to 0 to keep the island permanently shut down and safe.
ElementalIslandShutdownDurationMultiplier controls how long each shutdown lasts. A value of 2 doubles the duration. For example, a half-day shutdown becomes a full day. Set it to 0 to keep the island permanently charged and dangerous.
Bug Fixes
- Fixed an issue that could teleport players out of a cave while riding a flyer on Dragontopia.
- Fixed a server hang related to creature wind boosts.
- Fixed hotbar items being lost when dying in the void on Dragontopia.
- Fixed an issue that prevented Vitryon from completing its crystal harvesting milestone.
- Fixed too many dragons spawning around Dragon Nests with a single egg.
- Fixed a multiplayer disconnect when using the Ping Tracker’s radial menu near Dragontopia’s world border.
- Fixed the Steampunk Forge failing to smelt Dragontopia Gold after a restart.
- Fixed collision issues with Airships and Dropships in multiplayer.
- Improved creature spawn rates across Official Dragontopia servers.
- Fixed functionality issues with the Gene Scanner on Official Dragontopia servers.
- Fixed some mesh holes on Dragontopia.
- Fixed various exploits.

### v103.5 - Major version of Servers and Clients (v103.3) - 12/18/2026
Changes
Dragontopia
- Elemental Dragons now heal to full when taming begins.
- Increased some requirements during Pyraxus’s taming minigame.
- Reduced aggressive creature spawns across the Electric Ruin Islands.
- Added ledge detection for creature AI on Dragontopia.
- Increased the spawn rate and maximum number of active Supply Crates on Dragontopia.
- Extended the pickup timer for Shipyards and Air Shipyards to match Large Platforms.
- Reaper pregnancies conceived on Dragontopia can now progress there even when FreezeReaperPregnancy is enabled.
- Increased Nanuqo’s base Freeze duration from 3 to 6 seconds against players and enemy tames, and from 6 to 10 seconds against wild creatures.
- Reduced Draconic Chestpiece durability loss while gliding by 50%.
- Improved reward cache loot quality at every difficulty for Fortress Assault and Dragon Prison Outposts.
- Reduced Alchemy Cannon crafting costs.
- Reduced the cloning cost of Qilin.
- Increased Melee Damage gained per level-up by 20% for all elemental dragons, Khoron, and Xeranox.
- Increased Health gained per level-up by 20% for all elemental dragons and by 8% for Khoron.
- Reduced the Alchemy Crystal cost to unlock a Watchtower from 100 to 50.
- Capped Zuffin’s taming color sequence at four steps. On-screen flashes and egg nest markers now display color names.
Bug Fixes
- Fixed an issue that caused Potion Recipes not to drop.
- Fixed the Backpack Incubator recipe to require a Pyraxus Scale.
- Added a health marker for Drathorak’s Ice Ball weak point.
- Fixed players getting stuck when dismounting a dragon while they had a companion.
- Fixed creature item caches dropped over the void displaying equipment slots.
- Fixed the completed Qilin riding XP milestone notification reappearing on dismount.
- Fixed overly loud gliding sounds on Umbra and Lumina that could keep playing after gliding ended.
- Prevented harvesting the large redwoods that support tree platforms on Dragontopia.
- Fixed an issue that caused players to rubber-band back to the airship steering wheel after dismounting.
- Fixed some airship cannons becoming unusable near enemy airships.
- Qilin taming now correctly requires Rockarrots.
- Adjusted ambient audio in parts of Dragontopia.
- Fixed Zuffin shields incorrectly granting immunity to debuffs, including Bola effects.
- Fixed aquatic creatures being unable to swim to the surface of a lake in the Electric Ruins.
- Fixed a supply drop spawning inside the terrain.
- Fixed baby Xeranox model detail up close on Low and Medium graphics settings.
- Fixed airship anchoring with a gamepad.
- Fixed the airship maiden voyage music cutting out when the ship stopped.
- Crafting an Alpha Classic Dragon Offering now also grants credit for the Gamma and Beta milestones.
- Improved the appearance of environmental clutter on the Elemental Island.
- Fixed battle music failing to play when fighting Stone Army constructs.
- Fixed Outpost music failing to play while aboard an airship.
- Fixed Dragontopia dragon milestones and skill tree progress failing to track on other maps.
- Fixed a hitch when opening the inventory of a structure linked to a Library containing blueprints.
- Fixed the gamepad cursor’s starting position when selecting a server during a transfer. It now starts on the Join button.
- The team ping cooldown notification now appears only when attempting to ping while on cooldown.
- Fixed cases where other UI overlapped the camera adjustment UI while holding Alt.
- Fixed certain light-emitting structures disappearing after reloading a single-player save.
- Fixed torches and other fire-based lights losing their flame effects after going out of render range in single-player.
- Fixed shipyards spawning extra Portable Ladders after server restarts.
- Fixed an issue where Cryopodding and redeploying an addicted Ferox could reset its Element feeding requirement.
- Fixed a spot in the Genesis Part 1 volcano cave where players could build on PvP servers.
- Fixed multiple mesh holes across Aberration, Ragnarok, Scorched Earth and The Island.
- Improved the appearance of paper birch trunks.
- Fixed Federation Power Suit footsteps playing at full volume regardless of distance.
- Fixed Enigmasaur failing to respond to whistle commands.
- Fixed a game freeze when transforming a shoulder-mounted Pyromane into its large form.
- Fixed Lost Colony’s Heavy Footed visual effect replaying whenever it came back into view.
- Fixed various exploits.

### v102.5 - Major version for Servers and Clients - 12/15/2026
Changes
Dragons & Flight
- Dragon Sprint on all Dragons is now unlocked by default, and Dive now costs 1 skill point.
- Simplified Elemental Dragon offering missions by reducing some requirements and removing others.
- Increased the taming phase timers for Xeranox’s Hunt, Khoron’s Petrify and Kill, and Vitryon’s crystal kills from 3 to 6 minutes.
- Taming progress from qualifying kills during Xeranox’s Hunt and Vitryon’s crystal kill phase now scales with the target’s size.
- Xeranox’s Hunt no longer selects Stone Army targets.
- Made it easier to hit wild Khoron with a thrown Alchemy Shield during taming.
- Khoron’s Quartz and Toxic Heavy Bites now deal damage on both snaps.
- Increased the walking distance required during Qilin taming.
- Reduced the teleport preparation time for the tamed Drathorak from 60 to 20 seconds.
- Reduced Qilin’s flight unlock cost to 5 skill points, down from 10.
World & Encounters
- Increased wild creature spawns in the Scarlet Frostlands and Ashbloom Peaks.
- Halved creature spawn counts in the void.
- Expanded Zuffin spawns across Dragontopia’s biomes.
- Prevented wild creatures from spawning on Watchtowers.
- Added Magmasaur nests with eggs near existing Magmasaur spawn areas.
- Doubled Golden Isle spawns and Gold harvesting yields.
- Reduced Dragon Nest spawns.
- Added Rockarrots to the Elder Tree biome.
- Crystal cacti now yield sap when harvested.
- Updated music across Dragontopia.
Bug Fixes
Dragontopia
- Fixed an issue that caused flyers on Dragontopia to consume too much stamina for attacks and abilities.
- Fixed player turrets taking too long to target airships entering their range.
- Fixed creatures turning in place unexpectedly while on a rotating ship or airship.
- Fixed the Evacuation Alert appearing too early during Fortress Assault.
- Fixed the Drathorak reward crate floating above the ground.
- Improved weak point targeting for unridden dragons during the Drathorak fight.
- Fixed an issue that made Lumina’s Heavy Bite cooldown longer than intended.
- Prevented environmental hazard damage during void rescues.
- Fixed the void rescue halo lingering after mounting a flyer.
- Fixed controller navigation when opening the brewing menu from the Potion Station inventory.
- Replaced placeholder dome effects during Khoron taming.
- Fixed the missing icon for unfertilized Zuffin eggs.
- Fixed an issue where Dragontopia lights incorrectly required Lost Colony ownership.
- Fixed a server crash related to the void system.
Galaxy Wars
- Fixed an issue that caused the Dropship’s Creature Transport mode to remove creature’s saddles
- Fixed an issue accessing the Dropship’s Cryofridge and other onboard structure inventories.
- Fixed players appearing to sit when using a bed while wearing the Federation Power Suit.
General & Other Maps
- Fixed Torpor and taming progress readings sometimes failing to update for unconscious creatures in stasis.
- Fixed anti-mesh detection triggering incorrectly when teleporting into certain Astraeos boss arenas.
- Fixed new Lost Colony single-player saves sometimes spawning excessive numbers of wild creatures.
- Fixed Veilwyn clones transferring loot and harvested items to an overweight Veilwyn.
- Fixed missing sounds when equipping gear in multiplayer.
- Optimized Bloodstalker collision checks to reduce server processing costs.
- Fixed incorrect range checks for structures attached to moving ships on dedicated servers.
- Fixed several exploits.
### v101.19 - Minor version for Servers
- Demolishing Alchemy Turrets no longer returns resources.
- Destroying Gold Catalyst Nodes now yields only one Gold Catalyst.
- Grinding Gold Catalysts now yields 10 Gold instead of 100.
- Improved the Qilin’s taming process.
- Drathorak adjustments:
- Effectively increased damage done to Drathorak’s weak points by 25% on all modes and difficulties, 50% on Single Player.
- Reduced Draconic Tek Sword damage against the boss’s stone minions, now requiring approximately three hits to kill them.
- Increased the chance of spawning Drathorak reward:
- Gamma: 25%
- Beta: 50%
- Alpha: 75%
- Single Player: 100%
- Prevented damage from outside the arena grid during the boss fight.
- Updated text and HUD notifications related to damage from outside the arena.
- Fixed an issue that allowed dragons to transfer during ascension.
- Fixed a crash that could occur when saving.
### v101.16 - Minor version for Servers
- Fixed an exploit
- Temporarily disabled Marketplace from being placed on Dragontopia Official Servers
- Added server commandline “-DisableHexagonStore” which prevents hexes from being spent or hexagon store from being activated
- Set DisableHexagonStore live on Official Dragontopia Servers
### v101.8 - Major Version
ARK: Dragontopia is now live!
Awaken in a cloudbound paradise of fractured floating islands where myths take flight. Guided by echoes of a lost dragonrider order, step off the edge and bond with the true rulers of the sky in ARK: Dragontopia
- New Tameable Creatures
- Pyraxus — Soaring from volcanic calderas on wings of flame and obsidian, this relentless powerhouse spreads consuming fire across enemy ranks, erupting into volcanic fury to scour weakened foes from the skies.
- Nanuqo — Summon freezing rains and icy spikes to lock prey solid, then shatter frozen targets in a single crushing bite.
- Khoron — A two-headed marvel of stone and venom, built for solo mastery or tandem flight with a partner.
- Qilin — Gallop across land and cloud at breathtaking speed, deflecting blows mid-dash.
- Silvanor — A living guardian of bark, thorns, and ancient wildwoods.
- Vitryon — Shatter crackling orbs to snatch live crystals from midair, then unleash homing lightning salvos that leave enemies stunned.
- Xeranox — Warped by the untamed magic of the Elemental Sanctum, this four-winged berserker turns every wound into battle-fury.
- Zuffin — Worn on your back or wielded in hand, this spiky drake pilfers wild eggs unseen, shields you from harm, and launches like an explosive quill-bomb before zipping back.
- Drathorak — An ancient colossus freed by those brave champions who conquer Dragontopia's ultimate endboss!
- New Structures & Vehicles
- Sky Platform and Sky Platform Generator — Claim the open clouds by anchoring tileable Sky Platforms around a powered Generator to raise your own aerial strongholds.
- Air Shipyard, Flying Sloop and Flying Brigantine — Take the helm of rune-lifted Sloop and Brigantine warships to chart your own path through the skyworld.
- Includes player-configurable Alchemy Cannons.
- Potion Station — Brew dozens of alchemical concoctions from Crystals, Dragon Scales, Gold, and Catalysts - from flight, stealth, and gravity fields to crafting fortunes, transformations, and fuel.
- Unlock a wide range of potion recipes.
- New Weapons & Equipment
- Draconic Armor — Outfit your survivor in the Draconic
- Alchemy Shield — Parry blows to stagger attackers, then hurl your charged shield like a Captain's ricocheting boomerang through the enemy ranks.
- Dragonfire Launcher — Bring heavy anti-air firepower to the ground with direct, guided, or homing rockets built to knock rival flyers from the sky.
- Backpack Incubator — Strap fertilized eggs onto your back and complete field quests on the move to bond with your hatchlings and speed up dragon incubation.
- New Cosmetics
- Draconic Tileset Cosmetic — Style your fortress with the gold-trimmed Draconic Structure Tileset and matching skins for furnishings
- Includes a full building tileset, seating, storage, signs, a billboard, and lights and lamps.
- Ranger Cosmetic Outfit — Outfit the Draconic Ranger armor skins to look every inch the legendary dragonrider you are.
Galaxy Wars: Day One Content is now live!
Built to expand your survival game into the stars alongside Genesis Part 2, ARK Galaxy Wars brings heavy military hardware, tactical extraction tech, and large-scale galactic warfare to the world of ARK.
- Day One content is now available to players who buy ARK: Galaxy Wars.
- New Cosmetics
- Federation Power Suit — Suit up for deep-space combat in heavy space-marine power armor, giving your survivor the hulking battle-ready look of a true galactic veteran.
- Federation Power Rifle — Complete your loadout with a matching space-marine TEK Rifle skin, bringing burly sci-fi firepower to every firefight.
- New Vehicle
- Dropship — Take the helm of a heavy sci-fi VTOL ship built to carry your squad and tames straight into the heart of the fight.
- New Structure
- Creature Recall Beacon — Never leave a favorite tame stranded behind enemy lines again.
Changes
- Umbra, Lumina and Gargantar now spawn exclusively on Dragontopia.
- Updated the crafting recipes for early-access dragon saddles and the Drake Claw to require Dragontopia resources.
- Improved Drake Claw grappling mechanics.
- Added a Quick Pickup keybind in structure placement mode for eligible structures you’ve placed.
- Steam players can now check which map and DLC versions they have installed and see when a DLC version doesn’t match the base game.
- Added Low, Medium and Max HDR options.
- Reduced memory usage on Xbox Series S.
Bug Fixes
- Fixed an issue where Craft All could craft a different quantity than shown in multiplayer.
- Fixed multiplayer issues with Rock Drake and Megalania climbing and the Magmasaur’s Searing Spit.
- Fixed an issue where taking damage mid-transformation could leave a Ferox stuck, and corrected its ground attack speed.
- Fixed an issue where creatures released from Cryopods could appear to be falling when server frame rates were low.
- Fixed hit reactions interrupting attacks on some creatures.
- Fixed an issue where a swimming Giganotosaurus could sit too low in the water, causing it and its rider to drown.
- Restored the Giganotosaurus’s eating animation while asleep and the Therizinosaurus’s jump animation.
- Fixed the wood-harvesting step of Gargantar taming.
- Fixed structures sometimes failing to load while riding Umbra, Lumina or Gargantar in multiplayer.
- Using the Drake Claw now cancels gliding.
- Fixed Cryopod charge status failing to update when a Cryofridge was picked up or demolished.
- Fixed train track support issues.
- Restored the Wisp of Industry’s building range.
- Fixed creature and structure renaming and folder creation in PS5 multiplayer.
- Fixed several unintended gaps and hiding spots on Astraeos, along with stretched wooden planks on PS5 and Xbox.
- Fixed HDR brightness issues and incorrect flame effects on the Pyromane’s smaller form.
- Fixed the brush position in the female character painting preview, the Cursed Tek Sword icon and the Lost Colony tileset sign texture.
- Fixed rubber-banding that could occur while running or jumping.
- Reduced multiplayer hitching when rotating the character model in the inventory or when an Oasisaur comes into view.
- Fixed an issue where the dynamic mod download cache could fail to make room for new downloads when full.
- Fixed several client and server crashes.
- Fixed several exploits.
### v98.9 Minor version for Servers and Steam Clients
- Fixed a couple of client crashes.
- Fixed a couple of server crashes.
- Fixed Bowman's Rhythm not applying on servers.
- Fixed Armor being added from cosmetic skins.
- Fixed an Exploit.
### v98.6 - Minor version for servers
- Fixed multiple exploits
### 98.2 - Major version for Clients and Servers
Giga TLC - Wounded Fury Improvements
- Removed the Giganotosaurus’ low-health stamina regeneration penalty
- Wounded Fury now also grants the Giga scaling health regeneration, stamina regeneration, and movement speed
- Wounded Fury’s stamina regeneration remains active while running and attacking
- Successfully completing the Regain Control window now fully restores the Giga’s stamina
- Increased the Wounded Fury ally-buff radius from 30 metres to 50 metres
- The new regeneration and movement bonuses apply only to the Giga; allies continue receiving Wounded Fury’s existing damage and damage-resistance bonuses
Bug Fixes
- Gargantar
- Fixed inhale ability not working correctly.
- Fixed multiple skills and multipliers.
- Enigmasaur
- Fixed Enigmasaur Dreadmare mimic cryosickness buff not persisting on transform.
- Fixed Enigmasaur breaking dino following when transforming.
- Fixed Enigmasaur losing adaptation buffs on forced untransform.
- Fixed Enigmasaur replication issues when transforming.
- Reduced AI mimic interval when taming is active doesn’t seem to be in effect.
- Fixed transforming into Rock Golems and Reapers can spawn them buried.
- Climbers can teleport and attach to surfaces.
- Fixed Venomous adaptation is not applying torpor.
- Xbox: Fixed applying the wrong color for black.
- Fixed nest eggs not spawning across different maps.
- Fixed skills not updating when being moved or removed from your hotbar on server.
- Fixed Tree stumps being visible when hitting trees.
- Fixed being unable to tame Bloodstalker.
- Fixed allies being able to build ships in shipyards.
- Fixed logging out on a hoverskiff causing your character to respawn at the world origin when you log back in.
- Fixed a haloing artifact on dinos and foliage at a distance.
- Fix for unofficial server transfers. Characters will no longer be claimed or block upload if a character exists. It will still keep the character in the profile until it verifies the character downloaded correctly. Official server behavior has not changed.
### v97 - Major version for Servers and Clients - 11/06/2026
New Content and Features
Engine Upgrade 5.8 Release
- Upgraded to Unreal Engine 5.8, optimizing rendering to reduce GPU workload and improve performance. Foliage and distant vistas are also improved across all platforms. Lumen Lite is currently enabled with select PC graphics settings, with broader support planned soon.
Fantastic Tames Season 1: Enigmasaur is now live!
- The mysterious Enigmasaur closes out ARK Fantastic Tames: Season 1 with extraordinary shapeshifting abilities, allowing Survivors to mimic other creatures, combine their unique powers, and adapt to almost any challenge the ARKs throw their way!
- The Enigmasaur has been added to the following maps:
- The Center
- Scorched Earth
- Aberration
- Ragnarok
- Extinction
- Valguero
- Lost Colony
- Astraeos
Giga TLC is now live!
- The king of the ARKs roars back with a challenging new taming experience, devastating new attacks, and a fearsome rage that empowers nearby allies in the heat of battle!
- Visual & Animation Update
- Fully updated model and animations
- Added an additional color region
- New Passive - Wounded Fury
- Giganotosaurus becomes increasingly powerful below 75% health, reaching up to:
- 50% increased damage
- 30% increased damage resistance
- Wounded Fury’s visual and audio effects intensify as its strength increases
- Wounded Fury remains at maximum strength while Enraged
- Wounded Fury - Ally Buff
- Nearby allied non-Giganotosaurus creatures receive 50% of the Giga’s current Wounded Fury bonuses
- Added a toggleable rider display identifying allies currently receiving the buff
- New Ability - Heavy Stomp/Tail Slam
- Added a directional area attack that knocks back smaller creatures and briefly slows affected targets
- Looking forward or to the sides performs Heavy Stomp
- Looking backward performs Tail Slam
- Enrage Update
- Added a dedicated Rage bar for riders and visual indicators showing the Giga’s Rage buildup to other players
- Simultaneous damage instances, such as shotgun, can no longer immediately trigger Enrage
- Reaching maximum Rage now begins a short Regain Control window:
- Landing attacks reduces Rage and can cancel Enrage
- Failure to regain control causes the rider to be dismounted and Enrage to activate as normal
- New Taming Method - Apex Challenge
- Giganotosaurus is no longer tamed through a standard knockout encounter
- Carry an Apex Offering, crafted using Alpha trophies, near a wild Giganotosaurus to initiate an Apex Challenge
- During the challenge, attacks landed by the Giga increase its Torpidity
- Torpidity is initially capped at 50%; Enrage the Giga and survive until its Enrage ends to remove the cap
- Once Torpidity reaches 100%, the Giga becomes unconscious and can be fed
Changes & Balance
General
- Added the in-game Mod Browser to PC
Lost Colony
- Added Tek Spear blueprints to Thrall Outposts
- Added Gigadesmodus Saddle blueprints to Thrall Outposts
Creature Balance
Aureliax
- Reduced base health and health gained per level by 20%
- Reduced movement speed by 30% while carrying a player or creature
- Prevented Aureliax from picking up new player or creature targets while underwater
- Capped saddle armor at 75 on Official servers
Astrocetus
- Reduced Bomb damage scaling
Basilisk
- Reduced Spit damage scaling by 30%
Dreadnoughtus
- Increased Cannon Ball ability cooldown by 50%
- Increased damage received from Auto Turrets, Heavy Auto Turrets, Tek Turrets, and Tesla Coils by 50%
Gloon
- Reduced damage dealt to players by 50%
Karkinos
- Reduced health gained per level by 20%
Umbra & Lumina
- Reduced Umbra’s Plasma Projectile damage by 30%
- Reduced Umbra’s Plasma Projectile homing strength against players and tamed creatures by 50%
- Reduced Umbra and Lumina’s Projectile Burst damage by 30%
Gacha
- Tribes with more than 100 deployed Gachas now receive a Gacha feeding interval penalty:
- At or below the limit, Gachas eat every 20–30 seconds
- Above the limit, Gachas eat every 60–90 seconds
- The penalty is removed once the tribe returns to 100 or fewer deployed Gachas
- Added tooltip information displaying the tribe’s current deployed Gacha count, limit, and any active penalty
- Added the following Game.ini configs for Unofficial servers:
- NumGachasPerTribeForPenalty=100
- Set to -1 to disable the limit
- GachasOverTribeLimitPenalty=3
Structure Balance
Tesla Coil
- Tesla Coils now use the same incoming damage multipliers as Tek structures
Platform Saddles
- Platform-saddled creatures are now limited to one placed Tek Replicator
- Added the following Game.ini config for Unofficial servers:
- LimitReplicatorsPerSaddle=1
- 1 allows one Tek Replicator per platform saddle
- 0 prevents Tek Replicators from being placed
- -1 allows unlimited Tek Replicators
Tek Cloning Chambers
- Official servers now limit tribes to 10 Tek Cloning Chambers within a 1,000-meter radius
- Official servers now have a tribe-wide limit of 50 deployed Tek Cloning Chambers
- Added the following Game.ini configs for Unofficial servers:
- LimitCloningChambersRange=10000
- LimitCloningChambersInRangeNum=10
- Set to 0 to prevent placement or -1 for unlimited
- LimitCloningChambersInTribeNum=50
- Set to -1 for unlimited
Genesis Balance
Lunar Biome
- Fixed an issue that prevented creatures from being affected by knockback in the Genesis Part 1 Lunar biome
Ocean Biome
- Reduced Feral Ocean creature levels to the standard wild-creature level range
- Reduced the chance of dangerous Feral Ocean creatures spawning
Bug Fixes
- Fixed: Explorer notes for ??? are now correctly categorized on maps.
- Fixed an issue that could cause loss of mission progress on Genesis 1 when doing missions on Lost Colony while possessing a thrall
- Fixed cape bunching up after dismounting a fast, wall attaching dino
- Fixed: Rockdrake can now be painted with a brush in the live game.
- Fixed typos in the ratings section of the mod browser.
- Reduced the volume of Allosaurus’ vocalisations
- Fixed inherited traits no longer disappearing when Ferox transforms to a larger form and back
- Fixed flickering colors on BattleRig cars when teleporting away and back
- Players can now transfer DLC items between inventories without owning the DLC, but will receive a confirmation dialogue if trying to equip them
- Fixed the Pink Ranger bow displaying incorrect damage and durability values when applied to a compound bow
- Fixed Therizino chibi using old model and animations.
- Fixed market not allowing accessing the Hexagon Exchange Store on maps that are not Genesis
- Fixed the Fire Wyvern's breath attack to trigger from a distance, no longer requiring the player to be right next to the target
- Fixed unable to scroll through mods pages with gamepad
- Fixed texture issues appearing on characters, creatures, and structures on PS5 in Lost Colony map
- Fixed pixilated squares appearing and expanding in the sky in Lost Colony (PS5)
- Fixed cursed weapons ignoring 5% of armor without the Cursed Ruin skill
- Fixed occasional square artifacts appearing on the landscape in Lost Colony on PS5.
- Fixed client crash rendering player structures with mods on PS5
- Fixed unable to save VSync setting on console.
- Fixed flickering on snow in Lost Colony on Xbox
- Fixed white background flash in mod browser and uninstall all mods on Xbox/PS5.
- Fixed Cursed Ruin skill sometimes dealing more damage than intended
- Fixed an exploit that allowed players to use a ferox during Genesis gauntlet missions
- Fixed an exploit
- Fixed multiple crashes
### v96.6 - Major Version for Servers and Clients - 10/28/2026
🔸Fear Ascended is now live! Full info can be found here: https://survivetheark.com/index.php?/articles.html/community-crunch-529-ghouls-just-wanna-have-fun-r2565/
### v94.22 - Minor version for Steam Servers - 10/06/2026
- Fixed some bosses becoming unresponsive at low server FPS.
- Fixed an issue preventing the Genesis Part 1 land outpost from selling creatures.
- Fixed players getting stuck when using the Concavenator’s Unbury ability in Single Player.
- Fixed incorrect animations for Cerberax passengers.
- Fixed issues with Therizinosaurus color regions.
- Addressed various Cerberax taming issues:
- Fixed head mount options being inaccessible when a head clipped into terrain.
- Fixed players being unable to stand on a stunned Cerberax to reach its heads.
- Fixed inconsistent feeding progress for the venom head.
- Fixed the venom head’s bite not dealing damage after a missed feeding on PvE.
- Fixed an issue that could prevent players from mounting the fire head.
- Fixed an issue with wild Magmasaur targets during the hunting trial on Genesis Part 1.
- Fixed an issue preventing Cerberax between levels 50 and 100 from being knocked out.
- Fixed an issue with toggling between first-person and third-person views on controller.
- Fixed an intermittent performance issue when placing structures.
- Fixed multiple exploits.
### v94.7 - Major version for Servers - 09/30/2026
Fantastic Tames Season 1 Cerberax is now live!
- A fearsome three-headed hound built for battle whose fire, venom, and electrical attacks are deadliest in combination. Ride solo or bring tribemates along to unleash even more of its power, as each head works in tandem to overwhelm even the fiercest opponents on the ARKs.
- The Cerberax has been added to the following maps:
- The Center
- Scorched Earth
- Lost Colony
- Ragnarok
- Extinction
- Valguero
- Astraeos
- Genesis
ARK: Dragontopia Gargantar is now live!
- The battlefield is a banquet, and Gargantar has come hungry. This colossal dragon grows tougher as it inhales creatures and resources, with room in its enormous belly to shelter allies. What goes down can come back up, turning its stomach contents into a barrage of rather unpleasant acidic spit and vomit.
- The Gargantar has been added to the following maps:
- The Center
- Scorched Earth
- Lost Colony
- Ragnarok
- Extinction
- Valguero
- Astraeos
Therizino TLC is now live!
The iconic Tickle Chicken gets sharper with improved mobility, combat, harvesting, and a new visual overhaul that reflects its specialization to boot!
Visual & Movement Update
- Fully updated model, animations, and locomotion
- Expanded colorization to support all 6 color regions
- Added turn-in-place movement toggle
- Added a jump for easier traversal
Harvesting Specialization Visuals
- Power and Delicate Harvesting investment is now visually represented on each tamed Therizinosaurus
- Increasing Power Harvesting progressively changes the appearance of its claws, making them look more formidable
- Increasing Delicate Harvesting progressively increases claw length
- Added distinct Power , Balanced , and Delicate postures
- The displayed posture reflects the balance between both specializations
- The strength of the visual change reflects the total number of harvesting levels invested
- Added new options when assigning harvesting levels to reduce repeated inputs:
- +1 Level
- +5 Levels
- +All Remaining Levels
Hold-to-Attack
- Power and Delicate Harvest attacks can now be performed continuously by holding their respective inputs
- Hold Primary Attack to repeat Power Harvest
- Hold Secondary Attack to repeat Delicate Harvest
New Ability - Cross Swipe
- Added a powerful two-claw attack activated by holding the Bite input
- Features:
- Heavy Damage
- Larger attack radius
- Knocks back small and medium creatures
- Cross Swipe does not harvest resources
Wild Behaviour - Threat Display
- Wild Therizinosaurus will now warn players before attacking
- Players who back away and maintain a safe distance will be tolerated
- Moving too close or attacking the Therizinosaurus during the warning will cause it to enter combat immediately
Changes & Balance
- Cryolophosaurus spawns have been added to the snow regions of the following maps:
- The Island
- The Center
- Valguero
- Ragnarok
- Extinction
- Astraeos
- Adjusted ramming damage values on all ship types to be more appropriate for their speed and size.
- Reduced the homing strength of Umbra’s Plasma Projectile versus enemy players and tames.
- Allow Alliance creatures to count as packmates and gangmates for creatures that use the Pack or Gang systems.
- When filling the creature’s configured maximum Pack or Gang size, prioritise same-tribe creatures before allied creatures.
- Added an INI configuration that allows variants of the same creature to count towards each other’s Pack or Gang.
- For example, Raptors and Aberrant Raptors could count as packmates, while Megalodons and X-Megalodons could count as gangmates.
- Config is GameUserSettings.ini [ServerSettings] AllowVariantDinoPacks=false (default false)
Bug Fixes
- Fixed an issue that prevented players using a keyboard on Xbox from dropping or transferring items with T or O
- Fixed an issue that suppressed the virtual keyboard when using a keyboard and mouse on console
- Fixed passenger seats not working on some gestating creatures
- Fixed player stuttering when swinging or reeling in Cosmo’s web tether
- Fixed an issue on Genesis that could cause the camera to malfunction when using a Pyromane
- Fixed a visual issue that caused two spears to appear when throwing one
- Fixed an issue that prevented players from painting Rock Drakes with a paintbrush
- Fixed an issue that prevented players from toggling Rhyniognatha resin armor
- Fixed Maeguana’s inability to jump out of the new physical oceans
- Fixed cases where Wyvern breath damage varied with server or client frame rate
- Fixed the Cryohospital failing to recover various stats correctly
- Prevented Tidepup Cocoons from being placed in a Cryohospital
- Fixed the Ammo Box auto-refill function when set above 10%
- Fixed Shipyard Planning Mode issues that could cause incorrect placement
- Fixed the Genesis Pirate Market stocking standard creatures instead of X-variants
- Fixed the Genesis Pirate Market ignoring overrides that prevent specific items and creatures from appearing
- Fixed the Bounty Board not working on modded maps
- Fixed an issue that prevented players from entering Aquatic Compartments placed inside caves or underwater bubbles on Astraeos
- Fixed X-Rock Elementals granting the Alpha buff to nearby creatures
- Fixed an issue that could make the new physical ocean appear flat and low quality
- Adjusted lighting in the Lost Colony boss fight
- Fixed areas in some Astraeos boss arenas that incorrectly triggered anti-mesh detection
- Fixed multiple mesh and map holes on Genesis and Astraeos
- Fixed an issue causing Outposts on Lost Colony to spawn inside one another.
- Fixed an exploit involving Burrowbuck gateways
- Fixed multiple exploits
- Fixed multiple client crashes
- Fixed multiple server crashes
### 93.36 - Minor version for Servers - 09/24/2026
- Fixed a couple of exploits.
### 93.33 - Minor version for Servers and Steam Clients - 09/22/2026
- Fixed Pirate Ships spawning above the water.
- Fixed Shoulder Pets getting teleported to where they were last picked up when thrown off while on a Ship.
- Players who own Astraeos should now be able to learn and craft all cannonballs.
- Collision performance optimization for Ships.
- Fixed a client crash.
### v93.25- Minor version for Servers and Clients - 09/11/2026
- Bounty Board
- Bounty Boards should now work on modded maps.
- Fixed Alpha Raptors being assumed to only spawn on Astraeos and Lost Colony.
- Fixed an issue where Apprentice Bounties were not contributing to Apprentice Bounty milestones.
- Concavenator
- Fixed a case where Concavenators would not dismount Players during taming
- Tamed Concavenators can now be stunned with explosive damage if they're sand swimming.
- Stunned Concavenators will now have a 10-second cooldown before being able to bury again.
- Stunned Concavenators will now have a 20-second cooldown before being able to be stunned again.
- Fixed an issue where a Concavenator occasionally appeared unburied to a Player but failed to unbury in the game.
- Fixed Concavenator not being able to hit targets while buried and at low server FPS.
- Increased the radius of the dust cloud effect from 600 to 800.
- Fixed the Trick HUD appearing in Photo Mode in Singleplayer.
- Xbox
- Fixed a visual bug that caused rocks to constantly flicker on Xbox
- Misc
- Fixed being unable to place ceilings at the max buildable height on the Trireme.
- Added missing Red element conversion recipes to the Megalab.
- Fixed a server crash.
- Fixed a few exploits.
### 93.22 - Minor version for Servers - 09/08/2026
- Fixed inability to incubate in aquatic compartments.
- Ship decks no longer take increased melee damage.
- Ships no longer phase through each other or the world barrier.
- Fixed Hover skiff being able to be pushed by the Heavy Footed skill.
- Fixed the white background on consoles in Mod UI.
- Fixed a couple of crashes.
- Astraeos
- Fixed some ghost harvestable foliage respawning on re-render.
- Alpha Medusa no longer unlocks extra player levels.
### 93.19 - Minor version for Servers - 09/04/2026
- Fixed a crash
- Fix for character loss during ascension.
### 93.15 - Minor version for Servers - 09/02/2026
- Fixed an issue preventing players who own the required DLC from taming Cosmo or using its abilities.
- Fixed an issue that could make exiting a Shipyard more difficult on servers.
- Fixed a server crash.
- Fixed an exploit.
### v93.12 - Minor version for Servers - 09/01/2026
- Fixed an issue where NPC ships were appearing in the Genesis Part 1 Outpost Marketplace Shop.
- Fixed an Exploit.
- Fixed a few server crashes.
- Improved Server Performance with ship movement.
### v93.9 - Minor version for Clients - 08/29/2026
- Astraeos: Polished visual effects throughout the Kraken boss fight.
- Astraeos: Fixed Kraken tentacles floating above the water.
- Fixed an issue where inputs could still control the Bloodstalker while in Photo Mode.
- Corrected some underwater bubble visuals on Astraeos.
- PS5: Fixed the Mod Browser displaying a white background.
- Fixed some land Outposts continuing to prevent building after they were destroyed.
- Fixed several crashes.
### v93.7 - Minor version for Servers - 08/27/2026
- Fixed a server crash
### v93 - Major version for Servers and Clients - 08/27/2026
New Content and Features
Creatures
- Added the Boaratos to Astraeos
- A massive, fiercely aggressive, and scorching new boar found exclusively on Astraeos.
- Added the Concavenator to Scorched Earth, Ragnarok, Extinction and Astraeos
- Added the X-Concavenator to Genesis
- Added the Aberrant Concavenator to Aberration
- This ruthless pack hunter turns the desert into a lethal playground as they swim beneath the dunes ambushing prey with aerial attacks and blinding sand clouds!
Ships
- Added the Galleon for owners of Tides of Fortune
- Take the helm of the majestic Galleon, the ultimate naval titan designed for extensive fortress-style base building and a devastating battery of cannons built for catastrophic broadside barrages!
- Added the Trireme for owners of Astraeos
- The ocean is no longer a passive boundary. Dynamic, rolling wave mechanics and new weather events transform the seas into a restless, shifting frontier, giving the new ancient Trireme warship the perfect arena for rough-water navigation.
- The Shipyard and the various ship ammunition types can now also be crafted with Astraeos ownership
- The shipyard can now be converted into “Galleon Mode,” reconfiguring the Shipyard to support the larger vessel
- Added a rudder direction indicator on the Ship’s HUD
Genesis Changes
- Added three new Ocean Outposts:
- Brimstone Bay
- Chained Megachelon
- Market Port
- Added Land Outposts throughout the islands of the Genesis Ocean Biome
- Discover 20 different Pirate Camp layouts, defeat the pirates occupying them, and claim their loot
- You may instead encounter a friendly Market Camp, where neutral Pirate Merchants offer goods at a discounted price
Astraeos Official Release v0.1.4
New Additions
- Added Abyssanthos, an expansive new deep-sea region featuring underwater air pockets suitable for base building
- Added Helianthos, a medium-sized island featuring large mountain ridges, flower-filled plains, peaceful creatures, and scenic locations
- Added a new Boss Terminal on the western side of Astraeos
- Added the Boaratos, a new Astraeos-exclusive creature
- Added two new Ascension boss encounters:
- Abyssalus the Void Beneath
- Shallocis the Void Above
- Defeating both Krakens awards maximum player levels
- Added New Miniboss: Colossus
- Added New Miniboss: Kroaratos
- Added Grand Tortugar Saddle to Miniboss loot
- Added two new Apex Drops:
- Astral Souls
- Hex Coins
- Added the following new cosmetics available to unlock:
- Agamemnon Helmet
- Boaratos Spartan Saddle
- Divine Sword
- Divine Spear
- Divine Shield
- Trireme Chair
- Added the Trireme, a new ship type
- Added Tidepups and Palaeoctopus to Astraeos spawners
- Implemented new Ocean wave physics to Astraeos
Changes
- Improved waterfall VFX throughout Astraeos
- Boar Miniboss taxidermies now display correctly
Fixes
- Fixed multiple Waterfall VFX issues
- Fixed multiple mesh holes
- Fixed physics and post-processing issues in the Wyvern Cave
- Fixed grass clutter issues on Wyvern Island
- Fixed taxidermy display issues affecting the Hydra, Gorgon, Cyclops, Cave Minotaurus, Minotarchos, Kirayli, Erymanthian, and Kalydonios
General Bug Fixes
- Fixed an issue on Valguero where a white plane could be seen when exiting the Aberration Cave
- Fixed multiple mesh holes on Valguero
- Fixed floating foliage in the C2 region of Valguero
- Fixed a mesh hole at Helm’s Deep on Valguero
- Fixed an issue where items could disappear when using “Pick Up All Nearby” while the player’s inventory was close to its capacity
- Fixed an unintended build location at Pele on Valguero
- Fixed a mesh hole in the Spider Cave on Valguero
- Improved performance related to foliage interaction inside Lost Colony caves
- Fixed an unintended mesh location at Pele on Astraeos that allowed access to a large area beneath the map
- Fixed the Sloop door handle appearing on the incorrect side
- Fixed default textures appearing on the windows of the Farmhouse Land Outpost on Genesis
- Fixed an exploit that allowed players to construct floating structures inside the mesh using Saloon Tables or BattleRig Garages
- Fixed an issue where meteors from the Genesis Lunar Biome could damage players and creatures in other biomes
- Fixed default textures appearing on fortress windows across multiple Genesis Outposts
- Fixed a thatch structure in the Shattered Mines Outpost using default textures
- Fixed an issue where rebinding the “Use” input prevented players from dismounting ships
- Fixed X-Basilosaurus embryos producing the standard Basilosaurus variant when hatched using an Embryo Incubator
- Fixed an issue where players could not climb the Sloop’s port-side ladder while the ship was anchored
- Fixed a client crash that could occur when teleporting into an active Lost Colony Outpost in multiplayer
- Improved performance when a large number of Bounty Boards are placed
- Fixed an issue where the Companion buff could be lost after transferring using a bed, causing the associated Veilwyn or Armadoggo companion to be killed in multiplayer
- Restored missing ambient environmental audio across older Genesis biomes
- Fixed an exploit that allowed players to bypass the intended Shipyard placement limit using Ocean Platforms; Shipyards and Ocean Platforms now share the same area limit
- Fixed an issue where Pyromanes could jump through the barrier after a Genesis Gauntlet Mission had begun
- Fixed an issue that prevented creatures from swimming upward inside Aquatic Compartments
- Fixed an issue where boss minions could stop spawning during the final phase of the Genesis Final Test
- Fixed an issue where depositing blueprints into Dedicated Storage could convert them into the corresponding crafted structure or item
- Fixed the Hand Cannon being able to knock back creatures belonging to enemy tribes on PvE servers
- Fixed an issue where increasing an Astrocetus’ stats would not increase its Cosmic Power; Cosmic Power now scales with its Food stat
- Fixed an issue where players could retain the Shielded buff after lying on a Tek Bed within a Tek Forcefield and then lowering the forcefield
- Fixed an issue where players had unlimited Oxygen while being grabbed underwater by certain wild creatures
- Fixed an issue where a Deinonychus frozen by an allied Cryolophosaurus could become permanently unable to move
- Fixed Orbital Supply Drop rewards providing crafted MEKs instead of MEK blueprints
- Fixed an issue where Cryo Hospitals could instantly fully heal creatures and reduce their mating cooldowns
- Fixed an issue where certain Custom Cosmetics could incorrectly provide armor and be equipped to multiple accessory slots
- Fixed an issue where Bob’s Tall Tales Explorer Notes could incorrectly display a DLC ownership error for players who owned the required DLC
- Fixed an issue where mounted Palaeoctopus could rubber-band after climbing onto ships in multiplayer
- Fixed an issue where players could lose their inventory if their body was consumed by a creature during Genesis Gauntlet Missions
- Fixed an issue where Magmasaurs would not retain their intended movement-speed reduction while Smelting Mode was active
- Fixed an issue where HLN-A could initiate a scan when the player pressed the Map input
- Fixed irregular first-person movement directions when climbing with a Bloodstalker
- Fixed an issue where an incorrect map name in a server batch file could prevent creatures from spawning
- Fixed an issue where Bison walking and running sounds would only play through the right audio channel
- Fixed an issue where players could sometimes transmit voice globally without activating Push to Talk
- Fixed various exploits
- Fixed various client crashes
### v92.36 - Minor version for Servers - 08/10/2026
- Crafting items no longer count twice for Milestones.
- Companions now hide when their player drives a ship.
- Rafts now have an indicator in their floating HUD text to show if they are anchored.
- Bloodstalkers no longer enter swimming state while walking on ocean water.
- Fixed an issue with Astrocetus moving around when re-rendered.
- Fixed issues with raising water dinos in aquatic compartments.
- Added a drag weight limit for Astrocetus teleport.
- Astrocetus will now only teleport players and creatures on it.
- Astrocetus can now be cloned with the Tek Cloning Chamber.
- Mission 'To Boldly Go': Fixed one of the sparkles spawning in the mesh.
### v92.23 - Minor version for Servers and Clients - 07/24/2026
- Fixed an issue where Pteranodon attack sound effect would occasionally output to a single channel.
- Fixed an issue where the paint preview window would paint regions while zooming with a controller.
- Fixed an issue where Skin emote audio and HLNA voice lines would play simultaneously.
- Fixed Genesis Part 1 “Dodo Ball” mission timer ending 25 seconds too early.
- Fixed an issue with Megachelon being unable to breed in Genesis Part 1’s Ocean biome.
- Fixed an issue where you would lose Hexagons if your market items sold while you were offline.
- Fixed Bloodstalker desync on Client after relog.
- Motorboat is no longer craftable in player inventory.
- Fixed an issue where the ship steering wheel would fail to place properly if adjusted while the ship is in motion.
- Fixed an issue where bounty board contracts could be turned in without the contract in your inventory.
- Fixed an issue where foundations placed on the front of the skiff were unable to be picked up.
- Oasisaur dossier icon no longer shows Desert Titan.
- Gasbags Rider and Passenger seats are now in the correct positions.
- Non-Dedicated Server Fixes
- Non-Host players will now be unable to respawn if host is in a mission.
- Non-Host players are now able to use market UI.
- Fixed Players not being teleported into the Final Test Boss arena.
- Fixed Market items put up for sale not showing as listed after the player reconnects.
- Fixed an exploit.
### v92.21 - Minor version for Servers - 07/23/2026
Tides Of Fortune
- Fixed an issue where the camera height would offset while standing on launch planks.
- Fixed Ship loot crate debris VFX appearing in the sky on most maps.
- Ships
- Fixed being unable to pan left and right with cannons as a passenger in First Person View.
- Fixed being able to drive ships off waterfalls.
- Fixed an issue where modifying the deck to have a gap would revert to having collision on restart.
- Fixed an issue where you could not fire yourself out of a cannon if someone else was driving the ship.
Genesis Part 1
- Fixed dismounting raft/motorboat causing the player to bounce.
- Fixed Megachelons spawning in the mesh.
- Market-listed items now have a slower decay time.
General Fixes
- Fixed final creatures spawning in the mesh during the Mission “Rip it, Roll it, and Punch it!”
- Fixed an issue where Deinosuchus bleed would not apply during heavy server load.
- Fish basket now saves cosmetics on dinos.
- Fixed Bloodstalker reticule disappearing sometimes.
- Optimized performance for standing torches.
- Fixed an issue where dino collision could desync on server while mounted.
- Traits can now be added to cursed items.
- Fixed player appearing to be floating if you unequip a weapon while jumping.
- Fixed a server crash.
- Fixed an exploit.
### v91.8 - Major version of Servers and Clients - 07/09/2026
DLC: Dragontopia Day One Content Update
- New Tameable Dragon
- Lumina
- The shadow meets its light. Lumina awakens in Dragontopia.
- Umbra / Dragontopia Fixes
- Fixed several issues on Umbra’s Dragonhorn
- Fixed cases where Umbra’s AI struggled to hit its target
- Fixed an issue that caused Umbra to use abilities when using the Spyglass/Tek Binoculars while mounted
- Fixed several Gamepad issues with Umbra
- Fixed Umbra’s Gamepad Sprint control on the HUD
- Fixed Umbra appearing too low when displayed in a Display Case
- Fixed Deep Diver milestone not progressing with Umbra
- Fixed mindwipe not refunding Dragon Skill Points invested
- Fixed Tracked Dragontopia Milestones all disappearing after completing one of them
General Fixes
- Fixed inability to craft Cryopods/Cryofridges in Genesis Mission Terminals
- Fixed creatures getting stuck in Cryopods after starting the Gauntlet missions
- Fixed rain on the Genesis Ocean biome not refilling water stat or containers
- Fixed an issue that could sometimes cause foliage interaction not to work correctly on Genesis
- Fixed inaccuracies of player location on the Genesis Map
- Fixed an issue on Xbox where audio could be lost
- Fixed an entitlement issue with paid Cosmetics
- Fixed some missing Mission icons in the Mission UI
- Adjusted various Genesis Outpost mission text
- Fixed issues with HLNA’s Ocean Teleports: NE, N, E, W teleporting to the same island
- Fixed some localization issues with HLNA’s reactions
- Added some missing HLNA sound cues
- Adjusted some of Tides of Fortune’s Skill descriptions to be clearer
- Adjusted scatter limits on dreadlocks hairstyle to make dye colors truer on dark hair
- Increased Hand Cannon’s damage by 300%
- Fixed Hand Cannon having no water interaction when hitting a water surface
- Adjusted Grapeshot ammo crafting requirements to be more reasonable
- Fixed Corrosive Ship Cannonball not having an icon/name/description
- Improved Bounty Board’s map-specific creature whitelisting/blacklisting
- Fixed Treasure Map Bottles being lumped with generic loot crates when using the Treasure Hunter skill
- Prevented Bio-Grinder from working on mission creatures
- Prevented Wisp of Industry skill being activated while seated
- Fixed not being able to equip the Shovel when owning Tides of Fortune
- Added the Tek Bunker to the Tek Replicator’s inventory
- Megachelon Shell can now be grinded for Chitin
- Fixed Astrocetus not force-landing when flying above the Lost King’s city in Lost Colony
- Palaeoctopus
- Improved Palaeoctopus attacks on low-performing servers
- Increased melee swing radius on Palaeoctopus swipe attacks
- Fixed an issue where Palaeoctopus would have weird targeting after being unclaimed
- Bloodstalker
- Fixed Bloodstalker not being cloneable
- Fixed issue where Bloodstalker would correct its climbing location due to the climbing location being stuck inside terrain
- Adjusted Gamepad controls for Bloodstalker's Submerge ability from LB + L3 → LB + RT
- More comfortable control to press, and no longer toggles voice as it did in ASE.
- Tidepup
- Fixed Tidepup not retaining XP once evolving
- Fixed missing "Ready To Evolve" VFX on Tidepup if it was activated on your shoulder in first-person view
- Fixed shoulder-mounted dino HUD elements overlapping with shoulder-mounted Tidepup
- Genesis untameable ocean dino spawners will now not spawn close to shores or in playable underwater areas
- Untameable wild creatures are now named “Feral” instead of “Wild” on their floating name
- Fixed enemies sometimes spawning clipping the mesh during The Final Test Boss
- Hover Skiff
- Fixed Hover Skiff’s ramp having no damage overlay
- Fixed Hover Skiff damage overlay not displaying correctly
- Fixed being unable to build on Hover Skiff sometimes
- Fixed Hoverskiff not having a destructible mesh when destroyed
- Fixed Ammo Box looking filled visually in some languages
- Fixed Hammock Skin being automatically awarded on Tides of Fortune ownership
- Fixed an issue with orbit cam rotation when tapping on the Aquarium structure
- Revised settings for Aquarium SFX
- Skill Tree Menu hotbar highlight will now appear in the appropriate color for that Skill Tree when dragging an active skill
- Fixed issues where Lost Colony Activatable skills would cause ghost items to fill the player inventory
- NPC Pirate Ships and Outpost Towers now target Rafts and can be damaged by player-built Cannons using Regular Cannonballs
- Fixed custom-painted structure not displaying correctly with cosmetic mod attached
- Fixed Structure cosmetics displaying as black or flickering
- Fixed a crash related to mods on PlayStation
- Fixed an issue where vehicles could be healed by dino abilities
- Performed a one-time cleanup of Feroxes to address an exploit and remove any unintended advantage gained from it.
- Fixed several exploits
- Fixed several crashes
Ship Fixes
- Optimized & improved ship physics
- Improved ship buoyancy
- Reduced Sloop’s max speed and steering forced by approximately 10%
- Fixed Shipyard not correctly checking for obstruction when placing
- Fixed an issue that could cause a docked ship to be destroyed too easily from the Shipyard
- Fixed an issue with the Shipyard where ships could teleport to previous dock teleport location when launching
- Fixed custom keybindings preventing Ship functionality
- Fixed Steam gamepad controls not working with custom KBM keybindings
- Fixed Ship Skill: Smokescreen not working against Outpost NPC Pirate Ships
- Fixed NPC Pirate Ship’s inventory being accessible
- Fixed an issue that caused newly crafted ships to not auto-collect floating cargo
- Fixed ships crafted at Shipyard anchored visually and don't unanchor after moving on Singleplayer
- Fixed desync that could occur while piloting a ship
- Fixed a rare issue that caused structures to appear invisible on ships
- Fixed an issue that could prevent snapping structures on top of each other on a ship
- Fixed damage overlay not displaying on the ship’s decks correctly
- Fixed an issue that could cause the ship’s steering wheel to take damage
- Fixed inability to use Soap on ships
- Fixed a location near the ladder of ships that could cause you to control the cannons instead of using the ladder
- Fixed various Vacuum Compartment incorrect snapping logic
- Fixed water post-process not being removed when entering a Vacuum compartment placed in the Genesis Ocean biome
- Fixed a jitter that would happen when a player observed a character with armor on an anchored or docked ship
- Fixed Ships Ladder Cover not being destroyed when ships go out of replication range
- Fixed other tribes being able to steal Outpost mission loot with ships on PVE
- Players can now fire the cannons while in first-person view on the ship wheel, for a more immersive experience
- Repair resources required are now displayed on the Shipyard’s repair MUW option
- The cannon selection pulse has been disabled; the glow indicating selected cannons on ships is now static.
- Fixed combat music during ship combat not advancing sometimes
- Removed Vehicle HUD tooltip from ships
- NPC Pirate Ships and Outpost Towers now target Rafts and can be damaged by player-built Cannons using Regular Cannonballs
- Raised Brigantine structure limit to 200
- Raised Sloop structure limit to 75
### v89.24 - Major version for Servers and Clients - 07/03/2026
ARK GENESIS: PART 1 LAUNCH
Updated all legacy Genesis creatures, items, structures and environment.
New Creatures
- Palaeoctopus
- X-Acro
- X-Deinosuchus
- X-Archelon
- X-Xiphactinus
- X-Cryolophosaurus
New Breedable Creature
- Astrocetus
New Changes
- Massive overhaul of the Genesis Part 1 Ocean biome
- Added support for multi-layer maps across the various Map UIs
- Added new character hairstyles and facial hair options:
- Dreadlocks
- Viking
- Romantic
- Ponytail with Bangs
ARK TIDES OF FORTUNE LAUNCH
New Features
- Wind-driven sailing and naval combat
- Genesis: Part 1 Milestones and Ship Skill progression
New Tameable Creatures
- Tidepup
- A regenerative shoulder pet that heals allies, removes debuffs, and can protect itself from fatal blows.
- Parrot
- A treasure-hunting shoulder pet that can detect valuable loot and mimic nearby player speech.
New Structures
- Sloop
- A fast, highly maneuverable sailing vessel designed for exploration, scouting, and hit-and-run naval combat.
- Brigantine
- A versatile medium-sized sailing ship offering a balance of speed, durability and firepower.
- Shipyard
- Construct, repair, and dock sailing ships.
- Aquarium
- Display and customize your favorite fishbasket-stored aquatic creatures.
- Cargo Ledger
- Monitor and withdraw items and resources stored across nearby containers from a single interface.
- Bounty Board
- Accept procedurally generated tribe-wide contracts for Hexagon rewards.
- Market
- Buy and sell items and resources with other players through a server-wide marketplace.
- Aquatic Compartment
- Create enclosed water-filled spaces for keeping aquatic creatures, building underwater habitats, or constructing swimming pools.
New Weapons
- Hand Cannon
- A devastating short-range firearm capable of dealing massive damage and knocking back enemies.
- Ship Ammunition:
- Reinforced Ship Cannonball
- Incendiary Ship Cannonball
- Corrosive Ship Cannonball
- New Cosmetic Structure Tileset
- Spanish Colonial Structure Tileset
New Player Character Cosmetics
- Karl Urban’s Bob Character Appearance
- Scurvy Pirate Set
- Includes Hat, Shirt, Pants, Gloves and Boots
- Fancy Pirate Set
- Includes Hat, Shirt, Pants, Gloves and Boots
- Pirate Cutlass Sword Skin
- Milestone Progression Rewards:
- Captain’s Set
- Includes Hat, Shirt, Pants, Gloves and Boots
- Eye Patch
- Peg Leg
- Scurvy Mask
New Server Configs
Unofficial server owners can override these settings in the GameUserSettings.ini under [ServerSettings]
- Ships:
- MaxAnchoredVesselsInRange=50
- AnchoredVesselCheckRadius=30000
- Aquatic Compartment:
- NeedsPowerToActivateAquaticCompartments=True
DRAGONTOPIA DAY ONE CONTENT
New Tameable Dragon
- Umbra
- The legendary obsidian terror born to claim the night sky. Bound to your will through the mythic Dragon Horn, this shadow-forged executioner strikes with terrifying, unpredictable speed. Rain precision plasma from the cover of darkness, or slip through the void itself to ambush unsuspecting prey. As his fury builds in the heat of combat, Umbra awakens his ultimate form, a blinding surge of raw energy that shatters enemy defenses and renders him a near-untouchable terror of the skies.
New Tool
- Drake Claw
- Fires a claw that provides a speedy dash to targeted Tame or location.
New Feature
- Dragon Skill Tree
- Unlock a brand-new progression path that lets you forge a deeper bond with your dragons. Push the limits of their gravity-defying acrobatics, amplify their shadow-forged plasma attacks, or tailor their defensive auras, as you shape the ultimate apex predator around your exact playstyle.
New Player Character Cosmetics
- Draconic Armor
- Equip this cosmetic set and look every inch the legendary dragonrider.
Bug Fixes
- Fixed cases where Dino LODs were not correct on medium settings
- Fixed Maeguana when set to passive flee not jumping and gliding away to safety
- Fixed connected gamepad causing scrolling issues within the inventory when also using KB&M
- Fixed cases where an equipped Glider could cause the glider and hair to jitter
- Fixed a light flickering at Lost Colony’s bossfight terminal
- Fixed Araneo’s Web zipline sometimes appearing invisible on servers
- Fixed Jerboa’s desert cloth helmet misalignment when placed on Pet Stand
- Various optimisations
- Fixed several crashes
- Fixed several exploits
-
### v88.3 - Major version for Servers and Clients - 03/06/2026
New Feature
- Planning Mode
- Added Planning Mode, a new building feature that allows survivors to plan structures before committing resources.
- Enter Planning Mode while placing a structure by holding R (X or Square).
- Structures placed in Planning Mode are created as Hologram Structures and do not consume materials.
- Hologram Structures are visible only to tribe members, allowing tribe members to collaborate on build planning and construction.
- Enemy tribes cannot see Hologram Structures.
- Hologram Structures can be built over directly. New structures will snap to the holograms and automatically replace them when placed.
- Hologram Structures can be converted into Templates, allowing entire build layouts to be saved and repositioned using Lost Colony's Template Hammer.
- Structure skins are supported on Hologram Structures and will be preserved when saving Templates.
- Added Extended Range Mode, that can be toggled by holding the structure placement cancel key.
- Extended Range Mode allows survivors to place Hologram Structures from a greater distance for large-scale build planning.
- While Extended Range Mode is active, regular structure interactions are disabled.
- Added a Planning Mode View toggle to the Action Wheel (R, X or Square)
- Survivors can show or hide Hologram Structures at any time using the Planning Mode View toggle.
- Added a new PC keybind option for toggling Planning Mode View directly (unbound by default).
- Burrowbuck Balance QOL
- Allow wild Burrowbuck to share burrows to reduce the number of wild structures on servers.
- Prevent wilds spawning burrows too close to obstructions or over ledges.
- Fixed Burrowbucks defaulting to Burrow: Trap after taming instead of Burrow: Hidey Hole.
- Allow Burrowbuck to harvest carrots.
- Prevented extended HUD burrow icons being drawn when offscreen.
- Wild trap activation should aggro all nearby Burrowbuck, not just the Burrowbuck that placed the trap.
- Should only stay forced aggro’d on targets while trapped (Would continue to target for default trap duration even if buff ended early from struggle mechanics).
- Camouflage drops aggro of wild non-boss creatures.
- Add a configurable ini for unofficial to change or turn off entirely their tamed burrow decay timers.
- GameUserSettings: DisableBurrowDecayTimers=True
Balance Fixes
- Aureliax
- Reduced the pickup radius of both Claw Grab attacks from 13m to 8m
- Increased the cooldown of both Claw Grab attacks from <1 second to 2.5 seconds
- Reduced base health by approximately 20%, from 1550 to 1250
Bug Fixes
- Fixed Tek Spear attack issues when multiple clients nearby have Tek Spears equipped
- Fixed Tek Spear teleport inconsistencies on poorly performing servers
- Fixed client desyncs when attacking targets on poorly performing servers
- Fixed some Zombie movement rubber banding issues.
-
- Fixed Thralls getting stuck in the Lost Colony boss fight.
- Fixed an issue accessing cryofridges in corners when placed close together.
- Fixed perishable items save timers continuously getting reset after transfer.
- Fixed dropped items floating away from you when teleporting into an area (MP).
- Fixed alignment of Alpha Wyvern Trophy’s left eye.
- Fixed Burrowbuck camo ability causing chibis to scale incorrectly.
- Fixed issues with cryopoding Araneo removing the web line limit.
- Fixed a couple exploits.
- Fixed a couple of crashes.
### v87.11 - Major version for Servers and Clients (v87.4) - 05/19/2026
Fantastic Tames Season 1: Burrowbuck is now live!
- Meet the Burrowbuck, a swift and evasive utility creature perfect for mastering map control, misdirection, and brilliant ambushes! Carve out hidden, bunker-like underground dens and open temporary gateway tunnels for rapid long-distance travel, giving prepared Survivors new ways to reposition, retreat, or spring a trap. When danger closes in, the Burrowbuck can kick up disorienting dust clouds and leave behind concealed hazards for enemies reckless enough to follow.
- The Burrowbuck has been added to:
- The Center
- Scorched Earth
- Aberration
- Ragnarok
- Extinction
- Valguero
- Astraeos
Araneo TLC is now live!
The Araneo TLC is now live in ARK: Survival Ascended, transforming this once-overlooked crawler into a far more capable ambush predator. These overgrown spiders no longer cling to the ground alone, using web-lines to traverse elevated terrain, reposition through the environment, and descend on unsuspecting prey from above with unnerving precision.
Visual & Movement Update
- Fully updated model, animations, and locomotion
- Added full wall & ceiling climbing
- Added strafe movement while grounded
- Can now descend vertically from ceilings using web lines
- Wild Araneo can now spawn attached to walls and ceilings
Stat Changes
- Base Health increased from 150 → 200
- Base Stamina increased from 100 → 150
- Base Weight increased from 100 → 150
- Base Food increased from 900 → 1200
- Increased base Melee Damage by 50%
New Passive - Ambusher
- After attaching to or detaching from a surface, the Araneo’s next ability becomes empowered:
- +50% damage on next Melee or Web Shot
- Instantly applies maximum Webbed stacks
New Mechanic - Webbed
- Araneo’s attacks now apply Webbed , a stacking debuff that cripples prey over time.
- Slows movement
- Reduces attack speed
- Increases incoming damage
- At maximum stacks, targets cannot sprint or jump
- Targets overwhelmed by Webbed will spread the effect to nearby enemies upon death
Web Shot Rework
- Araneo’s ranged attack has been completely redesigned.
- Increased range and accuracy
- Toggles between:
- Web Shot - Damage-focused
- Poison Web Shot - Torpor-focused
- Applies Webbed stacks on hit
New Ability - Web Tether
- Araneo can now deploy versatile web lines for traversal and combat control.
- Web Zip Lines
- Create traversable web lines between surfaces
- Function similarly to player ziplines
- Araneo can naturally traverse web lines
- Temporary web structures decay over time
- Creature Grappling
- Grapple creatures and players with web tethers
- Pull small targets toward the Araneo
- Pull the Araneo toward larger targets
- Can tether prey to anchored web points for repositioning
- Pull strength scales with the Araneo’s Weight stat
New Ability - Web Descent
- While attached to ceilings, Araneo can:
- Descend on a suspended web line
- Fire Web Shots while hanging
- Attack while suspended
- Instantly detach to drop onto prey below
New Passive - Silk Harvesting
- Araneo now generates Silk from creatures slain while Webbed
- Higher Webbed stacks increase Silk yield
Additional Changes
- Added Turret Mode support
- Taming reworked to standard knock-out
- Wild AI updated
Bug Fixes
- Fixed Tek Spear teleport inconsistencies that could occur on poor performing servers
- Fixed an issue that caused the Tek Spear's Dash to be inconsistent on poor performing servers
- Fixed a desync issue that could occur when watching another player dash with the Tek Spear
- Fixed missing arms on the Forest Titan taxidermy
- Fixed invisible Ice Titan taxidermy
- Fixed Pheromone dart consuming itself when crafting
- Fixed Fire and Ice Wyverns from being considered in the same group when copying settings
- Fixed Thralls not visually seated correctly when riding creatures
- Fixed Kairuku overspawning on The Center
- Fixed a mesh hole on Lost Colony
- Fixed multiple GPU crashes that could occur on PC
- Fixed a crash that could occur during Scorched Earth ascension
Astraeos Official Release v0.1.3
- Fixes
- Fixed Landscape collision issues
- Fixed Floating statue issues
- Fixed Meshholes
- Fixed Dinospawn issues
### v86 - Major version for Servers and Clients - 05/01/2026
Gameplay Changes, Balance & QoL
- On Lost Colony: Ruins of the Ascendant Cavern, Cavern of the Whispering Needle and Cavern of the Sapphire Cascades have had their entrances reduced in size
- Note: These entrances were very open and easily accessible, particularly for larger creatures, so this change is intended to improve PvP viability and make them more defensible
- Equipment Traits can now be upgraded in the Megalab:
- 10 lower-tier Equipment Traits can be combined to create 1 of the next tier
- Note: We’ve seen that lower-tier traits were not particularly valuable on their own, so this change allows them to build toward something more meaningful
- Added Repeatable Global Milestones after completing all standard Global Milestones:
- These provide an ongoing source of XP for players who have completed all Milestone progression
- A rotating selection of higher-tier Milestone tasks can now be completed repeatedly
- XP rewards scale with player level to remain relevant at higher levels
- Completing a Repeatable Milestone while mounted will also grant a portion of the XP to the ridden creature
- Gigadesmodus can now walk backwards
- Note: As it functions as a semi-ground mount during ability use, it felt unnecessarily clumsy to control without this, so this should make handling feel much smoother
- Malwyn now has access to a traversal teleport ability
- Note: Malwyn was feeling noticeably immobile compared to other creatures in its size bracket, so this should help it better keep up
- Solwyn’s Ice Bridges can now be placed near enemy structures
- On PvE, Ice Bridges can be destroyed via the MUW to help prevent griefing
- Note: Placement was feeling overly restrictive, especially on PvE servers with dense structure coverage, so this should open up more practical usage
- Ossidon Taming: Reduced number of creatures required to roll up during taming by approximately ~30% (greater reduction at lower levels)
- Note: Taming required too much setup and area clearing beforehand, so this should make the process more approachable without removing the challenge entirely
- Player characters can now perform a larger jump while stuck or sliding on an incline, to help get unstuck in certain situations
- Note: Getting stuck in terrain has been a long-standing frustration, so this should help resolve some of the more common cases where players get trapped
- Gloon’s chargelight can now be toggled remotely using the player “Clap” emote, similar to other charge pets
- Added Boss Teleporter crafting functionality to Lost Colony loot crates as an alternative way to start the boss fight
- Added the option to disable custom proportions when wearing cosmetics
- Tribe Tower Element bonus now correctly applies during the Lost Colony boss fight
- Prevented Template Building on Platform saddles with the Clipboard & Hammer on Official PvP Servers
- Unofficial server owners can toggle this in GameUserSettings.ini with PreventTemplateOnSaddle=True
General Bug Fixes
- Fixed cases where Milestones could become stuck in a completed state
- Fixed cases where Milestone cosmetics would not remain unlocked
- Fixed an issue causing server transfers to fail after auto-dropping incompatible items
- Fixed an issue causing player profile data to bloat during server transfers
- Reduced the client stall when loading into a Lost Colony Outpost for the first time
- Fixed server stall when starting Lost Colony Outpost missions
- Fixed a large performance hit when destroying heavily snapped structure networks
- Fixed enemies becoming stuck inside structures during the Lost Colony boss fight
- Fixed erroneous anti-mesh triggers in parts of the Lost Colony boss fight arena
- Fixed a specific stuck spot in the Lost Colony boss fight arena
- Fixed being able to possess sleeping Thralls during the Lost Queen boss fight
- Fixed instances where Lost Colony Outpost enemies would get stuck or fall into the mesh during missions
- Fixed instances where Lost Colony Outpost enemies would fail to return to the mission area
- Fixed being unable to quick-mount a dino after placing structures in an Outpost Defense mission
- Fixed Lost Colony mission timers displaying incorrectly in SinglePlayer
- Fixed tamed Thralls reverting to “Follow” behavior on server restart
- Fixed Possessed Thralls using AI weapons when whistled to attack
- Fixed Veilwyns having difficulty pathing in water
- Fixed inability to use weapons correctly while grabbed by Aureliax
- Fixed an overspawn of Armadoggo on Extinction
- Fixed an issue where creatures would not die from blood loss if a Medical Stand was on their platform
- Fixed Scout not correctly consuming Red Element Dust when deployed
- Fixed losing the Scout when punching while using binoculars
- Fixed passengers occasionally falling into the mesh when dismounting a Grand Tortugar
- Fixed players getting stuck on top of Cryofridges when placed as flooring
- Fixed structures losing collision when applying steampunk cosmetics
- Fixed Titanosaur platform saddle displaying duplicate meshes
- Fixed Rhyniognatha force-landing after picking up structures inside a Vacuum Compartment
- Fixed Tek Replicator not being craftable within a Tek Replicator
- Fixed gamepad inability to toggle FPV/TPV on Gigadesmodus
- Fixed inability to toggle tooltips in the Garage UI
- Fixed gamepad input not correctly switching UI mode in the main menu
- Fixed Lost Colony Ceiling & Ground Lights casting light in the wrong direction
- Fixed Lost Colony Ceiling Lights floating after their supporting structure is removed
- Fixed respawn SFX not aligning correctly with respawn animation
- Fixed some sound effects failing to play after painting your character
- Updated Glider description to match its functionality as an accessory
- Fixed Pheromone Dart crafting only producing a single item when crafting multiple
- Adjusted HDR dropdown behavior in the UI on Steam
- Fixed ClubARK sometimes appearing as a Premium Mod
- Improved underwater detritus visuals across multiple maps
- Fixed Aberration ascension cutscene being overexposed
- Semi-translucent UI elements are now hidden when using AMD Frame Interpolation to prevent artifacts
- Fixed multiple mesh holes on Lost Colony
- Fixed trees visually respawning when leaving render range on Lost Colony (client-side)
- Added missing Lost Colony voice line when spotted by a Watcher
- Xbox:
- Fixed shadows behaving incorrectly on Lost Colony
- Fixed occasional player blinking issue
- Xbox/PS5:
- Fixed green overlay in Whisperwind Crag area on Lost Colony
- Fixed interactable snow VFX burst occasionally remaining on screen
- Fixed an issue that caused low FPS on Lost Colony when looking up towards the sky
- PS5:
- Fixed texture corruption on characters, creatures, and structures
- Fixed inability to delete structure templates using the Clipboard & Hammer
- Fixed a crash that could occur while dynamically downloading mods
- Fixed a client crash that could occur during Scorched Earth ascension in SinglePlayer
- Fixed several exploits
Astraeos Official Release v0.1.2
Added
- Added Grand Tortugar Saddle to Easy and Medium OSD loottable
Changes
- Astral creatures can't be knockbacked anymore
- Adjusted Weather changes
Fixes
- Fixed that some Astral creatures could be picked up by flyers
- Fixed Dinos spawning on top of Aberration fertile cave
- Fixed Meshholes
- Fixed Dinos randomly dying in underwater caves
- Fixed Pearl replication issues
- Potential fix for bees in the bee cave spawning in mesh
### v85.44 - Minor version for Servers - 04/21/2026
- Optimization for Dino Targeting
- Fixed a Crash
- Fixed an Exploit
### v85.41 - Minor version for Servers - 04/15/2026
- Merging a stack onto an item now merges correctly instead of defaulting to the first of that item in your inventory
- Fixed a routing issue that was causing intermittent connection timeouts and late server responses when interacting with the ARK Cross ARK Transfer system.
- Note: We are still monitoring for any connection issues with the transfer system over the next few days, so please proceed with caution.
### v85.29 - Minor version for Servers - 04/07/2026
- Lifedrinking trait no longer gives health for structures.
- Fixed an exploit.
### v85.28 - Minor version for Steam Clients and Servers - 04/07/2026
- Fixed being able to tame multiple Dreadmares with a single altar.
- Fixed misspelling of Longitude on map.
- Fixed chibis being killed when using an implant to respawn.
- Fixed Plant Species X destroying itself when on a raft.
- Fixed Garden compost bin skin setting option not saving properly.
- Fixed Warrior Rage displaying more upgrade stages than the intended two.
- Fixed a couple of exploits.
- Astraeos
- Fix spawning on bed in Pyranthos area after transferring.
