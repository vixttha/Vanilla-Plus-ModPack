# Expanded Vanilla+ Research — 2026-12-16

## Guardrails
Research expansion only. Minecraft 26.4, Fabric, the seven-mod proposed core, optional X-ray/skills and Player Profiles investigation remain unchanged. All 29 new records remain Possible. No installations, CurseForge profile changes, combined tests or main merge.

## Inventory management
- **MOD-000016 Inventory Management** is the strongest first candidate: sorting, transfer, auto-stack, locked slots, hotbar row swapping and durability alerts. Multiplayer requires client and server.

## Backpacks and portable storage
- **MOD-000017 Packed Up**: straightforward backpack storage; sensible first comparison point.
- **MOD-000018 Traveler's Backpack**: mature project with wearable/customizable backpacks; exact 26.4.11.5.2 file was published Dec 16, so verify beyond project history.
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
