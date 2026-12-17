# Vanilla Plus ModPack — Complete Interaction Matrix

**Target:** Minecraft 26.4 · Fabric  
**Branch:** mod-list-discussion  
**Status:** Planning-only research. See [six-area design resolution](DESIGN-RESOLUTION.md) and [distribution/license review](DISTRIBUTION-REVIEW.md). This document does not approve selection, installation, configuration, runtime testing, release, or merge.

## 1. Scope and evidence rules

This matrix covers 30 candidates:

- Seven owner-proposed core mods.
- Nine first-round additions.
- Ten second-round/optional candidates.
- Ambient Creatures as the wildlife fallback.
- Three additional research candidates from Google AI: Reliable Recipe Viewer (RRV), Ecologics, and Pet Status.

RRV and JEI are both included because they are alternatives for one function. Pet Status and Ecologics are included as research candidates, not approved additions. These three have not yet been added as canonical mod records.

**Evidence labels**

- **Documented:** stated by the author or visible in an exact official project/file/dependency page.
- **Potential overlap:** two mods touch the same gameplay, entity, UI, or world-generation surface; this is not proof of technical incompatibility.
- **Unknown:** public documentation does not establish the interaction.
- **Not applicable:** no material interaction in that category.
- **No hard conflict found:** no authoritative incompatibility declaration was found in this research pass. This is not a compatibility guarantee.

An exact Minecraft 26.4 Fabric Release file proves that a file is published for that target. It does not prove that it works with the other 29 candidates. No combined runtime tests have been performed.

## 2. Executive findings

### Highest-priority interaction clusters

1. **Companion systems:** Pet Companions, Companion, and Pet Status have potentially complementary roles, but custom-entity recognition is unverified. Pet Companions documents progression for vanilla mobs; do not assume Clutter, Ambient Creatures, Ecologics, or Friends&Foes tameables receive that progression.
2. **Wildlife duplication and density:** Clutter, Ambient Creatures, and Ecologics overlap in penguin content; Clutter and Ambient also overlap in capybaras. Friends&Foes adds a beach/mangrove Crab while Ecologics adds Coconut Crabs. These are distinct named mobs, not proven duplicate registry IDs, but they can crowd the same ecological niches.
3. **Resource-economy stacking:** All-in-One harvesting, Pet Companions' Silverfish/Allay/Bee/Panda abilities, Clutter's beaver/coati/Mossbloom mechanics, Ecologics' squirrel/tree/food mechanics, RightClickHarvest, and Experience Skills could collectively make resource gathering too easy.
4. **Structures and hostile pressure:** Repurposed Structures, Friends&Foes, Variants&Ventures, and Ecologics all touch structures, spawners, or biome content. Variants&Ventures adds Frostbite and Parched spawners to Trial Chambers; Repurposed Structures adds Frostbite spawners to some icy structures.
5. **Inventory and recipe UI:** Traveler's Backpack, Mouse Wheelie, Controlify, JEI, and RRV share inventory/UI surfaces. RRV has an optional Traveler's Backpack integration and is a 26.4 Release; JEI's exact 26.4 Fabric file is Beta. Do not plan to run both recipe viewers by default.
6. **Map and information UI:** Xaero's Minimap already has zoom features; Simple Zoom may be redundant. Jade, map overlays, player profiles, statistics, and controller navigation need UI/keybind review.
7. **Distribution:** Several candidates are All Rights Reserved or custom licensed. A CurseForge file existing does not automatically grant permission to rehost a JAR or distribute it outside the platform.

### Current technical-conflict conclusion

No confirmed hard incompatibility between the shortlisted mods has been established from the reviewed official evidence. There are multiple real functional overlaps, dependency requirements, licensing gates, and unverified entity/world-generation interactions. Those must not be described as either compatible or incompatible until the relevant source or runtime evidence exists.

## 3. Full per-mod interaction matrix

### A. Seven-mod proposed core

