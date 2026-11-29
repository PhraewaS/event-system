# F-05A — Release gate amendment RG-v2

29 November 2026 · Issue [#8](https://github.com/PhraewaS/event-system/issues/8) · Author `guluJa` · Requested reviewer `PhraewaS` · **Proposed contract/STS; not accepted or implemented**.

Base: `sprint2-staging` / `3e48a9ee89b54b41ca293f04745446527921f320` (PR #96). This amendment changes only the two rules below. The [CP-v1 contract](F-05A-cloudsql-credential-retirement.md), [LG design](../sprints/live-release-gate-design.md), role isolation, exact target binding, barriers and operation recovery remain applicable. No Cloud operation is authorized by review or merge of this document.

## 1. Reason, scope and unchanged behavior

| Rule | Implemented baseline | Proposed rule |
| --- | --- | --- |
| Revision service identity | `read-cloud-configuration.mjs` passes `revision.service` to a full-resource parser; a real Revision response with `service="gather"` fails `CROSS_PROJECT_RESOURCE` | Accept an exact short service ID or an authoritative same-project full service resource; reject any other identity |
| Evidence time | `verify_credential_fence.py` requires the entire fence proof to be at most 900 seconds old and within its original window | Keep fence/workflow events as immutable historical evidence; require a separately reviewed, fresh current proof and active activation window |

Actual GET-only diagnostics on 29 November found project `cpe334-omega-3`, full revision name under service `gather`, and short `revision.service="gather"`. The reader rejected this shape. This is not evidence of a foreign project. The completed fence window was 13:15–14:15 UTC+7; later application verification does not renew it. Detailed private/operational evidence remains in Issue #8, not copied into Git as approval values.

Links: FR-06 / F-05A, unchanged parent BR-01–06/10/11 and NFR-01–05; deployment responsibility CP-AC-08/LG-02/03/07/09. No UI, business API, application schema, migration, ownership, registration ID, cancellation, quota or capacity rule changes. No new dependency, workflow input, GitHub variable, WIF allowlist, IAM grant or database change. These are team release controls, not additional instructor-prescribed features.

## 2. Exact Revision service binding

1. Read Resource Manager first and verify expected project ID ↔ numeric project number. Existing service/revision names, revision UID/readiness and serving revision binding must still pass independently.
2. For `revision.service` only, accept the short value iff it is a nonempty valid service ID exactly equal to the final service ID in `expected.service`. Construct its meaning from the already validated expected project/location/service. No trim, substring match, arbitrary prefixing or fallback from a missing value.
3. A full value must have exactly `projects/{id-or-verified-number}/locations/{expected-region}/services/{expected-service}`. Canonicalize only the verified project number; require the complete canonical resource to equal `expected.service`.
4. Missing/null/non-string/empty, whitespace, wrong short ID, malformed or foreign full resource must fail closed. Short-name acceptance does not change parsing of secret, job, execution, revision or service-account resources.
5. Every other metadata check and full-configuration hash input remains unchanged. Do not force `cloudFieldsMatch=true`; the collector always returns `releaseActivationAllowed=false` even on a match. Token/payload/env redaction and GET-only boundaries remain.

## 3. Historical evidence and fresh current proof

### 3.1 Version, hashes and trust

Introduce an explicit proposed envelope `schemaVersion="CP_RELEASE_V2"` with exactly `schemaVersion`, `historicalEvidence`, `currentProof`, `review`, `readback`, `request`. The fence **method** stays `CLOUDSQL_CREDENTIAL_RETIREMENT_V1`; RG-v2 is an envelope/time-policy revision, not a stronger claim of NOLOGIN. Unsupported versions reject; do not reinterpret an old V1 envelope as V2. The existing V1 verifier/path keeps its current semantics until separately reviewed implementation replaces or dispatches to V2.

| Object | Required content / binding |
| --- | --- |
| `historicalEvidence` | Exactly `fence` and `workflow`; each has `body`, `hash`, `evidenceRef`. Hash binds the complete immutable body; reference is a locator, never sufficient proof. Fence body retains actual author/operator, implementation version, target, event window/times, before-control, management outcomes, flags/memberships, actual authentication SQLSTATE, session/in-flight and frozen-baseline results. Workflow body retains tested source/target, actor, actual time and normal journey/persistence/access results after the fence. |
| `currentProof` | Exactly `author`, `operator`, `implementationSha`, `verifiedAt`, `windowStart`, `windowEnd`, `historicalHashes`, `target`, `configReviewHash`, `checks`, `inventoryEvidence`, `continuityEvidence`. `historicalHashes` has fence/workflow hashes. Inventory/continuity evidence each has body/hash/evidenceRef. Current proof binds all those reviewed contents. |
| `review` | Exactly `reviewer`, `state`, `currentProofHash`, `historicalHashes`, `configReviewHash`, `reviewedAt`. State must be `APPROVED`; reviewer must be an independently authorized identity distinct from the current proof author/operator. Review must cover the attached historical and current evidence, including controlled migration authority. |
| `readback` | Exactly `observedAt`, `writesEnabled`, `target`; post-review readback, `writesEnabled=false`. Saved readback alone cannot replace in-process cloud/SQL observations. |
| `request` | Same exact target schema as CP-v1; no extra/missing target fields, no `latest` secret versions. |

Use the existing canonical hash rule: UTF-8 JSON, sorted keys, compact separators, `ensure_ascii=false`, no nonfinite numbers or duplicate keys, prefix `sha256:`. Hash each body/currentProof; exclude its externally supplied hash/review from that body's hash. Reviewer/state alone cannot approve self-declared hashes. Trusted historical/current/config hashes, accepted implementation/execution SHA and reviewer identities must come from an independent approval channel, separately pinned and compared. Missing, unknown, malformed or mismatched content rejects before activation. Do not copy real operational hashes into a passing fixture.

`author`/`operator` in the review boundary are accountable human identities from the trusted approval channel, not a shared PostgreSQL username such as `postgres`. Record SQL session identity in supporting evidence separately. An evidence reference change alone neither changes the hashed body nor grants approval; the resolved content must still match its trusted hash and scope. Do not treat an attacker-controlled replacement locator as trusted evidence.

Historical bodies may retain their original document shape; the implementation must explicitly validate the supported fence/workflow artifact shapes and required facts above, not accept arbitrary dictionaries or claim unsupported fields were checked. Any artifact-shape adapter is part of the reviewed implementation and tests. A previous facts-summary hash is not automatically the hash of a new currentProof.

Historical implementation SHAs identify the accepted code used at those events. `currentProof.implementationSha` and the separately trusted execution SHA identify the newly accepted gate implementation; they need not equal the historical gate SHA or candidate image SHA. Review must explicitly confirm compatibility with that same candidate/target and historical method. Never relabel a historical event as executed by the newer gate.

### 3.2 Time policy and scope of historical claims

- Historical fence start ≤ event completion; every historical fact keeps its real timestamp and original window. Workflow timestamps must follow completed fence and match its candidate target. Historical evidence must not be future-dated relative to current verification. An expired **historical** window alone does not require password rotation, session termination or replaying completed tests.
- All current times must include a timezone. Require `windowStart <= verifiedAt <= reviewedAt <= readback.observedAt <= now <= windowEnd`, with end > start. The window is a newly authorized current window, never a retroactive extension of the fence window.
- At every gate observation and immediately before PATCH: current proof age **≤900 seconds**, post-review readback age **≤300 seconds**, live cloud observation age **≤60 seconds** and collected after review. Equality passes; one tick older, future timestamps or expired window reject. Existing reader elapsed-budget and final SQL/barrier checks still apply.
- Historical frozen before/after equality describes the fence event only. Legitimate subsequent synthetic/normal registrations are allowed; do not compare the current database to that old row hash as if it must never change. Current reads must satisfy schema/ledger/ownership, persistence, counts, quotas and access invariants. Unexplained destructive drift rejects.
- Do not refresh history timestamps/hashes, present an old window as active, convert `28P01` to `28000`, or report `retiredLoginDisabled=true` while LOGIN remains true. Changed historical content needs a new hash/review and a factual justification; it is not a shortcut to renew approval.

### 3.3 Fresh checks and continuity evidence

`currentProof.checks` contains exactly these named booleans; all must be true with reviewed supporting evidence. Historical success alone cannot fill a current check.

| Current check | Required evidence / failure boundary |
| --- | --- |
| `contractAndImplementationAccepted` | Accepted RG-v2 contract/STS, reviewed implementation, meaningful RED/GREEN/regression and clean independently accepted execution SHA |
| `currentWindowApproved` | Authorized current operator/target/window, freeze and recovery scope; actual activation decision separate from execution |
| `freezeAndRecoveryReady` | Enforceable approved external maintenance and recovery plan; execute must actually establish them plus six-table barrier; check-only acquires no locks or maintenance mutations |
| `backupAvailable` | Reviewed successful applicable backup/recovery reference; historical backup is not described as a snapshot of later writes. Retention/recoverability/current data-loss exposure must be accepted; otherwise block and request a separately approved backup |
| `inventoryComplete` | Complete current writer/deployer/auth/privileged-path inventory, including human/admin/impersonation paths, migration owner SET profile and legacy jobs/revisions |
| `legacyPathsStillFenced` | Reviewed continuity evidence from historical fence through current observation: management/audit records, credential/secret version changes and authorized operator inventory show no unreviewed legacy password reset/restoration or access to replacement credentials. Unknown audit coverage or uncontrolled privileged path rejects; current zero sessions alone does not prove credential retirement |
| `replacementSecretIsolationVerified` | Current IAM/identity/secret binding evidence excludes old workloads and uncontrolled impersonation; scoped operator/migrator privileged paths explicitly reviewed |
| `replacementAndMigrationProfilesVerified` | Live exact instance/database/role OIDs/attributes/memberships, runtime isolation, schema ACL and controlled migration profile match approved target; no grant/reset/migration execution to make it pass |
| `oldSessionsZero` | Live inspection covers the retired role in all databases and finds zero; SQL fields must match proof. Nonzero/unknown rejects; the gate must not terminate sessions automatically |
| `historicalJourneyAndAccessAccepted` | Independently reviewed actual normal journey/persistence/access evidence for the same candidate; config/image/schema/role or behavior drift affecting coverage requires targeted new verification, not a blanket stale PASS |
| `targetAndConfigurationMatch` | Current proof = readback = request target; full approved config hash, enabled numeric secret metadata, exclusive traffic, stable idle job/executions and authoritative tag/digest mapping match |

Inventory/continuity evidence must name collection times, scope/resources, covered interval and sources, unresolved gaps and the accountable operator. Missing evidence or a gap is not `true` by assertion. The coordinator retains its boundary: it verifies live cloud/SQL capabilities but cannot discover every human/local writer or independently replay historical events. Independent review must address those attestations; do not advertise the gate as proof of all possible access paths.

### 3.4 Decision, mutation boundary and invalidation

An explicit approval for the **check-only decision** and trusted pins is required; use existing check-only defaults (`CP_CHECK_ONLY=true`, `CP_EXECUTE_APPROVED_ACTIVATION=false`). This returns verified preflight only: no locks, PATCH, job, SQL mutation, credential operation, maintenance change or automatic execution. Review/merge never supplies this approval. Map V2 trusted inputs explicitly during implementation; no new hosted workflow interface is authorized here.

Actual execution requires another explicit authorized request in the active current window, accepted clean source, approved external maintenance, fresh re-observation under the six SHARE locks and observed-etag binding. Preserve image, identities, secrets, volumes and all unrelated settings; only the approved lifecycle flag/latest traffic/new generated revision change as in LG-06 and PR #96 recovery rules. No build, job execution, password reset, membership change or session termination capability is added.

Changing target/config/history/current proof invalidates the corresponding approval; missing review, new legacy access/session, drift or stale current evidence blocks execution. Target mismatch is never repaired by editing expected values to match unexpected live state. Approval pins stay outside untrusted submitted evidence. Re-check freshness/source/locks immediately before send and locks after successful readback. Once PATCH may have started, preserve the original exact-operation settlement/recovery behavior; expiry after send must not release barriers or create a second PATCH. No old credential restoration or automatic traffic fallback.

## 4. AC / STS / impact

| AC | Observable outcome | New STS |
| --- | --- | --- |
| RG-AC-01 | Exact short service ID and verified same-project full resource pass identity binding; other identities reject without weakening remaining metadata checks | RG-01–04 |
| RG-AC-02 | Separately versioned historical/current envelope and externally pinned immutable hashes; age of history alone is not an activation failure; tampering/self review/unsupported schemas fail | RG-05–08 |
| RG-AC-03 | Fresh current proof/review/readback/live observations lie in the authorized current window with exact age boundaries | RG-09–12 |
| RG-AC-04 | Current continuity/inventory/backup/isolation/SQL/target evidence is complete; stale claims, unexplained drift or new old access reject with no automatic fence replay | RG-13–17 |
| RG-AC-05 | Current valid check-only is non-mutating; separate execution preserves existing barrier/source/etag/exact-operation safety and recovery | RG-18–20 |

Trace: CP-AC-08 → RG-AC-01–05; RB-01/08 → RG-01–04; LG-01/02/03/04/05/07/09 → RG-05–19; LG-06/08/10 and PR #96 recovery → RG-20. Existing CP-01–21, RB-01–13 and LG-01–10 remain historical IDs; do not overwrite their recorded results. New cases are in the [RG-v2 STS](../tests/release-gate-v2-sts.md) and [design vectors](../tests/release-gate-v2-cases.json).

Affected next implementation: metadata reader, proof schema/version dispatch, live coordinator/source/freshness binding and focused unit/transport/regression tests. No application/schema/migration change applies because the business contract and stored representation are unchanged. No migration or fence command is needed for document review. Runbook changes are proposed in the [amendment sequence](../../deploy/release-gate-v2.md).

## 5. Definition of Done and evidence status

- [ ] `PhraewaS` substantively reviews this contract/STS, and actual approval/date/accepted commit are recorded before implementation.
- [ ] Future implementation preserves design commit history; meaningful behavioral RED precedes code and the same assertions pass GREEN. Positive/mismatch/time-boundary cases and inherited guards run with actual counts/SHA.
- [ ] Reviewed implementation integrates into staging, then reviewed main release/CI; execution route and permissions are separately authorized where needed.
- [ ] Actual proof/config review, approved window and check-only results exist; live gaps remain explicit. Only separate execution approval permits activation.
- [ ] After authorized activation, cancellation/reactivation/persistence/access acceptance is captured before F-05A/#8 is closed.

Current status: **design only; no RG-v2 automated results, no accepted V2 proof, no config hash certified by the corrected reader, no activation**. Prior real workflow/fence evidence remains valid for its documented scope, not a result of these new planned tests. Deliverable 2 §§3.2/3.4/3.5 require this versioned contract-before-code sequence, honest AC→test→result status, reviewed integration and actual deployed feature evidence; this amendment does not complete Sprint 2 or Sprint 3.
