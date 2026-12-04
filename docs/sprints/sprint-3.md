# Sprint 3 — Attendance increment

> **Current status (4 December 2026):** [Final product baseline](final-product-baseline.md) records reviewed F-06 integration/release #102/#103 and selected GCP acceptance in [Issue #9](https://github.com/PhraewaS/event-system/issues/9), plus later F-05 acceptance and deployment-version distinctions. #9 remains open for final evidence/submission; it is not unimplemented. New final work targets sprint3-staging. The dated 1 December plan/status below is historical; its pending review and lifecycle=false statements must not be read as today's configuration.

Status date: 1 December 2026. Feature: F-06; Issue [#9](https://github.com/PhraewaS/event-system/issues/9). Developer: `guluJa`; independent review requested from `PhraewaS`.

This increment implements the remaining Theme 3 check-in and attendance-report workflows together. It is integrated through protected `sprint2-staging` for the Deliverable 2 candidate; the feature remains explicitly Sprint 3. This record does not backdate completion to the 29 November checkpoint.

## Current SRS and System SDS delta

| Requirement | Current rule and affected modules | Verification |
| --- | --- | --- |
| FR-07, BR-08 | Owning Organizer checks in an ACTIVE registration at/after event start, using database time. Repeats preserve first timestamp and actor. `attendance.ts`, private roster UI | F06-API01/02/03, UI01/02 |
| FR-07, BR-09 | Owner-only report: ACTIVE denominator; checked-in/not-checked-in counts; percentage rounded to two decimals, zero for an empty event. One aggregate query supplies a consistent snapshot | F06-API06/07, UI01 |
| BR-04/10, NFR-02 | Session role/CSRF, event ownership and registration/event relationship enforced server-side. Anonymous401, Participant403, foreign404; strict inputs400 | F06-API04/05/07, UI02 |
| NFR-01/04 | Migration004 adds nullable attendance timestamp/actor on registrations; FK and pair/status constraint. Existing rows, IDs, times and table owners preserved. No new table or stored counter | F06-DB01; inherited migration-owner upgrade tests |
| NFR-03/05 | Existing responsive roster gains summary, eligible action, busy/error feedback and persisted checked-in state | F06-UI01/02 at desktop1440/mobile390; inherited browser regression |

Architecture remains React → same-origin Express → PostgreSQL. The API calls `checkInParticipant` or `attendanceReport`; all identifiers are parameterized. Check-in acquires Event only, with transaction/rollback on one client. Existing registration/cancellation use Participant→Event and capacity uses Event only. Report performs no mutation. Nullable columns preserve existing registration writers and table-level runtime grants. No new infrastructure, IAM role, workflow, external service or live configuration is required by this feature implementation.

The [feature contract](../features/F-06-attendance.md) records exact endpoints, data rules and AC. The [STS](../tests/attendance-sts.md) records preconditions, inputs, expected results and test IDs. The implementation evidence record records executed results separately; review, integration and deployed acceptance are not inferred from local tests.

## Integration and remaining work

| Work | Owner / dependency | Completion condition / target |
| --- | --- | --- |
| F-06 source review and staging integration | PhraewaS review of guluJa's feature PR | Actual review and CI pass; target 2 December |
| Complete F-05A actual cancel/reactivate acceptance | guluJa; existing Issue #8 release gate and separately authorized activation | Real cancellation/reactivation, persistence and access evidence; target 3 December. Current production flag remains false until authorized |
| Integrated release and GCP acceptance | guluJa coordinates, PhraewaS reviews release; accepted staging and authorized deployment | Version-bound CI/deploy, selected S1/S2/F06 journeys and persisted retrieval on actual candidate; target 4 December |
| Targeted regression/UAT fixes and final evidence | Developer of affected feature; other teammate reviews | Retest affected AC, record remaining defects; target 11 December |
| Final submission | Both repository contributors | Accepted version, concise evidence/PDF and final demonstration by 13 December |

No F-05 acceptance criterion is removed by implementing F-06. No current production acceptance is claimed for this local increment. No new Issue is required for these planned steps; #8 and #9 retain feature ownership and status.