| Mod | Gameplay overlap / interaction | Entity and block compatibility | Dependencies and placement | License / distribution | World generation |
|---|---|---|---|---|---|
| **Xaero's Minimap** (MOD-000001) | Complements Xaero's World Map. Built-in zoom, cave map, and entity display overlap Simple Zoom and some resource-discovery functions of Better X-Ray. Server rules may restrict entity/cave display. | Displays nearby terrain, players, mobs, entities, and waypoints; does not add or modify mobs. | No required library recorded. Primarily client-side; server installation is optional for some multiplayer/world-identification features. | All Rights Reserved. Review the author's current modpack terms; do not rehost the JAR. | No generation changes; records/displays explored terrain. |
| **Xaero's World Map** (MOD-000002) | Designed to work with Xaero's Minimap. Mapping can make exploration easier; server policies may restrict map sharing or cave information. | Map display only; no entity AI or ownership changes. | No required library recorded. Client-facing map; server installation is optional for some features. | All Rights Reserved. Official page conditions restrict monetization to CurseForge/Modrinth unless written permission is obtained; outside those platforms, credit/link conditions apply. | No generation changes; displays explored chunks. |
| **All-in-One VeinMiner & TreeFeller** (MOD-000013) | Strong overlap with Pet Companions' Silverfish mining bonus, Clutter resource-gathering abilities, and Experience Skills if it boosts mining/harvesting. Shovel excavation remains outside the approved scope. | Author describes support for custom blocks/modded ores, but exact behavior with Ecologics trees, Clutter logs, protected blocks, and beaver-stripped logs is unverified. | Fabric API runtime; client and server for server gameplay. Verify activation, tool durability, tree detection, vein limits, and protection behavior. | All Rights Reserved. Use the CurseForge manifest/platform route; do not bundle/rehost the JAR or assume off-platform permission. | No generation changes; changes how generated/placed blocks are harvested. |
| **Sodium** (MOD-000010) | Rendering optimization; no gameplay overlap. Its rendering hooks make it a compatibility checkpoint for visual/animation/particle mods. | Does not change entity logic. Confirm modded mob models, Jade overlays, Falling Leaves particles, and Not Enough Animations render correctly. | No required library recorded. Client-side. | PolyForm Shield License 1.0.0; preserve the license and review its restrictions before redistribution or modification. | No generation changes. |
| **Lithium** (MOD-000014) | Logic/performance optimization. Its workload intersects high entity counts and AI from wildlife/hostile-mob mods, but it is not a spawn-control mod. | Changes game-logic execution, not mob design. AI/pathfinding and server tick behavior of custom mobs remain unverified. | No required library recorded. Client/server use. 26.4 port is newly published; backup and measure performance rather than assume gains. | LGPLv3; retain notices and comply with license requirements. | No generation changes. |
| **Jade** (MOD-000015) | Information HUD complements maps and recipe viewers. Possible screen clutter with maps, statistics, pet dashboard, and other overlays. | Displays block/entity information when supported. Whether every custom Clutter/Friends&Foes/Ecologics entity exposes useful Jade data is unknown. Its Show Recipes and Show Uses shortcuts explicitly require JEI. | No required dependency recorded in current catalog; verify exact file dependencies in CurseForge App before any future profile. Client/server environment is listed. | CurseForge labels the project Custom; its license panel states CC BY-NC-SA 4.0 for 1.16+ content. Treat its content as noncommercial; attribution/share-alike conditions apply to adaptations. | No generation changes. |
| **Better Statistics Screen** (MOD-000006) | Improves access to vanilla statistics. Its information surface may overlap Player Profiles, which is a separate identity/profile candidate, but the two are not proven duplicates. | Player/statistics UI only; no mob integration. | **Requires TCDCommons API** MOD-000059, exact Fabric 26.4 Release 5.11.0+fn-26.4, file 10160658. Client/server environment is listed. | Custom License; compiled binary redistribution is limited to CurseForge- or Modrinth-hosted modpacks. | No generation changes. |

### B. First-round additions

| Mod | Gameplay overlap / interaction | Entity and block compatibility | Dependencies and placement | License / distribution | World generation |
|---|---|---|---|---|---|
| **Mouse Wheelie** (MOD-000045) | Inventory sorting, refill, and scroll-transfer conveniences. Overlaps Traveler's Backpack workflow and Controlify navigation; it is not a second storage system. | Inventory/UI behavior only. Whether every Backpack screen/container is handled identically is unverified. | Fabric API; client-only. Check keybind and container-screen behavior. | Apache-2.0; retain required notices. | No generation changes. |
| **Traveler's Backpack** (MOD-000018) | Wearable storage and upgrades. Overlaps other backpack candidates, but is the preferred current backpack candidate. Optional recipe-viewer integration makes RRV/JEI relevant. Storage capacity/upgrades can reduce survival inventory pressure. | Adds an inventory/equipment item and backpack UI. Trinkets integration is optional; test equipment-slot behavior and multiplayer persistence. | **Exact mod file:** 11.5.2, Fabric 26.4 Release, file 10347005. **Required:** Fabric API and Forge Config API Port MOD-000058, file 10245114. **Optional:** RRV, JEI, REI, Trinkets and other integrations listed by the author. | LGPLv3. Author explicitly permits public/private modpacks; do not repost the JAR on other sites without permission or a link to the CurseForge page. | No new world generation documented. |
| **RightClickHarvest** (MOD-000047) | Crop-harvest convenience. Potential economy overlap with Pet Companions' Bee/Panda growth bonuses and Clutter/Ecologics crop, forage, or plant interactions. | Operates on supported crop blocks. Whether it recognizes Ecologics custom plants or every future crop is unknown; verify replant/tool rules. | **Requires JamLib** MOD-000052, Fabric 26.4 Release 2.3.3+26.4.x, file 10160456, plus Fabric API. Client/server; server installation required for multiplayer gameplay. | MIT; retain copyright and license notices. | No generation changes; affects harvesting of crops already present or planted. |
| **Pet Companions** (MOD-000065) | Main full-progression candidate. Overlaps Companion safety and Pet Status tracking, but those may be complementary. Silverfish mining, Allay collection, Bee/Panda farming, Villager discounts, Blaze smelting, and combat bonuses stack with other QoL/wildlife mechanics. | Documented progression roster is vanilla mobs. Clutter/Ambient/Ecologics/Friends&Foes tameables are not documented as progression companions. Keep guild mode ON: one companion out at a time, two-slot retinue, rank-based roster caps; guild mode OFF permits unlimited summons. | Fabric API, Fabric Loader, Java 25; both client and server. No separate library dependency recorded. | All Rights Reserved; author explicitly permits modpack inclusion through CurseForge or Modrinth. Do not rehost the JAR elsewhere. | Guild villages and sanctuaries add locations/structures or world content; exact generation frequency, biome placement, and save impact need confirmation. |
| **Friends&Foes** (MOD-000060) | Adds Mob Vote/vanilla-like creatures and related items/features. Crab overlaps Ecologics Coconut Crab ecologically; Moobloom/bees adds farming/ecology interaction; hostile encounters add pressure alongside Variants&Ventures and Repurposed Structures spawners. | Adds its own mobs (Crab, Moobloom, Glare, Iceologer, Wildfire, Illusioner, Mauler, Copper Golem, Tuff Golem, Rascal, Zombie Horse) and tame/breed/hostile behaviors. Pet Companions progression support for these entities is not documented. | Fabric API required; Mod Menu and YACL optional. Client/server. | CC BY-NC-ND 4.0. Author permits modpack use with credit/link back, subject to noncommercial/no-derivatives conditions. | Adds biome spawns and structures/encounters, including Iceologer Cabin, Wildfire Citadel, Illusioner Shack, and Copper Golem/Beekeeper village features. New chunks are relevant. |
| **Clutter: Bestiary** (MOD-000062) | Broad real/fantasy wildlife. Overlaps Ambient Creatures on capybara and penguin themes, Ecologics on penguin content, and resource loops through beaver log stripping, coati foraging, crop-growth effects, and butterfly elytra templates. | Nearly 20 entities across Overworld, Nether, and End; several are native tameables/breedables. These are not documented as Pet Companions progression targets. The 26.4 file restricts beaver stripping to natural trees rather than player-built log walls; whether Ecologics natural tree logs are recognized remains untested. | **Requires Architectury API** MOD-000067, Fabric 26.4 Release 23.2.3, file 10305251; Fabric API is in runtime_foundation. Trinkets is optional. Client/server. | MIT; retain notices. | Adds biome/dimension creature spawns; author says most mobs also spawn in several modded biome sets. No new structure set is documented. |
| **Repurposed Structures** (MOD-000030) | Exploration/structure variety. Structure and spawner population can combine with Friends&Foes and Variants&Ventures; desert/icy structure density can also combine with Ecologics. | Adds structures and spawners containing vanilla or modded mobs. 26.4 file notes Frostbite spawners in icy mineshafts/monuments/dungeons. | No required dependencies recorded. Server-side. | LGPLv3; retain notices and comply with redistribution requirements. | Major world-generation change: many vanilla-structure variants. Structure frequency, spacing, loot, and spawners matter. New chunks are relevant; explored chunks are not retroactively rebuilt. |
| **BetterDeco** (MOD-000021) | Adds furniture/decor blocks and recipes. RRV/JEI improve discovery; Jade may show block information. Could overlap later furniture additions, but none is in this shortlist. | Adds blocks/items; block-entity behavior and Jade display should be checked for supported furniture. No mob/companion integration. | No required dependency recorded. Client/server. | MIT; retain notices. | No structure or biome generation documented; decorative blocks are placed/crafted by players. |
| **Just Enough Items (JEI)** (MOD-000011) | Recipe/item lookup for BetterDeco, Traveler's Backpack, Pet Companions, Friends&Foes and other content. Functionally overlaps RRV; running both is unnecessary for the intended simple UI unless a specific use case justifies it. | Reads item/recipe registry and presents UI; no entity or spawn behavior. Confirm server recipe synchronization and modded recipe coverage. | No required dependency recorded. Exact Fabric 26.4 file 32.5.0.10, file 10326706, is **Beta**. UI is client-facing; project metadata lists Client & Server. | MIT; retain notices. | No generation changes. |

