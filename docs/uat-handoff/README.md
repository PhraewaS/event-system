# Download-only UAT handoff package / Issue116

Evidence update (11 December 2026): [received independent UAT images and review](crustcraft-2026-12-09-10/README.md). Preparation status below is historical and predates the tester report.

This support branch distributes the operator preparation kit. **Do not run the product from this support branch.** Clone/check out the exact product SHA below and extract the ZIP into that checkout's ignored `artifacts/uat-kit/` directory.

- Product tested checkout: `f9f824f8af4247cb4dd2fe4d38c9b199b905779e`
- Original runtime candidate:7a98679;113 runtime input hashes equal the accepted catalog
- [Download ZIP](Gather-UAT-six-sets-f9f824f.zip?raw=1)
- ZIP SHA256:`ed08fa312a67992cff2d6080fac966a6c58815535897b531af007eb98267d484`
- [Start here](START-HERE.md) / [detailed runbook](RUNBOOK.md)

The ZIP contains9files: setup/stop/fixture scripts, start/run/API instructions, blank result template, operator preparation receipt and checksums. No private.env/password/cookies/session/database/node_modules included. Recorded fixture IDs are examples from a local operator dry-run; regenerate on the tester's fresh isolated install. Prepare time-sensitive cutoff/attendance fixtures near the actual agreed session. Ports3186/55476 and new local SCRAM DB only; no Docker/cloud/deploy required by this route.

Operator setup/fixture readback passed; independent UAT and after-cutoff/started-attendance acceptance remain NOT_VERIFIED. Six impact-based sets are a proposed scope, not an instructor-mandated number. Current testers/schedule are not confirmed by this distribution.

Distribution is unmerged and does not change main/sprint3-staging, release tag or deployed app. #9/#116 remain open. No merge/deploy/activation/production mutation authorized by this package. If later kit fixes are needed, publish a new package SHA/version and preserve the original receipts rather than silently swapping the product version.
