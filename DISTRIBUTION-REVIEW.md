# Distribution and License Review — Vanilla Plus ModPack

**Target:** Public CurseForge modpack, free/noncommercial distribution recommended.  
**Status:** Research and packaging policy only; no public release or monetization authorized.  
**Important:** This is a practical source/permission review, not legal advice. Each third-party mod and dependency retains its own license. The Vanilla Plus ModPack repository license does not relicense third-party content.

## 1. Recommended distribution route

### CurseForge first

The current candidate catalog is researched around CurseForge file IDs, and CurseForge is the intended app workflow. Use the official CurseForge export format:

- Include CurseForge-hosted mod projects in the generated manifest.json.
- Do not copy CurseForge-hosted JARs into overrides/mods.
- Keep only the pack's own configs, scripts and other permitted files in overrides.
- Do not upload or commit third-party JARs to this repository.
- Keep a source/credit record and the exact file IDs used by the pack.

CurseForge's current submission guidance says a mod hosted on CurseForge is referenced through manifest.json; it also limits non-CurseForge override mods to approved projects with an open-use license or an accepted author permission. A third-party JAR that is not on CurseForge and not on the approved list can cause rejection.

### Modrinth is a separate permission pass

For a Modrinth pack, check the **specific file**, not just the project name:

1. If that exact file is hosted on Modrinth, the platform permits its use in Modrinth packs.
2. Otherwise, verify an open-source license that allows redistribution.
3. Otherwise, verify that the project description explicitly permits Modrinth modpacks.
4. Otherwise, obtain author permission through the required Modrinth process.
5. If none applies, do not include it in a Modrinth pack.

A CurseForge file ID is not proof that the same binary can be republished on Modrinth or another site.

### No JAR mirroring

Do not rehost third-party binaries in GitHub releases, repository folders, direct downloads, personal cloud drives or a second modpack site unless the applicable license and author terms explicitly allow it. A manifest reference is not a license to mirror the file.

## 2. Candidate permission register

Each MOD- ID row is backed by the official project/file evidence in its canonical state/mods record. RRV, Ecologics and Pet Status now have canonical Possible records; Zero Lib has a separate dependency-only record. Their exact source and license details are retained below.

The following covers the 30 candidates in the interaction matrix. “CurseForge manifest route” means the project is hosted on CurseForge and should be referenced by manifest.json, not copied into overrides/mods. It is not blanket permission to mirror the JAR elsewhere.