### C. Second-round / optional candidates

| Mod | Gameplay overlap / interaction | Entity and block compatibility | Dependencies and placement | License / distribution | World generation |
|---|---|---|---|---|---|
| **Companion** (MOD-000028) | Pet safety/recovery layer: portal following, chunk-unload recovery, low-health retreat, and friendly-fire protection. May complement Pet Companions, but could duplicate/override its recall/follow behavior. | Official Modrinth metadata lists server-side/singleplayer. Documented features target vanilla pets and leashed mobs; support for Pet Companions summons or Clutter/Ecologics tameables is not established. | No required library listed. Kiwi and Cloth Config are optional configuration helpers. Server-side/singleplayer; repository metadata should be corrected from its generic client/server label. | All Rights Reserved; no explicit public modpack permission was located in the reviewed source. Do not include in a public pack without permission. | No generation changes. |
| **Variants&Ventures** (MOD-000061) | Adds hostile variants/encounters. Overlaps Friends&Foes hostile mobs and Repurposed Structures spawner population; may make survival more dangerous than intended. | Adds or modifies hostile variant entities. Whether its conversion/variant rules affect Friends&Foes or other custom mobs is unknown. | No required library recorded for 26.4; YACL optional. Client/server. | CC BY-NC-ND 4.0; author permits modpack use with credit/link back, subject to noncommercial/no-derivatives conditions. | Alters hostile spawn/variant behavior and adds Frostbite/Parched spawners to Trial Chambers. |
| **Simple Zoom** (MOD-000034) | Zoom utility is redundant with multiple zoom options documented for Xaero's Minimap. Could also compete for a keybind with map/controller settings. | No entity or block changes. | No required dependency recorded. Client-only. | MIT; retain notices. | No generation changes. |
| **Not Enough Animations** (MOD-000037) | Player-action animation polish. Does not add progression or mob content. | Changes player animation presentation, not mob AI or tameable ownership. Confirm modded player models/skins and Sodium rendering. | No required dependency recorded. Client-only. | CurseForge labels the project Custom; the published tr7zw Protective License prohibits commercial advantage or monetary compensation and requires its copyright/permission notice. | No generation changes. |
| **AmbientSounds 6** (MOD-000039) | Environmental soundscape. Overlaps creature ambience supplied by Ambient Creatures, Ecologics, Clutter, and Friends&Foes; too many simultaneous sound layers could become noisy. | Does not alter mob AI. Whether it has dedicated sounds for each modded species is unknown. | No required dependency recorded. Client-only. Large file (about 80.9 MB in current catalog); measure memory/performance and volume balance. | LGPLv2.1; retain notices and comply with license. | No generation changes. |
| **Falling Leaves** (MOD-000049) | Cosmetic foliage particles. Could complement Ecologics' additional trees and Clutter's woodland wildlife; visual particle load may compound with other effects. | Particle rendering only. Whether every modded leaf block is recognized is unknown. | **Requires Cloth Config API** MOD-000053, Fabric 26.4 Release 26.4.173, file 10271452, plus Fabric API. Client-only. | MIT; retain notices. | No generation changes; particle effects are visual. |
| **Controlify** (MOD-000050) | Controller input/navigation. Overlaps input handling in Mouse Wheelie, Simple Zoom, map controls, backpack screens, and other GUI keybinds. | No entity/world changes. Check controller navigation across custom menus and recipe/backpack interfaces. | **Requires YACL** MOD-000054, Fabric 26.4 Release 3.9.12, file 10154149, plus Fabric API. Project lists client/server; verify which features require server placement. | LGPLv3; retain notices. | No generation changes. |
| **Better X-Ray** (MOD-000005) | Resource visibility changes survival balance. Overlaps cave/underground discovery from Xaero's Minimap and undermines intended resource exploration. | Client-side block visibility; no entity behavior. | No required library recorded. Client-only; author describes it as intended for singleplayer. | MIT; retain notices. | No generation changes; reveals existing blocks. Public-server use requires explicit permission. |
| **Experience Skills** (MOD-000008) | Adds player skill progression. Could layer with Pet Companions' pet progression and multiply combat/mining/farming advantages; overlaps Better Statistics Screen only at information/UI level. | Player attributes/progression, not pet entity progression. Exact attribute stacking with companion bonuses is unknown. | No required dependency recorded. Exact Fabric 26.4 file is Beta; client/server behavior and server enforcement need review. | MIT; retain notices. | No generation changes. |
| **Player Profiles** (MOD-000007) | Adds player identity/profile surface. Potentially complements Better Statistics Screen, but persistence/stat display duplication and privacy are unresolved. | Player data/profile system; no mob integration documented. | No required dependency recorded. Client/server. New/low-adoption project; investigate persistence, privacy, server authority, and unmodded-client access. | All Rights Reserved; distribution review required. | No generation changes. |
| **Ambient Creatures** (MOD-000063) | Smaller wildlife alternative. Overlaps Clutter on capybara and penguin themes, and Ecologics on penguins. Adding it to both would create avoidable duplicate ecological roles. | Four documented species: capybara, penguin, raccoon, owl. Raccoon/owl are WIP; raccoon chest behavior can leave a chest stuck open. Native taming does not imply Pet Companions progression. | No required dependencies recorded. Client/server. Exact 26.4 artifact is named 0.3.0-beta even though CurseForge labels its file type Release; treat maturity as Beta. | MIT; retain notices. | Adds passive wildlife spawns; no structure/worldgen system documented. |

