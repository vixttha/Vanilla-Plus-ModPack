# Complete Mod Inventory

**Research snapshot:** 2026-12-17  
**Target:** Minecraft 26.4 · Fabric  
**Canonical source:** `state/mods/*.json`  
**Status:** Complete explanatory view of the current research catalog; not a selection or installation manifest.

## Catalog totals

- **73 canonical records:** 59 gameplay/content mod projects and 14 dependency/library records.
- All 73 remain **Possible**. There are zero Confirmed mods, zero Denied mods and zero installed mods.
- The seven-mod proposed core, three owner-listed optional candidates and one investigation candidate remain unchanged.
- A published 26.4 file is compatibility evidence only. It is not proof of combined runtime, multiplayer, balance or distribution approval.

This inventory explains what each project does. Exact decisions, evidence, configuration, dependencies, licensing and history remain in the canonical JSON records and linked research documents.

## Gameplay and content mods — 59 records

### Navigation, performance, player information and general QoL

| ID | Mod | What it does | Role and exact 26.4 Fabric evidence |
|---|---|---|---|
| MOD-000001 | Xaero's Minimap | Adds a live minimap, waypoint navigation and map markers. | Proposed core · Release 26.6.4 · file 10213660. |
| MOD-000002 | Xaero's World Map | Adds a full-screen map of explored terrain and supports navigation across the world. | Proposed core · Release 1.47.5 · file 10213644. |
| MOD-000006 | Better Statistics Screen | Improves access to Minecraft's individual player statistics. | Proposed core · Release 5.11.0+fn-26.4 · file 10160664 · requires TCDCommons API. |
| MOD-000007 | Player Profiles | Adds player profile/identity records and a profile interface. | Investigation candidate · Release 1.0.0 · file 10180220 · persistence, privacy and server behavior need research. |
| MOD-000008 | Experience Skills | Adds activity-based skills and player progression. | Owner-listed optional candidate · Beta 26.4.0.0 · file 10293234. |
| MOD-000009 | Tab Info | Displays player information/statistics in the multiplayer tab list. | Alternative information UI · exact 26.4 file needs a research refresh. |
| MOD-000010 | Sodium | Replaces/optimizes the client rendering path to improve frame performance. | Proposed core · Release 0.9.4 · file 10150741. |
| MOD-000014 | Lithium | Optimizes Minecraft game logic and server/client tick performance. | Proposed core · Release 0.27.0 · file 10145335. |
| MOD-000015 | Jade | Shows contextual block and entity information in an in-game HUD. | Proposed core · Release 26.4.1 · file 10139971. |
| MOD-000034 | Simple Zoom | Adds a configurable zoom control for viewing distant objects. | Research candidate · Release 1.5.0 · file 10143085. |

### Harvesting and resource discovery

| ID | Mod | What it does | Role and exact 26.4 Fabric evidence |
|---|---|---|---|
| MOD-000003 | Tree Harvester | Fells connected parts of a tree as one harvesting action. | Separate harvesting alternative · exact 26.4 file needs a research refresh; overlaps the combined candidate. |
| MOD-000004 | Ore Harvester | Mines connected ore blocks in one harvesting action. | Separate vein-mining alternative · exact 26.4 file needs a research refresh; overlaps the combined candidate. |
| MOD-000005 | Better X-Ray | Makes selected underground resources easier to locate through an X-ray view. | Owner-listed optional utility · Release 2.0.0 · file 10201801 · server use requires explicit permission. |
| MOD-000013 | All-in-One VeinMiner & TreeFeller | Combines whole-tree harvesting and connected-ore mining in one mod. | Proposed core · Release 1.1.9 · file 10147818 · proposed scope excludes shovel-based area excavation. |

### Inventory management and portable storage

| ID | Mod | What it does | Role and exact 26.4 Fabric evidence |
|---|---|---|---|
| MOD-000016 | Inventory Management | Adds sorting, transfers, auto-stacking, locked slots and durability alerts. | Research candidate · Release 2.0.3 · file 10223421 · multiplayer requires server support. |
| MOD-000017 | Packed Up | Adds craftable backpacks with storage tiers, recorded from 27 to 72 slots. | Simpler backpack alternative · Release 1.1.2 · file 10144614 · requires SuperMartijn642's Config Lib and Core Lib. |
| MOD-000018 | Traveler's Backpack | Adds wearable, upgradeable backpacks with storage tiers and functional upgrades. | Preferred backpack research candidate · Release 11.5.2 · file 10347005 · requires Forge Config API Port. |
| MOD-000019 | Backpacks OG | Adds high-capacity backpacks and upgrades, with storage reaching 216 slots. | Alternative not preferred for the default pack · Release 1.4.0 · file 10171654 · requires OG Core. |
| MOD-000045 | Mouse Wheelie | Adds lightweight inventory sorting, scrolling, item transfer and refill conveniences. | Preferred lightweight inventory helper · Release 1.16.7 · file 10252853 · client-side. |
| MOD-000046 | Inventory Profiles Next | Adds advanced sorting, locked slots, equipment profiles and inventory controls. | Advanced alternative · Release 2.3.9 · file 10313338 · requires libIPN. |

