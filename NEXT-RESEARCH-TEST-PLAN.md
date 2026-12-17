# Next Research and Testing Plan — Vanilla Plus ModPack

**Checkpoint:** 2026-12-16  
**Branch:** `mod-list-discussion`  
**Target:** Minecraft 26.4 · Fabric  
**Status:** Research and design resolution complete; runtime testing has NOT been executed. See DESIGN-RESOLUTION.md and DISTRIBUTION-REVIEW.md. No mods installed, no CurseForge profile changed, no main merge or release authorized.

## 1. Decisions and evidence reconciled

### Pet progression — Pet Companions is the primary candidate

- Exact 26.4 Fabric Release: Pet Companions 1.3.0, CurseForge file **10148691**.
- The file metadata explicitly identifies 26.4/Fabric/Release. The project description's Requirements paragraph is stale and still says 26.3 or 26.2. Treat this as a documentation defect, not as absence of a 26.4 artifact.
- Requirements list **Java 25**, Fabric Loader and Fabric API; the mod is required on both client and server. The proposed runtime foundation already pins Fabric Loader 0.20.1 and Fabric API 0.169.4+26.4. Runtime compatibility remains untested.
- The author documents singleplayer, LAN and dedicated-server use, per-player persistence across death, and guild mode.
- **With guild mode ON**, the retinue has two slots: one companion is out and the other can be swapped in. This is NOT a two-companion total cap: guild ranks allow owned rosters of 2, 4, 8, 14, 22 and unlimited at Grandmaster. **With guild mode OFF**, the author says there are no limits and every companion can be summoned anywhere. That unbounded mode is not suitable for the intended balanced pack; keep guild mode ON in the candidate profile and test OFF only as an adversarial control. Sanctuaries can host up to three companions; lending and expeditions add further entity/state interactions.
- High-impact abilities need adversarial review: Silverfish mining speed, Blaze ore smelting/fire-lava rescue, Villager trade discounts, Allay item/XP collection, Bee/Panda crop growth, Piglin Brute bartering/combat, Enderman reach/projectile avoidance/void rescue, Warden detection/immunities and Wither Skeleton lifesteal/Wither damage.

### Vanilla companions versus modded tameables

Pet Companions' official description says it turns **vanilla mobs** into companions. No generic modded-mob progression integration is documented. Therefore:
- Pet Companions owns the progression layer for its documented vanilla roster.
- Clutter/Ambient tameable animals retain their own native taming, breeding and behavior.
- Do not promise that modded wildlife gets Pet Companions levels, talents, guild unlocks or expeditions.
- Test representative custom species to confirm actual behavior, but treat integration as unsupported unless explicit compatibility evidence appears.

### Companion (MOD-000028)

Companion is **conditional safety/conflict-test only**, not a second default pet system. First test Pet Companions alone. Only investigate Companion if a specific safety gap remains (portal/chunk-unload recovery or friendly-fire protection). Check whether Companion recognizes Pet Companions entities; do not assume it does. Its All Rights Reserved terms have no explicit public modpack permission in the reviewed source.

### Wildlife ranking

- **Friends&Foes (MOD-000060):** base vanilla-style Mob Vote/hostile-content layer; 26.4 Release 5.0.8, file 10321930. Latest update includes a zombie-horse trap server-crash fix, Glare animation fix and Mauler underground fix. It adds some hostile mobs and structures, not just passive wildlife.
- **Clutter: Bestiary (MOD-000062):** preferred first wildlife candidate; 20+ species across real and imaginative themes, with tameables and ecological/gameplay mechanics. 26.4 Release 1.2.3, file 10341614; 43 downloads on that exact file at research time; requires Architectury API MOD-000067 (23.2.3/file 10305251); MIT. Low adoption is a test-risk indicator, not proof of instability. No complete per-species enable/disable matrix was found in its public guide.
- **Ambient Creatures (MOD-000063):** fallback, smaller mostly passive layer. Detailed author documentation lists four species—capybara, penguin, raccoon and owl—even though the page header says three. Exact 26.4 artifact is 0.3.0-beta/file 10146660; CurseForge labels its file type Release, but the artifact is Beta-named. 428 downloads at research time; MIT; no required dependencies. Raccoon and owl behaviors are WIP; only penguins and owls currently make sounds; raccoons can leave chests stuck open.
- **Variants&Ventures (MOD-000061):** later optional hostile-variant layer, only after the base ecosystem passes.

Downloads are not compatibility proof. Each mod must pass its own isolated test.