### D. Additional candidates surfaced by Google AI

| Mod | Gameplay overlap / interaction | Entity and block compatibility | Dependencies and placement | License / distribution | World generation |
|---|---|---|---|---|---|
| **Reliable Recipe Viewer (RRV)** | Alternative to JEI. Has a specific optional Traveler's Backpack integration, making it a strong recipe-viewer candidate. Do not plan to install alongside JEI by default. | Reads item/recipe registry and presents UI; no mob/entity behavior. Confirm recipe coverage for BetterDeco, Backpack upgrades, Pet Companions, and Friends&Foes. | No dependencies listed on official Relations page. Exact Fabric 26.4 Release 9.0.4, file 10220937. Client/server metadata; recipe UI is client-facing. | MIT; retain notices. | No generation changes. |
| **Ecologics** | Adds vanilla-style biome content, food, trees, and animals. Overlaps Clutter/Ambient on penguins, Friends&Foes on coastal crab themes, All-in-One tree harvesting, and RightClickHarvest/companion farming/resource bonuses. | Adds Coconut Crabs, penguins, squirrels, camels/vanilla camel support, plants, food, wood sets, and related blocks. 26.4 release refines squirrel spawn variants, Coconut Crab hitboxes, and Penguin dimensions; it also adds an experimental Walrus that is not survival/standard-Creative accessible and may be incomplete. The 26.4 file limits beaver stripping to natural trees rather than player-built log walls; whether Ecologics natural tree logs are recognized remains untested. | No dependencies listed on official Relations page. Exact Fabric 26.4 Release 2.8.1, file 10294295. Client/server. | **Custom License:** source LICENSE marks common/Fabric/Forge resource directories All Rights Reserved and other repository files MIT. Do not infer the entire JAR/assets are freely redistributable from the MIT code portion; verify modpack distribution permission and asset terms. | Significant biome/world content: Coconut Trees on beaches; desert ruins/prickly pears; penguins and Thin Ice in snowy biomes; walnut trees/squirrels in plains; lush-cave additions; maple trees in forest variants. 26.4 notes say Fabric biome modifications are data-driven. It also documents a dispenser behavior override involving empty_bucket that may conflict with datapacks/mods using those files. The 26.4 file's experimental Walrus is not survival/standard-Creative accessible and is not guaranteed to be fully implemented. |
| **Pet Status** | Pet location/health/state dashboard. Complements Pet Companions and Companion rather than adding another progression loop. | Supports vanilla tamed animals, tamed horses/donkeys/mules, and compatible modded pets. The author does not name Pet Companions, Clutter, Ambient Creatures, or Ecologics as explicitly supported; entity recognition must be verified. Shows last-known data for unloaded chunks and does not force-load distant chunks. | **Requires Zero Lib 1.0.6+** (Fabric 26.4 Release file 10207247), **Architectury API** MOD-000067 (file 10305251), and Fabric API. Exact Fabric 26.4 Release 1.0.2, file 10258634; client and server both required. | All Rights Reserved, but the author explicitly permits free modpacks distributed through CurseForge or Modrinth. Rehosting elsewhere requires written permission. Zero Lib has its own ARR license; verify its distribution terms separately. | No generation changes; reads server-owned pet data and last-known positions. |

