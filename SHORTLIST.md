# Vanilla Plus ModPack — Recommended Shortlist

**Research checkpoint:** 2026-12-16  
**Target:** Minecraft 26.4 · Fabric  
**Status:** Advisory recommendation only. No mod is confirmed, installed, configured or combined-tested. The seven-mod owner-selected core remains unchanged.

**Design references:** [Six-area design resolution](DESIGN-RESOLUTION.md) · [30-candidate interaction matrix](INTERACTION-MATRIX.md) · [Distribution and license review](DISTRIBUTION-REVIEW.md). All are planning recommendations; no mod selection or testing authorization.

## Pack identity

Vanilla Plus should remain recognizably Minecraft, but it may include a deliberate RPG layer—especially for companion progression, exploration and creature discovery. Favor coherent systems with meaningful depth. Avoid progression that trivializes survival, unlimited pet armies, excessive storage/automation, unrelated fantasy rosters and uncontrolled combat power creep. The creature roster should balance believable wildlife with imaginative Minecraft-style creatures.

## Recommended first-test shortlist

These are the additions I recommend evaluating first, not installing blindly.

| Area | Mod | Why it earns a place | Main gate |
|---|---|---|---|
| Inventory | **MOD-000045 Mouse Wheelie** | Lightweight client-side sorting and item-transfer conveniences; less intrusive than a full inventory suite. | Test keybinds and public-server rules. |
| Backpacks | **MOD-000018 Traveler's Backpack** | Wearable storage with configurable abilities/upgrades; latest 26.4 Fabric Release is 11.5.2/file 10347005; author permits public/private modpacks. | Test a storage-focused config, capacity, recipes, death behavior and persistence; required Forge Config API Port is file 10245114. |
| Farming | **MOD-000047 RightClickHarvest** | Small crop-harvesting convenience rather than a new farming economy. | Requires JamLib and server installation; test replanting/tool rules. |
| Pet progression | **MOD-000065 Pet Companions** | Primary full companion-progression candidate: unlock challenges, levels, species talents, training, retinue, expeditions and guild/sanctuary progression. | File metadata confirms 26.4; use Java 25 and both client/server. Test guild caps, sanctuaries, high-impact abilities and server persistence. |
| Mob Vote content | **MOD-000060 Friends&Foes** | The strongest recognizable Minecraft-style mob expansion: restores forgotten Mob Vote concepts and adds related vanilla-like features. | Includes hostile encounters/structures; check spawn balance and CC BY-NC-ND noncommercial conditions. |
| Wildlife | **MOD-000062 Clutter: Bestiary** | Preferred first wildlife candidate: broad real-and-fantasy ecosystem. | Exact 26.4 file has low adoption; test spawn density, AI, tameable abilities and Architectury dependency. MOD-000063 Ambient Creatures is the fallback. |
| World generation | **MOD-000030 Repurposed Structures** | Later optional structure expansion, not part of the first content pass. | Defer until Pet Companions guild villages and Friends&Foes structures are measured; compare against Ecologics separately. |
| Decoration | **MOD-000021 BetterDeco** | The clearest restrained furniture/decoration fit; 100+ furniture pieces. | Review palette, recipe costs, block count and survival balance. |
| Controller | **MOD-000050 Controlify** | First controller-support candidate; exact 26.4 Fabric Release 4.1.0/file 10208808 supports Xbox and modded GUI navigation. | Requires YACL 3.9.12/file 10154149 and Fabric API. Test inventory, Backpack, recipe viewer, maps and text entry. |
| Recipe discovery | **Reliable Recipe Viewer (RRV)** | Preferred first recipe-viewer test: 26.4 Fabric Release 9.0.4/file 10220937, MIT, no required dependencies; Traveler's Backpack lists it as an optional integration. | Test recipe coverage. Jade's built-in recipe/usage shortcuts explicitly require JEI, so use JEI 32.5.0.10/file 10326706 (Beta) instead if those shortcuts are essential. Never run both by default. |

**My wildlife recommendation:** Clutter: Bestiary first, Ambient Creatures as fallback. Clutter better matches the approved balanced real/fantasy mix and its 26.4 release includes ecology/AI fixes, but its exact file has low adoption and must be stress-tested. Ambient is smaller but its 26.4 artifact is Beta-named; the detailed author guide lists four species (capybara, penguin, raccoon, owl), with raccoon/owl WIP and only penguins/owls making sounds. Test them separately and choose one for the initial combined ecosystem.