### Building, decoration and terrain shaping

| ID | Mod | What it does | Role and exact 26.4 Fabric evidence |
|---|---|---|---|
| MOD-000020 | Effortless Structure | Adds shape placement, mirroring, arrays and clipboard-based structure copying. | Conditional building candidate · Release 4.1.1 · file 10187685 · container-copy behavior creates survival-balance risk. |
| MOD-000021 | BetterDeco: Vanilla Furniture Mod | Adds furniture and decorative pieces intended to fit a vanilla-style building palette. | Recommended building candidate · Release 2.0.7 · file 10172778. |
| MOD-000022 | CivicCraft Furniture | Adds interactive furniture and decorative/utility pieces for builds. | Research candidate · Release 1.1.1 · file 10197756. |
| MOD-000023 | Chiseleded OG | Adds a very large catalog of decorative block variants, including shaped building pieces. | High-content decoration alternative · Release 1.3.4 · file 10161241 · requires OG Core. |
| MOD-000024 | MDM (Modern Decorations Mod) | Adds modern-style furniture and decorative blocks. | Research candidate · Release 3.2.1 · file 10250287 · current style fit is weaker than BetterDeco. |
| MOD-000033 | Countered's Terrain Slabs | Adds slab-based terrain/building pieces for smoothing and shaping landscapes. | Later building candidate · Release 3.5.2 · file 10333967. |

### Farming, crops and food

| ID | Mod | What it does | Role and exact 26.4 Fabric evidence |
|---|---|---|---|
| MOD-000025 | Croptopia | Adds a broad crop, fruit-tree and food expansion with many new ingredients and recipes. | Large farming/food alternative · Release 4.4.1 listed; exact file ID remains pending. |
| MOD-000026 | Farming for Blockheads | Adds a market and farming utilities such as chicken nests, troughs, fertilizer and sprinklers. | Larger farming-system alternative · Release 26.4.0.1 · file 10145819 · requires Balm. |
| MOD-000027 | TONI's Farming Expansion | Adds farming equipment and automation-oriented tools such as watering, sprinklers, fertilizer, grow lamps and harvesters. | Research candidate · Release 1.1.25 · file 10348095. |
| MOD-000047 | RightClickHarvest | Lets players harvest supported crops with a right-click action, reducing repetitive interaction. | Preferred simple farming convenience candidate · Release 4.7.2+26.4.x · file 10160600 · requires JamLib and server support. |

### Pets, wildlife and additional mobs

| ID | Mod | What it does | Role and exact 26.4 Fabric evidence |
|---|---|---|---|
| MOD-000028 | Companion | Adds safety and recovery behavior for familiar tamed pets/leashed mobs, including portal following, chunk-unload recovery, low-health behavior and friendly-fire protection. | Conditional safety/conflict-test only · Release 26.4.0 · file 10154238 · not a second progression system. |
| MOD-000029 | Mob Breeder | Adds animal-breeding automation and related animal-care/sorting systems. | Experimental alternative · Beta 0.9.5 · file 10239933. |
| MOD-000060 | Friends&Foes | Restores and expands Minecraft Mob Vote concepts with vanilla-style creatures, encounters and related structures. | First vanilla-style creature layer · Release 5.0.8 · file 10321930. |
| MOD-000061 | Variants&Ventures | Adds biome-appropriate hostile mob variants and additional encounters/spawners. | Later optional hostile-content layer · Release 1.0.31 · file 10323075. |
| MOD-000062 | Clutter: Bestiary | Adds a broad roster of realistic and imaginative wildlife, including tameable species and ecological interactions. | Preferred first wildlife test candidate · Release 1.2.3 · file 10341614 · requires Architectury API. |
| MOD-000063 | Ambient Creatures | Adds a smaller wildlife layer: capybaras, penguins, raccoons and owls. | Fallback wildlife candidate · Beta-labelled 0.3.0 · file 10146660 · raccoon/owl behavior remains WIP. |
| MOD-000064 | Tame Every Mob | Allows broad mob taming with commands, storage, riding and powerful upgrades. | Alternative not preferred for default use · Release 1.5 · file 10157706 · power and hostile-mob scope are excessive for the current design. |
| MOD-000065 | Pet Companions | Adds a full companion-progression system with unlocks, levels, training, species abilities, retinue, guild ranks, expeditions and sanctuaries. | Primary full-progression test candidate · Release 1.3.0 · file 10148691 · guild mode must remain ON in the proposed balance design. |
| MOD-000066 | [CMSJ] Pets | Adds captured pets with species skills, combat/mount abilities and passive utility/resource behavior. | Blocked for default multiplayer research · Beta 1.0.0 · exact file ID pending · author describes singleplayer-only testing. |
| MOD-000068 | Mochi Pets | Adds a distinctive companion species with bonding, personality, levels, abilities, home behavior and commands. | Blocked alternative · Release 0.34.2+26.4 · Modrinth version 6dqcgr9r · requires GeckoLib 26.4 Alpha and has unresolved distribution permission. |
| MOD-000071 | Ecologics | Adds vanilla-styled biome updates: coconut trees/crabs, penguins, squirrels, plants, food, maple content and desert ruins. | Deferred biome-content candidate · Release 2.8.1 · file 10294295 · no required dependencies · custom resource/code license split. |
| MOD-000072 | Pet Status | Adds a private remote dashboard for pet health, sitting state, location and distance, including last-known tracking without force-loading distant chunks. | Optional tracking candidate · Release 1.0.2 · file 10258634 · requires Architectury API and Zero Lib; Pet Companions summon recognition is unverified. |

