# Vanilla Plus ModPack — Mod List Discussion

**Permanent research and decision workspace.** This branch is the knowledge catalog for the Vanilla Plus ModPack; it is not the playable modpack and does not install Minecraft mods.

## Current project direction

- Minecraft target: **26.4**.
- Mod loader: **Fabric selected** after the initial Forge / NeoForge / Fabric comparison.
- Gameplay: recognizable Minecraft survival with deliberate RPG depth in companion progression and exploration; avoid power that trivializes core survival loops.
- Requested features: minimap/navigation, instant whole-tree harvesting, instant vein mining, optional X-ray, individual player statistics, profiles and skills.
- Multiplayer: public servers only where their rules and technical requirements permit the selected mods.
- Seven mods are selected for a **proposed core**; they remain Possible until separately promoted to Confirmed.
- Better X-Ray and Experience Skills remain optional owner-approved ideas; Player Profiles remains an investigation candidate. Other researched candidates remain advisory only.
- Research catalog contains 73 canonical records (59 mod projects and 14 dependency/library records) and 24 feature records, covering inventory, backpacks, building, farming, animals, exploration, world improvements, sound, animations, accessibility and controller input.

## Decision lists

- [Proposed pack selection](PROPOSED.md)
- [Confirmed mods](CONFIRMED.md)
- [Possible mods](POSSIBLE.md)
- [100% denied mods](DENIED.md)
- [Complete mod catalog](MOD-CATALOG.md)
- [Feature coverage](FEATURE-COVERAGE.md)
- [Expanded research findings](RESEARCH-EXPANSION.md)
- [Recommended Vanilla+ shortlist and every inclusion/exclusion rationale](SHORTLIST.md)
- [Complete 30-candidate interaction matrix](INTERACTION-MATRIX.md)
- [Six-area design resolution](DESIGN-RESOLUTION.md)
- [Distribution and license review](DISTRIBUTION-REVIEW.md)
- [Next research and isolated testing plan](NEXT-RESEARCH-TEST-PLAN.md)
- [Proposed item/recipe discovery feature](FEATURE-COVERAGE.md#feat-024--item-and-recipe-discovery)

The decision lists are derived from canonical JSON records in `state/mods/`. The separate proposed selection is canonical in `state/pack-selection.json`; proposed does not mean Confirmed, installed or tested.

## How to add a mod

1. Search the catalog for the mod, its aliases and overlapping functionality.
2. If it is genuinely new, copy [the mod template](templates/MOD-TEMPLATE.md) and assign the next unused `MOD-` ID.
3. Research the author's official project and exact Minecraft 26.4 file for each loader being considered.
4. Record reasons to include and exclude, dependencies, client/server behavior, conflicts, licensing and source evidence.
5. Add it to the Possible list unless the owner explicitly decides otherwise.
6. Update the derived views and run the catalog checks.

A project page's version badges are not proof that a particular file works. Published compatibility, successful installation and tested combined behavior are separate claims.

## Architecture

Built using the BNAI BP-02 persistent knowledge catalog composition (Layers 1–3). Canonical records are stored in `state/`; the Markdown lists are derived views. A repository-local specialist skill is in `skills/mod-list-discussion/SKILL.md`; its presence does not automatically register it in any host.

External catalogs may be consulted by an agent for a specific task, but this branch has no hard-coded peer product, mandatory catalog, external runtime or MCP dependency. Its records remain usable independently.

## Entry points

- [Project design](PROJECT-DESIGN.md)
- [Owner decisions](DECISIONS.md)
- [Categories](CATEGORIES.md)
- [Compatibility policy](COMPATIBILITY.md)
- [Agent contract](AGENTS.md)
- [Operating workflow](WORKFLOW.md)
- [Current handoff](HANDOFF.md)

**Status:** v0.0.1 foundation and research catalog updated with the owner-selected Fabric 26.4 proposal, 73 canonical records (59 mod projects and 14 dependencies) and 24 feature records. No mods have been installed, the combined pack has not been tested, and `main` is unchanged.

## Complete reference documents

- [Complete mod inventory](MOD-INVENTORY.md) — all 59 gameplay/content mods and 14 dependency/library records, with purpose and 26.4 file status.
- [Provenistem and A.R.C.H reconciliation](ECOSYSTEM-RECONCILIATION.md) — verified product pins, installed consumer-version gap and authority boundaries.