| Candidate | Recorded license / author statement | Distribution disposition |
|---|---|---|
| Xaero's Minimap (MOD-000001) | All Rights Reserved; author explicitly allows modpack use with conditions. Monetization is allowed only through CurseForge or Modrinth unless written permission is obtained; off-platform distribution requires an easily accessible official-page credit; pack name/description must not be confusingly similar. | Eligible through the authorized platform route subject to those conditions. Do not rehost. |
| Xaero's World Map (MOD-000002) | All Rights Reserved; same author modpack conditions as Xaero's Minimap. | Eligible through the authorized platform route subject to those conditions. Do not rehost. |
| All-in-One VeinMiner & TreeFeller (MOD-000013) | All Rights Reserved. No separate open redistribution license is recorded. | CurseForge manifest route only. Do not mirror. Do not use on servers except where the server owner permits the gameplay feature. Recheck author terms before any other platform. |
| Sodium (MOD-000010) | PolyForm Shield 1.0.0. It grants distribution rights subject to the license; requires the terms/URL and any Required Notice to accompany copies. It excludes use to provide a competing product. | Permitted for this non-renderer modpack if the license conditions are met. Preserve the license and required notice. Do not create a competing renderer product. |
| Lithium (MOD-000014) | LGPLv3. | Use the manifest route; retain notices and comply with LGPL source/modified-file obligations if redistributing covered modifications. |
| Jade (MOD-000015) | CurseForge labels the license Custom; its license panel states 1.16+ content is CC BY-NC-SA 4.0. | Treat Jade content as noncommercial, with attribution and share-alike obligations for adaptations. Do not monetize a pack containing it without written permission. Do not assume the entire modpack must be relicensed under CC BY-NC-SA; the licensed Jade content remains under its terms. |
| Better Statistics Screen (MOD-000006) | Custom License; compiled binary redistribution is limited to modpacks hosted on CurseForge or Modrinth. No standalone JAR distribution or other hosting. | Use only in a CurseForge/Modrinth-hosted pack via the platform route. Keep TCDCommons API's separate license condition too. |
| Mouse Wheelie (MOD-000045) | Apache-2.0. | Permissive; preserve required copyright, license and notice files if redistributing covered material. |
| Traveler's Backpack (MOD-000018) | LGPLv3. Author explicitly permits public and private modpacks; reposting the mod on other sites requires permission or a link to its CurseForge page. | Suitable for the proposed public pack. Use the official file/manifest; do not mirror the JAR. |
| RightClickHarvest (MOD-000047) | MIT. | Permissive; retain copyright and license notices. |
| Pet Companions (MOD-000065) | All Rights Reserved. Author explicitly allows inclusion in modpacks distributed through CurseForge or Modrinth and says not to re-upload elsewhere. | Suitable for a CurseForge/Modrinth pack only. Do not mirror or redistribute the JAR independently. |
| Friends&Foes (MOD-000060) | CC BY-NC-ND 4.0. Author explicitly permits use in any modpack and appreciates credit/link back. | Modpack use is permitted with credit, but the noncommercial/no-derivatives conditions remain. Do not monetize or modify/repackage its assets/code without separate permission. |
| Clutter: Bestiary (MOD-000062) | MIT. | Permissive; retain copyright and license notices. Required Architectury API has its own LGPLv3 terms. |
| Repurposed Structures (MOD-000030) | LGPLv3. | Use the manifest route; retain notices and comply with LGPL source/modified-file obligations if redistributing covered modifications. |
| BetterDeco (MOD-000021) | MIT. | Permissive; retain copyright and license notices. |
| Just Enough Items / JEI (MOD-000011) | MIT; exact 26.4 Fabric file is Beta. | License is permissive; Beta maturity is a technical, not licensing, gate. |
| Companion (MOD-000028) | All Rights Reserved; no explicit author modpack statement was found in the reviewed source. | Defer. CurseForge manifest is the only current packaging route to investigate; do not include in Modrinth/off-platform distribution without explicit permission. |
| Variants&Ventures (MOD-000061) | CC BY-NC-ND 4.0. Author explicitly permits use in any modpack with credit/link back. | Modpack use is permitted with credit; noncommercial/no-derivatives conditions remain. No monetization without written permission. |
| Simple Zoom (MOD-000034) | MIT. | Permissive; retain copyright and license notices. |
| Not Enough Animations (MOD-000037) | CurseForge labels the license Custom; the published terms are the tr7zw Protective License. It prohibits use for commercial advantage or monetary compensation and requires the copyright/permission notice. | If included, keep the pack noncommercial and preserve notices. Do not treat it as unrestricted MIT. |
| AmbientSounds 6 (MOD-000039) | LGPLv2.1. | Use the manifest route; retain notices and comply with LGPL obligations if redistributing covered modifications. |
| Falling Leaves (MOD-000049) | MIT. | Permissive; retain copyright and license notices. Cloth Config API has its own LGPLv3 terms. |
| Controlify (MOD-000050) | LGPLv3. | Use the manifest route; retain notices and comply with LGPL obligations if redistributing covered modifications. YACL and Fabric API have separate licenses. |
| Better X-Ray (MOD-000005) | MIT. Author says the mod is intended for singleplayer and to use it on servers only with explicit permission. | License is permissive, but server use is not. Keep it optional/singleplayer-only unless each server owner explicitly permits it. |
| Experience Skills (MOD-000008) | MIT; exact 26.4 file is Beta. | License is permissive; Beta maturity and progression balance remain gates. |
| Player Profiles (MOD-000007) | All Rights Reserved; no explicit author modpack statement was found in the reviewed source. | Defer. Use only the CurseForge manifest route unless explicit permission or a qualifying Modrinth file is verified; do not mirror. |
| Ambient Creatures (MOD-000063) | MIT; 26.4 artifact is Beta-named. | Permissive; retain notices. Beta/WIP status is a technical gate. |
| Reliable Recipe Viewer / RRV (MOD-000070) | MIT; 26.4 Fabric Release 9.0.4, no required dependencies on its Relations page. | Permissive; retain notices. Traveler's Backpack lists it as an optional integration. |
| Ecologics (MOD-000071) | Custom source license: common/Fabric/Forge resource directories are All Rights Reserved; other repository files are MIT. | Do not treat the entire JAR/assets as MIT. Use the CurseForge manifest route; do not extract/rehost assets or binaries. For Modrinth/off-platform use, verify the exact file and permission separately. |
| Pet Status (MOD-000072) | All Rights Reserved; author explicitly permits personal play, multiplayer servers and free modpacks distributed through CurseForge or Modrinth; rehosting elsewhere requires prior written permission. | Suitable for a free CurseForge/Modrinth pack. Do not mirror. Zero Lib is a separate All Rights Reserved dependency and must be handled independently. |

