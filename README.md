# Owner-Authorized Installation Adapters

This support branch contains narrowly scoped, one-time GitHub host adapters for owner-authorized product installations in `vixttha/Vanilla-Plus-ModPack`. It is not a product runtime and is not merged into `main`.

Each adapter checks exact repository identity, source pin, target branch baseline, owner actor and explicit scope. It writes only to its named target branch, verifies remote readback, refuses to overwrite an existing installation and records a receipt. No schedule, automatic retry, merge, release or branch deletion is used.

## README HQ

- Installed canonical branch version: v0.0.6.
- Target: `readme-hq`.
- Core integrity checker: passed.
- Graphify version-map and Veraphify adoption workflows: blocked by upstream Git-history dependencies; findings are recorded in `INSTALL-README-HQ-RECEIPT.json`.
- The newer v0.0.7 development candidate was not installed because its own instructions restrict it to read-only source trials.

## A.R.C.H

- Planned installation: official consumer package v0.0.1.7.
- Target: `A.R.C.H`.
- Method: official `install_consumer` → one complete initial observation → `verify_consumer`.
- The installation receipt is uploaded as a GitHub Actions artifact, not committed here. This adapter branch is itself part of the A.R.C.H inventory.

**After the A.R.C.H observation, do not change this branch or any other inventoried branch without a separately authorized observation refresh.**
