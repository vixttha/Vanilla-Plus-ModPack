# Vanilla Plus ModPack — Planned Test Cases

These cases describe intended verification. They are not execution receipts and do not claim that the modpack or any candidate mod has passed.

| Case | Area | Priority | Suggested implementation | Expected outcome |
|---|---|---|---|---|
| CATALOG-001 | Catalog | P0 | Python standard library and catalog tests | Every mod and feature has a unique permanent ID and exactly one valid decision status. |
| CATALOG-002 | Catalog | P0 | Validate canonical JSON records against derived Markdown views | Confirmed, Possible and 100% Denied lists match canonical records exactly. |
| FEATURE-001 | Feature coverage | P0 | Validate feature-to-mod references | Every candidate mod reference resolves and desired features remain independent of implementations. |
| COMPAT-001 | Compatibility | P0 | Review exact CurseForge file pages and loader metadata | Minecraft version, loader, file version, maturity and dependencies are recorded for every selected mod. |
| COMPAT-002 | Compatibility | P1 | Install each loader candidate in a disposable profile | The selected loader launches the exact pinned mod set without unresolved dependency or loader conflicts. |
| MULTI-001 | Multiplayer | P0 | Test on a permitted server with client-only and server-required sets | The pack clearly identifies which features work on an unmodified server and which require server installation. |
| WORLD-001 | World safety | P0 | Disposable survival world with natural trees and player-built wooden structures | Whole-tree harvesting behaves as configured and does not unexpectedly destroy protected player builds. |
| WORLD-002 | Vein mining | P0 | Disposable world with connected ores, tools and enchantments | Vein mining behavior, tool use, enchantments and durability are predictable and documented. |
| XRAY-001 | Optional utility | P0 | Compare default profile and optional X-ray installation | X-ray is not enabled by default and its use is clearly subject to server rules. |
| PLAYER-001 | Player systems | P0 | Two-player test world with separate accounts | Statistics, profiles and skills remain attributed to the correct individual player. |
| PLAYER-002 | Player persistence | P1 | Restart server and reconnect both test players | Individual player records persist correctly without cross-player contamination. |
| LICENSE-001 | Distribution | P0 | Review each selected mod's license and CurseForge distribution terms | Every distributed mod has a documented permission and attribution path; unresolved terms block release. |
| README-001 | Documentation | P1 | Audit README claims against canonical records and test evidence | Public documentation does not claim unselected mods, unsupported loaders or unperformed tests. |
| BRANCH-001 | Repository | P1 | Inspect branch tree and history | The Test Vault remains isolated on its dedicated branch; main is unchanged. |
