# Proposed Mod Selection — Owner-Selected Draft

**Status:** Proposal only. The owner selected this foundation on 2026-12-16. All entries remain Possible; none is Confirmed, installed or combined-tested.

## Target runtime

- Minecraft 26.4
- Fabric Loader 0.20.1 (stable)
- Fabric API 0.169.4+26.4 (stable; CurseForge file 10273003)

## Proposed core — 7 mods

| Mod ID | Mod | Exact Fabric 26.4 file | Purpose |
|---|---|---|---|
| MOD-000001 | Xaero's Minimap | 26.6.4 — file 10213660 | Minimap and waypoints |
| MOD-000002 | Xaero's World Map | 1.47.5 — file 10213644 | Full-screen explored-world map |
| MOD-000013 | All-in-One VeinMiner & TreeFeller | 1.1.9 — Fabric 26.4 Release; file 10147818 | Whole-tree harvesting and vein mining |
| MOD-000010 | Sodium | 0.9.4 — file 10150741 | Client rendering performance |
| MOD-000014 | Lithium | 0.27.0 — file 10145335 | Game logic and performance optimization |
| MOD-000015 | Jade | 26.4.1 — file 10139971 | Block/entity information HUD |
| MOD-000006 | Better Statistics Screen | 5.11.0+fn-26.4 — file 10160664 | Better access to vanilla player statistics |

## Optional candidates — not in default core

- **MOD-000005 — Better X-ray 2.0.0:** Fabric 26.4 Release, file 10201801. Client-side; author says intended for singleplayer. Server use requires explicit permission.
- **MOD-000008 — Experience Skills 26.4.0.0:** Fabric 26.4 Beta, file 10293234. Optional experiment only; activity-based skill progression needs balance and server testing.
- **MOD-000011 — Just Enough Items (JEI) 32.5.0.10:** Fabric 26.4 Beta, file 10326706. Optional recipe/item viewer for the expanded content profile; not part of the seven-mod core and actual combined recipe count remains unmeasured.

## Investigate before selection

- **MOD-000007 — Player Profiles 1.0.0:** Fabric 26.4 Release, file 10180220. Promising player identity, profile and stats features, but it is a very new, low-adoption project. Validate persistence, privacy, server requirements and unmodded-client access.

## Alternatives retained as Possible

- MOD-000003 Tree Harvester and MOD-000004 Ore Harvester: separate alternatives; the combined candidate is preferred for now.
- MOD-000009 Tab Info: statistics overlap; not selected for the first proposal.
- MOD-000011 JEI: moved to the optional test shortlist; not core, exact 26.4 Fabric file is Beta and combined recipe count is unmeasured.
- MOD-000012 Collective: only reconsider if a selected mod requires it.

## Dependency and license clarification

- MOD-000006 Better Statistics Screen requires MOD-000059 TCDCommons API (Fabric 26.4 Release 5.11.0+fn-26.4, file 10160658). Its custom license permits binary inclusion only in CurseForge- or Modrinth-hosted modpacks.
- MOD-000013 All-in-One 1.1.9 is All Rights Reserved. For a CurseForge pack, reference the CurseForge-hosted project through the generated manifest; do not bundle or rehost its JAR or distribute outside the platform without separate review.
- Fabric API 0.169.4+26.4 is already the canonical runtime foundation; it is not duplicated as a gameplay-mod record.

## Important harvesting boundary

The combined mod also advertises shovel-based area excavation. The proposed scope includes tree felling and ore vein mining only. Keep shovel 3x3 excavation disabled unless separately approved. Activation mode, durability, tool requirements, vein limits and structure protection still need configuration and test decisions.

## Compatibility and distribution gates

1. Confirm the exact All-in-One file 10147818 in CurseForge App before installation; keep shovel excavation disabled unless separately approved.
2. Check exact client/server placement and dependencies.
3. Review each third-party license and CurseForge manifest distribution rules. The modpack's own license does not relicense third-party mods.
4. Run a clean combined client test and dedicated-server test before calling the pack playable.
5. Verify public-server rules individually; X-ray requires explicit permission.

## Current state

- Confirmed mods: 0.
- Denied mods: 0.
- Installed mods: 0.
- Combined runtime tests: none.
- Dedicated-server tests: none.
- Main branch: unchanged.
