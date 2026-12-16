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
- Proposed combined candidate: MOD-000013 (All-in-One VeinMiner & TreeFeller).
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
