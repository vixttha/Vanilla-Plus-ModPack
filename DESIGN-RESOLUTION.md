# Design Resolution — Vanilla Plus ModPack

**Target:** Minecraft 26.4 · Fabric  
**Status:** Completed planning recommendation; not an owner-approved selection of individual mods.  
**Scope:** Resolves the six cross-system design questions before any mod installation or profile change.

## Executive resolution

| Area | Recommended design | Boundary |
|---|---|---|
| Pet experience | One primary companion-progression system, with optional safety/status tools only if they fill measured gaps | No second progression system; one companion active at a time |
| Wildlife | Two complementary content layers at most: one vanilla-like Mob Vote layer and one wildlife layer | Clutter preferred; Ambient Creatures is the fallback, not an addition |
| Resource economy | Convenience for harvesting, not automatic wealth or stacked progression bonuses | Tree/ore harvesting only; shovel excavation off; no second player-skill progression |
| World generation | Low-to-moderate additions while retaining vanilla terrain and biome identity | Content-specific structures first; at most one additional broad worldgen package later |
| Recipe/inventory/controller UX | One recipe viewer, one backpack system, one lightweight inventory helper, one controller layer | RRV first test; JEI alternative; Traveler's Backpack; Mouse Wheelie; Controlify |
| Distribution | CurseForge-first, manifest-based, free/noncommercial unless all relevant permissions allow otherwise | Never rehost third-party JARs; every dependency has its own license |

This resolves the architecture and test priorities. It does **not** promote any candidate from Possible to Confirmed, change the seven-mod proposed core, or authorize installation.

## 1. Pet experience architecture

### Recommended architecture: one progression owner

**Pet Companions (MOD-000065) is the primary full-progression test candidate.** It is the closest match to the owner's approved direction: unlock challenges, levels, species-specific bonuses, training, a retinue, expeditions, guild ranks, lending and sanctuaries.

Verified candidate: Fabric 26.4 Release 1.3.0, CurseForge file 10148691. The file is published for 26.4/Fabric; the project description's Requirements paragraph is stale and still names 26.3/26.2. The recorded requirements are Java 25, Fabric Loader and Fabric API, on both client and server. A published file is not a combined-runtime pass.

### Required design rules

1. **Guild mode ON.** Guild mode OFF removes the limits and permits every companion to be summoned anywhere. That is outside the pack's balance target.
2. **Two-slot retinue, one active companion.** The two slots are a travelling roster, not permission to have two active combat companions. One is out; the other is the reserve that can be swapped in.
3. **Progression stays earned.** Unlock challenges, seals, tributes, guild ranks and training remain meaningful. Do not bypass them with admin commands or pre-unlocked profiles.
4. **Guild rank is the owned-roster cap.** The documented progression is 2 / 4 / 8 / 14 / 22 / unlimited companions across No Guild, Applicant, Member, Journeyman, Master and Grandmaster. Unlimited is a late-game owned roster, not an unlimited simultaneous-summon rule.
5. **Sanctuaries are bounded.** A sanctuary holds up to three companions; test sanctuary count, lending and expeditions because each adds entity and persistent-state behavior.
6. **Multiplayer ownership is authoritative.** Test player ownership, lending, offline lending, logout/login, death, dimension changes, chunk unload, server restart and backup/restore.
7. **World-generation impact is part of the pet test.** Guild villages and their structures must be counted in the worldgen budget, not treated as a purely menu-based pet system.

### Keep progression and native wildlife separate

Pet Companions documents a vanilla-mob progression roster. Do not promise that Clutter, Ambient Creatures, Ecologics or Friends&Foes animals receive Pet Companions levels, talents, guild unlocks or expeditions.

The design is:

- Vanilla species explicitly supported by Pet Companions: progression companions.
- Modded tameables: their own native taming, breeding and behavior unless explicit integration evidence is found.
- A creature being tameable does not make it a Pet Companions companion.

### Supporting pet mods: conditional, not default

| Candidate | Intended role | Recommendation |
|---|---|---|
| Companion (MOD-000028) | Pet safety: portal/chunk-unload recovery, follow behavior and friendly-fire protection | Test only if Pet Companions alone reveals a specific safety gap. Do not add by default; duplicate follow/recall/recovery behavior and custom-entity recognition are unverified. |
| Pet Status | Location/health/state dashboard | Optional later UI test only if Pet Companions' own Lexicon/Retinue UI is insufficient. It does not provide a second progression loop. No Pet Companions entity integration is documented. |
| Tame Every Mob (MOD-000064) | Broad taming, riding, equipment and storage | Keep as a separate alternative, not alongside Pet Companions. Its scope and power budget overlap too much. |
| [CMSJ] Pets (MOD-000066) | Large pet/skill system | Not suitable for the first multiplayer design: Beta and singleplayer-only testing is documented. |
| Mochi Pets (MOD-000068) | Single species with its own bonding/progression | Keep blocked: it overlaps harvesting/storage powers and depends on an Alpha GeckoLib 26.4 file; distribution permission is unresolved. |

