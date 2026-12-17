# Next Research and Testing Plan — Vanilla Plus ModPack

**Checkpoint:** 2026-12-16  
**Branch:** `mod-list-discussion`  
**Target:** Minecraft 26.4 · Fabric  
**Status:** Planning only. No mods installed, no CurseForge profile changed, no combined runtime test performed, no main merge authorized.

## 1. Owner-approved design directions

### Pet system
Full companion progression is selected. Meaningful RPG depth is welcome: unlock challenges, levels, training, species-specific roles and abilities, commands, care, recovery and persistent multiplayer progression.

The boundary is not "avoid RPG." The boundary is "do not make the companion system so powerful that the player no longer needs to explore, gather, fight, build, travel or progress through Minecraft."

### Additional mobs
Use a balanced mixture of realistic wildlife and imaginative Minecraft-style/fantasy creatures. Favor biome identity, coherent ecology, natural behaviors and proportionate spawn density over maximum mob count.

These are approved design directions, not approvals of any specific mod.

## 2. Current candidate ranking

### Pet progression

| Priority | Candidate | Current role | Gate |
|---|---|---|---|
| 1 | MOD-000065 Pet Companions | Primary full-system test candidate | Verify exact 26.4 file in CurseForge App; project requirements paragraph still lists 26.3/26.2 although a 26.4 Release file is listed. Test server persistence and strong bonuses. |
| 2 | MOD-000028 Companion | Possible safety-support layer | Test alone, then with Pet Companions; movement/teleport/recovery overlap and All Rights Reserved distribution permission need review. |
| 3 | MOD-000064 Tame Every Mob | Secondary broad alternative | Hostile/powerful mobs, ride upgrades and storage create a broad power budget; All Rights Reserved distribution permission unresolved. |
| Blocked | MOD-000068 Mochi Pets | Single-species alternative | Requires MOD-000069 GeckoLib; exact 26.4 Fabric dependency is Alpha 5.6-alpha-1. High-power mining, flight, combat and storage overlap other systems; modpack permission unresolved. |
| Blocked | MOD-000066 [CMSJ] Pets | Singleplayer-only research | Author says Beta and only singleplayer-tested; no multiplayer/dedicated-server testing until author evidence changes. |

### Additional mobs and wildlife

| Priority | Candidate | Role | Gate |
|---|---|---|---|
| 1 | MOD-000060 Friends&Foes | Recognizable Mob Vote / vanilla-like creature layer | Inspect hostile encounters, structures, spawn balance and CC BY-NC-ND terms. |
| 2 | MOD-000062 Clutter: Bestiary | Broad realistic + magical wildlife comparison | Required MOD-000067 Architectury API; test species density, tameable behavior, drops and added mechanics. |
| 3 | MOD-000063 Ambient Creatures | Smaller realistic wildlife comparison | 26.4 file is named 0.3.0-beta; raccoon is WIP and only penguins currently make sounds. |
| Later | MOD-000061 Variants&Ventures | Hostile mob variants | Add only after passive/neutral wildlife and baseline combat balance pass. |

Do not assume Clutter or Ambient Creatures animals integrate with Pet Companions. Test custom-species taming and companion support explicitly.

## 3. Research gates before any runtime testing

1. Re-open official project and exact-file pages in CurseForge/Modrinth App; capture exact file/version identifiers, loader, dependencies, maturity and client/server placement.
2. Reconcile Pet Companions' 26.4 release listing with the requirements paragraph that still names 26.3/26.2.
3. Confirm author distribution permissions for every All Rights Reserved project before planning a public pack manifest. Pet Companions explicitly permits CurseForge/Modrinth modpack inclusion; Companion, Tame Every Mob and Mochi Pets require separate permission review.
4. Keep GeckoLib 5.6-alpha-1 out of the release-only dependency path. Revisit Mochi Pets only if a stable Fabric 26.4 GeckoLib release appears or the owner explicitly approves an Alpha dependency.
5. Pin exact files and dependency closure before building any test profile. Fabric API is already in runtime_foundation; Architectury API is required by Clutter: Bestiary.

