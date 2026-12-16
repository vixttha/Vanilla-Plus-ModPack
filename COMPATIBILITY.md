# Compatibility and Loader Research

## Owner-selected target

- Minecraft: **26.4**
- Loader: **Fabric**
- Fabric Loader: **0.20.1 stable** (Fabric's official 26.4 announcement, Dec 8, 2026).
- Fabric API: **0.169.4+26.4 stable**, CurseForge file ID **10273003**, uploaded Dec 13, 2026; Apache-2.0.

The owner approved the initial comparison of Forge, NeoForge and Fabric and then selected Fabric. Reopen this choice only if a required mod or compatibility test demonstrates a blocker.

## Proposed core — exact Fabric 26.4 files

| Mod | Version / file | CurseForge file ID | Maturity | Project license |
|---|---|---:|---|---|
| Xaero's Minimap | 26.6.4 — `xaerominimap-fabric-26.4-26.6.4.jar` | 10213660 | Release | All Rights Reserved |
| Xaero's World Map | 1.47.5 — `xaeroworldmap-fabric-26.4-1.47.5.jar` | 10213644 | Release | All Rights Reserved |
| All-in-One VeinMiner & TreeFeller | 1.1.9, Fabric 26.4 listing | Not captured | Release listing; file ID needs recheck | All Rights Reserved |
| Sodium | 0.9.4 — `sodium-fabric-0.9.4-mc26.4.jar` | 10150741 | Release | PolyForm Shield License 1.0.0 |
| Lithium | 0.27.0 — `lithium-fabric-0.27.0-mc26.4.jar` | 10145335 | Release | LGPLv3 |
| Jade | 26.4.1 — `Jade-mc26.4-Fabric-26.4.1.jar` | 10139971 | Release | Custom License |
| Better Statistics Screen | 5.11.0+fn-26.4 — `betterstats-5.11.0-fn-26.4.jar` | 10160664 | Release | Custom License |

Exact file pages:
- [Xaero's Minimap 26.4 Fabric](https://www.curseforge.com/minecraft/mc-mods/xaeros-minimap/files/10213660)
- [Xaero's World Map 26.4 Fabric](https://www.curseforge.com/minecraft/mc-mods/xaeros-world-map/files/10213644)
- [All-in-One project files](https://www.curseforge.com/minecraft/mc-mods/all-in-one-veinminer/files/all) — current indexed listing reports 1.1.9 Release for Fabric 26.4 uploaded Dec 8, 2026. A stale page snapshot did not expose the 26.4 row; verify the exact Fabric 26.4 file ID in the CurseForge App before installation.
- [Sodium 26.4 Fabric](https://www.curseforge.com/minecraft/mc-mods/sodium/files/10150741)
- [Lithium 26.4 Fabric](https://www.curseforge.com/minecraft/mc-mods/lithium/files/10145335)
- [Jade 26.4 Fabric](https://www.curseforge.com/minecraft/mc-mods/jade/files/10139971)
- [Better Statistics Screen 26.4 Fabric](https://www.curseforge.com/minecraft/mc-mods/betterstats/files/10160664)

## Optional and investigation candidates

| Mod | Exact 26.4 Fabric evidence | Status / caution |
|---|---|---|
| Better X-ray | 2.0.0 Release, file ID 10201801, Dec 10; MIT | Optional only. Client-side. Author says intended for singleplayer; server use only with explicit permission. |
| Experience Skills | 26.4.0.0 Beta, file ID 10293234, Dec 14; MIT | Optional experiment only; low early adoption and progression balance need testing. |
| Player Profiles | 1.0.0 Release, file ID 10180220, Dec 10; All Rights Reserved | Investigate. New project with very low adoption; server-side profile persistence, privacy and unmodded-client behavior need validation. |

## Other existing candidates

Tree Harvester and Ore Harvester remain Possible alternatives, not selected. They were historically recorded as requiring Collective. Because the owner selected a combined harvesting candidate, do not add the separate pair or Collective unless the combined mod fails a defined requirement.

Tab Info remains Possible and is not selected; compare its server-side statistics display with Better Statistics Screen before reconsidering. JEI remains Possible but is not selected for the minimal initial core.

## Multiplayer and installation distinctions

- Client-only: Sodium and Better X-ray.
- Client and server / server-aware projects: Xaero's map projects, All-in-One, Lithium, Jade, Better Statistics Screen and Player Profiles. Confirm actual required placement and server behavior from each file's project instructions before installation.
- Experience Skills is client and server; its progression must be server-authoritative in multiplayer.
- X-ray must not be used on a server without explicit permission.
- Public multiplayer compatibility means server rules and technical requirements are met; it is not a blanket guarantee.

## Evidence interpretation

A current official project/file listing proves that a compatible file is published. It does not prove that it installs, launches, coexists with the other selected mods, preserves a world, or is accepted by a public server. No combined runtime or multiplayer tests have been performed.

## Licensing and distribution gate

The licenses above are the project-page labels observed on Dec 16, 2026. Some are All Rights Reserved or custom licenses. Review the actual license terms and CurseForge modpack/manifest distribution rules before public release. The repository's own license does not override any mod author's license.
