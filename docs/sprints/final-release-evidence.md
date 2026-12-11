# Final release evidence — v1.0.0 / PR6

[Issue #123](https://github.com/PhraewaS/event-system/issues/123) · codex/final-release-evidence → sprint3-staging · 11 December 2026

**Packet scope:** source/image/revision lineage and reuse of dated evidence. **Current live metadata NOT_RECHECKED; final cloud acceptance INCOMPLETE.** No deploy, production DB/business requests, restart, fence, UAT or activation performed.

## Version chain

| Identity | Bound value / meaning |
| --- | --- |
| Assessed release | protected annotated v1.0.0 → tag object5ef8268440238a1d5e18ad511dcec34375bd3155 → main d3911aa0c8bb7858a4a42baf118d11f67e4c1159 |
| Actual assessed main CI | [48786127128](https://github.com/PhraewaS/event-system/actions/runs/48786127128), artifact16524220681, Python130/application370/browser46; [tag/commit/CI acceptance](https://github.com/PhraewaS/event-system/issues/121#issuecomment-7621317269) |
| Recorded deployed source | 89d0d065dddfe015c74c001c76da47981ceb4bf1; not d3911aa and not an image built from the v1.0.0 tag |
| Image | `asia-southeast1-docker.pkg.dev/cpe334-omega-3/gather/gather@sha256:37dd0a6285618c9ce0467ce6a0f5e85eae24ac29a587b71df9776e52824dee62` |
| GCP identity | cpe334-omega-3 / asia-southeast1 / gather, UID cfc807f4-7b0e-4bc4-9f35-c1d5a3d3f39d |
| Latest metadata in reused records | 4 December2026 12:06:45(+07): gather-00017-6hd, Ready,100%,public ingress,lifecycle=true; not a new live observation |
| Older selected F06/role observations | gather-00016-wvx,2December2026,lifecycle=false; same recorded image, different revision/config scope |
| Recovery | MANUAL_RECOVERY_VERIFIED_ENABLED; automatic coordinator verification false, no replay claimed |
| Historical service URLs | https://gather-75thi3dqbq-as.a.run.app and https://gather-297614851283.asia-southeast1.run.app; not fetched in this PR |

## What equivalence proves

**All37 explicit Docker build/copy/migration inputs** from server/,client/,package.json,package-lock.json,vite.config.ts,Dockerfile and dockerignore have identical Git bytes/SHA256 at recorded image source89d0d06, assessed tag d3911aa and staging6132b2e. The57 differing paths are outside that build-input closure (operator postcheck tooling/tests/docs/evidence); complete inventory/hashes are in the [packet](evidence/final-release-evidence/release-evidence.json). This conservatively includes all tracked server/client files, even ones an ignore rule may omit.

This supports reuse of unchanged application-source behavior with explicit runtime/config limits. It **does not** claim a new image/deployment, bit-reproducible rebuild, matching mutable base-image bytes, or an exact tag-built image. Dockerfile node:24-bookworm-slim is mutable. The source→image association is attributed to dated owner metadata and the reported successful Cloud Build51948ace-de31-4586-87ee-aa4e696693a5; a raw registry/Cloud Build attestation was not re-fetched.

## Reuse / expected–actual / remaining checks

| ID / area | Original version / date | Result and reusable evidence | Remaining boundary |
| --- | --- | --- | --- |
| REUSE-01 Release identity / main regression | v1.0.0 / d3911aa / main CI48786127128; 2026-12-11 | **PASS_SOURCE_BOUND_RELEASE**. Expected: Annotated protected tag resolves to actual reviewed main with successful main CI. Actual: tag object5ef8268 → d3911aa;113 runtime hashes and370/46case identities verified in main CI. [source report](https://github.com/PhraewaS/event-system/issues/121#issuecomment-7621317269) | No cloud deployment inferred. |
| REUSE-02 Existing image / revision17 metadata | 89d0d06 / gather-00017-6hd; 2026-12-04T05:06:45.907398+00:00 | **HISTORICAL_METADATA_SUPPORT**. Expected: Recorded service/revision/image/traffic/flag identity must agree. Actual: Full digest37dd0a...dee62,Ready,100%,lifecycle=true,public ingress in dated owner metadata. [original record](evidence/final-release-evidence/originals/deployment-20261204.json) | Current Cloud Run/registry state NOT_RECHECKED; not a deployment from the v1.0.0 tag. |
| REUSE-03 F05 cancel/reactivate + independent SQL connection | 89d0d06 / gather-00017-6hd / lifecycle=true; 2026-12-04 00:07–00:14 +07 | **HISTORICAL_SELECTED_PASS**. Expected: Cancel/reactivate persist same id/createdAt;counts/quota/place correct. Actual: POST200 cancel → reloadCANCELLED → POST200 reactivate → reload/SQL ACTIVE;one pair row andsame id/createdAt. [original record](evidence/final-release-evidence/originals/lifecycle-20261204.json) | Targeted developer result, not independent UAT or a new execution. |
| REUSE-04 F06 owner check-in/report/reload + SQL | 89d0d06 / gather-00016-wvx / lifecycle=false; 2026-12-02 | **HISTORICAL_SELECTED_PASS**. Expected: Owner check-in/report/SQL state plus selected validation/access/responsive checks. Actual: Owner200/check-in persisted actor/time,1/1/0/100;empty0/0/0/0;future UI disabled;selected401/400/404 and1440/390 views. [source report](https://github.com/PhraewaS/event-system/issues/9#issuecomment-7347314194) | Do not relabel as revision17/lifecycle=true or full F06 cloud acceptance;repeat/concurrency/exact boundaries remain automated support. |
| REUSE-05 Participant/owner access and private persisted record | 89d0d06 / gather-00016-wvx / lifecycle=false; 2026-12-02 | **HISTORICAL_SELECTED_PASS**. Expected: Participant403 private organizer endpoints,foreign record404;own201/reload/SQL andowner200readback. Actual: Recorded matching synthetic registration12007d79 andowner roster/report1/0/1/0. [source report](https://github.com/PhraewaS/event-system/issues/8#issuecomment-7347703999); [source report](https://github.com/PhraewaS/event-system/issues/8#issuecomment-7347893055) | Role/source-specific historical support;not every negative/current live result. |
| REUSE-06 Migration001–004 / selected upgrade | 89d0d06 / gather-00016-wvx; 2026-12-02 | **REPORTED_HISTORICAL_SUPPORT**. Expected: Recorded successful migration/ledger/checksum andsame SQL migration sources. Actual: Original report says gather-migrate-xl2kr SUCCESS,001–004 match;Cloud Build51948ace-de31-4586-87ee-aa4e696693a5 SUCCESS. [source report](https://github.com/PhraewaS/event-system/issues/9#issuecomment-7347314194) | Raw Cloud Build/registry provenance not independently re-fetched;no production migration replay. |
| REUSE-07 Cross-revision persisted ID versus controlled restart | revision16 historical record → revision17 historical record; 2026-12-02 → 2026-12-04 | **HISTORICAL_CROSS_RECORD_ID_SUPPORT**. Expected: Same original synthetic registration id remains visible across dated records. Actual: registration12007d79 recorded before andafter revision17 recovery;after record retains createdAt2026-12-02. [source report](https://github.com/PhraewaS/event-system/issues/9#issuecomment-7347907935); [original record](evidence/final-release-evidence/originals/lifecycle-20261204.json) | Not a controlled same-DB restart/redeploy test;final deployed restart/persistence NOT_VERIFIED. |
| REUSE-08 Independent UAT and manual recovery scope | UAT f9f824f local / recovery89d0d06 revision17; UAT2026-12-09–10 / recovery2026-12-04 | **SCOPED_ACCEPTANCE_WITH_LIMITS**. Expected: Preserve independent-versus-developer andmanual-versus-automatic distinctions. Actual: Independent local6sets accepted with documented limits;historical recovery MANUAL_RECOVERY_VERIFIED_ENABLED withcoreAutomaticVerificationPassed=false. [source report](https://github.com/PhraewaS/event-system/issues/116#issuecomment-7616579181); [original record](evidence/final-release-evidence/originals/manual-recovery-projection.json) | R2duplicate images,R5.2NOT_MANUALLY_TESTED,R6limited UI/focus;local Node+DockerPG is not cloud UAT or full product Compose. |

## Original-evidence audit and reproduction

[Checker](evidence/final-release-evidence/check_evidence.py) is read-only/no network/no DB/credential access. [Default audit](evidence/final-release-evidence/audit-result.json) checks source/derivative consistency and11 in-memory rejected controls. [Original audit](evidence/final-release-evidence/original-audit-result.json) additionally reconciles5 immutable Git-source records and10 authenticated GitHub comment snapshots. These audits do not execute historical operational instructions.

```powershell
py docs/sprints/evidence/final-release-evidence/check_evidence.py --self-test
```

For a fresh full clone, check out this PR branch and fetch the protected tag and immutable evidence commits below. These fetches read GitHub and add local Git objects only; they do not merge, move an existing tag, deploy, or execute historical scripts. Run from the repository root (Python3.11+ and Git required; use `python3` instead of `py` on Linux):

```powershell
git switch codex/final-release-evidence
git fetch origin tag v1.0.0
git fetch --no-tags origin d262dbb45de9cde1e71928879063d3967b99907a
git fetch --no-tags origin 88c8e97120b14268ff8b2d863d50b0ef6d685507
git fetch --no-tags origin d943e09bb69a6ed8072f81aa1346b82b088c7b8d
```

Then run original Git mode:

```powershell
py docs/sprints/evidence/final-release-evidence/check_evidence.py --self-test --original-evidence
```

To independently recheck all10 source comments with an already authenticated GitHub CLI, save the public-source responses in a temporary folder and run the combined mode. The folder holds comment JSON only; do not share credentials/config or private .env:

```powershell
$snapshotDir = Join-Path $env:TEMP 'event-system-pr124-comment-snapshots'
New-Item -ItemType Directory -Force -Path $snapshotDir | Out-Null
$comments = Get-Content -Raw docs/sprints/evidence/final-release-evidence/originals/comments.json | ConvertFrom-Json
foreach ($comment in $comments) {
    $response = gh api "repos/PhraewaS/event-system/issues/comments/$($comment.id)"
    if ($LASTEXITCODE -ne 0) { throw "Cannot read original comment $($comment.id)" }
    $response | Set-Content -Encoding utf8 -LiteralPath (Join-Path $snapshotDir "$($comment.id).json")
}
py docs/sprints/evidence/final-release-evidence/check_evidence.py --self-test --original-evidence --comment-snapshot-dir $snapshotDir
```

Mode output distinguishes original Git checks and authenticated comment-snapshot checks from default consistency. Both saved audits have15 negative controls: the initial11 plus duplicate/missing original inventory, substituted matrix evidence URL, inconsistent raw-original hash, and substituted rendered evidence link. The complete5-record inventory, all8 row-to-source mappings and their rendered links are checked; no network request is made by the checker itself.

Raw original file SHA256, immutable source URLs and local derivative hashes are stored per record. Four selected JSON records preserve original bytes; manual recovery uses an explicit projection removing human emails/full configuration/secret references, while retaining the raw-source hash and Git reference. Original mode reconstructs that projection and compares it to the raw immutable record. Old evidence states such as Issue8 pending at capture remain history, superseded by the later owner acceptance comment; no historical results are rewritten.

## Current-readback and acceptance boundary

Current session has no connected GCP API tool or discoverable gcloud executable; no credential/config/permission changes were attempted. **No current Cloud Run/Artifact Registry/Cloud Build GET or public-health request was made.** Therefore a current URL returning200 is not used to infer revision/image/source, and dated Ready/traffic/flag values are not claimed current.

When an owner later supplies a read-only metadata receipt, capture observedAt/serviceUID/full image digest/revision/traffic/flag/Ready and registry/build source evidence with sanitized fields, then compare it against this version chain. Do not deploy or replay authenticated journeys merely to manufacture evidence. If any binding differs, record the difference and affected checks before accepting current live state.

Reload plus independent SQL readback and the same persisted ID in2December/revision16 and4December/revision17 records support **historical cross-record persistence**, not a controlled final same-DB app restart/redeploy. Product Compose authenticated journey/reseed/restart remains NOT_VERIFIED and original project shutdown NOT_CONFIRMED; do not convert either from host/CI/UAT results.

Keep #9/#118 OPEN. [#118 FD-02–10](https://github.com/PhraewaS/event-system/issues/118) retains final cloud/persistence/container/UI/PDF/video/process work. #9 F06-CLOSE-01–04 remains its separate feature acceptance contract. Independent local UAT has already been accepted with R2 duplicate-image, R5.2 NOT_MANUALLY_TESTED, R6 inspected-layout/basic-focus limits; it is not independent cloud acceptance.

## PR workflow

This evidence branch begins at accepted staging6132b2e and does not change protected app tag v1.0.0 or main d3911aa. New PR head CI/synthetic merge/artifact are recorded in Issue123/PR after they exist; do not substitute assessed-main CI for new PR CI. No app/schema/dependency/test/deploy workflow/guard change. Independent documentation review, teammate staging merge and post-merge verification remain pending. Kanban access limitation remains explicit; no board update claimed.

## Author re-review before independent review

The [author review record](evidence/final-release-evidence/review-readiness.json) records two reproduced checker gaps and their fixes: complete unique original inventory/raw hashes, and source-bound packet/rendered evidence links. Both offline audits now reject15 negative controls. Explicit original Git/comment retrieval commands above make the same checks reproducible. Independent review and actual staging integration remain pending; final operational acceptance is still INCOMPLETE. Exact revised-head CI and original artifact reconciliation are recorded in Issue123/PR124, separate from the earlier a247d3c CI.