**Pet Status dependency closure if ever tested:** Fabric API, Architectury API 23.2.3 (file 10305251) and Zero Lib 1.0.6 (file 10207247). Zero Lib is a separate All Rights Reserved project; its permission must be checked independently even though Pet Status itself permits free CurseForge/Modrinth modpacks.

### Pet progression balance gate

Pet Companions' abilities are powerful enough to change core survival:

- Silverfish: up to +7 mining speed at level 100 on top of Efficiency.
- Allay: item collection and XP-orb attraction.
- Bee/Panda: crop, bamboo, sugarcane and cactus growth bonuses.
- Blaze: ore smelting and fire/lava rescue.
- Villager: owned trades and discounts.
- Piglin Brute: improved bartering and Nether combat.
- Enderman: reach, projectile avoidance and void rescue.
- Warden/Wither Skeleton: powerful combat, detection, resistance and lifesteal effects.

No supported per-ability power-nerf setting has been established in the reviewed documentation. Do not invent a config option. Measure these abilities against the vanilla/core control. If an ability breaks the intended balance and cannot be disabled or tuned through a documented supported setting, the candidate fails the balance gate rather than being silently nerfed by unsupported patches.

## 2. Wildlife architecture

### Recommended maximum: two content layers

Use two distinct roles, not three competing wildlife mods:

1. **Vanilla-like Mob Vote layer:** Friends&Foes (MOD-000060).
2. **Dedicated wildlife layer:** Clutter: Bestiary (MOD-000062) is the preferred first test.

Friends&Foes adds recognizable vanilla-style Mob Vote concepts and related features, including both passive creatures and hostile encounters/structures. Clutter supplies the broader real-world and imaginative wildlife mix. These roles complement one another better than stacking several overlapping passive-animal packs.

### Clutter versus Ambient Creatures

- **Clutter first:** 1.2.3, Fabric 26.4 Release file 10341614; requires Architectury API. It offers the broadest real/fantasy roster, but the exact file has low adoption and must receive isolated spawn, AI, performance and survival-balance testing.
- **Ambient Creatures fallback:** 0.3.0-beta, file 10146660. Its smaller roster is simpler, but raccoon/owl work is WIP and the artifact is Beta-named despite the CurseForge file type being Release.
- **Do not enable both by default.** They overlap in capybara and penguin themes. Combined spawn density would add complexity without a clear need.

### Defer Ecologics and Variants&Ventures

- **Ecologics** is a biome-content package, not just another wildlife mod. It adds trees, plants, food, animals, ruins and biome features; it overlaps penguin and crab themes with other candidates. Keep it for a separate later biome-content comparison.
- **Variants&Ventures** is a hostile-variant/spawner layer, not a required wildlife layer. Defer it until the base ecosystem is stable and only add it if the pack needs more hostile variety.

This gives the pack a recognizable vanilla-like creature set plus one richer wildlife ecosystem, without turning the Overworld into a crowded creature catalog.

## 3. Resource gathering and RPG economy

### Preserve the chosen harvesting scope

- Keep All-in-One VeinMiner & TreeFeller as the combined candidate for whole-tree harvesting and connected-ore harvesting.
- Keep shovel-based area excavation disabled.
- Prefer the Sneak activation mode for deliberate use rather than Always; validate the exact behavior and any tool/durability/vein-limit settings in a disposable profile.
- Do not add Tree Harvester and Ore Harvester alongside All-in-One.

### One convenience layer per loop

- **Mining/wood:** All-in-One handles the harvesting interaction. Pet Companions' Silverfish mining bonus must be measured on top of it.
- **Farming:** RightClickHarvest may be considered as a click/harvest convenience. Verify supported crops, replanting, tool rules and whether it changes yield; do not assume it is economy-neutral without testing.
- **Wildlife:** Clutter can add foraging, growth or resource interactions. Do not stack Clutter and Ecologics before testing their combined resource effects.
- **Storage:** Traveler's Backpack should be configured as portable storage, not as a second progression/automation engine. The author documents controls for storage slots, upgrade slots, tool slots, functionality upgrades, backpack abilities and loot.
- **Player progression:** Experience Skills stays optional and out of the first default experience. Pet Companions already creates a substantial progression system; adding player skills at the same time makes balance attribution difficult.

### Economy acceptance measures

Compare the same world seed, tools, player level and conditions with/without each candidate:

- Time and tool durability to harvest a fixed tree and fixed ore vein.
- Time, yield and replanting behavior for a fixed crop plot.
- Crop growth time with and without Bee/Panda bonuses.
- Items collected automatically by Allay and other helpers.
- Villager trade prices before/after companion bonuses.
- Storage capacity and the frequency of return trips to base.

The target is less repetitive clicking, not unlimited resources, effortless farming, free ore smelting or a second automation economy.

## 4. World-generation budget

### Recommended level: low-to-moderate

Preserve vanilla terrain, biome identity and the normal exploration loop. Do not use a terrain replacement or broad biome overhaul in the first pass.

### First content pass

Allow only the structures and spawns that come naturally with the selected content systems:

- Pet Companions guild villages/sanctuaries.
- Friends&Foes structures and biome spawns.
- Clutter wildlife spawns.

