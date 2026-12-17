# Compatibility and Loader Research

## Owner-selected target

- Minecraft: **26.4**
- Loader: **Fabric**
- Fabric Loader: **0.20.1 stable** (Fabric's official 26.4 announcement, Dec 8, 2026).
- Fabric API: **0.169.4+26.4 stable**, CurseForge file ID **10273003**, uploaded Dec 13, 2026; Apache-2.0.

The owner approved the initial comparison of Forge, NeoForge and Fabric and then selected Fabric. Reopen this choice only if a required mod or compatibility test demonstrates a blocker.

## Proposed core — exact Fabric 26.4 files

| Mod | Version / file | CurseForge file ID | Maturity | Project license |
|---|---|---:|---|---|
| Xaero's Minimap | 26.6.4 — `xaerominimap-fabric-26.4-26.6.4.jar` | 10213660 | Release | All Rights Reserved |
| Xaero's World Map | 1.47.5 — `xaeroworldmap-fabric-26.4-1.47.5.jar` | 10213644 | Release | All Rights Reserved |
| All-in-One VeinMiner & TreeFeller | 1.1.9 | 10147818 | Release | All Rights Reserved |
| Sodium | 0.9.4 — `sodium-fabric-0.9.4-mc26.4.jar` | 10150741 | Release | PolyForm Shield License 1.0.0 |
| Lithium | 0.27.0 — `lithium-fabric-0.27.0-mc26.4.jar` | 10145335 | Release | LGPLv3 |
| Jade | 26.4.1 — `Jade-mc26.4-Fabric-26.4.1.jar` | 10139971 | Release | Custom License |
| Better Statistics Screen | 5.11.0+fn-26.4 — `betterstats-5.11.0-fn-26.4.jar` | 10160664 | Release | Custom License |

Exact file pages:
- [Xaero's Minimap 26.4 Fabric](https://www.curseforge.com/minecraft/mc-mods/xaeros-minimap/files/10213660)
- [Xaero's World Map 26.4 Fabric](https://www.curseforge.com/minecraft/mc-mods/xaeros-world-map/files/10213644)
- [All-in-One project files](https://www.curseforge.com/minecraft/mc-mods/all-in-one-veinminer/files/all) — current indexed listing reports 1.1.9 Release for Fabric 26.4 uploaded Dec 8, 2026. A stale page snapshot did not expose the 26.4 row; verify the exact Fabric 26.4 file ID in the CurseForge App before installation.
- [Sodium 26.4 Fabric](https://www.curseforge.com/minecraft/mc-mods/sodium/files/10150741)
- [Lithium 26.4 Fabric](https://www.curseforge.com/minecraft/mc-mods/lithium/files/10145335)
- [Jade 26.4 Fabric](https://www.curseforge.com/minecraft/mc-mods/jade/files/10139971)
- [Better Statistics Screen 26.4 Fabric](https://www.curseforge.com/minecraft/mc-mods/betterstats/files/10160664)

## Optional and investigation candidates

| Mod | Exact 26.4 Fabric evidence | Status / caution |
|---|---|---|
| Better X-ray | 2.0.0 Release, file ID 10201801, Dec 10; MIT | Optional only. Client-side. Author says intended for singleplayer; server use only with explicit permission. |
| Experience Skills | 26.4.0.0 Beta, file ID 10293234, Dec 14; MIT | Optional experiment only; low early adoption and progression balance need testing. |
| Player Profiles | 1.0.0 Release, file ID 10180220, Dec 10; All Rights Reserved | Investigate. New project with very low adoption; server-side profile persistence, privacy and unmodded-client behavior need validation. |

## Other existing candidates

Tree Harvester and Ore Harvester remain Possible alternatives, not selected. They were historically recorded as requiring Collective. Because the owner selected a combined harvesting candidate, do not add the separate pair or Collective unless the combined mod fails a defined requirement.

Tab Info remains Possible and is not selected; compare its server-side statistics display with Better Statistics Screen before reconsidering. JEI remains Possible but is not selected for the minimal initial core.

## Multiplayer and installation distinctions

- Client-only: Sodium and Better X-ray.
- Client and server / server-aware projects: Xaero's map projects, All-in-One, Lithium, Jade, Better Statistics Screen and Player Profiles. Confirm actual required placement and server behavior from each file's project instructions before installation.
- Experience Skills is client and server; its progression must be server-authoritative in multiplayer.
- X-ray must not be used on a server without explicit permission.
- Public multiplayer compatibility means server rules and technical requirements are met; it is not a blanket guarantee.

## Evidence interpretation

A current official project/file listing proves that a compatible file is published. It does not prove that it installs, launches, coexists with the other selected mods, preserves a world, or is accepted by a public server. No combined runtime or multiplayer tests have been performed.

## Licensing and distribution gate

The licenses above are the project-page labels observed on Dec 16, 2026. Some are All Rights Reserved or custom licenses. Review the actual license terms and CurseForge modpack/manifest distribution rules before public release. The repository's own license does not override any mod author's license.


## Expanded research candidates — Minecraft 26.4 Fabric

All entries below are Possible research candidates, not confirmed or installed. Published file availability does not prove combined runtime or multiplayer compatibility.

| ID | Candidate | Version | File ID | Key consideration |
|---|---|---|---:|---|
| MOD-000016 | Inventory Management | 2.0.3 | 10223421 | Research only |
| MOD-000017 | Packed Up (Backpacks) | 1.1.2 | 10144614 | Research only |
| MOD-000018 | Traveler's Backpack [Fabric] | 11.5.2 | 10347005 | Research only |
| MOD-000019 | Backpacks OG | 1.4.0 | 10171654 | Research only |
| MOD-000020 | Effortless Structure | 4.1.1 | 10187685 | Research only |
| MOD-000021 | BetterDeco: Vanilla Furniture Mod | 2.0.7 | 10172778 | Research only |
| MOD-000022 | CivicCraft Furniture | 1.1.1 | 10197756 | Research only |
| MOD-000023 | Chiseleded OG | 1.3.4 | 10161241 | Lower-priority candidate |
| MOD-000024 | MDM (Modern Decorations Mod) | 3.2.1 | 10250287 | Lower-priority candidate |
| MOD-000025 | Croptopia | 4.4.1 | Pending | Research only |
| MOD-000026 | Farming for Blockheads | 26.4.0.1 | 10145819 | Research only |
| MOD-000027 | TONI's Farming Expansion | 1.1.25 | 10348095 | Lower-priority candidate |
| MOD-000028 | Companion (Fabric) | 26.4.0 | 10154238 | Research only |
| MOD-000029 | Mob Breeder | 0.9.5 | 10239933 | Lower-priority candidate |
| MOD-000030 | Repurposed Structures (Fabric) | 7.9.1 | 10325632 | Research only |
| MOD-000031 | ReTerraForged: From the Ashes | 0.0.38 | 10324739 | Lower-priority candidate |
| MOD-000032 | Better World Generation | 1.5.2 | 10296425 | Lower-priority candidate |
| MOD-000033 | Countered's Terrain Slabs | 3.5.2 | 10333967 | Research only |
| MOD-000034 | Simple Zoom | 1.5.0 | 10143085 | Research only |
| MOD-000035 | Control Freak | 1.3.0 | 10288274 | Research only |
| MOD-000036 | Tactile: Immersive Ambience & Animations | 0.27.0 | 10338020 | Research only |
| MOD-000037 | Not Enough Animations | 1.12.8 | 10158147 | Research only |
| MOD-000038 | Sounds | 2.7.0 | 10175901 | Research only |
| MOD-000039 | AmbientSounds 6 | 6.3.12 | 10214373 | Research only |
| MOD-000040 | Atmosfera | 2.7.6 | 10200726 | Research only |
| MOD-000041 | Accessibility Alerts | No Fabric 26.4 file found | Pending | No 26.4 file |
| MOD-000042 | Balm | 26.4.0.3 | 10227847 | Dependency only |

### Dependency reconciliation
- Farming for Blockheads requires **Balm**. MOD-000026 references MOD-000042.
- Do not add Balm unless Farming for Blockheads or another selected mod requires it.
- Verify dependencies and client/server placement in CurseForge App before installation.

### World-generation safety
- Repurposed Structures adds familiar structure variants; new structures generate in new chunks.
- ReTerraForged and Better World Generation are terrain presets, not additive decoration mods. Do not combine them.
- ReTerraForged is a new-world-only decision. Its author documents that 26.3 preset worlds do not open on 26.4 because Minecraft removed the `minecraft:interpolated` registry key used by the old preset datapack.
- Terrain Slabs is separate from a full terrain overhaul. Its 3.5.2 release fixes a Lithium raycast compatibility crash, but the combination still requires our own test.

### Sound and animation overlap
- Tactile combines ambience, particles, weather, wildlife and some animations.
- Sounds focuses on interaction/UI effects.
- AmbientSounds 6 and Atmosfera focus on ambient soundscapes.
- Not Enough Animations focuses on third-person player actions.
- Do not include multiple overlapping sound or animation suites by default.

### Accessibility status
- Simple Zoom provides client-side magnification.
- Control Freak improves keybind organization; it is not a complete accessibility suite.
- Preserve Minecraft Java's built-in accessibility menu and subtitles.
- Accessibility Alerts is useful in concept but has no verified 26.4 Fabric release.

### Backpack comparison
| Candidate | Strength | Main concern |
|---|---|---|
| Packed Up | Straightforward backpack storage | All Rights Reserved; check dependencies |
| Traveler's Backpack | Mature project and wearable/customizable storage | Exact 26.4 file newly published |
| Backpacks OG | Large upgrade path, quick stash and fluid tank | Up to 216 slots can overpower survival inventory |

Initial comparison priority: **Packed Up and Traveler's Backpack**. Keep Backpacks OG as the higher-capacity alternative. Never stack all three without a specific reason.

| MOD-000043 | PadCraft | 1.1.1 | 10348830 | Controller/menu navigation and input controls; new project |
| MOD-000044 | OG Core | 1.4.0 | 10161130 | Dependency-only shared library for OG mods; aligns with Backpacks OG 1.4.0 |


## Additional exact Fabric 26.4 files — verified 2026-12-16

| ID | Project | Exact file | Maturity | Environment | Required non-runtime dependencies | License |
|---|---|---|---|---|---|---|
| MOD-000045 | Mouse Wheelie | 1.16.7 · 10252853 | Release | Client | Fabric API (runtime foundation) | Apache-2.0 |
| MOD-000046 | Inventory Profiles Next | 2.3.9 · 10313338 | Release | Client | MOD-000055 libIPN | AGPLv3 |
| MOD-000047 | RightClickHarvest | 4.7.2+26.4.x · 10160600 | Release | Client & Server | MOD-000052 JamLib | MIT |
| MOD-000048 | Visuality | 0.8.0 · 10175122 | Release | Client | MOD-000053 Cloth Config API; Fabric API runtime | MIT |
| MOD-000049 | Falling Leaves | 2.0.9 · 10187798 | Release | Client | MOD-000053 Cloth Config API; Fabric API runtime | MIT |
| MOD-000050 | Controlify | 4.1.0+mc26.4 · 10208808 | Release | Client & Server | MOD-000054 YetAnotherConfigLib; Fabric API runtime | LGPLv3 |
| MOD-000051 | Sound Physics Remastered | 1.5.4+26.4 · 10184225 | Beta | Client & Server | None required; optional Cloth Config, Mod Menu and Simple Voice Chat | GPLv3 |
| MOD-000052 | JamLib | 2.3.3+26.4.x · 10160456 | Release | Client & Server | None | MIT |
| MOD-000053 | Cloth Config API | 26.4.173 · 10271452 | Release | Client & Server | None | LGPLv3 |
| MOD-000054 | YetAnotherConfigLib | 3.9.12 · 10154149 | Release | Client & Server | None | LGPLv3 |
| MOD-000055 | libIPN | 6.10.0 · 10313140 | Release | Client | None | AGPLv3 |
| MOD-000056 | SuperMartijn642's Config Lib | 1.1.8 · 10143225 | Release | Client & Server | None | All Rights Reserved |
| MOD-000057 | SuperMartijn642's Core Lib | 1.1.28 · 10289012 | Release | Client & Server | None | All Rights Reserved |
| MOD-000058 | Forge Config API Port | 26.4.2-mc26.4.x+fabric · 10245114 | Release | Client & Server | None | MPL-2.0 |
| MOD-000059 | TCDCommons API | 5.11.0+fn-26.4 · 10160658 | Release | Client & Server | Fabric API runtime | Custom License |

### Required dependency edges

- MOD-000006 Better Statistics Screen → MOD-000059 TCDCommons API.
- MOD-000017 Packed Up → MOD-000056 Config Lib + MOD-000057 Core Lib.
- MOD-000018 Traveler's Backpack → MOD-000058 Forge Config API Port.
- MOD-000046 Inventory Profiles Next → MOD-000055 libIPN.
- MOD-000047 RightClickHarvest → MOD-000052 JamLib.
- MOD-000048 Visuality and MOD-000049 Falling Leaves → MOD-000053 Cloth Config API.
- MOD-000050 Controlify → MOD-000054 YetAnotherConfigLib.
- Fabric API 0.169.4+26.4 (file 10273003) remains in runtime_foundation and is intentionally not duplicated as a gameplay-mod record.

### Compatibility and placement notes

- Mouse Wheelie and Inventory Profiles Next are client-side inventory alternatives; do not stack them with Inventory Management by default.
- RightClickHarvest is server-dependent; it is not guaranteed on arbitrary public servers.
- Visuality and Falling Leaves are client-side cosmetics; both partially overlap Tactile.
- Controlify's project labels Client & Server; test controller detection, menu navigation and actual server placement.
- Sound Physics Remastered is Beta for 26.4 and is not eligible for default-core consideration until a Release file is published.
- Backpacks remain alternatives: Packed Up requires two All Rights Reserved libraries; Traveler's Backpack requires Forge Config API Port and exposes configurable utility upgrades.

### Distribution boundary

CurseForge's current support instructions state that CurseForge-hosted mods are referenced through the generated manifest.json rather than bundled directly in overrides/mods. TCDCommons' custom license separately limits binary inclusion to CurseForge- or Modrinth-hosted modpacks. Preserve third-party licenses; the pack's own license does not relicense its dependencies.


## Pet and additional-mob research — exact Fabric 26.4 evidence

| ID | Project | Exact file | Maturity | Environment | Required/optional dependency and license notes |
|---|---|---|---|---|---|
| MOD-000060 | Friends&Foes | 5.0.8 · 10321930 | Release | Client & Server | Fabric API required (runtime foundation); Mod Menu and YACL optional; CC BY-NC-ND 4.0, author permits modpack use with credit |
| MOD-000061 | Variants&Ventures | 1.0.31 · 10323075 | Release | Client & Server | YACL optional; no required dependency; CC BY-NC-ND 4.0, author permits modpack use with credit |
| MOD-000062 | Clutter: Bestiary | 1.2.3 · 10341614 | Release | Client & Server | Architectury API required (MOD-000067); Trinkets optional; Fabric API runtime; MIT |
| MOD-000063 | Ambient Creatures | 0.3.0-beta · 10146660 | Beta-labelled build (CurseForge file type Release) | Client & Server | No dependencies listed; MIT |
| MOD-000064 | Tame Every Mob | 1.5 · 10157706 | Release | Client & Server | No dependencies listed; All Rights Reserved, permission review |
| MOD-000065 | Pet Companions | 1.3.0 · 10148691 | Release | Client & Server | Fabric API required (runtime foundation); All Rights Reserved, author permits CurseForge/Modrinth modpacks |
| MOD-000066 | [CMSJ] Pets | 1.0.0 · file ID pending | Beta | Client & Server (metadata); multiplayer untested | Fabric API required; JEI optional; MIT |
| MOD-000067 | Architectury API | 23.2.3 · 10305251 | Release | Client & Server | LGPLv3; required by Clutter: Bestiary |

Fabric API 0.169.4+26.4 (file 10273003) is already in `runtime_foundation` and is not duplicated as a gameplay-mod record. The exact 26.4 file for [CMSJ] Pets is not yet captured by file ID; do not install it until the official file identity is pinned.


## Owner-selected companion progression and balanced mob mix — 2026-12-16

| ID | Candidate | Exact 26.4 Fabric evidence | Dependencies / gate |
|---|---|---|---|
| MOD-000065 | Pet Companions | Release 1.3.0, CurseForge file 10148691; client & server | Fabric API is in runtime_foundation. Exact file metadata explicitly identifies 26.4; the Requirements paragraph is stale (26.3/26.2). Java 25, Fabric API, Fabric Loader and both client/server are required; runtime remains untested. |
| MOD-000028 | Companion | Release 26.4.0, CurseForge file 10154238; client & server | Kiwi and Cloth Config are optional configuration helpers. All Rights Reserved; distribution permission unresolved. Test overlap with Pet Companions. |
| MOD-000068 | Mochi Pets | Release 0.34.2+26.4, Modrinth version ID 6dqcgr9r; client & server | Fabric API plus GeckoLib. GeckoLib 26.4 Fabric is Alpha only (MOD-000069); All Rights Reserved distribution permission unresolved. Blocked from normal test path. |
| MOD-000069 | GeckoLib | Alpha 5.6-alpha-1, CurseForge file 10186760 | No stable Fabric 26.4 file found. Dependency-only and not installable under a release-only dependency policy. |
| MOD-000060 | Friends&Foes | Release 5.0.8, CurseForge file 10321930 | Fabric API required; Mod Menu and YACL optional. CC BY-NC-ND 4.0; author explicitly permits modpack use with credit/link back, subject to noncommercial/no-derivatives terms. |
| MOD-000062 | Clutter: Bestiary | Release 1.2.3, CurseForge file 10341614 | Architectury API required (MOD-000067); Trinkets optional. MIT. 26.4 ecology fixes include capybara water behavior, stoat seasonal coats, turtle breeding and lower-cost AI searches. |
| MOD-000063 | Ambient Creatures | Beta-labelled 0.3.0, CurseForge file 10146660 (CurseForge labels file type Release) | MIT; no dependencies listed. Detailed guide lists capybara/penguin/raccoon/owl despite stale three-mob header; raccoon/owl WIP, only penguins/owls currently make sounds; raccoon chest issue documented. |
| MOD-000061 | Variants&Ventures | Release 1.0.31, CurseForge file 10323075 | YACL optional; no required library. CC BY-NC-ND 4.0; author permits modpack use with credit/link back, subject to license terms. |

Pet Companions' project page describes one summoned companion at a time, a two-member retinue, level 1–100, unlock challenges, ten-level seals, training talents, expeditions, guild ranks/villages and sanctuaries. It documents dedicated-server use and per-player persistence. Its page's 26.4 release listing and requirements paragraph are inconsistent; treat this as a pre-test documentation gate, not proof of runtime success.

Mochi Pets' 26.4 Release is 0.34.2+26.4 (version ID 6dqcgr9r). Its feature set includes flight/morph forms, combat abilities, a 54-slot bag, vein mining and whole-tree harvesting. These overlap existing proposed gameplay. The exact 26.4 GeckoLib dependency found is Alpha 5.6-alpha-1 (file 10186760), and the mod's All Rights Reserved page did not show explicit modpack distribution permission. Keep MOD-000068 blocked pending a stable 26.4 dependency and permission review.


## Reconciliation pass — Pet Companions, wildlife and JEI — 2026-12-16

| ID | Exact Fabric 26.4 file | Evidence status | Current interpretation |
|---|---|---|---|
| MOD-000065 Pet Companions | 1.3.0 · file 10148691 | Release; exact 26.4 metadata confirmed | Project description's Requirements paragraph is stale (26.3/26.2). File metadata itself explicitly lists 26.4. Requirements list Java 25, Fabric Loader and Fabric API; both client and server are required. Runtime still untested. |
| MOD-000062 Clutter: Bestiary | 1.2.3 · file 10341614 | Release; 43 file downloads at check time | Preferred first wildlife test. Requires MOD-000067 Architectury API 23.2.3/file 10305251; Trinkets optional. MIT. 26.4 ecology/AI fixes documented. |
| MOD-000063 Ambient Creatures | 0.3.0-beta · file 10146660 | CurseForge type Release, artifact Beta-named; 428 file downloads at check time | Fallback wildlife test. Detailed author page lists capybara, penguin, raccoon and owl despite stale three-mob header; raccoon/owl WIP; only penguins/owls currently make sounds. MIT; no required dependencies. |
| MOD-000060 Friends&Foes | 5.0.8 · file 10321930 | Release; 393 file downloads at check time | Base vanilla-style creature/hostile layer. Latest 26.4 file fixes zombie-horse trap server crash, Glare animation and Mauler underground behavior. CC BY-NC-ND 4.0; author permits modpack use with credit, subject to noncommercial/no-derivatives terms. |
| MOD-000011 JEI | 32.5.0.10 · file 10326706 | Beta | Optional item/recipe viewer candidate. MIT. Do not add to core. The assembled pack's recipe count is not yet measured. |
| MOD-000028 Companion | 26.4.0 · file 10154238 | Release | Conditional pet-safety/conflict test only; All Rights Reserved and no explicit public modpack permission located. No documented integration with Pet Companions entities. |

### Companion boundary and balance

Pet Companions documents a vanilla-mob roster; no generic modded-mob progression integration was found in its official feature documentation. Treat Clutter/Ambient tameable species as native tamables unless a specific integration is verified. The retinue has two slots and one summoned companion, but guild ranks permit owned rosters of 2/4/8/14/22/unlimited; guild mode off removes roster limits. Sanctuaries can hold up to three companions and companion lending/expeditions add further entity interactions. Do not describe this as a two-pet total cap.

High-impact documented bonuses requiring adversarial balance tests include Silverfish mining speed, Blaze ore smelting/fire-lava rescue, Villager discounts/trades, Allay item/XP collection, Bee/Panda crop growth, Piglin Brute bartering/combat, Enderman reach/projectile avoidance/void rescue, Warden detection/immunities and Wither Skeleton lifesteal/Wither damage.

### JEI decision

JEI is returned to the optional test shortlist because BetterDeco advertises 100+ furniture pieces, Traveler's Backpack has five tiers and eleven functional upgrades, Pet Companions adds craftable progression stations/items, and Friends&Foes adds item/block content. This establishes a meaningful discovery use case, not a measured recipe total. The exact combined recipe count must be measured from the assembled profile; do not estimate it from item counts.
