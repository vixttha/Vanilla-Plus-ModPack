# Project Design — Owner-Approved Baseline

## Product identity

Vanilla Plus ModPack remains recognizably vanilla Minecraft while adding useful quality-of-life improvements and small gameplay expansions. It is not a kitchen-sink, expert-progression or replacement-for-vanilla pack.

## Approved product decisions

1. Quality of life plus small gameplay expansions.
2. Research Forge, NeoForge and Fabric before selecting a loader; the owner has now selected Fabric for the proposed Minecraft 26.4 pack.
3. Include individual player statistics, profiles and skills as desired capabilities.
4. Whole-tree harvesting and vein mining should happen immediately.
5. X-ray is optional and never part of the default experience.
6. Public multiplayer is supported only where the specific server permits the relevant features and installation model.
7. Maintain the permanent Mod List Discussion branch and canonical mod/feature records.
8. Use verified author/project sources and exact version-specific files.

## Proposed foundation

### Runtime

- Minecraft: 26.4.
- Loader: Fabric.
- Fabric Loader: 0.20.1 stable.
- Fabric API: 0.169.4+26.4 stable.

### Proposed core

- Xaero's Minimap.
- Xaero's World Map.
- All-in-One VeinMiner & TreeFeller.
- Sodium.
- Lithium.
- Jade.
- Better Statistics Screen.

These are selected for the proposed core, not yet moved to the Confirmed list. The combined runtime and dedicated-server behavior remain untested.

### Optional / investigation

- Better X-ray: optional client-side utility, separate from the default core; use on servers only with explicit permission.
- Experience Skills: optional experimental feature; its current Fabric 26.4 file is Beta.
- Player Profiles: investigate server behavior, data persistence, privacy and maturity before deciding whether it belongs in the pack.

## Harvesting scope

Use the combined All-in-One candidate instead of installing Tree Harvester and Ore Harvester together. Proposed scope is whole-tree harvesting and connected-ore harvesting. Its additional shovel-based area excavation is outside the approved scope unless separately approved. Activation mode, tool durability, vein limits and structure protection remain test/configuration gates.

## Multiplayer architecture

Classify every mod as client-only, server-required or client-and-server. A client-side convenience mod does not make a feature universally permitted on public servers. Server-side gameplay features require server compatibility and administrator approval. X-ray is not for public servers without explicit permission.

## Version policy

Prefer the latest stable Minecraft version only when the loader and required mods have compatible files and the complete pack has been tested. Preserve a verified playable baseline before upgrades.

## Licensing and distribution

Each third-party mod retains its own license. The Vanilla Plus ModPack repository license does not relicense third-party mods. Follow [DISTRIBUTION-REVIEW.md](DISTRIBUTION-REVIEW.md): CurseForge-first manifest packaging, no JAR mirroring, and separate Modrinth file/permission review. The current proposed core includes Jade's CC BY-NC-SA 4.0 content, so use a free/noncommercial distribution policy unless written permission or a different mod selection resolves that restriction.

See [DESIGN-RESOLUTION.md](DESIGN-RESOLUTION.md) for the completed six-area design recommendation and test gates.

## Explicit non-goals

- A large kitchen-sink or expert progression pack.
- A replacement for vanilla survival.
- Automatically adding every interesting mod.
- Treating every client-side mod as compatible with every public server.
- Treating X-ray as universally permitted.
- Treating file availability as proof of combined runtime compatibility.

## Open design and verification gates

- Confirm the exact individual CurseForge file ID for All-in-One 1.1.9 Fabric 26.4; current indexed listing shows the release, but the exact file ID was not captured.
- Verify dependencies and required client/server placement in the CurseForge App.
- Test harvesting activation, durability, structure protection, vein limits and disabling shovel excavation.
- Test the seven-mod core together in a clean client and dedicated server.
- Review third-party distribution terms.
- Decide default map and waypoint settings.
- Investigate Player Profiles persistence/privacy and Experience Skills progression balance.
- Decide whether X-ray is a separate optional profile or a documented add-on.

## Expanded research scope — not selected

The owner requested additional research across inventory management, backpacks, building, exploration, farming, animals, sound, animations, accessibility, controller input and world improvements. These are research categories only; they do not change the seven-mod proposed core. Alternatives remain separate and must be compared for compatibility, licensing, balance and vanilla-plus fit. Only one backpack mod and one primary sound suite should normally be considered. Full world-generation overhauls are new-world decisions and must not be layered together casually.

No new candidate is Confirmed, installed or combined-tested.
