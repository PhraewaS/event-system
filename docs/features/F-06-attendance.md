# F-06 — Organizer check-in and attendance reporting

> **Current-status overlay (4 December 2026):** [Final product baseline](../sprints/final-product-baseline.md) records completed #102/#103 review/integration and selected cloud acceptance in #9. This contract's sprint2-staging wording describes its original integration; new final work uses protected sprint3-staging. F06-AC01-07/STS and the explicit limits on pre-implementation independent approval are unchanged; final submission remains pending.

1 December 2026 · FR-07; BR-08/09/10; NFR-01–05 · Issue [#9](https://github.com/PhraewaS/event-system/issues/9)

Developer: `guluJa`. Requested independent reviewer: `PhraewaS`. Contract versioned before implementation; implementation review/integration and deployment acceptance remain separate. The existing protected `sprint2-staging` remains the integration branch for the Deliverable 2 candidate, including this explicitly Sprint 3 work. No new unprotected integration branch is introduced.

## Rules and data

- Only the owning Organizer checks in an ACTIVE registration belonging to that event. Authoritative database time must be at or after event start. There is no additional end cutoff because the baseline defines no event end time.
- Eligibility is compared directly in PostgreSQL after the Event lock, preserving timestamp microseconds. The database also assigns the attendance timestamp; API callers cannot supply a clock or actor.
- Repeated/concurrent check-in preserves the first timestamp and actor. No extra attendance row, seat or quota adjustment occurs.
- Anonymous401, Participant403, foreign/missing event or unrelated registration404. Wrong role/CSRF is checked before private lookup. Invalid UUID/extra body/query400. Before start409 `CHECK_IN_NOT_OPEN`; cancelled409 `REGISTRATION_NOT_ACTIVE`.
- Add nullable `checked_in_at` and `checked_in_by` to registrations via migration004. Both NULL or both present; a checked-in registration must be ACTIVE. Actor FK references users. Existing IDs/times/status and old migrations remain unchanged. Normal registration inserts omit these optional columns. No new table, trigger, background process or external provider.
- Check-in takes only the event row lock, then examines/updates the registration on the same connection/transaction. It never takes a Participant lock after an Event lock; existing Participant→Event allocation/cancellation and Event-only capacity ordering remains.
- Private report counts ACTIVE registrations, checked-in ACTIVE registrations, notCheckedIn=activeRegistered−checkedIn; attendancePercent=100×checkedIn/activeRegistered rounded to two decimals, or0 when empty. One aggregate SQL statement yields a consistent snapshot. CANCELLED registrations are excluded. No public report/roster or cross-owner detail is added.
- Deadline<=start and cancel requires DB time<deadline: normal API cannot cancel an already checked-in registration. The database constraint also blocks an invalid CANCELLED/checked-in combination.

## API and UI

`POST /api/events/:id/registrations/:registrationId/check-in`, owning Organizer+CSRF, exact empty object: 200 `{data:{id,checkedInAt,checkedInBy}}`; repeat200 with the same values. Both URL IDs are validated. No caller-supplied actor/time.

`GET /api/organizer/events/:id/attendance`, owning Organizer, no query fields: 200 `{data:{eventId,activeRegistered,checkedIn,notCheckedIn,attendancePercent}}`. Unowned/absent events404 with the same public error shape.

Existing private roster adds `checkedInAt` and server-computed `canCheckIn`. Organizer detail displays the summary and per-attendee Check in/Checked in status, disabled eligibility, busy/error feedback and refresh after mutation. Refresh/reload preserves state; stale responses cannot update a different route/session. Layout must work at desktop1440 and mobile390 widths. This uses the existing UI/API/session framework, not a separate dashboard or authentication system.

## AC / STS / DoD

| AC | Observable result | Planned test |
| --- | --- | --- |
| F06-AC01 | Owner check-in at/after start persists exact actor/time/ID; no seat/quota changes | F06-API01/DB01 |
| F06-AC02 | Repeated/concurrent requests preserve first result and one registration row | F06-API02 |
| F06-AC03 | Before-start and CANCELLED rejected with no mutation | F06-API03 |
| F06-AC04 | Auth/ownership/CSRF/strict-input errors protect data | F06-API04/05 |
| F06-AC05 | Accurate private ACTIVE-only aggregate, empty denominator and rounding | F06-API06/07 |
| F06-AC06 | Additive upgrade preserves history and enforces new constraints | F06-DB01 |
| F06-AC07 | Owner UI check-in/report persists on reload and protects private routes | F06-UI01/02 |

See [STS](../tests/attendance-sts.md). Meaningful RED must be a failed expected domain/API behavior, not an import/setup error; then GREEN, actual DB/API and selected browser checks. Retain inherited S1/S2/quota/ownership regressions. Record exact source/commands/counts and actual review/CI/integration; do not claim cloud acceptance from local tests. Plan: full check-in and report in the same feature PR, then reviewed integrated release/deployment and selected live evidence. No cloud resource/config or real database is changed by preparing this feature.