## 4. Pairwise and cross-system interaction matrix

This section records meaningful interactions among the 30 candidates. Unrelated pairs are not assigned artificial conflicts; the per-mod table identifies where no relevant interaction is documented.

| Pair / group | Interaction classification | Evidence and unresolved point | Planning treatment |
|---|---|---|---|
| Xaero's Minimap + Xaero's World Map | Documented complement | World Map's official description says it works with Minimap. | Treat as a coherent pair; review UI placement, waypoint sharing, fair-play/server rules, and map synchronization. |
| Xaero's Minimap + Simple Zoom | Feature redundancy | Minimap already has multiple zoom options. | Only keep Simple Zoom under consideration if it adds a capability the Minimap lacks. |
| Xaero maps + Better X-Ray | Gameplay/fairness overlap | Cave maps/entity/block visibility and X-ray both improve information access. | Resolve server policy and intended survival fairness; no technical incompatibility established. |
| All-in-One + Pet Companions | Progression/economy overlap | Silverfish grants mining speed; All-in-One automates connected ore/tree harvesting. | Evaluate whether the combined effort reduction trivializes resource gathering. |
| All-in-One + Ecologics | Custom-block interaction unknown | Ecologics adds tree/wood types; All-in-One advertises custom-block support. | Verify tree recognition, leaf/log boundaries, durability, and protection behavior for each Ecologics tree. |
| All-in-One + Clutter | Custom-block interaction unknown | Clutter's 26.4 beaver behavior targets natural trees, not player-built log walls. | Check whether TreeFeller triggers on beaver-stripped natural logs or interrupts beaver behavior. |
| Pet Companions + Experience Skills | Progression stacking | One progresses pets; the other progresses players. | Assess attribute/ability stacking, combat and resource power budget. |
| Pet Companions + Companion | Potential entity-hook overlap | Companion manages vanilla pet/leash recovery; Pet Companions has follow/recall/recovery behavior. | Verify custom entity recognition; check duplicate teleport, low-health retreat, recall loops, ownership and persistence. |
| Pet Companions + Pet Status | Potential complementary integration | Pet Status supports compatible modded pets and provides private last-known tracking. | Verify whether it recognizes Pet Companions summons and guild storage/retinue state. |
| Pet Companions + Clutter/Ambient/Ecologics/Friends&Foes | Entity/progression boundary | Pet Companions documents a vanilla-mob progression roster. Other mods add native tameables or creatures. | Until integration is proven, classify them as native tameables, not levelled Pet Companions. |
| Clutter + Ambient Creatures | Wildlife duplication | Both document capybaras and penguins. | Compare species/behaviors and spawn weights; do not assume both are needed. |
| Clutter + Ecologics | Wildlife and tree interaction | Clutter includes Emperor Penguins; Ecologics adds penguins. Clutter's 26.4 beavers target natural trees; Ecologics natural tree compatibility is not verified. | Check spawn density and exact custom-log stripping/TreeFeller interaction. |
| Ambient Creatures + Ecologics | Wildlife duplication | Both add penguin content. | Decide whether visual/behavioral differences justify duplicate penguin populations. |
| Friends&Foes + Ecologics | Coastal ecology overlap | Friends&Foes adds a Crab in beaches/mangroves; Ecologics adds Coconut Crabs on beaches. | Measure coastal spawn density, aggression, drops, and whether players perceive needless duplication. |
| Friends&Foes + Clutter | Aesthetic/ecology overlap | Moobloom and Mossbloom both add flower-themed creatures, but are different concepts/entities. | Review whether the visual roster remains coherent rather than overly whimsical. |
| Friends&Foes + Repurposed Structures | Documented optional integration; 26.4 gap | Official compatibility mod adds Copper Golems and Beekeepers to RS villages. Latest verified compatibility-mod file is 26.2, not 26.4. | The two main mods may still run together, but do not claim the village integration exists for 26.4. |
| Friends&Foes + Variants&Ventures | Hostile-mob interaction unknown | Both add/alter mobs and encounter difficulty. | Verify whether variant rules affect only vanilla spawns or also Friends&Foes entities; compare hostile counts and drops. |
| Variants&Ventures + Repurposed Structures | Cumulative spawner pressure | Variants&Ventures adds Frostbite/Parched spawners to Trial Chambers; Repurposed Structures adds Frostbite spawners in some icy structures. | Compare encounter frequency, mob caps, difficulty, and loot. These are different structure families, not evidence of duplicate structure registries. |
| Ecologics + Repurposed Structures | Structure density overlap | Ecologics adds desert ruins; Repurposed Structures adds many vanilla-structure variants. | Measure desert structure spacing, frequency, loot density, and new-chunk generation. |
| Ecologics + RightClickHarvest | Crop/block interaction unknown | Ecologics adds plants/food and custom blocks; RightClickHarvest targets supported crop blocks. | Verify which Ecologics plants are supported crops and whether right-click harvesting/replanting is appropriate. |
| Clutter + RightClickHarvest/Pet Companions | Farming/economy overlap | Clutter includes crop-growth/foraging effects; Pet Companions adds Bee/Panda growth bonuses; RightClickHarvest reduces harvest effort. | Measure combined growth rate, harvest yield, replanting, and whether farming becomes trivial. |
| Traveler's Backpack + RRV | Documented optional integration | Backpack lists RRV as an optional dependency/integration. RRV has no required dependencies of its own. | Verify integration and that Backpack recipes/upgrades appear correctly. |
| Traveler's Backpack + JEI | Documented optional integration | Backpack lists JEI as an optional dependency/integration. | Confirm which recipe viewer is chosen; avoid duplicate UI by default. |
| RRV + JEI | Functional duplication | Both are recipe/item viewers. RRV has a 26.4 Fabric Release 9.0.4/file 10220937 and no required dependencies; JEI's exact 26.4 Fabric file is Beta. | Prefer RRV first; choose JEI instead if Jade's JEI-specific recipe/usage shortcuts are essential. Do not select both by default. |
| Traveler's Backpack + Mouse Wheelie | Inventory workflow overlap | Backpack adds its own storage UI; Mouse Wheelie adds inventory sorting/transfer conveniences. | Verify Mouse Wheelie behavior inside Backpack storage and upgrade screens. |
| Traveler's Backpack + Controlify | Input/UI interaction | Controller navigation must handle backpack slots and upgrade screens. | Check focus navigation, tooltips, keybinds, and mouse-only interactions. |
| Mouse Wheelie + Controlify | Input overlap | Scroll/transfer actions and controller navigation share inventory UI surfaces. | Check unintended transfers and keybind collisions. |
| BetterDeco + RRV/JEI | Functional synergy | Furniture adds blocks/recipes; a recipe viewer exposes those recipes. | Measure recipe completeness and whether the content justifies a viewer. |
| Better Statistics Screen + Player Profiles | UI/data overlap | One enhances vanilla statistics; the other investigates player identity/profile. | Determine whether Player Profiles duplicates statistics, where data persists, and privacy/access controls. |
| Jade + modded mobs/BetterDeco | UI integration checkpoint | Jade displays supported block/entity information. Its Show Recipes and Show Uses shortcuts explicitly require JEI. | Verify custom entity/furniture data; RRV support for Jade's shortcuts is not documented. If those shortcuts are required, JEI may be preferred despite its Beta file. |
| AmbientSounds + wildlife mods | Audio overlap | Clutter, Ambient Creatures, Ecologics, and Friends&Foes add creatures and/or sounds. | Verify dedicated sounds per species and whether the overall soundscape becomes repetitive or too loud. |
| Falling Leaves + Ecologics/Clutter | Rendering integration checkpoint | New tree/leaf blocks meet a client particle effect. | Verify custom leaf-block particle coverage and Sodium rendering/performance. |
| Sodium + visual/animation mods | Rendering integration checkpoint | Sodium is the client renderer foundation; Falling Leaves and Not Enough Animations change visual output. | Check model/particle rendering, culling, and performance; no hard conflict established. |
| Controlify + maps/Jade/zoom/recipe UI | Input/UI integration checkpoint | Controller navigation must cover multiple overlays and screens. | Check keybind collisions, focus traps, text entry, map movement, and menu accessibility. |