### Exploration and world generation

| ID | Mod | What it does | Role and exact 26.4 Fabric evidence |
|---|---|---|---|
| MOD-000030 | Repurposed Structures | Adds biome-themed variations of familiar vanilla structures to create more exploration destinations. | Recommended structure candidate · Release 7.9.1 · file 10325632 · server-side world generation; new content appears in new chunks. |
| MOD-000031 | ReTerraForged: From the Ashes | Replaces vanilla terrain generation with a more elaborate terrain/continent/erosion model. | Full terrain overhaul alternative · Release 0.0.38 · file 10324739. |
| MOD-000032 | Better World Generation | Adds configurable terrain, oceans, continents and mountain/world-generation presets. | Full world-generation alternative · Release 1.5.2 · file 10296425. |

### Sound, visuals, animation and atmosphere

| ID | Mod | What it does | Role and exact 26.4 Fabric evidence |
|---|---|---|---|
| MOD-000036 | Tactile: Immersive Ambience & Animations | Bundles broad ambience, particles, foliage, sound and animation enhancements. | Broad optional visual/audio candidate · Release 0.27.0 · file 10338020. |
| MOD-000037 | Not Enough Animations | Adds visible third-person player animations for actions that otherwise appear only in first person. | Focused animation candidate · Release 1.12.8 · file 10158147 · restrictive noncommercial license. |
| MOD-000038 | Sounds | Adds configurable sound effects for block interactions, UI events and player actions. | Sound candidate · Release 2.7.0 · file 10175901. |
| MOD-000039 | AmbientSounds 6 | Adds dynamic environmental soundscapes that respond to surroundings and biome context. | Sound candidate · Release 6.3.12 · file 10214373 · large file footprint should be measured. |
| MOD-000040 | Atmosfera | Adds customizable ambient audio that reacts to the surrounding environment. | Alternative ambience candidate · Release 2.7.6 · file 10200726. |
| MOD-000048 | Visuality | Adds cosmetic particle effects to selected interactions and world events. | Optional client visual candidate · Release 0.8.0 · file 10175122 · requires Cloth Config API. |
| MOD-000049 | Falling Leaves (Fabric) | Adds falling-leaf particles around foliage to make forests feel more animated. | Optional client visual candidate · Release 2.0.9 · file 10187798 · requires Cloth Config API. |
| MOD-000051 | Sound Physics Remastered | Simulates acoustic attenuation, absorption and reverberation through the world. | Conditional audio candidate · Beta 1.5.4+26.4 · file 10184225. |

### Accessibility, keybinds and controller support

| ID | Mod | What it does | Role and exact 26.4 Fabric evidence |
|---|---|---|---|
| MOD-000035 | Control Freak | Organizes keybinds and input profiles and helps identify control conflicts. | Input-management candidate · Release 1.3.0 · file 10288274. |
| MOD-000041 | Accessibility Alerts | Aims to provide directional/visual alerts for important sounds and nearby threats. | Blocked · no Minecraft 26.4 Fabric file was verified; latest listed support is 26.3. |
| MOD-000043 | PadCraft | Adds controller support and controller-oriented navigation/input options. | Alternative controller candidate · Release 1.1.1 · file 10348830. |
| MOD-000050 | Controlify | Adds controller support, configurable input and controller-oriented navigation through Minecraft interfaces. | Preferred controller candidate · Release 4.1.0+mc26.4 · file 10208808 · requires YACL. |

