# Feature Coverage — Derived View

## FEAT-001 — Vanilla+ scope boundary
- Owner status: **approved**
- Quality-of-life improvements and small gameplay expansions while preserving recognizable vanilla Minecraft.
- Candidate mods: None.
- Open questions: Keep every addition proportionate to the Vanilla+ goal.

## FEAT-002 — Minimap and waypoints
- Owner status: **approved**
- Proposed core: MOD-000001 (Xaero's Minimap).
- Verified file: Fabric 26.4, 26.6.4, CurseForge file 10213660.
- Open questions: Default waypoint categories and entity indicators; public-server restrictions.

## FEAT-003 — Full-screen world map
- Owner status: **approved**
- Proposed core: MOD-000002 (Xaero's World Map), paired with Xaero's Minimap.
- Verified file: Fabric 26.4, 1.47.5, CurseForge file 10213644.
- Open questions: Whether to investigate a server-shared map later.

## FEAT-004 — Instant whole-tree harvesting
- Owner status: **approved**
- Proposed combined candidate: MOD-000013 (All-in-One VeinMiner & TreeFeller), exact Fabric 26.4 Release 1.1.9, file 10147818. Shovel excavation remains excluded pending separate approval.
- MOD-000003 (Tree Harvester) remains an unselected alternative.
- Open questions: Activation mode, axe requirements, durability, tree/building protection.

## FEAT-005 — Instant vein mining
- Owner status: **approved**
- Proposed combined candidate: MOD-000013 (All-in-One VeinMiner & TreeFeller).
- MOD-000004 (Ore Harvester) remains an unselected alternative.
- Open questions: Vein size, pickaxe requirements, durability, enchantment behavior.

## FEAT-006 — Optional X-ray utility
- Owner status: **approved**
- Optional candidate: MOD-000005 (Better X-ray), Fabric 26.4 Release 2.0.0, file 10201801.
- Never part of the default core; author says intended for singleplayer and server use only with explicit permission.
- Open questions: Separate optional profile versus documented add-on.

## FEAT-007 — Individual player statistics
- Owner status: **approved**
- Proposed core: MOD-000006 (Better Statistics Screen), which improves access to vanilla statistics.
- MOD-000009 (Tab Info) remains an unselected alternative.
- Open questions: Which stats should be visible in multiplayer and whether server-side display is needed.

## FEAT-008 — Individual player profiles
- Owner status: **approved capability; mod decision pending**
- Investigation candidate: MOD-000007 (Player Profiles), Fabric 26.4 Release 1.0.0, file 10180220.
- Open questions: Persistence, privacy, profile fields, low early adoption and server/unmodded-client behavior.

## FEAT-009 — Individual player skills
- Owner status: **approved capability; optional implementation**
- Optional experimental candidate: MOD-000008 (Experience Skills), Fabric 26.4 Beta 26.4.0.0, file 10293234.
- Open questions: Skill list, progression balance, configuration and server authority.

## FEAT-010 — Public multiplayer where permitted
- Owner status: **approved**
- Candidate set includes MOD-000001, MOD-000002 and MOD-000013; server requirements and rules must be checked for each feature.
- Client-only QoL does not guarantee compatibility with every public server.
- X-ray requires explicit server permission.

## FEAT-011 — Mod loader selection
- Owner status: **approved; decision completed**
- Forge, NeoForge and Fabric were compared; owner selected Fabric for the proposed 26.4 pack.
- Open questions: Reopen only if a required mod or test demonstrates a blocker.

## FEAT-012 — Latest compatible stable Minecraft
- Owner status: **approved**
- Target: Minecraft 26.4, with Fabric 0.20.1 and Fabric API 0.169.4+26.4.
- Open questions: Upgrade only after exact files and full-pack tests support the newer version.

## FEAT-013 — Client and game logic performance optimization
- Owner status: **approved**
- Proposed core: MOD-000010 (Sodium) and MOD-000014 (Lithium).
- Sodium targets client rendering; Lithium targets game logic and client/server performance.
- Open questions: Which hardware and test world should be used for repeatable performance comparisons?

## FEAT-014 — Block and entity information HUD
- Owner status: **approved**
- Proposed core: MOD-000015 (Jade), Fabric 26.4 Release 26.4.1, file 10139971.
- Open questions: Which information fields should be enabled by default?


## FEAT-015 — Inventory management and portable storage
- Owner status: **requested for research**
- Candidate records: MOD-000016–MOD-000019.
- Compare inventory sorting and one backpack option; do not stack backpack mods.
- Open questions: storage balance, recipes, persistence, death behavior and multiplayer.

## FEAT-016 — Building tools and decoration
- Owner status: **requested for research**
- Candidate records: MOD-000020–MOD-000024 and MOD-000033.
- Compare survival build tools and one coherent decorative style.
- Open questions: batch-building permissions, resource consumption, recipes and block counts.

## FEAT-017 — Farming, crops and food production
- Owner status: **requested for research**
- Candidate records: MOD-000025–MOD-000027.
- Farming for Blockheads requires MOD-000042 Balm.
- Open questions: light farming utilities versus broad crop expansion; automation and food balance.

## FEAT-018 — Full companion progression and pet management
- Owner status: **approved design direction; individual mod selection pending**
- Owner decision: **B — full companion progression**. RPG depth is welcome, but companion power must not push the overall pack too far from balanced survival, exploration, combat, gathering, travel or economy.
- Primary test candidate: MOD-000065 Pet Companions (vanilla-mob unlock challenges, levels 1–100, training, species talents, two-member retinue with one active, expeditions, guild progression and sanctuaries).
- Supporting safety candidate: MOD-000028 Companion; test separately and then with Pet Companions because both can affect follow/teleport/recovery behavior.
- Alternative: MOD-000068 Mochi Pets; currently blocked because its required GeckoLib 26.4 Fabric dependency is Alpha (MOD-000069) and modpack distribution permission is unresolved. Its flight, mining, woodcutting and large storage overlap other pack features.
- MOD-000064 Tame Every Mob remains a broader alternative, but hostile-mob taming, ride-anything upgrades and Mob Pockets create a high power budget; distribution permission also needs review.
- MOD-000066 [CMSJ] Pets is not eligible for multiplayer testing while the author labels it Beta and singleplayer-only tested.
- Acceptance: meaningful unlocks, progression, species roles, commands, care, recovery, persistence and multiplayer ownership; no unlimited pet army or abilities that trivialize survival systems.
- Open questions: vanilla versus custom species support; active companion limit; acceptable ability power; permanent loss versus recovery; guild/expedition depth; Companion compatibility.

## FEAT-019 — Exploration, structures and world improvements
- Owner status: **requested for research**
- Candidate records: MOD-000030–MOD-000034.
- Prefer additive structures before terrain-generation overhauls.
- Open questions: new-world-only changes and existing-save preservation.

## FEAT-020 — Ambient sound and atmosphere
- Owner status: **requested for research**
- Candidate records: MOD-000036 and MOD-000038–MOD-000040.
- Avoid overlapping sound suites by default.
- Open questions: environmental ambience versus improved interaction/UI sounds.

## FEAT-021 — Player and world animations
- Owner status: **requested for research**
- Candidate records: MOD-000036–MOD-000037.
- Compare third-person player actions with broader environmental animations.
- Open questions: visual style, performance and animation conflicts.

## FEAT-022 — Accessibility, magnification and input controls
- Owner status: **requested for research**
- Candidate records: MOD-000034, MOD-000035, MOD-000041 and MOD-000043.
- Preserve vanilla accessibility settings and subtitles; Accessibility Alerts has no 26.4 file.
- Open questions: a verified 26.4 caption/visual-alert enhancement and improved control/readability support.


## Research expansion links — 2026-12-16

- FEAT-007 Player statistics: MOD-000006 requires MOD-000059 TCDCommons API (file 10160658).
- FEAT-015 Inventory and portable storage: add MOD-000045 Mouse Wheelie and MOD-000046 Inventory Profiles Next; compare against MOD-000016 and choose at most one inventory manager.
- FEAT-017 Farming: add MOD-000047 RightClickHarvest; server installation is required for multiplayer gameplay.
- FEAT-019 World improvements: add MOD-000048 Visuality and MOD-000049 Falling Leaves as optional client-side cosmetics.
- FEAT-020 Sound: add MOD-000051 Sound Physics Remastered as conditional because its 26.4 file is Beta.
- FEAT-021 Animations/particles: add MOD-000048 and MOD-000049; both partially overlap MOD-000036 Tactile.
- FEAT-022 Accessibility/input: add MOD-000050 Controlify as a controller-support alternative to MOD-000043 PadCraft; it requires MOD-000054 YACL.
- FEAT-004/005 harvesting: MOD-000013 exact file 10147818 is verified; keep shovel excavation disabled pending separate approval.


## FEAT-023 — Balanced wildlife and Minecraft-style additional mobs
- Owner status: **approved design direction; individual mod selection pending**
- Owner decision: **a balanced mixture of realistic wildlife and imaginative Minecraft-style/fantasy creatures**.
- MOD-000060 Friends&Foes is the first Mob Vote/vanilla-like creature test.
- Compare MOD-000062 Clutter: Bestiary (broad real + magical wildlife) with MOD-000063 Ambient Creatures (smaller, more realistic wildlife; Beta-labelled build and WIP behaviors).
- MOD-000061 Variants&Ventures is a later hostile-mob layer, not part of the first passive-wildlife comparison.
- Acceptance: biome-appropriate ecology, distinct passive/neutral/hostile roles, restrained spawn density, coherent visuals/audio, meaningful but balanced drops, no duplicate species or overlapping spawn systems.
- Test each mod alone in a disposable world, then Friends&Foes with the selected wildlife mod. Test custom-animal taming/companion integration separately; do not assume compatibility with FEAT-018.
- Open questions: which real-world and fantasy species add the most value; passive/hostile ratio; which mobs should be tameable; spawn frequency and structure/loot balance.