## 5. Dependency closure and distribution notes

Known required libraries for the current matrix are below. Fabric API is the common runtime foundation and is not repeated as a gameplay mod.

| Dependency | Exact Fabric 26.4 evidence | Required by | License / note |
|---|---|---|---|
| Fabric API | 0.169.4+26.4, file 10273003 | Runtime foundation; Pet Companions, Traveler's Backpack, RightClickHarvest, Friends&Foes, Clutter, Controlify, Falling Leaves, Pet Status | Apache-2.0; retain notices. |
| TCDCommons API | 5.11.0+fn-26.4, file 10160658 | Better Statistics Screen | Custom License; compiled binary redistribution only in CurseForge/Modrinth-hosted modpacks. |
| Forge Config API Port | v26.4.2, file 10245114 | Traveler's Backpack | MPL-2.0. Despite its name, the listed dependency file is a Fabric build. |
| JamLib | 2.3.3+26.4.x, file 10160456 | RightClickHarvest | MIT. |
| Architectury API | 23.2.3, file 10305251 | Clutter: Bestiary and Pet Status | LGPLv3. |
| YetAnotherConfigLib (YACL) | 3.9.12, file 10154149 | Controlify; optional configuration support for Friends&Foes and Variants&Ventures | LGPLv3. |
| Cloth Config API | 26.4.173, file 10271452 | Falling Leaves; optional Companion configuration UI | LGPLv3. |
| Zero Lib (MOD-000073) | 1.0.6, file 10207247 | Pet Status (MOD-000072) | All Rights Reserved. Verify its own distribution permission; do not assume Pet Status permission automatically covers this separate library. |

Additional optional relations if those integrations are wanted: Trinkets for Traveler's Backpack/Clutter; Mod Menu for Friends&Foes; Kiwi and Cloth Config for Companion. These are not all mandatory for the core feature set and should not be added automatically.

## 6. World-generation and save-impact matrix