### Recipe viewer — RRV preferred, JEI alternative

Use one recipe viewer only.

- **RRV:** preferred first test. Exact Fabric 26.4 Release 9.0.4, file 10220937; MIT; no required dependencies listed on its official Relations page. Traveler's Backpack lists RRV as an optional integration.
- **JEI (MOD-000011):** alternative if Jade's Show Recipes and Show Uses shortcuts are essential and RRV does not support them. Exact Fabric 26.4 Beta 32.5.0.10, file 10326706; MIT. Jade's official description explicitly says those shortcuts require JEI.
- Do not install RRV and JEI together by default. Compare search, recipe/usage coverage, Backpack integration, keybinds and screen readability.
- The combined registered recipe count has not been measured. Do not invent one. Measure actual loaded recipe registrations and item-use lookups after the candidate content stack is assembled.
- Keep cheat mode and unintended recipe actions disabled for survival use. JEI remains the Beta fallback, not the default recommendation.

## 2. Stage A — Core + QoL baseline

No pet or extra-mob candidates in this stage. This isolates the existing proposal and the everyday quality-of-life layer.

### A0 — Lock the baseline environment

Pin:
- Minecraft 26.4
- Java 25
- Fabric Loader 0.20.1
- Fabric API 0.169.4+26.4, file 10273003
- Exact seven-mod proposed core from `PROPOSED.md`, with exact dependency closure

Do not change the existing CurseForge profile. The eventual test must use a separate disposable profile and a new disposable world.

### A1 — Core-only control

Run the seven-mod core without newly researched content mods:
- Clean client startup and shutdown.
- Fresh-world creation, save, reload and backup/restore.
- Minimap/world-map behavior and waypoints.
- Jade and statistics screens.
- Sodium/Lithium performance baseline.
- All-in-One tree/vein behavior, durability, activation, structure protection and disabled shovel excavation.
- Clean dedicated-server startup and two-client join where the exact mods require server placement.
- Record client FPS, memory, server TPS/MSPT and logs.

This is the control dataset for later comparisons.

### A2 — QoL additions, one at a time, then together

Evaluate each candidate separately against the A1 control, then combine only those that pass:
1. **Mouse Wheelie (MOD-000045):** sorting, transfer, keybind conflicts and client/server behavior.
2. **Controlify (MOD-000050):** exact 4.1.0+mc26.4/file 10208808; required YACL MOD-000054 (file 10154149) and Fabric API. Test an Xbox controller through title screens, inventory, Backpack, recipe viewer, maps, Jade, pet menus and text entry.
3. **Traveler's Backpack (MOD-000018):** exact 26.4 Release 11.5.2/file 10347005; required Forge Config API Port MOD-000058/file 10245114. Test storage-focused configuration, tier recipes, eleven upgrades, death behavior, save persistence and ability toggles. Do not stack another backpack mod.
4. **RightClickHarvest (MOD-000047):** required JamLib MOD-000052; test replanting, tool/durability rules and server authority.
5. **BetterDeco (MOD-000021):** 100+ furniture pieces; inspect recipe costs, block palette, survival acquisition and interaction behavior.
6. **RRV:** preferred first recipe-viewer test; exact 26.4 Fabric Release 9.0.4/file 10220937, MIT, no required dependencies. Test search, recipe/usage views, Backpack integration, keybinds and recipe sync.
7. **JEI (MOD-000011):** alternative only if Jade's Show Recipes/Show Uses shortcuts are required and RRV does not provide them. Exact 26.4 Fabric file 10326706 is Beta. Never install RRV and JEI together by default.

For the recipe audit, record two separate measures:
- Static recipe resources shipped by each mod/datapack, grouped by namespace.
- Actual recipes registered by the running candidate profile, grouped by namespace and recipe type.

Do not confuse furniture/item counts with recipe counts. The final report must state the measured counts, exact profile manifest and method used. If the actual recipe registry cannot be exported reliably, mark the total unmeasured rather than guessing.

**Stage A exit:** stable core + selected QoL set, repeatable baseline metrics, no save or dependency errors, and a documented decision on whether RRV or JEI materially improves discovery. Use one viewer only; JEI remains the Beta fallback.

## 3. Stage B — Pet Companions isolation

Use the passing A-stage baseline and **Pet Companions as the only active pet progression system**. Do not add Companion by default.

### B1 — Progression and entity lifecycle

