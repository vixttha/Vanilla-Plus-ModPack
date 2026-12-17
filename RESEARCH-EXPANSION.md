# Expanded Vanilla+ Research — 2026-12-16

## Guardrails
Research expansion only. Minecraft 26.4, Fabric, the seven-mod proposed core, optional X-ray/skills and Player Profiles investigation remain unchanged. All 54 research-scope records (MOD-000016–MOD-000069) remain Possible. No installations, CurseForge profile changes, combined tests or main merge.

## Inventory management
- **MOD-000016 Inventory Management** is the strongest first candidate: sorting, transfer, auto-stack, locked slots, hotbar row swapping and durability alerts. Multiplayer requires client and server.

## Backpacks and portable storage
- **MOD-000017 Packed Up**: straightforward backpack storage; sensible first comparison point.
- **MOD-000018 Traveler's Backpack**: mature project with wearable/customizable backpacks; exact Fabric 26.4 Release file 10347005 is verified; it requires MOD-000058 Forge Config API Port and supports disabling special abilities/upgrades through configuration.
- **MOD-000019 Backpacks OG**: five tiers, 27–108 slots, upgrades up to 216 slots and a 16-bucket tank. Powerful but risks weakening survival inventory constraints.
- Do not stack backpack mods. Compare capacity, recipe costs, death/drop behavior, save persistence, equipment slots, server placement and license terms. Initial comparison priority: Packed Up vs Traveler's Backpack.

## Building and decoration
- **MOD-000020 Effortless Structure**: shape building, mirroring, repeating and clipboard. Verify item/tool consumption, claims and permissions.
- **MOD-000021 BetterDeco**: best explicit vanilla-style furniture candidate.
- **MOD-000022 CivicCraft Furniture**: 342 variants with seats, storage and displays; promising but new.
- **MOD-000023 Chiseleded OG**: 2,200+ decorative variants; probably too large for a minimal first pass.
- **MOD-000024 MDM**: modern furniture, less vanilla in style and All Rights Reserved.
- Avoid combining several furniture/block catalogs without a clear visual and gameplay need.

## Farming and food
- **MOD-000025 Croptopia**: 58 crops, 26 fruit trees and 250+ foods; large content expansion, exact Fabric file ID pending.
- **MOD-000026 Farming for Blockheads**: market, chicken nest, feeding trough, sprinklers and fertilizer; requires **MOD-000042 Balm**.
- **MOD-000027 TONI's Farming Expansion**: watering cans, sprinklers, fertilizer, grow lamps, harvesters, sickles and tillers. Very recent file, low adoption and a recent MixinExtras startup fix; low priority until tested.

## Animals and pets
- **MOD-000028 Companion**: conditional pet-safety/conflict-test only if Pet Companions leaves a measured gap; not a default pet-system recommendation.
- **MOD-000029 Mob Breeder**: optional animal husbandry automation; 26.4 file is Beta and has very low adoption. Keep out of default core pending tests.

## Exploration and world improvements
- **MOD-000030 Repurposed Structures**: best fit; adds familiar structure variants and is server-side, with vanilla clients permitted by the author.
- **MOD-000031 ReTerraForged**: major terrain overhaul, new-world-only. The author documents that 26.3 preset worlds do not open on 26.4 because Minecraft removed `minecraft:interpolated`. Requires Java 25, Fabric Loader 0.20.1+ and Fabric API 0.169+.
- **MOD-000032 Better World Generation**: configurable terrain preset, but zero downloads were shown for the exact Fabric 26.4 file at research time.
- **MOD-000033 Countered's Terrain Slabs**: smaller terrain-smoothing option. Version 3.5.2 includes a Lithium raycast compatibility fix, but our exact core still needs testing.
- Do not combine ReTerraForged and Better World Generation. Prefer additive structure variety before full terrain overhaul.

## Sound and atmosphere
- **MOD-000036 Tactile**: broad package combining ambience, wildlife, weather, particles and animations; every effect is switchable.
- **MOD-000038 Sounds**: interaction/UI effects; project metadata says client/server while description says client-only, so verify placement.
- **MOD-000039 AmbientSounds 6**: mature ambient audio; 80.9 MB file.
- **MOD-000040 Atmosfera**: client-side ambient audio; 61.2 MB file.
- Avoid multiple overlapping sound suites by default.

## Animations
- **MOD-000037 Not Enough Animations**: established client-side player-action animation mod.
- **MOD-000036 Tactile**: broader environmental and eating/combat animation package.
- Compare coverage and avoid duplicate/conflicting player-animation systems.

