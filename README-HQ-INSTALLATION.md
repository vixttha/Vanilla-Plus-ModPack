# README HQ Installation Record

- Installed product branch: README HQ v0.0.6.
- Source repository: https://github.com/vixttha/README-HQ
- Source branch: `readme-hq`.
- Exact source commit: `b1bbc9a72a5193afcaeaf823f097753070bfa43f`.
- Target repository: `vixttha/Vanilla-Plus-ModPack`.
- Target branch: `readme-hq`.
- Install mode: exact product-source snapshot on a blank dedicated branch; source history remains pinned by this record.
- Upstream .github/workflows source-repository automation was intentionally excluded; it is not adopter runtime content and its triggers are bound to the upstream repository. A target-specific read-only validation workflow is added separately.
- Source checker: passed before copy. Target checker is deferred until the upstream workflow files are restored through the repository writer; a branch-local validation workflow will run it after installation.
- Latest v0.0.7 development/distribution candidate: not installed. Its own distribution instructions prohibit treating it as a release and limit source checkout to read-only trials. v0.0.6 is the canonical branch version installed here.
- Project-specific README draft: `workspace/Vanilla-Plus-ModPack/v0.0.1/README-DRAFT.md`.
- Draft is not accepted, archived as a release, or published to `main`.
- No changes to `main` or other product branches are authorized by this installation.