These are already meaningful exploration changes. Count their structures, spacing, spawn frequency and hostile encounters before adding another worldgen package.

### Second pass: choose at most one broad worldgen addition

- **Repurposed Structures:** choose this if the priority is more vanilla-style structure variety.
- **Ecologics:** choose this if the priority is more biome-specific plants, trees, wildlife and small environmental features.

Do not add both automatically. Test each separately, compare structure/feature density, and only then consider a combined run. Variants&Ventures remains a later hostile-spawner decision.

### Existing-world policy

Worldgen content generally appears in new chunks; already explored terrain is not retroactively regenerated. A fresh world is recommended for the complete intended experience. Existing saves may still be usable after backup, but users must be told that old and new chunks can contain different content.

### Worldgen acceptance

Use disposable worlds with matched seeds and settings. Record structure counts and spacing, guild-village frequency, biome feature distribution, passive/neutral/hostile mob counts, mob-cap pressure, loot, and new-chunk behavior. Do not call a worldgen mod compatible merely because it has a 26.4 file.

## 5. Recipe, inventory and controller usability

### Recipe discovery: one viewer only

**RRV is the preferred first test**, not a confirmed selection:

- RRV 9.0.4, Fabric 26.4 Release file 10220937.
- MIT license.
- CurseForge Relations currently lists zero dependencies.
- Traveler's Backpack lists RRV as an optional integration.

**JEI is the alternative**, not an addition:

- JEI 32.5.0.10, Fabric 26.4 Beta file 10326706.
- MIT license.
- Jade's own Show Recipes and Show Uses shortcuts explicitly require JEI. RRV's compatibility with those Jade-specific shortcuts is not documented.

Therefore test RRV first for stable release maturity and Backpack integration. If Jade's recipe/use shortcuts are essential and do not work with RRV, either choose JEI despite its Beta status or accept that those Jade shortcuts are unavailable. Never install RRV and JEI together merely to avoid making the choice.

### Inventory and backpack

- **Traveler's Backpack:** preferred single backpack candidate. Latest recorded Fabric 26.4 Release is 11.5.2, file 10347005. Required libraries: Fabric API and Forge Config API Port file 10245114. RRV and JEI are optional integrations, not required dependencies.
- **Mouse Wheelie:** preferred lightweight sorting/transfer helper. Test its behavior in the Backpack UI; avoid a second full inventory-management suite.
- Use one backpack mod only. Do not combine Traveler's Backpack with Packed Up, Backpacks OG or Mochi Pets storage.

Configure Traveler's Backpack for restrained survival storage: review storage/upgrade/tool slot counts, functionality upgrades, backpack abilities and chest/mob loot. The author explicitly exposes these controls. Do not assume every upgrade should be enabled.

### Controller and accessibility

**Controlify is the first controller-support candidate**:

- Controlify 4.1.0+mc26.4, Fabric 26.4 Release file 10208808.
- Required dependencies: Fabric API and YetAnotherConfigLib 3.9.12 (file 10154149).
- The author documents Xbox/controller identification, navigation of vanilla and modded GUIs, inventory cursor snapping, on-screen keyboard and radial menu support.

Test a real Xbox controller through title screens, inventory, Traveler's Backpack, RRV/JEI, maps, Jade, pet menus, dialogs and text entry. Test keybind collisions with Mouse Wheelie, Xaero and the companion menu. Do not assume controller compatibility just because the mod launches.

### Remove redundant interface layers

- Simple Zoom is unnecessary unless it adds something Xaero's Minimap does not already provide.
- Inventory Profiles Next is too heavy for the first pass; Mouse Wheelie is the restrained option.
- Do not run multiple recipe viewers or backpack systems.
- Keep overlays readable: Jade, statistics, minimap and recipe viewer must not bury the game screen.

## 6. Implementation order and stop gates

1. **Core control:** test the existing seven-mod proposed core alone; preserve a reproducible baseline.
2. **Everyday QoL:** test Mouse Wheelie, Traveler's Backpack, RightClickHarvest, BetterDeco, RRV and Controlify one at a time; use JEI only as RRV's alternative.
3. **Pets:** test Pet Companions alone with guild mode ON, then test its balance, save persistence and multiplayer behavior. Companion and Pet Status remain conditional.
4. **Wildlife:** test Friends&Foes, Clutter and Ambient Creatures individually; compare Friends&Foes+Clutter against Friends&Foes+Ambient.
5. **Worldgen:** test Repurposed Structures and Ecologics separately as later alternatives; do not combine them before separate evidence exists.
6. **Full integration:** combine only candidates that pass their isolated gates, with exact dependency closure and a fresh disposable world.

### Authorization boundary

- No mod has been installed.
- No CurseForge profile has been changed.
- No runtime test or disposable world has been created.
- No candidate has been promoted to Confirmed or Denied.
- The seven-mod proposed core and canonical selection records remain unchanged.
- No main merge, public release or public distribution is authorized.

This document is the completed design recommendation for the six requested areas. The individual mod selections and runtime execution remain owner-controlled.
