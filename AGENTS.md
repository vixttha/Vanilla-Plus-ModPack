# Agent Operating Contract

## Authority

- The human owner controls product scope, loader selection, individual mod approval/denial, gameplay balance, publication and changes to protected branches.
- Research may create or update Possible records when supported by evidence. Never promote a mod to Confirmed or 100% Denied without an explicit owner decision.
- Do not infer approval from a recommendation, compatibility result, prior candidate status or a previous agent's wording.
- Do not change the target repository's `main` branch, merge branches, publish a release or install mods into CurseForge unless separately authorized.
- No multi-agent delegation. One agent performs the sequence Head → Worker → Validate → Internal Auditor → Head.
- Do not create meta-prompts unless the owner explicitly approves them.

## Research rules

- Prefer official author/project pages, exact release files, loader documentation and official license terms.
- Record the exact Minecraft version, loader, file version/ID, release maturity, source URL and research date.
- Distinguish project-page claims, published file availability, actual installation, combined runtime tests and multiplayer-server permission.
- Unknown is a valid value. Never turn an unavailable or untested fact into a pass.
- Research disadvantages and alternatives as carefully as advantages.
- Check feature overlap and dependency chains before recommending a mod.
- Treat X-ray as optional and subject to each server's explicit rules.
- Preserve existing IDs and decision history. Never silently delete or reuse a mod or feature ID.

## Catalog integrity

- Canonical records live under `state/`; Markdown lists are derived views.
- Each mod has one unique permanent `MOD-` ID and exactly one decision status: confirmed, possible or denied.
- Each feature has one unique permanent `FEAT-` ID.
- Keep mod identity separate from the feature it may implement.
- Preserve exact source evidence and identify stale research.
- Run the catalog tests after changes. Do not claim success unless the run result is observed.

## Boundaries

- This workspace is independently usable. Do not add mandatory peer-product dependencies, peer-specific adapters or hidden cross-branch writers.
- No custom CLI, MCP server, database or paid hosting is required by this foundation.
- Use free public GitHub-hosted runners for repository checks.
- Keep product licensing unresolved until the owner approves terms; preserve third-party mod licenses and notices.
