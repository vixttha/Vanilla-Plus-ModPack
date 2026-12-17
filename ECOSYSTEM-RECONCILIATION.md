# Provenistem and A.R.C.H Reconciliation

**Snapshot:** 2026-12-17  
**Repository:** vixttha/Vanilla-Plus-ModPack  
**Scope:** Documentation and architecture reconciliation only. No peer-product installation, upgrade, branch refresh or external write is authorized by this document.

## 1. Vanilla Plus remains the source of truth for the modpack

The Vanilla Plus repository owns its own canonical records:

- `state/mods/*.json`: mod identities, purpose, dependencies, overlaps, alternatives, compatibility evidence, licensing, installation and test state.
- `state/features/*.json`: modpack feature requirements and owner direction.
- `state/pack-selection.json`: owner-selected proposed core, optional candidates, investigation candidate, harvesting scope and research-only scope.
- `MOD-CATALOG.md`, `POSSIBLE.md`, `FEATURE-COVERAGE.md` and `MOD-INVENTORY.md`: derived/explanatory views, never independent approval.

The research and decision workspace is `mod-list-discussion`. It is not the playable modpack. Its catalog must remain usable without another product, database, external service, agent host, MCP server or hidden cross-branch writer.

## 2. Provenistem — optional project-ideas reference, not a mod catalog

### Verified product pins

- Official product checkpoint: **v0.0.2.32 — Adoption & Maintenance**.
- Official release tag: `v0.0.2.32`.
- Immutable release source commit: `9e0308b01b1276869eeb3021b748da3677ff4ce5`.
- Current Provenistem `main` readback: `4366f8a8ec604de5483cd34a0cba37b303cfe3a1`, a documentation-only merge correcting the .32 adoption guide. The product checkpoint remains .32; this is not a .33 feature-development step.
- No dedicated Provenistem branch is currently installed in the Vanilla Plus repository.

### Correct responsibility boundary

Provenistem is an Ideas & Features tracker. It is suitable for preserving high-level project ideas, feature identities, rationale and progress histories. It is not a substitute for the modpack's 73-record mod/dependency catalog.

If Provenistem is used as an optional reference later:

1. Keep Vanilla Plus MOD identities, dependency edges, compatibility evidence, licenses and installation state canonical here.
2. Keep Vanilla Plus FEAT identities and detailed modpack-specific acceptance requirements canonical here.
3. Cross-reference only selected high-level project ideas/features when useful; do not copy every mod record into Provenistem.
4. Never infer a mod approval, installation, runtime pass or release from a Provenistem idea/feature status.
5. Do not write to or upgrade the Provenistem product repository as part of ordinary mod-list research.

**Disposition:** .32 reference-only. No Provenistem installation, branch creation, catalog write or product change was performed.

## 3. A.R.C.H — repository branch intelligence, not a mod catalog or scheduler

### Verified product and consumer pins

- Current owner-frozen A.R.C.H product baseline: **v0.0.1.8**.
- A.R.C.H product `main`: `f4f288ecbce7af4741ee250a18e3374c7f5b548e`.
- `development/v0.0.1.8` readback: the same commit, `f4f288ecbce7af4741ee250a18e3374c7f5b548e`.
- The Vanilla Plus repository already has a dedicated consumer branch named `A.R.C.H`.
- Its installed manifest records source revision `bb83501c4519a69084a02c4f88edb57e5949c197`, which is the earlier **v0.0.1.7** package, installed at `2026-12-16T21:20:29Z`.
- The Vanilla Plus `A.R.C.H` consumer branch head is `89705abf765cf663f9a643e98379ced7a58a2d47`.
- The separate `A.R.C.H-Install-Adapter` branch head is `57a40270b2033ed01923c165bc7a15e51fe11bdd`. Its README records the .1.7 bootstrap and says the installed A.R.C.H branch or any inventoried branch must not be changed without a separately authorized observation refresh.

### Reconciliation finding: installed consumer is behind

The A.R.C.H product's current frozen baseline is .1.8, but the A.R.C.H consumer instance in this repository remains pinned to .1.7. This is a real adoption/version gap, not evidence that the .1.7 consumer branch is corrupt.

**No upgrade or observation refresh was performed.** The existing adapter explicitly guards against changing the installed/inventoried branch without separate authorization. The .1.8 upgrade therefore remains a separate owner decision and controlled task.

### Correct responsibility boundary

A.R.C.H is responsible for repository branch identity, lineage, recorded history, workspace coordination and lifecycle evidence. It does not own:

- Mod identities, mod descriptions or feature selection.
- Minecraft/Fabric compatibility claims or runtime test results.
- Third-party licensing and distribution permissions.
- Modpack configuration or CurseForge profile changes.
- Task scheduling or automatic agent orchestration.

The Vanilla Plus catalog must not be moved into A.R.C.H records. A.R.C.H branch/workspace views may help locate repository context, but they do not approve a mod, classify a branch, assign workspace membership or authorize lifecycle operations.

**Disposition:** Existing .1.7 consumer installation preserved. .1.8 upgrade gap documented and awaiting separate owner authorization. No A.R.C.H branch, adapter branch or product repository was changed.

## 4. BNAI foundation

The existing BNAI BP-02 persistent-knowledge-catalog foundation remains at Layers 1–3. This reconciliation does not add layers, requalify the agent, create another agent, or introduce a new BNAI runtime dependency.

The repository-local mod-list-discussion skill and operating contract continue to govern the catalog workflow. Provenistem and A.R.C.H are optional, separate peer products—not hidden requirements of this workspace.

## 5. Authority and change boundaries

This reconciliation permits the documentation/catalog work on `mod-list-discussion` only.

It does not authorize:

- Updating the installed A.R.C.H consumer branch from .1.7 to .1.8.
- Refreshing A.R.C.H observations or changing A.R.C.H workspace/lifecycle records.
- Installing Provenistem or creating a Provenistem branch.
- Writing to the Provenistem or A.R.C.H product repositories.
- Adding peer-product adapters, hidden cross-branch writers or mandatory peer dependencies.
- Installing Minecraft mods, changing the CurseForge profile, creating test worlds or running Minecraft runtime tests.
- Promoting any mod to Confirmed or Denied.
- Changing `main`, merging, releasing or publishing the modpack.

The modpack remains independently usable. Any future peer-product installation or upgrade requires its own exact source pin, target-branch baseline, owner authorization and verification.