Test:
- Unlock challenges and advancement tracking.
- Level 1–100 progression and XP sharing.
- Ten-level seals, item/XP tributes and companion-specific tasks.
- Vitality, strength and gift talents; training focus.
- Naming, skins, commands, passive/defend/aggressive modes and target marking.
- Defeat/recovery timers, sleeping recovery, healing while dismissed and death persistence.
- Dimension travel, portals, chunk unload/reload, logout/login and server restart.
- Guild mode on/off and the different behavior for new versus existing worlds.
- All guild rank caps, especially Master (22) and Grandmaster (unlimited); verify that guild mode ON maintains one companion out at a time and that guild mode OFF removes limits/allows all companions to be summoned.
- Two-slot retinue, one summoned companion, guild storage, sanctuaries, sanctuary caps, companion lending and expeditions.
- Two-player ownership, lending, permissions, simultaneous entities and save persistence.

### B2 — Ability balance

Record baseline versus companion-assisted outcomes for:
- Silverfish: mining speed at levels 1/50/100, with and without Efficiency.
- Blaze: ore smelting, fire/lava damage and rescue.
- Villager: trade discounts, owned offers and villager leveling.
- Allay: item collection and XP-orb behavior.
- Bee/Panda: crop/bamboo/sugarcane/cactus growth rates.
- Piglin Brute: bartering, aggression and Nether combat.
- Enderman: reach, projectile avoidance and void rescue.
- Warden: mob detection and damage/immunity effects.
- Wither Skeleton: Wither application, lifesteal and damage.

Reject or disable a bonus only if a documented supported configuration exists; do not assume per-ability nerfs are configurable. The public settings menu documents sound/cooldown/portrait/spawn-egg display options, not ability-power controls.

### B3 — Modded-tameable boundary

After Pet Companions passes alone, test one representative tameable from Clutter (for example red panda, coati or capybara) and one from Ambient Creatures (capybara). Verify native taming/behavior and whether the Pet Companions menu actually recognizes them. If not, record them as native tameables, not progression companions.

### B4 — Conditional Companion conflict test

Only if a specific pet-safety gap remains:
- Test Companion alone with vanilla wolves/cats/parrots and leashed mobs.
- Record portal following, chunk-unload recovery, low-health behavior and friendly fire.
- Determine whether it recognizes Pet Companions entities at all.
- If it does, test the pair for duplicate teleports, follow loops, ownership changes, damage, recovery timers and persistence.
- Do not include it in the final public pack unless the measured benefit justifies it and distribution permission is resolved.

**Stage B exit:** a clear progression/balance report and an explicit decision whether Pet Companions alone is sufficient.

## 4. Stage C — Wildlife tests, individually

Use separate disposable worlds for each run, with the same seed/settings where practical. Do not combine mob mods yet.

### C1 — Friends&Foes alone

Test:
- Each added mob's spawn biomes, frequency, passive/neutral/hostile role and AI.
- Mob Vote concepts, hostile encounters and related structures.
- Zombie-horse trap, Glare animation and Mauler underground behavior.
- Drops, structures, loot and new-chunk generation.
- Client/server logs, mob caps and performance.

### C2 — Clutter: Bestiary alone (+ Architectury API)

Test:
- Representative real and imaginative species across Overworld, Nether and End.
- Taming/breeding, crop-growth effects, item foraging, beaver log stripping, combat helpers and butterfly-elytra progression.
- Capybara water/sleep behavior, seasonal Stoat coats, Manta Ray predation, turtle breeding and AI-search cost.
- Species overlap with vanilla mobs and biome appropriateness.
- Whether config can disable or tune individual species; if not documented, test the shipped spawn rules rather than assume control exists.

### C3 — Ambient Creatures alone

Test all four documented species:
- Capybara taming, follow/sit and spawning.
- Penguin fish hunting, item pickup and ice behavior.
- Raccoon chest-food behavior, stuck-open chest issue and WIP behavior.
- Owl flight, ambient audio and WIP behavior.
- Verify the species count and sound behavior in the exact 26.4 file, because project headers are stale.

### Common wildlife evidence

For every mod record:
- Biomes/dimensions and spawn frequencies.
- Passive/neutral/hostile entity counts.
- Mob-cap pressure, despawn and pathfinding.
- Sound, animation, models and visual consistency.
- Drops, breeding, taming and special abilities.
- Structures/loot and new-chunk behavior.
- Client FPS, memory, server TPS/MSPT and logs.
- Any duplicate species, abnormal AI loops, item loss or world/save issues.

