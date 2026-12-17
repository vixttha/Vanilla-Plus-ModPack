# Vanilla Plus ModPack — Recommended Shortlist

**Research checkpoint:** 2026-12-16  
**Target:** Minecraft 26.4 · Fabric  
**Status:** Advisory recommendation only. No mod is confirmed, installed, configured or combined-tested. The seven-mod owner-selected core remains unchanged.

## Pack identity

Vanilla Plus should feel like Minecraft with thoughtful additions that could plausibly belong in the base game. Favor useful quality-of-life, modest survival improvements, biome-appropriate wildlife, meaningful pets and additive exploration. Avoid large progression systems, excessive storage, automation chains, unrelated fantasy rosters and combat power creep.

## Recommended first-test shortlist

These are the additions I recommend evaluating first, not installing blindly.

| Area | Mod | Why it earns a place | Main gate |
|---|---|---|---|
| Inventory | **MOD-000045 Mouse Wheelie** | Lightweight client-side sorting and item-transfer conveniences; less intrusive than a full inventory suite. | Test keybinds and public-server rules. |
| Backpacks | **MOD-000018 Traveler's Backpack** | Wearable storage with configurable abilities/upgrades; author permits private and public modpacks. | Test a storage-focused config, capacity, recipes, death behavior and persistence. |
| Farming | **MOD-000047 RightClickHarvest** | Small crop-harvesting convenience rather than a new farming economy. | Requires JamLib and server installation; test replanting/tool rules. |
| Pet safety | **MOD-000028 Companion** | Lightweight pet-safety candidate that improves familiar vanilla pet reliability without an RPG progression tree. | Verify exact behaviors and whether it supports modded tameable species. |
| Mob Vote content | **MOD-000060 Friends&Foes** | The strongest recognizable Minecraft-style mob expansion: restores forgotten Mob Vote concepts and adds related vanilla-like features. | Includes hostile encounters/structures; check spawn balance and CC BY-NC-ND noncommercial conditions. |
| Wildlife | **MOD-000063 Ambient Creatures** *or* **MOD-000062 Clutter: Bestiary** | Ambient Creatures is the smaller realistic option; Clutter adds a much larger species roster and more tameable animals. | Do not stack them initially; both have early 26.4 builds and distinct maturity/content risks. |
| Exploration | **MOD-000030 Repurposed Structures** | Adds reasons to explore while preserving familiar structure language. | Server-side world generation; new structures appear in new chunks. |
| Decoration | **MOD-000021 BetterDeco** | The clearest restrained furniture/decoration fit in the current catalog. | Review palette, recipe costs, block count and survival balance. |

**My first wildlife comparison:** Ambient Creatures versus Clutter: Bestiary. Ambient Creatures is more restrained but has a Beta-labelled build and WIP raccoon behavior. Clutter is broader but includes magical/whimsical creatures and additional progression mechanics. We should choose one, not both, for the first combined test.

## Optional second-pass candidates

| Mod | Why it stays optional | Why it is not in the first-test shortlist |
|---|---|---|
| **MOD-000065 Pet Companions** | The most complete current pet/companion management system: naming, follow behavior, recovery, levels, species bonuses, sanctuaries and guild storage. | Level-100 progression, guild ranks, expeditions, strong bonuses and guild villages are more RPG-like than the target. Test in a separate profile only if a full pet system is wanted. |
| **MOD-000061 Variants&Ventures** | Compact, configurable, biome-appropriate hostile variants. | Adds combat pressure and encounter variation; test only after the base mob layer. |
| **MOD-000034 Simple Zoom** | Small client-side convenience with little gameplay impact. | Useful but not essential to the pack identity. |
| **MOD-000037 Not Enough Animations** | Focused player-action animations rather than a broad visual overhaul. | Cosmetic; custom-license review required. |
| **MOD-000039 AmbientSounds 6** | Strong environmental ambience option. | Large 80.9 MB file; compare audio balance and performance. |
| **MOD-000049 Falling Leaves** | Focused foliage atmosphere. | Purely cosmetic; skip if the pack already has enough visual effects. |
| **MOD-000050 Controlify** | Stronger controller-support candidate than PadCraft. | Test the actual controller, menus, keybinds and client/server placement. |
| **MOD-000005 Better X-Ray** | Retain only as the previously owner-approved optional utility. | Never default-enabled; public-server use requires explicit permission. |
| **MOD-000008 Experience Skills** | Retain as the previously owner-approved optional experiment. | Beta and changes vanilla progression; do not include without a separate balance test. |
| **MOD-000007 Player Profiles** | Retain as the existing investigation candidate. | Persistence, privacy, server requirements and low early adoption remain unresolved. |

## Pet-system recommendation

The pet requirement needs a deliberate choice between lightweight animal care and a full companion progression system.

### Preferred Vanilla+ direction

- Keep vanilla wolves, cats, parrots and mounts as the baseline.
- Test **Companion (MOD-000028)** for pet safety and recovery.
- Add one carefully chosen wildlife mod if it provides tameable animals that fit the world.
- Prefer naming, Follow/Stay/Sit, feeding, healing, safe recovery and home behavior. Avoid automatic resource production, hostile-mob armies and high-power combat skills.

