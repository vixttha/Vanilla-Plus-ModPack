# README HQ Installation and Validation Record

- Installed product branch: README HQ v0.0.6.
- Source repository: https://github.com/vixttha/README-HQ
- Source branch: `readme-hq`.
- Exact source commit: `b1bbc9a72a5193afcaeaf823f097753070bfa43f`.
- Target repository: `vixttha/Vanilla-Plus-ModPack`.
- Target branch: `readme-hq`.
- Install mode: source-branch tree snapshot on a blank dedicated branch; source history remains pinned by this record.
- Upstream `.github/workflows/*` files were initially excluded from the content snapshot because the GitHub Actions token could not create workflow files. The source workflows were subsequently restored using the authorized repository writer.
- Source and target `tools/check_readme_hq.py` validation: **passed**. The latest validation on the installed branch is GitHub Actions run `49906421862`, job `153807345499`; result: 2 standalone versions, 17 techniques, 85 local links and 159 imported files validated. The earlier run `49905768728` also passed the same check.
- Graphify version-map workflow: **failed / portability limitation**. Latest run `49906421862`, job `153807344638`. The checker could not resolve historical source commit `d8c4517c7e43fce02b132c3abd82b8da93e75e3e` in this target repository because the installation copied the source tree but not the upstream Git commit ancestry.
- Veraphify adoption workflow: **failed / source-pin limitation**. Run `49905768956`, job `153805011099`. Its pinned source commit `f50e3749dab90ddfe35894284d1660097a1fb1a8` is not available in this target repository. The workflow is bound to the upstream source repository history.
- Latest v0.0.7 development/distribution candidate: not installed. Its own distribution instructions prohibit treating it as a release and limit source checkout to read-only trials. v0.0.6 is the canonical branch version installed here.
- Project-specific README draft: `workspace/Vanilla-Plus-ModPack/v0.0.1/README-DRAFT.md`.
- The draft is not accepted, archived as a release or published to `main`.
- No changes to `main` were made.
