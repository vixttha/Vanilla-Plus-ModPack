# Owner-Authorized Installation Adapters

This support branch contains narrowly scoped, one-time GitHub host adapters for owner-authorized product installations in `vixttha/Vanilla-Plus-ModPack`. It is not a product runtime and is not merged into `main`.

Each adapter checks exact repository identity, source pin, target branch baseline, owner actor and explicit scope. It writes only to its named target branch, verifies remote readback, refuses to overwrite an existing installation and records a receipt here. No schedule, automatic retry, merge, release or branch deletion is used.

Current adapter: README HQ v0.0.6 on `readme-hq`. A.R.C.H installation is a separate operation and will use its own exact pinned source and verifier.