### Recipe and item discovery

| ID | Mod | What it does | Role and exact 26.4 Fabric evidence |
|---|---|---|---|
| MOD-000011 | Just Enough Items (JEI) | Adds item and recipe search, recipe viewing and item-use lookup. | Owner-listed optional candidate and RRV alternative · Beta 32.5.0.10 · file 10326706 · Jade's recipe/usage shortcuts explicitly require JEI. |
| MOD-000070 | Reliable Recipe Viewer (RRV) | Adds configurable item, recipe and usage discovery without adding recipes itself. | Preferred advisory first-test candidate, not an owner-approved selection · Release 9.0.4 · file 10220937 · zero required dependencies; optional Traveler's Backpack integration. |

## Dependency and library records — 14 records

These records are not independent gameplay additions. Include a library only when a selected mod requires it. Fabric API is the separate runtime foundation recorded in the pack-selection file, not one of these 73 canonical mod records.

| ID | Library | What it provides | Required by / exact 26.4 Fabric evidence |
|---|---|---|---|
| MOD-000012 | Collective | Shared library used by a number of Serilum mods. | Tree Harvester/Ore Harvester alternatives; exact current file needs a research refresh. |
| MOD-000042 | Balm | Shared API/library used by farming and other mods. | Farming for Blockheads · Release 26.4.0.3 · file 10227847. |
| MOD-000044 | OG Core | Shared core library for OG-family content mods. | Backpacks OG and Chiseleded OG · Release 1.4.0 · file 10161130. |
| MOD-000052 | JamLib | Shared library for crop/farming interaction features. | RightClickHarvest · Release 2.3.3+26.4.x · file 10160456. |
| MOD-000053 | Cloth Config API | Configuration screen/API library. | Visuality and Falling Leaves; optional configuration UI for some mods · Release 26.4.173 · file 10271452. |
| MOD-000054 | YetAnotherConfigLib (YACL) | Configuration screen/API library. | Controlify; optional configuration support for some creature mods · Release 3.9.12 · file 10154149. |
| MOD-000055 | libIPN | Shared library for Inventory Profiles Next. | Inventory Profiles Next · Release 6.10.0 · file 10313140. |
| MOD-000056 | SuperMartijn642's Config Lib | Configuration library. | Packed Up · Release 1.1.8 · file 10143225. |
| MOD-000057 | SuperMartijn642's Core Lib | Shared core library. | Packed Up · Release 1.1.28 · file 10289012. |
| MOD-000058 | Forge Config API Port | Fabric-side configuration API compatibility library. | Traveler's Backpack · Release 26.4.2 · file 10245114. |
| MOD-000059 | TCDCommons API | Shared API used by Better Statistics Screen. | Better Statistics Screen · Release 5.11.0+fn-26.4 · file 10160658 · custom platform-limited license. |
| MOD-000067 | Architectury API | Cross-loader API/library used by content mods. | Clutter: Bestiary and Pet Status · Release 23.2.3 · file 10305251. |
| MOD-000069 | GeckoLib | Shared 3D animation and rendering library. | Mochi Pets · Alpha 5.6-alpha-1 · file 10186760 · no stable 26.4 Fabric file was found. |
| MOD-000073 | Zero Lib | Shared cross-loader runtime library for ZeroTeam mods. | Pet Status · Release 1.0.6 · file 10207247 · All Rights Reserved; separate distribution permission remains unresolved. |

## Important distinctions

- **Proposed core is not Confirmed:** the seven core proposals remain Possible until individual owner approval and later verification.
- **Optional does not mean selected:** Better X-Ray, Experience Skills and JEI remain the owner-listed optional candidates. RRV is an advisory preferred test candidate, not a silent replacement or owner-approved selection.
- **One recipe viewer:** RRV and JEI are alternatives; do not plan to install both by default.
- **One primary pet progression system:** Pet Companions is the primary full-system test candidate. Companion is conditional safety support; Pet Status is a possible dashboard, not a progression system.
- **Two wildlife layers at most:** Friends&Foes plus one wildlife package. Clutter is preferred; Ambient Creatures is fallback. Ecologics is a separate biome-content option, not an automatic third wildlife layer.
- **No unverified integration claims:** modded tameables are not assumed to receive Pet Companions progression; Pet Status recognition of Pet Companions summons is not documented.
- **Dependency closure is conditional:** the library list is not an instruction to install all libraries.
- **Licensing is separate from compatibility:** consult [DISTRIBUTION-REVIEW.md](DISTRIBUTION-REVIEW.md) for each project's actual terms and permission status.
- **No combined runtime test has been performed.** All file/version information is a published-file observation, not an integration pass.

Canonical records and decision history remain authoritative. This inventory is a navigation and explanation layer only.