## Optional second-pass candidates

**Worldgen budget:** the first pass should rely on content-specific structures from Pet Companions and Friends&Foes. Defer Repurposed Structures and Ecologics; if more worldgen is desired later, test one at a time, not together.

| Mod | Why it stays optional | Why it is not in the first-test shortlist |
|---|---|---|
| **MOD-000028 Companion** | Conditional pet-safety/conflict-test only if Pet Companions leaves a measured gap. | Not a second progression system; entity recognition/overlap is unverified and All Rights Reserved distribution permission is unresolved. |
| **MOD-000061 Variants&Ventures** | Compact, configurable, biome-appropriate hostile variants. | Adds combat pressure and encounter variation; test only after the base mob layer. |
| **MOD-000034 Simple Zoom** | Small client-side convenience with little gameplay impact. | Useful but not essential to the pack identity. |
| **MOD-000037 Not Enough Animations** | Focused player-action animations rather than a broad visual overhaul. | Cosmetic; custom-license review required. |
| **MOD-000039 AmbientSounds 6** | Strong environmental ambience option. | Large 80.9 MB file; compare audio balance and performance. |
| **MOD-000049 Falling Leaves** | Focused foliage atmosphere. | Purely cosmetic; skip if the pack already has enough visual effects. |
| **MOD-000050 Controlify** | First controller-support candidate to test. | Controller usability is a first-pass UX gate; exact GUI coverage and keybinds still need runtime testing. |
| **MOD-000005 Better X-Ray** | Retain only as the previously owner-approved optional utility. | Never default-enabled; public-server use requires explicit permission. |
| **MOD-000008 Experience Skills** | Retain as the previously owner-approved optional experiment. | Beta and changes vanilla progression; do not include without a separate balance test. |
| **MOD-000007 Player Profiles** | Retain as the existing investigation candidate. | Persistence, privacy, server requirements and low early adoption remain unresolved. |

## Pet-system recommendation — full companion progression

The owner has selected **B — full companion progression**. Pet Companions is the primary test candidate; no individual mod is Confirmed.

### Primary candidate: Pet Companions (MOD-000065)

- Exact Fabric 26.4 Release 1.3.0, file 10148691.
- The file metadata explicitly identifies 26.4/Fabric/Release. The project description's Requirements paragraph is stale and still says 26.3 or 26.2. Treat this as a documentation defect, not as absence of a 26.4 file.
- Requirements list Java 25, Fabric Loader and Fabric API; the mod is required on both client and server. Runtime compatibility still needs a clean test.
- Vanilla mobs only are documented as progression companions. Do not promise automatic progression for modded tameables.
- Levels 1–100, ten-level seals, item/XP tributes, species talents/training, expeditions, orders, guild ranks, guild villages, sanctuaries and lending create a substantial RPG loop.

**Important roster correction:** with guild mode ON, the two-slot retinue keeps one companion out at a time; it is not a two-pet total cap. Guild ranks allow 2/4/8/14/22/unlimited owned companions. With guild mode OFF, there are no limits and every companion can be summoned anywhere. That unbounded mode is not acceptable for the intended pack: keep guild mode ON. Sanctuaries can hold up to three companions; lending and expeditions add more entity/state interactions. Test all limits and simultaneous entity counts.

**Balance gates:** test Silverfish mining speed (+7 at level 100 on top of Efficiency), Blaze ore smelting/fire-lava rescue, Villager discounts/trades, Allay item/XP collection, Bee/Panda crop growth, Piglin Brute bartering/combat, Enderman reach/projectile avoidance/void rescue, Warden detection/immunities and Wither Skeleton lifesteal/Wither damage.

