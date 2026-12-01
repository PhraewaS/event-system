# Cloud config readback — test design before implementation

> **Proposed 29 November amendment:** [RG-01–04](release-gate-v2-sts.md) extend RB-01/08 for exact short `revision.service` IDs while retaining project/resource/metadata safeguards. New tests remain planned; no reader implementation or live-read PASS is claimed by this document PR.

28/11/2026 · #8 · accepted parent contract PR #93 / accepted offline-only boundary PR #94 (173da9f)

Scope: read-only collector for Cloud Run service + serving revision + migration job, SQL instance metadata, executions and Secret Manager version **metadata**. No secret payload access, SQL queries, mutation, dispatch, deploy or activation. CP release hard stop remains unchanged. This implements observation preparation for CP-AC-08, not complete activation integration.

| ID | Input/action | Expected result | Level |
| --- | --- | --- | --- |
| RB-01 | API fixtures match approved cloud target | cloudFieldsMatch=true; releaseActivationAllowed=false; SQL role/database/source-SHA evidence remains unverified | Mocked API |
| RB-02 | Change actual service/serving revision/job digest/identity/instance/DB secret version while expected proof remains unchanged | mismatch reasons, never fill observation from proof | Mocked API |
| RB-03 | split traffic, tag route, latest/serving revision mismatch, unready/reconciling generation | reject unsupported/unstable observation | Mocked API |
| RB-04 | secret latest/missing version/disabled metadata/literal DATABASE_URL | reject and redact all literal/private values | Mocked API |
| RB-05 | API denied/network/malformed/missing data | unavailable/blocked with generic reason; no raw response/error/payload in report | Mocked API |
| RB-06 | Service/job/secret changes during sequential reads | detect with second reads/etag+uid; no automatic retry or activation | Mocked API |
| RB-07 | old/running job execution on a subsequent page | reject; pagination fully exhausted or fail closed at budget | Mocked API |
| RB-08 | Resource names use project number instead of ID | canonicalize only after authoritative Resource Manager project-ID/number binding | Mocked API |
| RB-09 | Unexpected multiple containers/command overrides, wrong migration owner profile | reject unsupported Gather profile | Mocked API |
| RB-10 | Exercise production HTTP adapter with injected fetch/token | GET-only allowlisted endpoints; no :access, no SQL, no body/secret/token logging; no ambient credentials | Offline transport |
| RB-11 / review #95 | SQL volume declared but container mount missing, wrong name/path or ambiguous, in serving revision, service template or migration job | Reject; require unique named Cloud SQL volume bound to container at exactly /cloudsql | Mocked API |
| RB-12 / review #95 | Job starts after initial executions scan, finishes quickly, appears on a later page, or changes latest execution metadata | Repeat full paginated scan near return, compare execution identities/status and final job markers; reject any change or unknown read | Mocked API |
| RB-13 / review #95 round 2 | latestCreatedExecution reports RUNNING/PENDING/unknown despite empty executions; metadata appears on any job read | Reject independently of execution list. Require a known terminal status, valid matching execution name and completion time for an existing latest execution; missing reference with positive executionCount is unknown. No executionCount/reference (never run) remains valid. Test terminal statuses and all job read points. | Mocked API |
| RB-14 / 1 December compatibility correction | Authoritative Job.latestCreatedExecution.name is a short execution ID rather than a full resource | Accept only a syntactically valid short reference scoped to the independently validated job and matched to a full, same-project/location/job execution in the exhausted list with nonempty UID and identical completionTime. Check both initial and final scans. Retain RB-13 terminal/unknown handling and all full-resource, pagination, redaction, time-budget and drift guards. | Mocked API + config-hash bridge |

RB-14 was specified before its corrective implementation, following the user's request and the GET-only main-source observation recorded in [execution-reference correction](../sprints/execution-reference-readback.md). It refines CP-AC-08 / RB-13 representation compatibility; it does not add a business feature or authorize an operation. Peer implementation review remains pending. Cases: matching short/full/verified project-number forms, later-page matching, absent/foreign/malformed/unobserved names, mismatched completionTime, missing UID, terminal versus running/pending/unknown, all job-read points, final-list disappearance/change/unavailability, stable page-order variation and unchanged GET-only capability. Full references retain their existing RB-13 behavior, including a terminal reference with an empty list; short references require additional authoritative resolution. This is not permission to accept short names in execution-list entries or other resource fields.

Review #95 additions above were specified before the corrective implementation. Stable completed execution history may pass, including API page order changes; a new completed execution must still fail because work happened during observation. Repeated reads remain non-atomic and never authorize activation.

All API fixtures are synthetic. Tests do not authenticate to Google or establish real GCP readiness. Runtime collection requires a privately supplied authorized token provider; this turn prepares code only. Normal env literals/API response bodies are never persisted or returned; only whitelisted metadata is emitted. Sequential reads are not an atomic cross-service transaction: future activation needs reviewed authoritative readback + mutation binding/concurrency controls and SQL proof, hence current hard stop stays.
