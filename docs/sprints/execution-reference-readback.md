# Execution reference compatibility correction — Issue #8

1 December 2026 · Author `guluJa` · requested reviewer `PhraewaS` · base `sprint2-staging` / `4be3890` (same content as reviewed main release `a1afc06` from PR #99).

## Observed problem and bounded contract refinement

The GET-only reader on accepted main passed short `Revision.service` but rejected `Job.latestCreatedExecution.name` as `CROSS_PROJECT_RESOURCE`. The actual latest reference was `gather-migrate-6gsd9`, terminal `EXECUTION_SUCCEEDED`, completion `2026-11-28T15:36:33.226229Z`. An independent read of the bound job's paginated execution list found the full name `projects/cpe334-omega-3/locations/asia-southeast1/jobs/gather-migrate/executions/gather-migrate-6gsd9`, a nonempty UID and the same completionTime. No job was started, no secret payload or database was read and no Cloud setting was changed. This is an observed reference representation; a short string alone is not proof of project/job ownership. [Google ExecutionReference schema](https://cloud.google.com/run/docs/reference/rest/v2/projects.locations.jobs#ExecutionReference).

The user requested the narrow correction before implementation. [RB-14 STS](../tests/cloud-config-readback-sts.md) is versioned before code. CP-AC-08 and RB-13 still require authoritative resource binding and known terminal execution state; RB-14 resolves the short reference through a full bound list entry and exact completionTime, rather than treating it as a full resource or dropping a project check. Other resource parsers, activation rules and existing full-reference behavior remain. This clarification is included for teammate review, not recorded as already approved.

UI, business API, application data/schema/migrations, identities/permissions, environment variables, workflow definitions and lifecycle behavior need no change. The collector stays GET-only and always returns `releaseActivationAllowed=false`; a matched cloud observation is not activation or complete gate acceptance.

## Planned correction and verification

Normalize only the latest-execution reference. Reject invalid/foreign full resources and malformed short IDs; retain independent terminal/status/time/count guards at every Job read. Resolve a short ID against the already validated job, then require the exact full name, UID and matching completionTime in both exhausted execution snapshots. Missing/unknown evidence blocks. Keep repeat scans, budgets, no-retry behavior and drift detection. Do not turn a short execution-list entry into a trusted full resource.

Regression file: `tests/execution-reference-readback.test.ts`, RB-14. Retain `cloud-config-readback.test.ts` (RB-01–13), `release-gate-v2-readback.test.ts` (RG-01–04) and `live-release-readback.test.ts` (full config hash/redaction). Record exact assessed source, RED/GREEN and actual counts before submission; results are pending at this design revision. No source review, CI, cloud readback PASS, release or deployment is claimed here.