[Official Pet Companions page](https://www.curseforge.com/minecraft/mc-mods/pet-companions) · [Exact 26.4 file](https://www.curseforge.com/minecraft/mc-mods/pet-companions/files/10148691).

### Vanilla progression versus modded wildlife

- Pet Companions: its documented vanilla-mob roster receives levels, unlocks, talents and guild progression.
- Clutter/Ambient animals: retain their own native taming, breeding and behaviors unless explicit compatibility is proven.
- A red panda, coati, capybara, raccoon or owl is not automatically a Pet Companions progression companion.
- Test one representative modded tameable from each wildlife option to confirm the boundary; do not claim integration in advance.

### Companion (MOD-000028) — conditional conflict test only

Not part of the default first-test shortlist and not a second progression system. First test Pet Companions alone. Only investigate Companion if a specific safety gap remains (portal/chunk-unload recovery or friendly-fire protection). Verify whether it recognizes Pet Companions entities before attempting a combined test. All Rights Reserved; no explicit public modpack distribution permission was located.

### Alternative: Mochi Pets (MOD-000068) — blocked

Mochi Pets is a different model: one distinctive red-panda-like companion with personality, breeding, a home, bonding, levels 1–30, commands and abilities. Its 26.4 Fabric Release is 0.34.2+26.4, Modrinth version ID `6dqcgr9r`. It also adds flight/morph forms, combat abilities, ore sensing, whole-vein/whole-tree mining and a 54-slot backpack. Those powers overlap MOD-000013 and MOD-000018. More importantly, it requires GeckoLib, whose exact Fabric 26.4 file is Alpha 5.6-alpha-1 (MOD-000069); its All Rights Reserved license also has no explicit modpack permission in the reviewed source. Do not test until dependency maturity and distribution rights are resolved. [Official Mochi Pets page](https://modrinth.com/mod/adorable-mochi-pets).

### Other pet alternatives

- **Tame Every Mob (MOD-000064):** keep as a secondary alternative, not an automatic rejection for being RPG-like. It allows hostile/powerful mob taming, ride upgrades, equipment, storage pockets and recall; its scope is broad and All Rights Reserved with no explicit modpack permission located.
- **[CMSJ] Pets (MOD-000066):** blocked from multiplayer testing; Beta and author says only singleplayer testing has been performed. Adds 60+ mobs, skill trees, item production and mounts.
- **Pets Mod:** screened but not cataloged as a progression candidate because it is client-side cosmetic pet display, not a persistent server-authoritative companion system.

## Extra-mob recommendation — balanced realistic and fantasy mix

The owner selected a balanced mixture of real-world wildlife and Minecraft-style/fantasy creatures. Test these layers separately:

- **Friends&Foes (MOD-000060):** first Mob Vote/vanilla-like creature layer. 5.0.8, Fabric 26.4 Release file 10321930. Adds Copper Golem, Crab, Glare, Moobloom, Iceologer, Rascal, Tuff Golem, Wildfire, Illusioner and Zombie Horse, with related features. CC BY-NC-ND 4.0; author permits modpack use with credit/link back, subject to noncommercial/no-derivatives terms.
- **Clutter: Bestiary (MOD-000062):** preferred wildlife candidate, combining 20+ real animals and magical/whimsical species across dimensions; several are tameable. 1.2.3 Fabric 26.4 Release file 10341614; requires Architectury API MOD-000067. Its 26.4 ecology/AI fixes make it worth testing, but exact-file adoption is low (43 downloads at check time); measure spawn density and gameplay effects.
- **Ambient Creatures (MOD-000063):** fallback smaller wildlife layer. The detailed author guide lists capybara, penguin, raccoon and owl despite a stale three-mob header. 26.4 file 10146660 is named `0.3.0-beta` even though CurseForge labels its file type Release; raccoon/owl are WIP and only penguins/owls currently make sounds.
- **Variants&Ventures (MOD-000061):** later hostile-variant layer, not part of the initial passive-wildlife comparison. 1.0.31 Fabric 26.4 Release file 10323075; configurable and no required library.

Test Clutter and Ambient Creatures separately. Clutter is preferred; Ambient is fallback. Do not combine both by default because of capybara overlap and cumulative spawn density. Then test Friends&Foes with the selected wildlife layer. Add Variants&Ventures only after the baseline mob mix passes.

## Reason for retaining or excluding every cataloged mod project

"Not shortlisted" means not recommended for the first pack; it does not mark the canonical record Denied. All records remain Possible until the owner decides otherwise.

| ID | Mod | Recommendation | Reason |
|---|---|---|---|
| MOD-000001 | Xaero's Minimap | Keep in proposed core | Owner-selected navigation feature; compact, familiar map/waypoint utility. |
| MOD-000002 | Xaero's World Map | Keep in proposed core | Complements the minimap with a full-screen explored-world map; not a duplicate feature. |
| MOD-000003 | Tree Harvester | Not shortlisted | Separate tree-only alternative; the combined All-in-One candidate already covers the chosen harvesting direction. |
| MOD-000004 | Ore Harvester | Not shortlisted | Separate vein-mining alternative; the combined All-in-One candidate already covers the chosen direction. |
| MOD-000005 | Better X-Ray | Optional only | Owner-approved optional utility, but changes resource discovery and is prohibited on servers without explicit permission. |
| MOD-000006 | Better Statistics Screen | Keep in proposed core | Directly supports the requested individual statistics experience; requires TCDCommons API. |
| MOD-000007 | Player Profiles | Investigate only | Potentially useful identity/profile layer, but persistence, privacy, server behavior and low early adoption remain unverified. |
| MOD-000008 | Experience Skills | Optional experiment | Owner-approved optional idea, but the 26.4 build is Beta and skills alter vanilla progression/balance. |
| MOD-000009 | Tab Info | Not shortlisted | Statistics overlap with Better Statistics Screen and it is server-side; no distinct need for the first pack. |
| MOD-000010 | Sodium | Keep in proposed core | Client rendering/performance foundation. |
| MOD-000011 | Just Enough Items (JEI) | Optional recipe-viewer shortlist | Exact Fabric 26.4 Beta 32.5.0.10/file 10326706; BetterDeco, Traveler's Backpack, Pet Companions and Friends&Foes make recipe lookup worth testing. Actual combined recipe count remains unmeasured. |
| MOD-000012 | Collective | Dependency only | No independent gameplay value; include only if a selected mod requires it. |
| MOD-000013 | All-in-One VeinMiner & TreeFeller | Keep in proposed core | Matches the owner's combined instant tree/vein direction. Keep shovel excavation off and test durability, activation and protection. |
| MOD-000014 | Lithium | Keep in proposed core | Game-logic optimization complements Sodium's rendering focus. |
| MOD-000015 | Jade | Keep in proposed core | Useful block/entity information HUD without adding a progression system. |
| MOD-000016 | Inventory Management | Not shortlisted | More extensive and server-dependent than needed; Mouse Wheelie is the lighter client-side option. All Rights Reserved. |
| MOD-000017 | Packed Up | Backup backpack option | Straightforward storage, but its two required SuperMartijn642 libraries are All Rights Reserved; Traveler's Backpack has a clearer permission path. |
| MOD-000018 | Traveler's Backpack | Preferred backpack candidate | Wearable storage with configuration options and explicit author permission for private/public modpacks; test disabling special abilities/upgrades and survival capacity. |
| MOD-000019 | Backpacks OG | Not shortlisted | Up to 216 slots and a large fluid tank undermine intended survival inventory limits. |
| MOD-000020 | Effortless Structure | Not shortlisted | Shape building and clipboard/copy tools can bypass survival resource costs and claims; too much for the first pass. |
| MOD-000021 | BetterDeco | Shortlist | Most coherent vanilla-style furniture/decoration option; still review recipes and block count. |
| MOD-000022 | CivicCraft Furniture | Not shortlisted | Very new/low adoption; style and recipe footprint are not established enough for the first pack. |
| MOD-000023 | Chiseleded OG | Not shortlisted | 2,200+ decorative variants are a large catalog expansion and add unnecessary block/recipe bloat. |
| MOD-000024 | MDM (Modern Decorations Mod) | Not shortlisted | Modern aesthetic clashes with the vanilla style; overlaps decoration mods and is All Rights Reserved. |
| MOD-000025 | Croptopia | Not shortlisted | Hundreds of food/crop additions are a content overhaul, not a small Vanilla+ farming improvement; exact file evidence also needs refresh. |
| MOD-000026 | Farming for Blockheads | Not shortlisted | Market, feeding troughs and automation introduce a larger farming/economy system; requires Balm. |
| MOD-000027 | TONI's Farming Expansion | Not shortlisted | Watering, sprinklers, grow lamps and harvesters are an automation suite; very new and low adoption. |
| MOD-000028 | Companion (Fabric) | Conditional conflict-test only | Test only if Pet Companions leaves a measured safety gap; no documented entity integration and public modpack permission unresolved. |
| MOD-000029 | Mob Breeder | Not shortlisted | 26.4 file is Beta and automates animal breeding; risks mob-cap and survival-balance issues. |
| MOD-000030 | Repurposed Structures | Shortlist | Additive structure variety preserves the familiar world; server-side and new structures generate in new chunks. |
| MOD-000031 | ReTerraForged: From the Ashes | Not shortlisted | Full terrain/world-generation overhaul; new-world-only and creates upgrade/preset compatibility concerns. |
| MOD-000032 | Better World Generation | Not shortlisted | Very immature 26.4 candidate with negligible exact-file adoption; not a safe foundation for the first world. |
| MOD-000033 | Countered's Terrain Slabs | Hold for later | Small building enhancement, but new 26.4 file has low adoption and adds another block family. |
| MOD-000034 | Simple Zoom | Optional | Useful small client-side convenience; not essential to the pack identity. |
| MOD-000035 | Control Freak | Not shortlisted | New/low-adoption control utility and overlaps Controlify's input customization. |
| MOD-000036 | Tactile | Not shortlisted for first pass | Broad sound/animation/particle suite overlaps several focused candidates and its exact 26.4 adoption is still low. |
| MOD-000037 | Not Enough Animations | Optional | Focused player-action animation improvement; cosmetic, custom-license review required. |
| MOD-000038 | Sounds | Not shortlisted | Overlaps AmbientSounds/Tactile, carries All Rights Reserved terms, and its project/client-server metadata needs clarification. |
| MOD-000039 | AmbientSounds 6 | Optional | Strong environmental audio candidate, but its 80.9 MB file needs performance and volume review. |
| MOD-000040 | Atmosfera | Not shortlisted | Overlaps the ambient-sound role and has a 61.2 MB footprint; choose one sound suite, not several. |
| MOD-000041 | Accessibility Alerts | Blocked | No verified Fabric 26.4 file. Do not use an older-version file. |
| MOD-000042 | Balm | Dependency only | Required by Farming for Blockheads; that mod is not shortlisted, so Balm is not independently needed. |
| MOD-000043 | PadCraft | Not shortlisted | New/low-adoption controller candidate; Controlify is the more established alternative. |
| MOD-000044 | OG Core | Dependency only | Required by Backpacks OG/Chiseleded OG; neither is shortlisted. |
| MOD-000045 | Mouse Wheelie | Shortlist | Preferred lightweight inventory convenience; client-side, Fabric 26.4 Release and less complex than Inventory Profiles Next. |
| MOD-000046 | Inventory Profiles Next | Not shortlisted | Advanced gear sets/locked slots are unnecessary for the first pass; AGPLv3 and libIPN add compliance/dependency overhead. |
| MOD-000047 | RightClickHarvest | Shortlist | Focused crop QoL; requires JamLib and server installation for multiplayer. |
| MOD-000048 | Visuality | Not shortlisted for first pass | Cosmetic particles only; overlaps broad visual suites and adds another config dependency. |
| MOD-000049 | Falling Leaves | Optional | Subtle foliage effect; use only if a dedicated leaves effect is wanted. |
| MOD-000050 | Controlify | Optional | Best current controller-support candidate; verify server placement and test the real controller/menu flow. |
| MOD-000051 | Sound Physics Remastered | Not shortlisted | Exact 26.4 Fabric file is Beta; hold until a Release and voice-chat/server testing exist. |
| MOD-000060 | Friends&Foes | Shortlist | Strongest recognizable vanilla-like Mob Vote expansion; includes some hostile encounters, so test spawn and structure balance. |
| MOD-000061 | Variants&Ventures | Optional later layer | Good configurable enemy-variant layer, but increases combat pressure; do not add before the base mob set is stable. |
| MOD-000062 | Clutter: Bestiary | Preferred first wildlife test | Strongest fit for balanced real/fantasy wildlife; 20+ species, but exact 26.4 file adoption is low and spawn/AI balance must be tested. Requires Architectury API. |
| MOD-000063 | Ambient Creatures | Fallback wildlife test | Four documented species despite stale three-mob header; 26.4 artifact is Beta-named, raccoon/owl WIP and only penguins/owls make sounds. |
| MOD-000064 | Tame Every Mob | Secondary alternative only | Not rejected for RPG depth; held back because hostile-mob taming, ride-anything upgrades, equipment and pet storage create a very broad power budget. All Rights Reserved; distribution permission unresolved. |
| MOD-000065 | Pet Companions | Primary full-system test candidate | Best match for the owner's selected progression direction: unlocks, levels, training, species talents, limited retinue, expeditions and guild progression. Test Java 25/both-side runtime, guild roster limits, sanctuary/entity counts and high-impact ability balance; the Requirements paragraph remains stale. |
| MOD-000066 | [CMSJ] Pets | Blocked for multiplayer | Beta and singleplayer-only tested; dedicated-server/multiplayer behavior is unverified, with high-power pet abilities. |

| MOD-000068 | Mochi Pets | Blocked alternative | Strong single-species progression but flight, combat, whole-vein/tree mining and a 54-slot backpack exceed the desired power budget; GeckoLib is Alpha on 26.4 and distribution permission is unresolved. |

## Dependency-only records

These are not independent gameplay features. Include only when a shortlisted mod requires them.

| ID | Library | Include only if | Reason |
|---|---|---|---|
| MOD-000012 | Collective | A selected mod requires it | Shared library, no gameplay value by itself. |
| MOD-000042 | Balm | Farming for Blockheads is selected | Dependency only; the market/automation mod is not shortlisted. |
| MOD-000044 | OG Core | Backpacks OG or Chiseleded OG is selected | Dependency only; both content mods are not shortlisted. |
| MOD-000052 | JamLib | RightClickHarvest is selected | Required by the focused farming QoL candidate. |
| MOD-000053 | Cloth Config API | Visuality or Falling Leaves is selected | Config library; both are optional cosmetics. |
| MOD-000054 | YetAnotherConfigLib | Controlify or Friends&Foes/Variants&Ventures config UI is selected | Optional configuration library; verify whether it is needed for chosen settings. |
| MOD-000055 | libIPN | Inventory Profiles Next is selected | Dependency for an advanced inventory mod not shortlisted. |
| MOD-000056 | SuperMartijn642's Config Lib | Packed Up is selected | Required by the backup backpack option; All Rights Reserved. |
| MOD-000057 | SuperMartijn642's Core Lib | Packed Up is selected | Required by the backup backpack option; All Rights Reserved. |
| MOD-000058 | Forge Config API Port | Traveler's Backpack is selected | Required compatibility library for the preferred backpack. |
| MOD-000059 | TCDCommons API | Better Statistics Screen is selected | Required by the owner-selected stats mod; custom license limits binary inclusion to CurseForge/Modrinth-hosted packs. |
| MOD-000067 | Architectury API | Clutter: Bestiary is selected | Required library for Clutter: Bestiary; Trinkets is optional. |
| MOD-000069 | GeckoLib | Mochi Pets is reconsidered after its blocker clears | Required animation library; the only exact Fabric 26.4 file found is Alpha 5.6-alpha-1. |

Fabric API 0.169.4+26.4 is the canonical runtime foundation, not a gameplay mod record.

## Compatibility exclusions outside the canonical catalog

These were screened but not promoted into the 26.4 catalog because no exact Fabric 26.4 file was verified in this pass: Naturalist, Critters and Companions, Wild Creatures, Wilder Wild, Tameful, Petting, PetCraft Plus and Loyal Companion. Reconsider only when an exact compatible file appears.

Yagen's Mobs is not shortlisted: its creature mix is more fantastical/utility-heavy than the desired style, its project is All Rights Reserved, and its 26.4 release notes reference a GeckoLib Alpha dependency. Better Monsters is a combat overhaul rather than a restrained wildlife addition.

## Phased test sequence

1. Stage A: core-only control, then add QoL candidates one at a time (Mouse Wheelie, Traveler's Backpack, RightClickHarvest, BetterDeco and optional JEI).
2. Stage B: Pet Companions alone; validate the actual guild roster limits, high-impact bonuses and vanilla-only progression boundary. Companion only if a measured safety gap remains.
3. Stage C: Friends&Foes, Clutter and Ambient Creatures individually in separate disposable worlds.
4. Stage D: compare Friends&Foes + Clutter (preferred) against Friends&Foes + Ambient (fallback); add Variants&Ventures only later.
5. Stage E: full integration preview using only passing candidates and exact dependencies.

See [NEXT-RESEARCH-TEST-PLAN.md](NEXT-RESEARCH-TEST-PLAN.md) for the detailed procedure, metrics and stop conditions. No installation, profile change, Confirmed/Denied promotion, main merge or release is authorized.
