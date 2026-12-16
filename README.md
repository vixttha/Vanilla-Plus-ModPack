# Owner-Authorized Installation Adapters

This support branch contains narrowly scoped, one-time GitHub host adapters for owner-authorized product installations in `vixttha/Vanilla-Plus-ModPack`. It is not a product runtime and is not merged into `main`.

Each adapter checks exact repository identity, source pin, target branch baseline, owner actor and explicit scope. It writes only to its named target branch, verifies remote readback, refuses to overwrite an existing installation and records receipts as GitHub Actions artifacts. No schedule, automatic retry, merge, release or branch deletion is used.

## README HQ

- Installed canonical branch version: v0.0.6.
- Target: `readme-hq`.
- Core integrity checker: passed.
- Graphify version-map and Veraphify adoption workflows: blocked by upstream Git-history dependencies; findings are recorded in `INSTALL-README-HQ-RECEIPT.json`.

## A.R.C.H

- Official consumer package v0.0.1.7 bootstrap branch is installed at `3aa4abe249f5f6ca7b7f2be282348fd8cbc28706`.
- Initial inventory publication stopped before observation because the first snapshot omitted the required top-level `source` field. No observation was published in that attempt.
- A separate observation-only operation now completes the owner-authorized initial inventory and production verification. It does not reinstall or overwrite the bootstrap branch.
- Target: `A.R.C.H`.

**After the initial observation succeeds, do not change this branch or any other inventoried branch without a separately authorized observation refresh.**