## 3. Additional pet alternatives outside the 30-candidate interaction matrix

These were considered in the broader pet comparison and are not part of the 30-candidate interaction-matrix count:

| Candidate | License / author statement | Distribution disposition |
|---|---|---|
| Tame Every Mob (MOD-000064) | All Rights Reserved; no explicit author modpack statement was located in the reviewed project page. | Defer. CurseForge manifest route only; no JAR mirroring or Modrinth/off-platform use without explicit permission. |
| [CMSJ] Pets (MOD-000066) | MIT. | License is permissive with notices, but the current Beta build is documented as singleplayer-tested only; multiplayer is a technical no-go until validated. |
| Mochi Pets (MOD-000068) | All Rights Reserved; no explicit author modpack permission was located in the reviewed source. | Keep blocked. Do not assume Modrinth/off-platform rights; CurseForge manifest route is the only route to investigate. It also depends on GeckoLib, whose recorded 26.4 Fabric file is Alpha. |

## 4. Dependency license closure

Only add a library when a selected mod requires it. Each library has its own terms.

| Dependency | License | Distribution note |
|---|---|---|
| Fabric API | Apache-2.0 | Preserve required notices. |
| Forge Config API Port (MOD-000058) | MPL-2.0 | Preserve notices and comply with file-level source obligations for covered modifications. |
| JamLib (MOD-000052) | MIT | Preserve copyright and license notices. |
| Architectury API (MOD-000067) | LGPLv3 | Preserve notices and comply with applicable LGPL obligations. |
| YetAnotherConfigLib / YACL (MOD-000054) | LGPLv3 | Required by Controlify; optional config relation for some content mods. |
| Cloth Config API (MOD-000053) | LGPLv3 | Required by Falling Leaves; optional for some configuration interfaces. |
| TCDCommons API (MOD-000059) | Custom License | Compiled binary inclusion only in CurseForge/Modrinth-hosted modpacks; no standalone or other-site hosting. |
| Zero Lib (MOD-000073) | All Rights Reserved | Required by Pet Status. No separate author pack permission was located on its own project page; use only through an authorized platform route and do not rehost. |
| GeckoLib (MOD-000069) | MIT | License is permissive, but the recorded 26.4 Fabric artifact is Alpha; it remains a technical blocker for Mochi Pets. |

Optional integrations such as Trinkets and Mod Menu are not mandatory dependencies. Do not add them unless the selected feature actually needs them.

## 5. Whole-pack monetization consequence

Several current proposed/shortlisted candidates carry noncommercial terms:

