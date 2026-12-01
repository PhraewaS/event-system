# Execution reference compatibility correction — Issue #8

1 December 2026 · Author `guluJa` · requested reviewer `PhraewaS` · base `sprint2-staging` / `4be3890` (same content as reviewed main release `a1afc06` from PR #99).

Current review follow-up: [PR #100 corrections and updated evidence](execution-reference-review100.md). The historical results below retain their original assessed source.

## Observed problem and bounded contract refinement

The GET-only reader on accepted main passed short `Revision.service` but rejected `Job.latestCreatedExecution.name` as `CROSS_PROJECT_RESOURCE`. The actual latest reference was `gather-migrate-6gsd9`, terminal `EXECUTION_SUCCEEDED`, completion `2026-11-28T15:36:33.226229Z`. An independent read of the bound job's paginated execution list found the full name `projects/cpe334-omega-3/locations/asia-southeast1/jobs/gather-migrate/executions/gather-migrate-6gsd9`, a nonempty UID and the same completionTime. No job was started, no secret payload or database was read and no Cloud setting was changed. This is an observed reference representation; a short string alone is not proof of project/job ownership. [Google ExecutionReference schema](https://cloud.google.com/run/docs/reference/rest/v2/projects.locations.jobs#ExecutionReference).

[Selected pre-correction GET metadata](../../evidence/sprint-2/execution-reference/observed-before.json) preserves the actual short reference and matched full-list record from separate reads; it is not an atomic snapshot or activation proof.

The user requested the narrow correction before implementation. [RB-14 STS](../tests/cloud-config-readback-sts.md) is versioned before code. CP-AC-08 and RB-13 still require authoritative resource binding and known terminal execution state; RB-14 resolves the short reference through a full bound list entry and exact completionTime, rather than treating it as a full resource or dropping a project check. Other resource parsers, activation rules and existing full-reference behavior remain. This clarification is included for teammate review, not recorded as already approved.

UI, business API, application data/schema/migrations, identities/permissions, environment variables, workflow definitions and lifecycle behavior need no change. The collector stays GET-only and always returns `releaseActivationAllowed=false`; a matched cloud observation is not activation or complete gate acceptance.

## Planned correction and verification

Normalize only the latest-execution reference. Reject invalid/foreign full resources and malformed short IDs; retain independent terminal/status/time/count guards at every Job read. Resolve a short ID against the already validated job, then require the exact full name, UID and matching completionTime in both exhausted execution snapshots. Missing/unknown evidence blocks. Keep repeat scans, budgets, no-retry behavior and drift detection. Do not turn a short execution-list entry into a trusted full resource.

Regression file: `tests/execution-reference-readback.test.ts`, RB-14. Retain `cloud-config-readback.test.ts` (RB-01–13), `release-gate-v2-readback.test.ts` (RG-01–04) and `live-release-readback.test.ts` (full config hash/redaction). Record exact assessed source, RED/GREEN and actual counts before submission; results are pending at this design revision. No source review, CI, cloud readback PASS, release or deployment is claimed here.

## Subsequent implementation and actual results

The paragraph above records design-time status. Design/RED commit `09be651` precedes implementation `5a74c99`; no teammate approval of this correction is fabricated. Initial RED: 36 tests, 8 failed / 28 passed; the matching short-reference positive and later-job-read cases failed against the original parser. Further inherited-guard regressions bring RB-14 to 52 tests. GREEN on `5a74c99`: **151 passed / 0 failed / 0 skipped** across four metadata/bridge files (52 RB-14 + 99 retained). Production `npm run build` passed. [Evidence manifest and exact commands/source](../../evidence/sprint-2/execution-reference/results.json).

An explicitly separate GET-only diagnostic from that tested but **not yet peer-reviewed** source matched the unchanged expected candidate target on GCP: `cloudFieldsMatch=true`, no reasons, `releaseActivationAllowed=false`. [Scoped diagnostic](../../evidence/sprint-2/execution-reference/GET-only-diagnostic.json) retains the actual timestamp, source and configuration hash. This did not run the release coordinator or an approved proof, read secret payloads, open SQL connections, change maintenance, execute a job, deploy or activate anything. SQL/role/source/inventory and other limits remain in `notVerified`. A configuration hash in a diagnostic is not an independently approved pin or a fresh future activation receipt.

Hosted CI, teammate review, staging integration, reviewed main release and actual release-gate/activation acceptance remain pending. `Deploy demo` stays disabled; this PR does not authorize enabling it. Keep #8 open. New reader functionality uses the existing fixed GET-only endpoints and adds no credential/workflow/environment capability.