| Mod | World / biome / structure impact | Existing-world implication |
|---|---|---|
| Xaero's Minimap / World Map | Reads and displays explored terrain; no generation changes. | Existing map data and explored chunks are the relevant data. |
| All-in-One VeinMiner & TreeFeller | No generation; changes harvesting of generated/placed blocks. | Can affect existing trees/ores when mined; test protection and block boundaries. |
| Sodium / Lithium / Jade / Better Statistics Screen | No generation. | Performance/UI changes; preserve backups before any future combined runtime. |
| Mouse Wheelie / Backpack / RightClickHarvest / BetterDeco / JEI / RRV | No new terrain/structure generation documented. Backpack/decoration/farming add items or blocks. | Inventory, placed blocks, and crop state matter; no world reset is implied by documented features. |
| Pet Companions | Guild villages/sanctuaries and related content are documented, but exact natural generation rules need confirmation. | Check generated guild content and companion records in a disposable world; do not test on a valued save. |
| Friends&Foes | Mob spawns plus several structures/encounters, including Illusioner Shack, Iceologer Cabin, Citadel, and village features. | Structures/spawns are relevant to new chunks; confirm old-world behavior and loot/spawner balance. |
| Clutter: Bestiary | Creature spawns across Overworld, Nether, and End; author says many also spawn in several modded biome sets. No new structure set documented. | Existing generated chunks may not gain newly added natural spawns; compare old/new chunks if relevant. |
| Repurposed Structures | Large structure-generation expansion; includes spawner/loot/structure changes. | New structures are expected in new chunks; do not promise retroactive structures in explored areas. |
| Variants&Ventures | Hostile variant/spawn behavior and Trial Chamber spawner additions. | Existing structures may not be rewritten; test existing and newly generated Trial Chambers. |
| Ambient Creatures | Passive wildlife spawns. | New natural spawn behavior needs old/new chunk comparison. |
| Ecologics | Beach Coconut Trees, desert ruins/prickly pears, snowy penguins/Thin Ice, plains walnut trees/squirrels, lush-cave additions, maple trees and related blocks/food. | Significant biome content. Test a fresh world and new chunks; 26.4 uses data-driven biome modifications. Check datapack interactions, especially documented empty_bucket dispenser behavior. |
| Pet Status / RRV / Simple Zoom / Not Enough Animations / AmbientSounds / Falling Leaves / Controlify / Better X-Ray / Experience Skills / Player Profiles / Companion | No world generation documented. | Save/persistence still matters for server/player/pet data; no terrain reset is implied. |

### Specific world-generation gates

- **Friends&Foes + Repurposed Structures:** the official compatibility mod adds Copper Golems and Beekeepers to RS villages, but the latest exact file found is for Minecraft 26.2. The old datapack is for 1.20.4. No exact 26.4 Fabric compatibility add-on was found. Do not list that village integration as available for 26.4.
- **Repurposed Structures + Variants&Ventures:** both introduce Frostbite-related spawner encounters in different structure families. Measure hostile density and spawner balance.
- **Repurposed Structures + Ecologics:** both add structures/content in some overlapping biomes, especially deserts. Measure structure spacing and loot frequency.
- **Clutter + Ecologics + Ambient Creatures:** measure wildlife population by biome and dimension; avoid treating overlapping penguins/capybaras as automatically additive value.
- **Ecologics dispenser behavior:** the 26.4 file notes a bucket-placement behavior for maple spiles that overrides the default empty_bucket behavior and may conflict with datapacks/mods using those files. Keep this as an explicit datapack interaction gate.

## 7. Licensing and distribution risk register

This is a source/permission review, not legal advice. The modpack's own license does not relicense third-party mods.

### Highest-priority permission checks

1. **All Rights Reserved with no explicit author pack statement located:** Companion, Player Profiles and other deferred ARR candidates. Keep them out of a cross-platform release until the applicable platform route or explicit permission is confirmed.
2. **All Rights Reserved with platform-specific permission:** Pet Companions and Pet Status permit free modpacks through CurseForge/Modrinth; no off-platform JAR rehosting. Zero Lib has its own ARR license and needs a separate permission check.
3. **All Rights Reserved / manifest-only or review required:** All-in-One VeinMiner & TreeFeller and Xaero's mods. Do not rehost binaries. Review each author's current modpack conditions.
4. **Custom resource/code split:** Ecologics' source license marks common/Fabric/Forge resource directories All Rights Reserved and other repository files MIT. Do not treat the entire binary/assets as MIT.
5. **Noncommercial custom licenses:** Jade's 1.16+ content is CC BY-NC-SA 4.0; Not Enough Animations uses the tr7zw Protective License; Friends&Foes and Variants&Ventures use CC BY-NC-ND 4.0. Respect attribution, noncommercial, share-alike/no-derivatives conditions as applicable.
6. **Custom platform-limited license:** Better Statistics Screen/TCDCommons API allow compiled binary redistribution only in CurseForge/Modrinth-hosted packs.
7. **Other copyleft/custom licenses:** LGPLv2.1/LGPLv3, MPL-2.0, PolyForm Shield, and other custom licenses require their notices and exact conditions to be respected.

See [DISTRIBUTION-REVIEW.md](DISTRIBUTION-REVIEW.md) for the complete candidate-by-candidate permission register and CurseForge/Modrinth packaging rules. No public distribution decision is made by this matrix. Every third-party license remains independently authoritative.

## 8. Data-quality corrections and source evidence

### Corrections surfaced by this matrix

