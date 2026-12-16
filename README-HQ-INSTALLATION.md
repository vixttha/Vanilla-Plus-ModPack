# README HQ Installation and Validation Record

- Installed product branch: README HQ v0.0.6.
- Source repository: https://github.com/vixttha/README-HQ
- Source branch: `readme-hq`.
- Exact source commit: `b1bbc9a72a5193afcaeaf823f097753070bfa43f`.
- Target repository: `vixttha/Vanilla-Plus-ModPack`.
- Target branch: `readme-hq`.
- Install mode: exact source-branch tree snapshot on a blank dedicated branch, with an adopter-owned README workspace.
- Source snapshot: all 214 source-branch files are present; the target branch additionally contains the Vanilla Plus README workspace and installation record.
- Product version boundary: v0.0.6 is the canonical source-branch version installed. README HQ's v0.0.7 package is still an unpublished development/distribution candidate; it is not represented as an authorized release.
- Adopter portability overlay:
  1. The Graphify workflow fetches the upstream `readme-hq` Git history and verifies that the exact source commit in `graphify-hq/source-commit.txt` is an ancestor before running the map checker. This preserves the pinned source evidence without importing or rewriting upstream Git history into the target branch.
  2. The Veraphify adoption workflow explicitly checks out the pinned adopter commit from `vixttha/README-HQ`, rather than incorrectly searching for that upstream commit in the adopter repository.
- These are two narrowly scoped workflow portability adaptations. Product source, historical archives, map data, technique records and the target repository's `main` branch are unchanged.
- Initial copied-snapshot workflow runs exposed the missing upstream Git-object assumption; they are retained as failed historical evidence, not hidden or relabeled. The corrected workflow results will be recorded separately.
- Project-specific README draft: `workspace/Vanilla-Plus-ModPack/v0.0.1/README-DRAFT.md`.
- The draft is not accepted, published, or promoted to the target homepage.
- No changes to `main` were made.