## Accessibility and controls
- **MOD-000034 Simple Zoom**: lightweight client magnification.
- **MOD-000035 Control Freak**: categories, profiles, visual key map and conflict assistance; an input-organization tool, not a full accessibility suite.
- **MOD-000041 Accessibility Alerts**: useful directional sound/hostile-mob visual alerts, but no 26.4 Fabric release was found; blocked for this target.
- **MOD-000043 PadCraft**: controller support, menu navigation, inventory controls and stick settings. Exact 26.4 Fabric release exists, but the project is new and file adoption is low; it is controller/input support, not a complete accessibility suite.
- Preserve Minecraft Java's built-in accessibility menu and subtitles. A supported 26.4 caption/visual-alert enhancement remains an open research gap.

## Dependency-only records
- **MOD-000042 Balm** is included only because Farming for Blockheads requires it.
- **MOD-000044 OG Core 1.4.0** is the exact Fabric 26.4 library file matching Backpacks OG 1.4.0; the OG project lists Chiseleded among its dependent mods. Confirm the minimum compatible OG Core version for each selected dependent mod in CurseForge App. Do not add it unless a dependent mod is selected.

## Suggested evaluation order — not a selection
1. Inventory Management.
2. One backpack: Packed Up vs Traveler's Backpack.
3. Companion.
4. Effortless Structure.
5. BetterDeco.
6. Repurposed Structures.
7. Simple Zoom and Not Enough Animations.
8. One sound/ambience option after comparison.
9. Farming utilities, then optional crop expansion.
10. Terrain-generation overhauls and experimental animal automation last.

## Remaining gates
- Capture Croptopia's exact individual Fabric 26.4 file ID.
- Verify all dependencies and client/server placement in CurseForge App.
- Review each third-party license and manifest distribution rules.
- Compare backpack capacity, recipes, persistence and multiplayer.
- Test new-world generation and preserve existing saves before terrain changes.
- Test Lithium + Terrain Slabs despite the published fix.
- Find a supported 26.4 Fabric accessibility-alert/caption enhancement.


## Follow-up research expansion — 2026-12-16

All entries below remain Possible. No mod was confirmed, installed or added to the proposed core.

### Inventory management — compare, do not stack
- MOD-000045 Mouse Wheelie 1.16.7 — Fabric 26.4 Release, file 10252853, client-only, Apache-2.0. Sorting, scrolling and refill convenience; Fabric API is in the runtime foundation. Best first lightweight inventory candidate.
- MOD-000046 Inventory Profiles Next 2.3.9 — Fabric 26.4 Release, file 10313338, client-only, AGPLv3; requires MOD-000055 libIPN. Advanced sorting, moving matching items, locked slots and gear sets. More powerful than the minimum requirement.
- MOD-000016 Inventory Management remains Possible, but its Client & Server environment and All Rights Reserved license make it less suitable as client-only convenience on arbitrary public servers.
- Recommendation: evaluate Mouse Wheelie first; compare Inventory Profiles Next only if its advanced features are wanted. Do not stack either alongside Inventory Management without a specific reason.

### Backpacks — exact dependency closure
- MOD-000017 Packed Up 1.1.2 — Fabric 26.4 Release, file 10144614. Standard storage starts at 27 slots; higher tiers reach 72. The author FAQ permits modpack use, but it requires MOD-000056 SuperMartijn642's Config Lib and MOD-000057 SuperMartijn642's Core Lib, both separately labelled All Rights Reserved.
- MOD-000018 Traveler's Backpack 11.5.2 — Fabric 26.4 Release, file 10347005. Requires MOD-000058 Forge Config API Port (26.4.2, file 10245114) plus the existing Fabric API runtime. The author documents configuration to disable special abilities and functional upgrades; this could allow a storage-focused Vanilla+ configuration.
- MOD-000019 Backpacks OG remains the high-capacity alternative; its up-to-216-slot progression is a balance concern.
- Recommendation: Packed Up is mechanically simpler; Traveler's Backpack is more configurable and has a cleaner documented modpack permission path. Test one only.

### Farming and food
- MOD-000047 RightClickHarvest 4.7.2+26.4.x — Fabric 26.4 Release, file 10160600, MIT; requires MOD-000052 JamLib. It is a small crop-harvesting QoL candidate, but its project environment is Client & Server, so it is not guaranteed on arbitrary public servers.
- Farming for Blockheads remains a larger market/automation expansion requiring Balm. Croptopia remains a broad crop/food expansion with its exact file ID still pending.
- Recommendation: evaluate RightClickHarvest before market systems or large food catalogs.