This is the best Vanilla+ direction, but Companion is not a full pet-management UI.

### Full pet-system alternative

**Pet Companions (MOD-000065)** is the strongest full system worth testing separately. It provides a companion menu, naming, follow/close behavior, passive/defend/aggressive modes, recovery, levels, species bonuses, expeditions, guild ranks, retinue, storage and sanctuaries. Its 26.4 Fabric Release is file 10148691 (12.2 MB; 92 downloads at check time). Some bonuses are powerful (ore smelting, villager discounts, reach increases and combat abilities), and the guild/leveling loop is more RPG-like than the intended pack. The author explicitly permits modpack inclusion through CurseForge or Modrinth; do not rehost the JAR elsewhere.

Test it in a separate profile. Do not assume it manages Clutter's or Ambient Creatures' custom animals; its documented companion roster is vanilla mobs.

### Pet systems not recommended for default

- **Tame Every Mob (MOD-000064):** too broad. It makes hostile and powerful mobs tameable and adds ride-anything upgrades, pet armor, combat abilities, Mob Pockets and recall. All Rights Reserved; no explicit modpack permission was located.
- **[CMSJ] Pets (MOD-000066):** not eligible for multiplayer consideration yet. The author labels it Beta and explicitly says only singleplayer testing has been performed. It also adds over 60 pets, skill trees, resource production and powerful mounts.

## Extra-mob recommendation

The best first comparison is **Friends&Foes plus one wildlife mod**.

- **Friends&Foes** supplies recognizable Mob Vote concepts and related structures. The author explicitly permits modpack use with credit/link back under CC BY-NC-ND 4.0. That license is noncommercial and no-derivatives; do not assume commercial distribution or permission to modify assets/code.
- **Ambient Creatures** is the smaller wildlife option: capybara, penguin and raccoon. The capybara is tameable; raccoon behavior is WIP and only penguins currently make sounds.
- **Clutter: Bestiary** is the larger alternative: more than 20 creatures, including tameable species, but it mixes real animals with magical/whimsical creatures and adds gameplay mechanics such as foraging, butterfly elytra templates and combat pets. The current 26.4 file is very new.
- **Variants&Ventures** is a later optional layer for hostile variants. It is configurable and its author permits modpack use with credit/link back under CC BY-NC-ND 4.0, which remains noncommercial/no-derivatives.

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
| MOD-000011 | Just Enough Items (JEI) | Not shortlisted yet | Recipe lookup is unnecessary for the small first pack; reconsider if recipe-heavy additions are chosen. |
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
| MOD-000028 | Companion (Fabric) | Shortlist | Best lightweight pet-safety candidate; verify portal, low-health and friendly-fire behavior, including support for modded tameable species. |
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
| MOD-000062 | Clutter: Bestiary | Optional wildlife alternative | Broadest species roster and several tameable animals, but includes magical/whimsical creatures and new gameplay mechanics; exact 26.4 file has only 43 downloads at check time. |
| MOD-000063 | Ambient Creatures | Optional wildlife alternative | More restrained animal roster, including a tameable capybara, but the 26.4 file is beta-labelled, raccoon behavior is WIP and only penguins currently make sounds. |
| MOD-000064 | Tame Every Mob | Not shortlisted | Too powerful for default: hostile-mob taming, ride-anything upgrades, combat duplicates and pet storage; All Rights Reserved. |
| MOD-000065 | Pet Companions | Optional full-system test | Closest complete pet-management system, but guild ranks, levels, bonuses and guild villages push it toward RPG; test separately. |
| MOD-000066 | [CMSJ] Pets | Not shortlisted | Beta and singleplayer-only tested; dedicated-server/multiplayer behavior is unverified, with high-power pet abilities. |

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

Fabric API 0.169.4+26.4 is the canonical runtime foundation, not a gameplay mod record.

## Compatibility exclusions outside the canonical catalog

These were screened but not promoted into the 26.4 catalog because no exact Fabric 26.4 file was verified in this pass: Naturalist, Critters and Companions, Wild Creatures, Wilder Wild, Tameful, Petting, PetCraft Plus and Loyal Companion. Reconsider only when an exact compatible file appears.

Yagen's Mobs is not shortlisted: its creature mix is more fantastical/utility-heavy than the desired style, its project is All Rights Reserved, and its 26.4 release notes reference a GeckoLib Alpha dependency. Better Monsters is a combat overhaul rather than a restrained wildlife addition.

## Test gates before any owner selection

1. Create an isolated Fabric 26.4 test profile; do not change the existing CurseForge profile.
2. Test Companion with vanilla pets and then with the selected wildlife mod's tameable species.
3. Test Pet Companions in a separate profile only if a full pet UI/progression system is wanted.
4. Test Friends&Foes alone; inspect structures, hostile encounters and server stability.
5. Compare Ambient Creatures and Clutter: Bestiary on separate fresh worlds; do not install both together initially.
6. Test Friends&Foes with the selected wildlife mod only after each passes alone.
7. Test Variants&Ventures separately; compare hostile encounter frequency and difficulty.
8. Verify dependencies, author permissions and license terms in CurseForge App.
9. Obtain explicit owner approval before changing the proposed core, marking any mod Confirmed, installing mods, changing the profile, merging or releasing.
