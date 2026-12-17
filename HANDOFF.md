# Current Handoff

- Workspace version: v0.0.1.
- Canonical branch: `mod-list-discussion`.
- BNAI blueprint: BP-02, Layers 1–3.
- Provenistem v0.0.2.32 is an optional reference only; no mandatory dependency.
- Canonical catalog records: 73 (59 mod projects + 14 dependency/library records); all remain Possible until individually confirmed or denied.
- Canonical feature records: 24.
- Categories: 37.
- Existing proposed core: 7 mods, unchanged.
- Existing optional ideas: Better X-ray and Experience Skills. RRV is the preferred first recipe-viewer test; JEI is the Beta alternative because Jade's recipe/usage shortcuts require JEI. Player Profiles remains an investigation candidate.
- Existing investigation candidate: Player Profiles, unchanged.
- Research-scope records: 58 (MOD-000016–MOD-000073), including 45 mod projects and 13 dependency/library records.
- Owner-approved pet direction: full companion progression; RPG depth allowed but must not trivialize survival, exploration, combat, gathering, travel or economy.
- Owner-approved mob direction: balanced realistic wildlife and Minecraft-style/fantasy creatures.
- Research topics: inventory, backpacks, building, farming, animals, exploration/world generation, sound, animations, accessibility and controller input.
- Confirmed mods: 0. Denied mods: 0. Installed mods: 0.
- Minecraft target: 26.4; loader: Fabric.
- Evidence gap: Croptopia individual Fabric file ID pending.
- Accessibility Alerts and Better Subtitles have no verified 26.4 Fabric file; Controlify is a more established controller-support alternative to PadCraft, not a full accessibility suite.
- Dependency-only records: Collective, Balm, OG Core, JamLib, Cloth Config API, YACL, libIPN, SuperMartijn642 Config Lib, SuperMartijn642 Core Lib, Forge Config API Port, TCDCommons API, Architectury API and GeckoLib. Fabric API remains in runtime_foundation.
- Combined runtime tests: none. Dedicated-server tests: none. Public multiplayer tests: none.
- CurseForge profile changes: none. Main branch changes: none.

## Next research gates

1. Follow `NEXT-RESEARCH-TEST-PLAN.md` as the canonical next sequence; it is planning only.
2. Pet Companions is the primary full-progression test candidate; exact 26.4 Release metadata is verified, while the Requirements paragraph is stale (26.3/26.2). Use Java 25, Fabric Loader/API and both client/server. Keep guild mode ON; guild mode OFF allows unlimited summons.
3. Companion is conditional conflict-test only if Pet Companions leaves a measured safety gap; it is not a second default pet system and distribution permission is unresolved.
4. Clutter: Bestiary is preferred first; Ambient Creatures is fallback (four documented species, Beta-named artifact, raccoon/owl WIP). Test both individually, then compare Friends&Foes+Clutter against Friends&Foes+Ambient.
5. Keep Variants&Ventures as a later hostile-mob layer.
6. Keep Mochi Pets blocked until GeckoLib has a stable Fabric 26.4 file and modpack distribution permission is resolved.
7. Keep Tame Every Mob as a secondary alternative and [CMSJ] Pets blocked for multiplayer pending evidence.
8. Verify dependencies, exact files, licensing and distribution permission before any future installation.
9. Do not change the seven-mod proposed core, optional X-ray/skills or Player Profiles investigation without separate owner direction.
10. No mod installation, profile changes, Confirmed/Denied promotion, main merge or public release is authorized. Use one recipe viewer only (RRV preferred, JEI alternative); actual combined recipe count remains unmeasured.


## Exact core evidence correction

- All-in-One VeinMiner & TreeFeller 1.1.9 Fabric 26.4 Release is now verified at file 10147818; shovel excavation remains excluded.
- Better Statistics Screen requires TCDCommons API MOD-000059 (file 10160658); its custom license limits binary inclusion to CurseForge/Modrinth-hosted modpacks.
- The proposed seven-mod core is unchanged; no candidate is Confirmed, installed or combined-tested.


## Complete interaction matrix — 2026-12-16

- Added INTERACTION-MATRIX.md covering 30 candidates: seven proposed core mods, first-round shortlist, second-round candidates, Ambient Creatures fallback, and RRV/Ecologics/Pet Status research candidates.
- Matrix records gameplay overlap, entity/block compatibility, required/optional dependencies, license/distribution caveats, world-generation effects, pairwise interaction clusters, and dependency closure.
- No confirmed hard incompatibility was established from static official evidence. This is not a runtime compatibility claim.
- Important findings: Clutter/Ambient/Ecologics penguin overlap; Clutter/Ambient capybara overlap; Friends&Foes Crab/Ecologics Coconut Crab coastal overlap; All-in-One/Pet Companions/Clutter/Ecologics resource-economy stacking; Repurposed Structures/Friends&Foes/Variants&Ventures structure and spawner interactions.
- RRV 9.0.4 is a 26.4 Fabric Release with no required dependencies and optional Traveler's Backpack integration; JEI is a 26.4 Beta alternative.
- Pet Status 1.0.2 is a 26.4 Fabric Release; it requires Zero Lib 1.0.6+, Architectury API and Fabric API. Compatibility with Pet Companions custom summons remains unverified.
- Ecologics 2.8.1 is a 26.4 Fabric Release with no dependencies; its source license splits resources (All Rights Reserved) from other code (MIT), so binary/asset redistribution permission needs review.
- Companion's official Modrinth metadata identifies it as server-side/singleplayer, correcting the repository's generic client/server label; no Pet Companions entity integration is documented.
- No 26.4 Friends&Foes/Repurposed Structures compatibility add-on was found; the current compatibility mod file is 26.2.
- This was documentation-only. No canonical mod selection, installation, CurseForge profile change, runtime test, test world, main merge, or release occurred.