### Animals and pets
- Companion remains the strongest vanilla-friendly animal candidate because it focuses on pet safety and reliability rather than introducing a large new creature roster.
- Mob Breeder remains Beta/experimental automation and is not recommended for the default pack.
- No new animal-content mod is promoted in this round; preserving vanilla animal behavior remains the default.

### Building and decoration
- BetterDeco 2.0.7 (file 10172778) remains the clearest vanilla-style furniture candidate, but adoption is comparatively low; test models, recipes and block count before selection.
- Effortless Structure 4.1.1 (file 10187685) offers shape building, mirroring and clipboard/copy tools. It is a server-aware building utility, not a harmless cosmetic add-on; verify resource consumption, permissions, claims and container-copy behavior before considering survival use.
- Recommendation: BetterDeco first for decoration; Effortless Structure remains optional and must pass a survival-balance review.

### Exploration and world improvements
- Repurposed Structures 7.9.1 (file 10325632) remains the strongest additive exploration candidate. It is server-side/world-generation content and only benefits a world when the server has it; new structures generate in new chunks.
- ReTerraForged and Better World Generation remain major terrain/worldgen choices, not ordinary QoL. Keep them out of the first Vanilla+ pass.
- MOD-000048 Visuality 0.8.0 (file 10175122) and MOD-000049 Falling Leaves 2.0.9 (file 10187798) are client-side cosmetic candidates. Both require MOD-000053 Cloth Config API; neither changes world generation.

### Sound and atmosphere
- Tactile remains a broad suite with many configurable effects but comparatively low adoption.
- AmbientSounds 6 remains the mature ambient-sound candidate; Sounds focuses more on interaction/UI effects.
- MOD-000051 Sound Physics Remastered 1.5.4+26.4 (file 10184225) adds attenuation, reverberation and absorption through blocks. Its 26.4 Fabric file is Beta, so keep it conditional and out of the default pack until a Release appears.
- Recommendation: choose one primary ambient/interaction suite first; treat Sound Physics as a later acoustic layer, not a replacement for ambience.

### Animations
- Not Enough Animations remains the focused player-action option.
- Tactile is broader and overlaps some cosmetic/ambient features.
- Visuality and Falling Leaves add particles/foliage, not full player animation systems. Do not stack multiple broad effect packages without a measured reason.

### Accessibility and input
- MOD-000050 Controlify 4.1.0+mc26.4 — Fabric 26.4 Release, file 10208808, LGPLv3; requires MOD-000054 YetAnotherConfigLib (3.9.12, file 10154149). It is the more established controller-support candidate compared with PadCraft, but project metadata labels it Client & Server; verify exact placement and test controller/menu navigation.
- Simple Zoom and Control Freak remain focused zoom/keybind tools.
- Accessibility Alerts still has no verified 26.4 Fabric file. Better Subtitles also has no verified 26.4 Fabric file in this research pass. A supported caption/visual-alert enhancement remains an open gap.

### Dependency closure and core corrections
- MOD-000052 JamLib supports RightClickHarvest.
- MOD-000053 Cloth Config API supports Visuality and Falling Leaves.
- MOD-000054 YetAnotherConfigLib supports Controlify.
- MOD-000055 libIPN supports Inventory Profiles Next.
- MOD-000056 and MOD-000057 support Packed Up.
- MOD-000058 Forge Config API Port supports Traveler's Backpack.
- MOD-000059 TCDCommons API supports Better Statistics Screen. Its custom license permits compiled binary inclusion only in CurseForge- or Modrinth-hosted modpacks.
- Fabric API 0.169.4+26.4 remains the canonical runtime foundation; it is not duplicated as a gameplay-mod record.
- All-in-One VeinMiner & TreeFeller 1.1.9 now has exact Fabric file ID 10147818 verified. The shovel module remains excluded pending separate approval.

## Updated evaluation order — recommendations only
1. Mouse Wheelie versus Inventory Profiles Next versus Inventory Management.
2. Traveler's Backpack versus Packed Up; select at most one.
3. Companion for pet safety.
4. RightClickHarvest for small farming QoL; keep server requirements explicit.
5. BetterDeco for decoration; Effortless Structure only after survival/permission review.
6. Repurposed Structures for a server-controlled world; no terrain overhaul yet.
7. Not Enough Animations versus Tactile; Visuality/Falling Leaves as focused cosmetic alternatives.
8. Controlify versus PadCraft for controller support.
9. AmbientSounds/Sounds/Tactile comparison; Sound Physics remains Beta and conditional.
10. Large crop catalogs, terrain overhauls and animal automation last.

