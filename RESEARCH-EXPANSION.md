# Expanded Vanilla+ Research — 2026-12-16

## Guardrails
Research expansion only. Minecraft 26.4, Fabric, the seven-mod proposed core, optional X-ray/skills and Player Profiles investigation remain unchanged. All 44 research-scope records (MOD-000016–MOD-000059) remain Possible. No installations, CurseForge profile changes, combined tests or main merge.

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
- **MOD-000028 Companion**: strong vanilla-friendly pet safety and reliability candidate.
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