**Stage C exit:** each mod receives an isolated pass/fail/conditional result with evidence. A version listing alone is not a pass.

## 5. Stage D — Combined ecosystem and spawn-density balance

Only use wildlife mods that passed Stage C.

### D1 — Preferred pair

**Friends&Foes + Clutter: Bestiary**.

This is the preferred first combined ecosystem because Friends&Foes supplies recognizable Minecraft-style creatures while Clutter adds the desired real/fantasy wildlife mix.

### D2 — Fallback pair

**Friends&Foes + Ambient Creatures**.

Use this if Clutter creates too much complexity, spawn pressure, gameplay power or performance cost.

### D3 — Do not stack both wildlife mods by default

Clutter and Ambient both include capybaras. Test them together only if their unique species/behaviors justify the overlap and both separate-pair results pass. Otherwise choose one wildlife foundation.

### D4 — Hostile overlay

Add **Variants&Ventures** only after the base pair passes. Measure the change in hostile encounter frequency, difficulty, drops and server load. It is optional, not required to satisfy the balanced real/fantasy mob direction.

### Repeatable density protocol

- Use fixed seed, view distance, simulation distance, difficulty, player count and test route.
- Sample representative plains, forest, swamp/river and cold biomes.
- Use matched 15-minute windows across day/night and repeat each run three times.
- Record per-species counts, total passive/neutral/hostile counts, mob-cap occupancy, despawns and pathfinding anomalies.
- Compare every combined run to the A1 vanilla/core control and the relevant C-stage individual runs.
- Report the actual counts and deltas. Do not invent a universal spawn-rate setting or claim a species is configurable unless the file proves it.

**Stage D exit:** selected ecosystem pair, spawn-density evidence, hostile difficulty comparison and acceptable client/server performance.

## 6. Stage E — Full integration preview

Combine only the candidates that passed:
- Existing seven-mod proposed core.
- QoL candidates that passed A2, with exact dependencies.
- Pet Companions as the single primary progression system.
- Friends&Foes plus the selected wildlife candidate.
- Variants&Ventures only if D4 passes and it adds needed value.
- One recipe viewer only: RRV preferred; JEI only as the alternative if Jade's JEI-specific shortcuts are required and the owner accepts its Beta maturity.
- Controlify only if the controller/menu test passes.
- No separate worldgen package in the first content pass. If more worldgen is desired, test Repurposed Structures and Ecologics separately and choose at most one for the first release.

Test:
- Clean client, LAN and dedicated Fabric 26.4 server with two clients.
- New world creation; existing saves remain untouched.
- Save/reload, backup/restore, dimension travel, chunk unload, death and server restart.
- Player ownership and pet persistence.
- Recipe registry and RRV/JEI lookup, with exactly one viewer enabled; test Jade's recipe/usage shortcuts explicitly.
- Controller navigation through all selected modded screens.
- Pet Companions guild villages and Friends&Foes structures, new chunks, spawn balance, mob caps and world performance. Defer Repurposed Structures/Ecologics until a separate worldgen comparison passes.
- Conflicts, keybind overlap, missing dependencies, log warnings and crashes.
- Public multiplayer behavior and each mod's distribution/license conditions.

The preview is not a release. Preserve a locked manifest, exact file IDs, dependency closure, test logs and known limitations.

## 7. Acceptance targets and evidence

A candidate passes only when:
- Exact 26.4 Fabric file and dependency closure are pinned.
- Clean client and dedicated-server startup succeed.
- No crashes, corrupt saves, lost companions, duplicated entities or item duplication. Guild mode must remain ON; reject unbounded guild-mode-off behavior for the intended pack.
- Player ownership, persistence, commands and recovery behave predictably.
- Companion bonuses do not trivialize core survival loops.
- Mob ecology is biome-appropriate without pathological crowding or hostile pressure.
- Server sustains 20 TPS with p95 MSPT at or below 50 ms on the recorded test hardware; recurring spikes above 100 ms require investigation.
- Client performance regression is measured against the same A-stage control; target no more than 15% median-FPS loss under the same scene/settings.
- All license and modpack distribution permissions are satisfied.

Record test hardware and settings. The performance targets are evaluation thresholds, not claims about current performance.

## 8. Authorization boundary

- No mods installed now.
- No existing CurseForge profile changed.
- No test world created yet.
- No mod marked Confirmed or Denied.
- No change to the seven-mod proposed core.
- No main merge, public release or public distribution.
- This document authorizes research and planning only; runtime execution requires separate explicit authorization for a disposable profile.