## 4. Future isolated test sequence

These are planned test stages only. Do not execute until the owner separately authorizes profile installation.

### Stage A — Baseline and pet progression

- Create a disposable Fabric 26.4 test profile separate from the existing CurseForge profile.
- Pin Java/runtime, Fabric Loader, Fabric API and all exact candidate files.
- Use a fresh disposable world and a baseline with no candidate pet mod.
- Test Pet Companions alone: unlock challenges, level progression, seals/tributes, training, talents, one-active/two-retinue behavior, guild ranks, expeditions, orders, sanctuaries, recovery, naming and persistence.
- Test each high-impact companion independently: Warden, Enderman, Wither Skeleton, Ghast, Piglin Brute, Blaze, Villager, Allay and Silverfish.
- Measure actual effects on combat, mining, exploration, resource collection, villager prices and player progression. Record the baseline and companion-assisted result; do not infer balance from descriptions.
- Test death/recovery, dimension changes, chunk unload/reload, logout/login, server restart and two-player ownership.
- Test Pet Companions with a custom wildlife mod only after standalone behavior passes. Determine whether custom tameable species are supported or remain outside the progression roster.

### Stage B — Pet-safety interaction

- Test Companion alone with vanilla wolves, cats, parrots and leashed mobs.
- Record portal following, chunk-unload recovery, low-health retreat, friendly fire and parrot behavior.
- Only then test Companion + Pet Companions. Check duplicate teleports, follow loops, ownership, damage, recovery timers and save persistence.
- If either system breaks pet state or produces duplicate/unpredictable behavior, keep only the passing system.

### Stage C — Mob ecosystem, one mod at a time

Use separate disposable worlds for each run:
1. Friends&Foes alone.
2. Clutter: Bestiary alone with Architectury API.
3. Ambient Creatures alone.
4. Variants&Ventures alone, as a later hostile-encounter test.

For every world, record:
- Which biomes and dimensions each species uses.
- Passive/neutral/hostile role and spawn frequency.
- Mob-cap pressure, despawn behavior and pathfinding.
- Sound, animation, model and visual consistency.
- Drops, breeding, taming, special abilities and loot balance.
- Structures, loot, new-chunk generation and existing-world safety.
- Client frame rate, memory, server tick performance and logs.

Compare Clutter and Ambient Creatures separately first. Only test them together if the species overlap, spawn density and ecosystem roles justify the extra content. Then test Friends&Foes with the chosen wildlife set. Add Variants&Ventures only after the baseline mob mix passes.

### Stage D — Combined candidate profile

Only after individual gates pass:
- Combine the unchanged seven-mod proposed core with the selected pet system and chosen mob layers.
- Add exact required dependencies only.
- Test clean client, LAN and dedicated server with two clients.
- Test world creation, save/reload, dimension travel, entity persistence, chunk unload, player death, backups and restore.
- Run a sustained representative session and capture client/server logs and performance evidence.
- Check public multiplayer behavior and server rules.

## 5. Acceptance gates

A candidate passes only with evidence for:
- Exact 26.4 Fabric file and dependency closure.
- Stable client startup and dedicated-server startup.
- No crashes, corrupt saves, lost companions or duplicated items/entities.
- Per-player companion ownership and persistence.
- Predictable companion commands, combat modes, recovery and multiplayer behavior.
- No severe power bypass of core survival, mining, combat, travel or economy.
- Biome-appropriate mob ecology, balanced spawn density and sensible drops.
- Acceptable client/server performance.
- License and modpack distribution permission.

No mod is promoted to Confirmed from a version listing alone. A successful isolated test is not proof of combined compatibility.

## 6. Stop conditions and authorization boundary

- Do not install any mod now.
- Do not alter the existing CurseForge profile.
- Do not change the seven-mod proposed core, optional X-ray/skills or Player Profiles investigation.
- Do not mark any candidate Confirmed or Denied based on this plan.
- Do not merge to main or publish a modpack.
- Return test evidence and a recommendation for explicit owner review before any promotion or distribution.