- **Companion environment:** official CurseForge metadata lists client/server, while the Modrinth project metadata has described it as server-side/singleplayer. Do not hard-code a single placement from generic metadata; verify the exact 26.4 file's instructions and test client/server behavior.
- **Pet Status (MOD-000072) is a real 26.4 Fabric candidate:** exact Release 1.0.2, file 10258634. It requires Architectury API (MOD-000067) and Zero Lib (MOD-000073); Fabric API remains the separate runtime foundation. The 26.4 file release notes require Zero Lib 1.0.6+; its Pet Companions summon recognition remains unverified.
- **RRV (MOD-000070) is a real 26.4 Fabric Release:** 9.0.4, file 10220937, MIT, no required dependencies on its Relations page. It is now a canonical Possible record and remains an advisory first-test candidate, not an owner-approved selection. Traveler's Backpack lists RRV as an optional integration. Jade's recipe/usage shortcuts explicitly require JEI; RRV compatibility with those shortcuts is not documented.
- **Ecologics (MOD-000071) is a real 26.4 Fabric Release:** 2.8.1, file 10294295, no dependencies on its Relations page. It is now a canonical Possible record; the custom resource/code license split remains a distribution gate. Its custom resource/code license split needs explicit distribution review.
- **Clutter's species list includes Emperor Penguins.** Ecologics adds Penguins and Ambient Creatures also adds Penguins; this is a real thematic/spawn overlap, even though the entities are not proven to share registry IDs.
- **Friends&Foes adds a Crab in beaches/mangrove swamps; Ecologics adds Coconut Crabs on beaches.** Treat this as coastal ecological overlap, not a proven technical entity-ID conflict.
- **Repurposed Structures + Friends&Foes compatibility:** an official integration add-on exists, but the latest verified version found is 26.2, not 26.4.
- **JEI vs RRV:** both are recipe viewers. RRV has a 26.4 Release; JEI's exact 26.4 Fabric file is Beta. This is a maturity difference, not a final selection.

### Canonical record reconciliation — 2026-12-17

The three previously supplemental candidates now have permanent Possible records: RRV, Ecologics and Pet Status. Zero Lib has its own dependency-only record. The full explanatory list is in [MOD-INVENTORY.md](MOD-INVENTORY.md). No selection or installation status changed.

### Official source register

- [Xaero's Minimap](https://www.curseforge.com/minecraft/mc-mods/xaeros-minimap)
- [Xaero's World Map and modpack conditions](https://www.curseforge.com/minecraft/mc-mods/xaeros-world-map)
- [Sodium 26.4 Fabric file](https://www.curseforge.com/minecraft/mc-mods/sodium/files/10150741)
- [Traveler's Backpack dependency relations](https://www.curseforge.com/minecraft/mc-mods/travelers-backpack-fabric/relations/dependencies)
- [Pet Companions](https://www.curseforge.com/minecraft/mc-mods/pet-companions)
- [Friends&Foes](https://www.curseforge.com/minecraft/mc-mods/friends-and-foes)
- [Friends&Foes / Repurposed Structures compatibility mod](https://www.curseforge.com/minecraft/mc-mods/repurposed-structures-friends-and-foes-compat-mod)
- [Clutter: Bestiary](https://www.curseforge.com/minecraft/mc-mods/clutterbestiary)
- [Repurposed Structures 26.4 Fabric file](https://www.curseforge.com/minecraft/mc-mods/repurposed-structures-fabric/files/10325632)
- [Variants&Ventures 26.4 Fabric file](https://www.curseforge.com/minecraft/mc-mods/variants-and-ventures/files/10323075)
- [Ambient Creatures](https://www.curseforge.com/minecraft/mc-mods/ambient-creatures)
- [Ecologics 26.4 file](https://www.curseforge.com/minecraft/mc-mods/ecologics/files/10294295)
- [Ecologics source license](https://github.com/samedifferent/Ecologics/blob/1.19-crossplatform/LICENSE)
- [RRV 26.4 Fabric file](https://www.curseforge.com/minecraft/mc-mods/rrv/files/10220937)
- [Pet Status 26.4 Fabric file](https://www.curseforge.com/minecraft/mc-mods/pet-status/files/10258634)
- [Pet Status dependency relations](https://www.curseforge.com/minecraft/mc-mods/pet-status/relations/dependencies)
- [Zero Lib 26.4 Fabric file](https://www.curseforge.com/minecraft/mc-mods/zero-lib/files/10207247)
- [Companion official project](https://modrinth.com/mod/companion)

## 9. Planning conclusions — not selections

The matrix supports these conclusions without selecting any mod:

- Keep the current seven-mod core unchanged while researching.
- Treat Pet Companions as the only documented full progression system under consideration; Companion and Pet Status are separate support/visibility layers whose custom-entity support is unverified.
- Compare Clutter and Ambient Creatures rather than assuming both are needed. Ecologics is a broader biome-content candidate and must be evaluated for its penguins, Coconut Crabs, trees, ruins, and custom license.
- Treat Friends&Foes, Variants&Ventures, Repurposed Structures, and Ecologics as a combined world/ecology design problem, not four independent additions.
- Keep one recipe viewer under consideration. RRV currently has stronger 26.4 maturity evidence; JEI remains an alternative, not an additional requirement.
- Do not promote any candidate to Confirmed or Denied based on this document.

## 10. Authorization boundary

- Research and planning only.
- No mods installed.
- No CurseForge profile changed.
- No runtime tests or test worlds created.
- No candidate selected or promoted to Confirmed/Denied.
- No canonical mod decision changed.
- No main merge, release, or public distribution authorized.

The next planning step is to resolve the design choices raised by this matrix. Runtime testing requires separate explicit authorization for a disposable profile.