- Jade: CC BY-NC-SA 4.0 for Minecraft 1.16+.
- Friends&Foes: CC BY-NC-ND 4.0.
- Variants&Ventures: CC BY-NC-ND 4.0.
- Not Enough Animations: tr7zw Protective License, prohibiting commercial advantage or monetary compensation.

The current proposed core includes Jade. Therefore the conservative pack policy is **free and noncommercial** unless written permission is obtained or the relevant restricted content is removed. Do not assume that CurseForge/Modrinth hosting, rewards, sponsored links, banners, paid server access or donations with perks automatically satisfy a noncommercial license.

Xaero's own terms allow monetization through CurseForge or Modrinth, but that does not override the stricter noncommercial terms of other included mods. The strictest applicable condition controls the pack's practical distribution plan.

## 6. Distribution recommendation

1. Target CurseForge first.
2. Use CurseForge's generated manifest.json for every CurseForge-hosted mod.
3. Keep the pack free/noncommercial while Jade or any other noncommercial candidate remains.
4. Include attribution/official links for authors who request them, especially Friends&Foes, Variants&Ventures and Xaero.
5. Keep the pack name/description distinct from Xaero's project names.
6. Do not mirror mod JARs or assets.
7. Do not publish a Modrinth pack until every exact file, including dependencies, passes the Modrinth file/license/permission checklist.
8. Keep the modpack's own license as not selected until the owner decides how original documentation/configs are licensed; it cannot override third-party terms.

## 7. Sources

- [CurseForge: Exporting a Modpack for Project Submission and Third Party Mods](https://support.curseforge.com/support/solutions/articles/9000197908)
- [Modrinth: Obtaining modpack permissions](https://support.modrinth.com/en/articles/8797527-obtaining-modpack-permissions)
- [Xaero's Minimap modpack conditions](https://www.curseforge.com/minecraft/mc-mods/xaeros-minimap)
- [Xaero's World Map modpack conditions](https://www.curseforge.com/minecraft/mc-mods/xaeros-world-map)
- [Jade license](https://www.curseforge.com/minecraft/mc-mods/jade/license)
- [Not Enough Animations license](https://www.curseforge.com/minecraft/mc-mods/not-enough-animations/license)
- [Friends&Foes license and modpack statement](https://www.curseforge.com/minecraft/mc-mods/friends-and-foes)
- [Variants&Ventures license and modpack statement](https://www.curseforge.com/minecraft/mc-mods/variants-and-ventures)
- [Sodium PolyForm Shield license](https://www.curseforge.com/minecraft/mc-mods/sodium/license)
- [Traveler's Backpack file and modpack statement](https://www.curseforge.com/minecraft/mc-mods/travelers-backpack-fabric/files/10347005)
- [Pet Companions project, guild mode and modpack statement](https://www.curseforge.com/minecraft/mc-mods/pet-companions)
- [Pet Status modpack statement](https://www.curseforge.com/minecraft/mc-mods/pet-status)
- [Zero Lib license](https://www.curseforge.com/minecraft/mc-mods/zero-lib/license)
- [Ecologics project page](https://www.curseforge.com/minecraft/mc-mods/ecologics)
- [Ecologics source license](https://github.com/samedifferent/Ecologics/blob/1.19-crossplatform/LICENSE)
- [RRV project page](https://www.curseforge.com/minecraft/mc-mods/rrv)
- [Pet Status project page and permission statement](https://www.curseforge.com/minecraft/mc-mods/pet-status)
- [Reliable Recipe Viewer dependencies](https://www.curseforge.com/minecraft/mc-mods/rrv/relations/dependencies)
- [Traveler's Backpack dependencies](https://www.curseforge.com/minecraft/mc-mods/travelers-backpack-fabric/relations/dependencies)
- [Controlify dependencies](https://www.curseforge.com/minecraft/mc-mods/controlify/relations/dependencies)
- [Controlify controller features](https://www.curseforge.com/minecraft/mc-mods/controlify)
- [Variants&Ventures 26.4 file 10323075](https://www.curseforge.com/minecraft/mc-mods/variants-and-ventures/files/10323075)