## Six-area design resolution — 2026-12-16

- Added DESIGN-RESOLUTION.md covering pet architecture, wildlife count, economy balance, worldgen budget, recipe/inventory/controller UX, and validation order.
- Added DISTRIBUTION-REVIEW.md with all 30 interaction-matrix candidates, dependency license closure, and CurseForge/Modrinth distribution rules.
- Recommended pet architecture: Pet Companions is the only primary progression candidate; guild mode ON, two-slot retinue/one active, rank-limited owned roster. Companion is conditional safety only; Pet Status is optional tracking only; no assumed modded-wildlife progression.
- Recommended wildlife architecture: Friends&Foes plus one wildlife layer. Clutter is preferred; Ambient Creatures is fallback, not an addition. Ecologics is deferred as a separate biome-content option; Variants&Ventures is later hostile content.
- Economy boundary: All-in-One tree/ore only, shovel off; one convenience layer per resource loop; no default Experience Skills; measure Pet Companions' high-impact bonuses and reject if they cannot be balanced through documented settings.
- Worldgen boundary: preserve vanilla terrain; first pass uses only content-specific structures from Pet Companions/Friends&Foes. Defer Repurposed Structures and Ecologics; compare separately and choose at most one broad addition later.
- UX direction: RRV is the preferred first recipe-viewer test (26.4 Release 9.0.4/file 10220937, zero required dependencies); JEI is the Beta alternative because Jade's Show Recipes/Show Uses shortcuts explicitly require JEI. Do not use both by default. Traveler's Backpack 11.5.2/file 10347005; Controlify 4.1.0/file 10208808 with YACL required.
- Distribution recommendation: CurseForge-first manifest; no third-party JAR mirroring. Jade's 1.16+ license is CC BY-NC-SA 4.0; Not Enough Animations uses tr7zw Protective License; Friends&Foes and Variants&Ventures use CC BY-NC-ND 4.0. Treat pack as free/noncommercial unless written permission is obtained.
- Corrected current evidence: Traveler's Backpack 11.5.2; Controlify YACL required; RRV no required dependencies; Variants&Ventures 1.0.31 file 10323075; Clutter 26.4 beaver behavior is limited to natural trees, not player-built log walls.
- Canonical selection status unchanged. No mods installed, no profile changes, no runtime tests/worlds, no Confirmed/Denied promotions, no main merge or public release.

- Updated HANDOFF with the six-area design recommendation and candidate-by-candidate distribution review; no canonical mod decision changed.

## 2026-12-17 — Complete inventory and peer-product reconciliation

- Added [MOD-INVENTORY.md](MOD-INVENTORY.md), covering all 73 canonical records: 59 gameplay/content mod projects and 14 dependency/library records. Every record remains Possible; the seven-mod proposed core, three owner-listed optional candidates and one investigation candidate are unchanged.
- Added canonical Possible records for RRV, Ecologics, Pet Status and Zero Lib. The three supplemental candidates are now represented in the catalog; Zero Lib closes Pet Status's dependency record. Updated feature relationships, dependency edges, inventory and catalog views, interaction matrix and distribution review.
- RRV is the preferred advisory recipe-viewer test candidate, not an owner-approved selection or replacement for JEI. Ecologics remains deferred. Pet Status remains an optional tracking dashboard with Pet Companions summon recognition unverified. Zero Lib's separate All Rights Reserved license remains a distribution gate.
- Added [ECOSYSTEM-RECONCILIATION.md](ECOSYSTEM-RECONCILIATION.md). Provenistem .32 is reference-only; no Provenistem branch is installed. A.R.C.H is installed in this repository on the dedicated consumer branch at .1.7, while the current owner-frozen A.R.C.H baseline is .1.8. The upgrade gap is documented but not changed; the adapter requires separate authorization for an observation refresh or branch update.
- BNAI BP-02 Layers 1–3 remain unchanged. No mandatory Provenistem/A.R.C.H dependency or cross-branch writer was added.
- Documentation/catalog work only. No mod installation, CurseForge profile change, Minecraft runtime test, test world, confirmation/denial promotion, main merge, product-repository write or public release.