## Updated remaining gates
- Verify selected dependencies and server/client placement in CurseForge App before any installation.
- Test inventory interactions and backpack persistence/death behavior.
- Test RightClickHarvest on a dedicated Fabric 26.4 server if selected.
- Test Controlify with the intended controller and keybind layout.
- Test cosmetic particle density and sound performance; avoid overlapping suites.
- Keep TCDCommons custom license platform-limited to CurseForge/Modrinth pack distribution.
- Capture Croptopia's exact individual Fabric 26.4 file ID and continue searching for 26.4 accessibility captions/visual alerts.


## Pet system and additional vanilla-style mobs — 2026-12-16

### Pet-system recommendation

The pet requirement needs a deliberate choice between lightweight animal care and a full companion progression system:
- MOD-000028 Companion is not part of the default pet shortlist. Test only if Pet Companions leaves a measured safety gap; first verify whether Companion recognizes Pet Companions entities or only ordinary tamed pets/leashed mobs.
- MOD-000065 Pet Companions is the strongest complete pet-management candidate: naming, follow/close behavior, passive/defend/aggressive modes, recovery, levels, species bonuses, expeditions, guild ranks, retinue, storage and sanctuaries. Its 26.4 Fabric Release is file 10148691 (12.2 MB; 92 downloads at check time). It is a full RPG progression system, not a light pet QoL mod. Author explicitly permits modpack distribution through CurseForge/Modrinth; do not rehost elsewhere. The exact file metadata explicitly identifies 26.4; the Requirements paragraph is stale (26.3/26.2). Requirements list Java 25, Fabric Loader, Fabric API and both client/server; runtime testing remains necessary.
- MOD-000064 Tame Every Mob has Follow/Stay/Wander, Passive/Defensive/Aggressive, pet healing, equipment, upgrades, Mob Pockets and recall. It also makes hostile/powerful mobs tameable and includes ride-anything/giant/combat-duplicate upgrades. Too much power creep for default Vanilla+; All Rights Reserved and no explicit modpack permission found.
- MOD-000066 [CMSJ] Pets is excluded from multiplayer consideration: author labels it Beta and says only singleplayer testing has been performed. It adds 60+ pets, skill trees, resource production and powerful mounts; exact file ID remains pending.
- MOD-000062 Clutter: Bestiary and MOD-000063 Ambient Creatures each add tameable wildlife, but neither is a complete pet-management UI. Do not assume their animals integrate with Companion or Pet Companions.

### Wildlife and mob additions
- MOD-000060 Friends&Foes 5.0.8, Fabric 26.4 Release file 10321930. Restores Mob Vote concepts (Copper Golem, Crab, Glare, Moobloom, Iceologer, Rascal, Tuff Golem, Wildfire, Illusioner and Zombie Horse) and includes Mauler updates. Strongest vanilla-like mob candidate; includes hostile encounters and structures. Fabric API required; Mod Menu and YACL optional. Author explicitly permits modpack use with credit/link back under CC BY-NC-ND 4.0; that license is noncommercial/no-derivatives.
- MOD-000061 Variants&Ventures 1.0.31, Fabric 26.4 Release file 10323075. Adds biome-appropriate hostile variants and spawn changes; compact and configurable, but increases combat variety. Optional later layer. YACL optional; no required dependency. Author permits modpack use with credit/link back under CC BY-NC-ND 4.0; noncommercial/no-derivatives terms still apply.
- MOD-000063 Ambient Creatures 0.3.0-beta, Fabric 26.4 file 10146660. Detailed author documentation lists four species: capybara, penguin, raccoon and owl (the page header still says three). Capybara is tameable; raccoon and owl are WIP; only penguins and owls currently make sounds. The raccoon may leave a chest stuck open. The 26.4 file has 428 downloads at check time; no dependencies.
- MOD-000062 Clutter: Bestiary 1.2.3, Fabric 26.4 Release file 10341614, MIT. Adds 20+ creatures across Overworld, Nether and End. Includes real-world animals but also magical/whimsical creatures, item/progression mechanics and some neutral/hostile species. Several are tameable. The 26.4 file has 43 downloads at check time. Required dependency: MOD-000067 Architectury API 23.2.3, file 10305251; optional Trinkets; Fabric API is in runtime_foundation. The public wiki does not document a complete per-species enable/disable matrix.

