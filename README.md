# Vanilla Plus ModPack — Mod List Discussion

**Permanent research and decision workspace.** This branch is the knowledge catalog for the Vanilla Plus ModPack; it is not the playable modpack and does not install Minecraft mods.

## Current project direction

- Minecraft target under research: **26.4**.
- Mod loader: **not selected**; compare Forge, NeoForge and Fabric.
- Gameplay: quality-of-life improvements and small gameplay expansions that preserve vanilla Minecraft.
- Requested features: minimap/navigation, instant whole-tree harvesting, instant vein mining, optional X-ray, individual player statistics, profiles and skills.
- Multiplayer: public servers only where their rules and technical requirements permit the selected mods.
- No individual mod is confirmed yet.

## Decision lists

- [Confirmed mods](CONFIRMED.md)
- [Possible mods](POSSIBLE.md)
- [100% denied mods](DENIED.md)
- [Complete mod catalog](MOD-CATALOG.md)
- [Feature coverage](FEATURE-COVERAGE.md)

The lists are derived from the canonical JSON records in `state/mods/`. Each mod has one permanent ID and exactly one decision status.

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

**Status:** v0.0.1 foundation installed. Research candidates are not final selections. No mods have been installed or tested together.
