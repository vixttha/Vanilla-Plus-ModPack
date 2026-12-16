# README HQ Validation Findings

## Passing check

The README HQ v0.0.6 project integrity checker passed on the installed branch.

- Workflow run: https://github.com/vixttha/Vanilla-Plus-ModPack/actions/runs/49905768728
- Job: 153805011060
- Result: 2 standalone versions, 17 techniques, 85 local links and 159 imported files validated.

## Blocked checks

1. **Graphify version maps:** the upstream workflow references historical source commit `d8c4517c7e43fce02b132c3abd82b8da93e75e3e`. The target branch contains a source-tree snapshot, not the upstream Git ancestry, so `git show <commit>:graphify-hq/catalog.json` cannot resolve that historical commit.
2. **Veraphify adoption:** the upstream workflow attempts to fetch pinned commit `f50e3749dab90ddfe35894284d1660097a1fb1a8`, which is not present in this target repository's history.

These are installation-portability limitations, not failures of the local README HQ integrity checker. No upstream product code was changed to conceal them. Preserving the source branch's Git ancestry or providing an adopter-safe, independently pinned workflow is required before those integrations can pass.

The project README draft remains a draft. This validation does not prove the Minecraft modpack, selected mods, loader or multiplayer behavior.
