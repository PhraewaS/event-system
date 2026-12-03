# Actual maintenance observations — 3 December 2026

Source: `89d0d065dddfe015c74c001c76da47981ceb4bf1`; revision `gather-00016-wvx`.
Window18:15–19:00 UTC+7. Authorized ingress-only maintenance entered18:18; lifecycle=false.

## Actual hashes for review

- `CURRENT-OBSERVATIONS.json` **body only**, canonical SHA-256: `sha256:d148d9e00f3a94e11f25406fce4a456c49070195e1f6a3d5ebe3f6a29adf50a8`.
- Accepted reader full configuration canonical hash: `sha256:b7f5691efc42d91ff1ae8b3653918af565b0fd9cf67184077a2807b72400ba5d`.
- Individual file-byte hashes: `SHA256.json`. Wrapper/raw file hash is different from body hash.
- Extract ZIP then run `python verify-actual.py` offline. It checks every listed file and both canonical bodies, without GCP/SQL/check-only.

## Reviewer action

Read actual observation body, config, SQL profile/persistence/invariants, maintenance and bounded audit tail. `CURRENT-REVIEW-MAP.json` maps all11 current checks to their sources without creating all-true checks. Historical files/hash/source mapping are reused from the already reviewed packet; do not rerun fence/UAT/full IAM audit.

Reply with actual observation body hash and config hash plus either `REVIEWED — observations match the stated scope` or a precise field/source discrepancy. This review is not an authorization to run check-only/activation; do not ask reviewer to log in to PostgreSQL or perform writes.

## Boundaries

The packet contains actual time-stamped observations, not an approved CP_RELEASE_V2 envelope or trusted final fence pins. An independent exact-hash review is still pending. A supporting hash match does not itself prove all inventory/continuity controls or approve operation. Do not retime these observations after expiry; a later check-only requires its own user decision and freshness checks.

`continuity-tail.json` reads available scoped project/organization audit metadata after retained cutoff, not every SQL write. Profiles use runtime/migrator replacement credentials only in memory; no legacy credential replay or password/session changes. Backup1796180400000 predates004/candidate data; previously reviewed recovery plan applies and no restore was performed/authorized.

This snapshot was packaged during maintenance. The separate restoration result will be recorded after paired ingress restoration, no later than approved window end. Never treat an old `maintenanceActive` collection record as a later live service state.
