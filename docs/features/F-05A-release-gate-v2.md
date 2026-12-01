# F-05A — Release gate amendment RG-v2

> **Pending successor proposal, 1 December 2026:** [RG-3](F-05A-release-gate-v3.md) / [STS](../tests/release-gate-v3-sts.md) reduce repeated current-proof review and scope historical/candidate compatibility. RG-v2 text/results remain the accepted historical and implemented baseline until a separately reviewed implementation/release changes the selected path.


29 November 2026 · Issue [#8](https://github.com/PhraewaS/event-system/issues/8) · Author `guluJa` · Reviewer `PhraewaS` · **Contract/STS accepted at bf24c08 in PR #97 before implementation.** Later [implementation and verification status](../sprints/release-gate-v2-implementation.md) is recorded separately; actual execution remains unapproved.

Base: `sprint2-staging` / `3e48a9ee89b54b41ca293f04745446527921f320` (PR #96). This amendment changes only the two rules below. The [CP-v1 contract](F-05A-cloudsql-credential-retirement.md), [LG design](../sprints/live-release-gate-design.md), role isolation, exact target binding, barriers and operation recovery remain applicable. No Cloud operation is authorized by review or merge of this document.

**30 November review revision:** addressed PhraewaS's [review of c836568](https://github.com/PhraewaS/event-system/pull/97#pullrequestreview-6111905394) by specifying bound execution approval and authoritative ongoing external-maintenance checks in §3.4.1–3.4.2 / RG-21–22. These clarified the execution boundary before the later design approval on bf24c08. [Disposition](../sprints/release-gate-v2-review97.md).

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
4. Missing/null/non-string/empty, whitespace, wrong short ID, malformed or foreign full resource must fail closed. Revision.service normalization does not change parsing of secret, job, revision or service-account resources. The separate 1 December [RB-14 correction](../tests/cloud-config-readback-sts.md) permits a short **Job.latestCreatedExecution reference only** when it resolves to a full, bound execution-list entry with matching completionTime; full execution-list names remain mandatory. This bounded correction is recorded separately from the originally accepted RG-v2 design and remains subject to peer implementation review.
5. Every other metadata check and full-configuration hash input remains unchanged. Do not force `cloudFieldsMatch=true`; the collector always returns `releaseActivationAllowed=false` even on a match. Token/payload/env redaction and GET-only boundaries remain.

## 3. Historical evidence and fresh current proof

### 3.1 Version, hashes and trust

Introduce an explicit proposed envelope `schemaVersion="CP_RELEASE_V2"` with exactly `schemaVersion`, `historicalEvidence`, `currentProof`, `review`, `readback`, `request`. The fence **method** stays `CLOUDSQL_CREDENTIAL_RETIREMENT_V1`; RG-v2 is an envelope/time-policy revision, not a stronger claim of NOLOGIN. Unsupported versions reject; do not reinterpret an old V1 envelope as V2. The existing V1 verifier/path keeps its current semantics until separately reviewed implementation replaces or dispatches to V2.

| Object | Required content / binding |
| --- | --- |
| `historicalEvidence` | Exactly `fence` and `workflow`; each has `body`, `hash`, `evidenceRef`. Hash binds the complete immutable body; reference is a locator, never sufficient proof. Fence body retains actual author/operator, implementation version, target, event window/times, before-control, management outcomes, flags/memberships, actual authentication SQLSTATE, session/in-flight and frozen-baseline results. Workflow body retains tested source/target, actor, actual time and normal journey/persistence/access results after the fence. |
| `currentProof` | Exactly `author`, `operator`, `implementationSha`, `verifiedAt`, `windowStart`, `windowEnd`, `historicalHashes`, `target`, `configReviewHash`, `checks`, `inventoryEvidence`, `continuityEvidence`, `maintenancePolicy`. `historicalHashes` has fence/workflow hashes. Inventory/continuity evidence each has body/hash/evidenceRef. Current proof binds all those reviewed contents, including the exact maintenance policy in §3.4.2. |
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
- PR #98 implementation clarification: repeat the **same Cloud snapshot's** age comparison after SQL/persistence/maintenance reads and at pre-send after token identity validation. A fresh maintenance timestamp does not renew the Cloud snapshot. If it became stale, stop before PATCH; never rewrite its timestamp.
- Historical frozen before/after equality describes the fence event only. Legitimate subsequent synthetic/normal registrations are allowed; do not compare the current database to that old row hash as if it must never change. Current reads must satisfy schema/ledger/ownership, persistence, counts, quotas and access invariants. Unexplained destructive drift rejects.
- Do not refresh history timestamps/hashes, present an old window as active, convert `28P01` to `28000`, or report `retiredLoginDisabled=true` while LOGIN remains true. Changed historical content needs a new hash/review and a factual justification; it is not a shortcut to renew approval.

### 3.3 Fresh checks and continuity evidence

`currentProof.checks` contains exactly these named booleans; all must be true with reviewed supporting evidence. Historical success alone cannot fill a current check.

| Current check | Required evidence / failure boundary |
| --- | --- |
| `contractAndImplementationAccepted` | Accepted RG-v2 contract/STS, reviewed implementation, meaningful RED/GREEN/regression and clean independently accepted execution SHA |
| `currentWindowApproved` | Authorized current operator/target/window, freeze and recovery scope; actual activation decision separate from execution |
| `freezeAndRecoveryReady` | Approved recovery scope and external maintenance already established by an authorized operator; authoritative fresh maintenance read passes §3.4.2 in check-only and again in execution. Execute additionally establishes the six-table barrier; check-only acquires no locks and changes no maintenance setting. A plan, old check-only receipt or held DB locks alone does not pass |
| `backupAvailable` | Reviewed successful applicable backup/recovery reference; historical backup is not described as a snapshot of later writes. Retention/recoverability/current data-loss exposure must be accepted; otherwise block and request a separately approved backup |
| `inventoryComplete` | Complete current writer/deployer/auth/privileged-path inventory, including human/admin/impersonation paths, migration owner SET profile and legacy jobs/revisions |
| `legacyPathsStillFenced` | Reviewed continuity evidence from historical fence through current observation: management/audit records, credential/secret version changes and authorized operator inventory show no unreviewed legacy password reset/restoration or access to replacement credentials. Unknown audit coverage or uncontrolled privileged path rejects; current zero sessions alone does not prove credential retirement |
| `replacementSecretIsolationVerified` | Current IAM/identity/secret binding evidence excludes old workloads and uncontrolled impersonation; scoped operator/migrator privileged paths explicitly reviewed |
| `replacementAndMigrationProfilesVerified` | Live exact instance/database/role OIDs/attributes/memberships, runtime isolation, schema ACL and controlled migration profile match approved target; no grant/reset/migration execution to make it pass |
| `oldSessionsZero` | Live inspection covers the retired role in all databases and finds zero; SQL fields must match proof. Nonzero/unknown rejects; the gate must not terminate sessions automatically |
| `historicalJourneyAndAccessAccepted` | Independently reviewed actual normal journey/persistence/access evidence for the same candidate; live read-only verification retains the historical workflow's registration IDs while permitting additional legitimate rows. Equal total counts cannot hide a missing tracked ID. Other schema/ownership/behavior drift still needs current evidence and targeted verification; this is not proof of every untracked row |
| `targetAndConfigurationMatch` | Current proof = readback = request target; full approved config hash, enabled numeric secret metadata, exclusive traffic, stable idle job/executions and authoritative tag/digest mapping match |

Inventory/continuity evidence must name collection times, scope/resources, covered interval and sources, unresolved gaps and the accountable operator. Missing evidence or a gap is not `true` by assertion. The coordinator retains its boundary: it verifies live cloud/SQL capabilities but cannot discover every human/local writer or independently replay historical events. Independent review must address those attestations; do not advertise the gate as proof of all possible access paths.

### 3.4 Decision, mutation boundary and invalidation

An explicit approval for the **check-only decision** and trusted pins is required; use existing check-only defaults (`CP_CHECK_ONLY=true`, `CP_EXECUTE_APPROVED_ACTIVATION=false`). This returns verified preflight only: no locks, PATCH, job, SQL mutation, credential operation, maintenance change or automatic execution. Review/merge never supplies this approval. Map V2 trusted inputs explicitly during implementation; no new hosted workflow interface is authorized here.

Actual execution requires another explicit authorized request in the active current window, accepted clean source, approved external maintenance, fresh re-observation under the six SHARE locks and observed-etag binding. Preserve image, identities, secrets, volumes and all unrelated settings; only the approved lifecycle flag/latest traffic/new generated revision change as in LG-06 and PR #96 recovery rules. No build, job execution, password reset, membership change or session termination capability is added.

### 3.4.1 Trusted execution approval must bind the intended action

The execution flags and decision-only approval are necessary but not sufficient for PATCH. Separately supply a `trustedExecutionApproval` through the authorized operator's approval channel, outside the untrusted V2 envelope. Its exact fields are `approver`, `state`, `approvalRef`, `approvedAt`, `operator`, `targetHash`, `currentProofHash`, `historicalHashes`, `configReviewHash`, `acceptedExecutionSha`, `windowStart`, `windowEnd`; `state` is `APPROVED_EXECUTION`. Validate types, timezone-qualified times and canonical hash syntax. The reference must identify the actual independently verified user authorization, not a self-written JSON assertion; author/operator may approve an operation only if independently established as an authorized approver. This is distinct from independent proof review, which still cannot be self-approved.

Require `targetHash=canonical_hash(request)` after exact currentProof/readback/request target equality. Require current-proof, fence/workflow and full-config hashes, accepted clean execution SHA and human operator to equal the trusted reviewed inputs and actual execution context. Approval window endpoints must exactly equal the current proof's authorized window, with `approvedAt <= now` and `windowStart <= now <= windowEnd`; a partial overlap with another window does not grant permission. Approval may be issued before the window opens. No implicit approval from PR merge, past check-only success, a broad boolean or another target/hash/window is accepted.

Compare this record at execution entry, under the final barrier, and immediately before the sole conditional PATCH after token retrieval. Missing, revoked/unknown authorization or any mismatched target/hash/source/operator/window rejects before PATCH, even if all other gates pass. A changed current proof requires matching new execution approval. This contract adds no hosted workflow input or runnable authorization value; the later implementation must define the operator-only trust adapter and test it explicitly.

PR #98 implementation clarification: the selected gcloud account label alone does not prove bearer identity. The exact access token placed in the PATCH Authorization header must resolve through Google's fixed authoritative UserInfo endpoint to a verified identity matching the approved human operator. Do not use a different ID/access token, locally decoded unverified claims, or a fallback to the account label. Missing scope, unknown identity, impersonation as another principal or lookup failure blocks before PATCH. No additional identity delegation rule or IAM change is authorized here; keep the bearer out of URLs/logs.

### 3.4.2 External maintenance is a live precondition, independent of DB locks

The initially supported policy is exactly `maintenancePolicy={method,service,serviceUid,requiredIngress,coveredRoutes}`: `method="CLOUD_RUN_INGRESS_INTERNAL_V1"`, `service=request.service`, independently observed service UID, `requiredIngress="INGRESS_TRAFFIC_INTERNAL_ONLY"`, and a nonempty reviewed inventory of that service's public hostnames/routes. Bind this policy in the reviewed currentProof hash. Reject unsupported methods, malformed/missing policy, unbound resources or unaccounted public/tag routes; do not silently substitute a different maintenance mechanism. Existing exclusive-traffic/no-tag guards remain. The ingress policy isolates public application entry; it does not claim to stop every internal/admin/job/SQL writer, which must still be controlled by the reviewed inventory and execution's DB barrier.

An in-process read-only `external_maintenance(target, policy)` capability must GET authoritative Cloud Run service metadata over the approved fixed endpoint. Compare service name/project/UID and actual ingress with the pinned policy, current route inventory and stable service observation; pending or unknown ingress state, incomplete route coverage or unavailable reads reject. Return only scoped metadata with timezone-qualified `observedAt`, service identity, required/observed ingress and verified route coverage. No caller-supplied `active=true`, stale saved JSON, SQL lock result or historical screenshot can replace that observation. Do not log tokens, environment values or secret payloads.

Check maintenance in check-only, at the start of execution, under the final SQL barrier after cloud/SQL rechecks, immediately before PATCH after token retrieval, and at the successful post-update check before releasing the barrier. Each authoritative observation must be no older than 60 seconds and not future-dated; the pre-send check is performed again at that boundary rather than replaying check-only's observation. Keep external maintenance effective throughout the controlled update and recovery period. The gate itself has no ingress/IAM/job/session mutation capability; initial establishment and later public-access restoration are operator actions requiring their authorized scope.

If maintenance is lost or unknown after check-only but before send, reject with **zero PATCH even when all six DB locks are granted**; do not auto-enable maintenance or continue using only locks. Before any possible PATCH, follow the accepted pre-mutation stop/cleanup policy with lifecycle still false. If a PATCH may already have started, maintenance loss is an uncertain/critical execution outcome: retain the DB barrier when possible and use #96 exact-operation settlement plus authorized recovery. Do not automatically release locks, repeat PATCH, restore public access or claim success because one layer still holds. SQL/process loss still cannot preserve session locks; independent external recovery remains necessary. Releasing public maintenance after a known successful outcome is not an automatic side effect of check-only or this document PR.

Changing target/config/history/current proof invalidates the corresponding approval; missing review, new legacy access/session, drift or stale current evidence blocks execution. Target mismatch is never repaired by editing expected values to match unexpected live state. Approval pins stay outside untrusted submitted evidence. Re-check freshness/source/locks immediately before send and locks after successful readback. Once PATCH may have started, preserve the original exact-operation settlement/recovery behavior; expiry after send must not release barriers or create a second PATCH. No old credential restoration or automatic traffic fallback.

After the final maintenance read, inspect the same backend's six granted locks again before reporting success or completing recovery/releasing the barrier. During recovery, inspect locks even if that maintenance read failed; lost locks are a critical unknown outcome, not a reason to keep claiming a held barrier. These checks implement the existing before-release lock requirement; they add no session-termination or maintenance mutation capability.

## 4. AC / STS / impact

| AC | Observable outcome | New STS |
| --- | --- | --- |
| RG-AC-01 | Exact short service ID and verified same-project full resource pass identity binding; other identities reject without weakening remaining metadata checks | RG-01–04 |
| RG-AC-02 | Separately versioned historical/current envelope and externally pinned immutable hashes; age of history alone is not an activation failure; tampering/self review/unsupported schemas fail | RG-05–08 |
| RG-AC-03 | Fresh current proof/review/readback/live observations lie in the authorized current window with exact age boundaries | RG-09–12 |
| RG-AC-04 | Current continuity/inventory/backup/isolation/SQL/target evidence is complete; stale claims, unexplained drift or new old access reject with no automatic fence replay | RG-13–17 |
| RG-AC-05 | Current valid check-only is non-mutating; exact target/hash/window-bound execution approval and live external maintenance are required independently of DB locks; preserve existing source/etag/exact-operation safety and recovery | RG-18–22 |

Trace: CP-AC-08 → RG-AC-01–05; RB-01/08 → RG-01–04; LG-01/02/03/04/05/07/09 → RG-05–19; LG-06/08/10 and PR #96 recovery → RG-20; review #97 execution approval / external maintenance → RG-21/22. Existing CP-01–21, RB-01–13 and LG-01–10 remain historical IDs; do not overwrite their recorded results. New cases are in the [RG-v2 STS](../tests/release-gate-v2-sts.md) and [design vectors](../tests/release-gate-v2-cases.json).

Affected next implementation: metadata reader, proof schema/version dispatch, live coordinator/source/freshness binding and focused unit/transport/regression tests. No application/schema/migration change applies because the business contract and stored representation are unchanged. No migration or fence command is needed for document review. Runbook changes are proposed in the [amendment sequence](../../deploy/release-gate-v2.md).

## 5. Definition of Done and evidence status

- [x] `PhraewaS` substantively reviewed this contract/STS on bf24c08 in PR #97, 30 November 2026 at 19:27:24 UTC+7, before implementation.
- [x] Local implementation preserves design history; behavioral RED commit 7c2a0ad precedes code, the same assertions pass GREEN, and positive/mismatch/time-boundary/inherited checks have [actual counts and assessed SHA](../../evidence/sprint-2/rg-v2/results.json). This is local verification, not implementation acceptance or cloud activation.
- [ ] Reviewed implementation integrates into staging, then reviewed main release/CI; execution route and permissions are separately authorized where needed.
- [ ] Actual proof/config review, approved window and check-only results exist; live gaps remain explicit. Only separate execution approval permits activation.
- [ ] After authorized activation, cancellation/reactivation/persistence/access acceptance is captured before F-05A/#8 is closed.

Status at design approval (PR #97): **design only; no RG-v2 automated results, no accepted V2 proof, no config hash certified by the corrected reader, no activation**. Later local implementation results are linked above without rewriting that historical status. Prior real workflow/fence evidence remains valid for its documented scope. Deliverable 2 §§3.2/3.4/3.5 require this versioned contract-before-code sequence, honest AC→test→result status, reviewed integration and actual deployed feature evidence; this amendment does not complete Sprint 2 or Sprint 3.
