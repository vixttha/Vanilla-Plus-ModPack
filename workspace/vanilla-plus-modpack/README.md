# Veraphify Workspace — Vanilla Plus ModPack

Target repository: https://github.com/vixttha/Vanilla-Plus-ModPack

## Purpose

Use Veraphify to preserve source-backed relationships and project evidence when the modpack's catalog, tests and implementation become stable enough to produce a meaningful graph.

## Current state

- Project research branch: `mod-list-discussion`.
- Catalog checkpoint: `cfeae95cfea5d4b7b7a689decfe2e24d0bdba9a3`.
- Mod List Discussion contains canonical mod/feature records, categories and catalog validation.
- The modpack has no selected loader, no confirmed mods and no combined gameplay implementation.
- No Veraphify archive has been imported yet.

## Archive policy

Do not fabricate a Graphify `graph.json`, `receipt.json`, source citation or discovery record. The first archive should be produced from an exact target commit using a pinned graph producer, then imported and validated by the installed Veraphify tools.

The first useful archive candidate is the catalog foundation itself: canonical feature records, mod records, schemas, catalog tests and their documentation. It must not imply that the Minecraft gameplay features are implemented.