### Recommended test order
1. Test Pet Companions alone as the primary progression system.
2. Test Companion only if Pet Companions leaves a measured safety gap; it is conditional conflict-test only, not a default second pet system.
3. Test Friends&Foes alone; inspect mob behavior, structures, server stability and spawn density.
4. Compare Ambient Creatures with Clutter: Bestiary on separate fresh worlds; do not install both together initially.
5. Test Friends&Foes with the selected wildlife mod only after each passes alone.
6. Test Variants&Ventures separately; compare hostile encounter frequency and difficulty.
7. Verify every dependency and license/distribution condition in CurseForge App before owner selection.

All new records remain Possible. No new mod is Confirmed, installed or combined-tested; the seven-mod proposed core remains unchanged.


## Owner decision reconciliation — 2026-12-16

The owner has now selected **full companion progression** and **a balanced mixture of realistic wildlife and Minecraft-style/fantasy creatures**. This supersedes earlier language that treated RPG progression as outside the desired pack boundary. RPG depth is acceptable; progression that trivializes core survival, exploration, combat, gathering, travel or economy is not.

- **Pet Companions (MOD-000065)** becomes the primary full-system test candidate, not a merely optional RPG experiment. Its 26.4 Fabric Release is 1.3.0/file 10148691; the file metadata is correct while the Requirements paragraph is stale. It documents unlock challenges, levels 1–100, ten-level seals, talents/training, expeditions, guild ranks/villages and sanctuaries. With guild mode ON, the two-slot retinue has one companion out at a time; guild limits are 2/4/8/14/22/unlimited. With guild mode OFF, there are no limits and every companion can be summoned anywhere, so the intended pack must keep guild mode ON. Use Java 25 and both client/server; exact runtime compatibility remains untested.
- **Companion (MOD-000028)** is conditional safety/conflict-test only. First test Pet Companions alone; only investigate Companion if a specific safety gap remains. Verify entity recognition before any pair test. All Rights Reserved; no explicit public modpack permission located.
- **Mochi Pets (MOD-000068)** is newly cataloged as a possible single-species alternative. Exact Fabric 26.4 Release 0.34.2+26.4 is Modrinth version ID 6dqcgr9r. It has rich personality, home and progression systems, but also flight/morphs, combat, vein/tree mining and a 54-slot backpack. It requires GeckoLib; the exact Fabric 26.4 GeckoLib file found is Alpha 5.6-alpha-1 (MOD-000069), and modpack permission is unresolved. Both records remain blocked from normal testing.
- **Tame Every Mob (MOD-000064)** remains a secondary alternative; its breadth, hostile-mob taming, ride upgrades and storage need a high power-budget review and distribution permission.
- **[CMSJ] Pets (MOD-000066)** remains blocked for multiplayer because the author says Beta and singleplayer-only tested.
- **Friends&Foes (MOD-000060)** is the first vanilla-like Mob Vote/creature layer. Compare **Clutter: Bestiary (MOD-000062)** as a broad realistic-plus-magical wildlife layer with **Ambient Creatures (MOD-000063)** as the smaller realistic option. Test separately before combining; add **Variants&Ventures (MOD-000061)** only after the base ecosystem passes.

The complete staged plan is [NEXT-RESEARCH-TEST-PLAN.md](NEXT-RESEARCH-TEST-PLAN.md). It is planning only; no profile installation or runtime test is authorized.


## Triple-check reconciliation — 2026-12-16

- Pet Companions: exact 26.4 Release metadata is verified; the project Requirements paragraph is stale (26.3/26.2). Use Java 25, Fabric Loader, Fabric API and both client/server. Guild rank caps are 2/4/8/14/22/unlimited; guild mode off removes limits. The two-slot retinue is not a total roster cap.
- Pet progression boundary: Pet Companions documents vanilla mobs. Clutter/Ambient tameables remain native tamables unless explicit integration is proven.
- Companion MOD-000028: conditional safety/conflict-test only. Do not include by default or treat as a second progression system; no explicit public modpack permission was found.
- Wildlife ranking: Clutter: Bestiary is preferred first (20+ real/fantasy species, MIT, 26.4 Release 1.2.3/file 10341614, 43 file downloads at check time). Ambient Creatures is fallback (four species listed in detailed author docs despite stale three-mob header; 26.4 artifact 0.3.0-beta/file 10146660, 428 downloads; raccoon/owl WIP). Friends&Foes remains the vanilla-style layer.
- JEI MOD-000011: returned to the optional shortlist, not the core. Exact Fabric 26.4 Beta 32.5.0.10/file 10326706, MIT. The actual combined recipe count remains unmeasured.
