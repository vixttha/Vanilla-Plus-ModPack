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
- Primary test candidate: MOD-000065 Pet Companions; exact 26.4 Release file 10148691 is verified. The page's Requirements paragraph is stale (26.3/26.2), while file metadata identifies 26.4. Test with Java 25, Fabric Loader, Fabric API and both client/server.
- Pet Companions documents vanilla-mob progression only. Modded tameables from Clutter/Ambient remain separate native tamables unless an integration is proven.
- Retinue: two slots, one summoned companion. This is not the total roster cap: guild ranks allow 2/4/8/14/22/unlimited companions; guild mode off removes limits. Sanctuaries can host three companions and lending/expeditions add further entity activity.
- Balance tests must target Silverfish mining, Blaze ore smelting, Villager trade discounts, Allay item/XP collection, crop-growth bonuses, Piglin Brute bartering, Enderman reach/avoidance, Warden immunity/detection and Wither Skeleton lifesteal.
- MOD-000028 Companion is conditional safety/conflict-test only, not a second default pet system. Test it only if Pet Companions leaves a measured safety gap and public distribution permission is resolved.
- MOD-000068 Mochi Pets remains blocked by GeckoLib 26.4 Alpha and unresolved modpack distribution permission.
- MOD-000072 Pet Status is an optional tracking/dashboard candidate only; it does not provide progression, and recognition of Pet Companions summons or arbitrary modded tameables is unverified.
- Acceptance: meaningful unlocks/progression/commands/care/recovery/persistence without trivializing survival; bounded entity behavior and reliable multiplayer ownership.
- Open questions: accept vanilla-only progression; guild-mode/rank/sanctuary caps; allowed power budget; future modded-species integration.

## FEAT-019 — Exploration, structures and world improvements
- Owner status: **requested for research**
- Candidate records: MOD-000030–MOD-000034 and MOD-000071 Ecologics.
- Ecologics is a deferred biome-content option, not an automatic addition alongside Repurposed Structures; compare biome features, structures, wildlife overlap and its custom license.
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
- Owner decision: a balanced mixture of realistic wildlife and imaginative Minecraft-style/fantasy creatures.
- MOD-000060 Friends&Foes is the first vanilla-style Mob Vote/hostile-content layer.
- MOD-000062 Clutter: Bestiary is the preferred first wildlife candidate: 20+ real and imaginative species, tameables, ecology mechanics; exact 26.4 Release 1.2.3/file 10341614 had 43 downloads at check time; requires Architectury API MOD-000067.
- MOD-000063 Ambient Creatures is the fallback: four documented species (capybara, penguin, raccoon, owl) despite stale three-mob headers; exact artifact is Beta-named 0.3.0-beta, raccoon/owl WIP, only penguins/owls currently make sounds.
- MOD-000071 Ecologics is a deferred biome-content candidate; its penguins and coastal content overlap the wildlife layer, so do not treat it as an automatic third creature pack.
- Test all three independently, then compare Friends&Foes + Clutter (preferred) against Friends&Foes + Ambient (fallback). Do not stack both wildlife mods by default; capybara overlap and spawn density require evidence.
- MOD-000061 Variants&Ventures is a later hostile layer after the base ecosystem passes.
- Acceptance: biome-appropriate ecology, restrained spawn density, no pathological AI/entity crowding, balanced drops/encounters, coherent visual/audio style and acceptable client/server performance.


## FEAT-024 — Item and recipe discovery
- Owner status: **proposed; not owner-approved as a required feature**
- MOD-000011 JEI is the owner-listed optional recipe/item viewer candidate, exact Fabric 26.4 Beta 32.5.0.10/file 10326706.
- MOD-000070 RRV is the preferred advisory first-test candidate, exact Fabric 26.4 Release 9.0.4/file 10220937 with zero required dependencies. It is not an owner-approved replacement; choose one viewer only.
- Actual combined recipe count is unmeasured; measure loaded recipes by namespace after the candidate content stack is assembled.
- Keep JEI outside the seven-mod core; test cheat-mode-disabled survival lookup and UI/performance impact.
