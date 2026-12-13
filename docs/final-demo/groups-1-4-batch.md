# Groups 1-4 - one combined evidence batch

**Latest authorized follow-up:** [combined actual execution and Cloud validation](execution-20261213/README.md) supersedes the older blockers below. Config/metadata baseline, new CANCELLED fixture/read-only16-row baseline and default Full Compose journey/reseed/app restart have actual results; regional Cloud dry-run returned200, **Cloud apply still not authorized/executed**.

Parent [#118](https://github.com/PhraewaS/event-system/issues/118), demo [#127](https://github.com/PhraewaS/event-system/issues/127), PR128 Draft. Current result: **actual read-only DB baseline obtained; all four groups are not complete**. [Machine-readable receipt](groups-1-4-readback.json). Earlier dated receipts remain unchanged evidence of their own observations.

The user requested one combined review after the four groups, before arranging joint recording. No intermediate teammate comment/review request was posted. Both B3 confirmations and previously accepted SQL/runtime/readback/PDF scopes remain accepted; do not request those again. The older config extension at0898c9e and this batch can be reviewed together later.

| Group | Work actually completed | Remaining gate |
| --- | --- | --- |
| 1 Config | Read service YAML from start to end; record allowlisted template, current session-secret version metadata and direct/inherited IAM role groups | Complete semantic policy/config snapshot and process-injected numeric session-secret version remain unverified; semanticConfigHash stays null |
| 2 Real DB baseline | Verified existing runtime credential binding and authenticated Studio; ran one read-only transaction with three result sets and terminal ROLLBACK; PostgreSQL17.12, fingerprint, four migration records and selected raw registration/actor/timestamp fields obtained | Required CANCELLED fixture absent in the synthetic scope; no creation/cancellation/reseed performed. Fresh operation-window baseline still required |
| 3 Persistence | Existing protocol and operation template retained; selected active/checked-in records now observed | No restart/deploy allowed; no operation, post-operation results or comparison. Missing config/fixture/exact approved operation/operator/tester/window |
| 4 Full Compose / original resources | Project-filtered container/volume reads attempted; separate synthetic-only Compose config validation exited0 | Both resource reads failed because engine pipe was absent. Full build/journey/reseed/restart and original resource state remain unverified. No engine or container operation |

## Database result and boundaries

Database transaction timestamp **13 December 2026,19:50:41.377018 Asia/Bangkok** (`2026-12-13T12:50:41.377018Z`), transaction_read_only=on; database name/OID fingerprint `f37bf4723fe35dafdb9fd6dabffa543e`. This fingerprint is tied to the verified project/instance/runtime connection reference, not globally unique DB identity alone. All four migration ledger rows were returned. Studio displayed execution22.3ms and three result sets from one Run; the [Studio session documentation](https://docs.cloud.google.com/sql/docs/postgres/manage-data-using-studio) explains that separate runs use new sessions, so the transaction was not split across editor executions.

The query returned **15 matching synthetic registrations, output_truncated=false, one ACTIVE row with attendance, zero CANCELLED rows**. The aggregate JSON cell was truncated by the accessibility representation after13 complete objects, so this receipt stores only two complete selected rows rather than claiming a complete15-row export:

- Registration `44a284b6-32ea-4e7c-8e69-af2bc5f4c4e2`: ACTIVE, event588d9082, capacity2, active1, checked-in1/not-checked-in0/100%; checkedInAt `2026-12-02T13:34:10.310712+00:00`, actor O1 / synthetic ID `10000000-0000-4000-8000-000000000001`, actor flag true.
- Registration `12007d79-e2b6-43aa-9ab4-7bd1fb738434`: ACTIVE, event844754ff, capacity4, active1/remaining3/checked-in0; registeredAt `2026-12-03T17:08:02.180712+00:00`. It matches the selected ID in the previously accepted UI readback, not a controlled restart comparison.

Zero CANCELLED rows is a fixture gap, not PASS. No business data was changed to manufacture one. This observed baseline does not fill the approved-operation template's before/after fields or authorize any operation. The prepared SQL source remains unchanged; its preparation-only header describes source preparation, while this separate dated receipt records actual execution of its statements.

## Credential scope and config observations

After one user-supplied credential failed for the runtime role, the user explicitly asked to check the existing runtime password to continue. Only the currently referenced `gather-runtime-database-url-v2:2` private value was accessed for authentication; username/database/exact Cloud SQL socket binding were verified. The value was used in Studio, not printed or saved in public evidence/repo, and temporary parsed credential variables were cleared. No password reset, rotation, grant or config change. This later DB-specific authorization does not rewrite the earlier metadata-only receipt and does not authorize reading the session-secret payload.

Current refreshed session-secret metadata lists version1 Enabled, created-on display `11/19/26, 7:21 PM`; no payload opened. Version1 is the current latest candidate from the list, not independent inspection of what every process injected. Permissions view shows two direct role groups: Cloud Run Invoker/allUsers and Gather Cloud Run Policy Manager/one User (identity withheld). With inherited roles enabled, six groups are displayed. This is scoped UI evidence, not a complete raw IAM policy export. Template projection/selected-record digests cover only the explicitly named objects, not a full semantic configuration or all DB rows.

## Execution order when missing prerequisites are resolved

1. Finish complete fresh config/policy evidence and an eligible existing CANCELLED record. If none exists, any fixture preparation needs its own explicit business-write scope; do not silently cancel a real registration.
2. Use the [existing targeted protocol](https://github.com/PhraewaS/event-system/issues/118#issuecomment-7651489182) to finalize the exact supported same-image operation/request/diff, operator/tester/window and recovery/stop checks. Current no-restart/no-deploy instruction remains binding. The disabled deploy workflow, deploy/release scripts, migration/fence/activation and DB restart are not substitutes.
3. Before Full Compose, make Docker available through an authorized start and inspect the original project/volume without modifying it. Establish isolated project/port/private synthetic environment boundaries before any build/start/seed. Follow the [accepted reproduction guide](../sprints/final-reproduction-guide.md#docker-compose-path--separate-project-and-volume), including NODE_ENV=development only for the isolated explicit seed and name-only DEMO_PASSWORD pass-through. Existing volume credentials stay unchanged; no down-v or deletion.
4. Actual local app restart/reseed/journey and cloud persistence are separate results and need their allowed operation scope. After real results and disclosed blockers are consolidated, verify the exact final head/CI and draft one delta-only request to guluJa. Do not ask for another review of each intermediate receipt.

Joint recording remains deferred until groups1-4 are resolved as requested. Actual video, final report sign-offs, merge/deploy and submission have not occurred. PR128 remains Draft; #118/#127 remain OPEN.
