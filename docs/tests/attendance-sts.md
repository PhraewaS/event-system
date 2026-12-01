# F-06 Software Test Specification

1 December 2026 · [contract](../features/F-06-attendance.md) · planned before code; results recorded separately

Synthetic local disposable PostgreSQL *_test only. Seed four role accounts. Create future event+registration, then move fixture times directly in the isolated test DB to test the started event. No clock override in production API.

| ID / AC | Level; input | Expected |
| --- | --- | --- |
| F06-API01 / 01 | Actual API/DB; owner, ACTIVE attendee, started event, empty body | 200; authoritative time/owner persisted, ID and allocation unchanged; fresh connection returns same check-in |
| F06-API02 / 02 | Actual API/DB; repeated and concurrent owner requests through two app pools | All200 same first timestamp/actor; one row and one check-in |
| F06-API03 / 03 | Actual API/DB; before start / CANCELLED attendee | 409 matching code; exact prior registration state preserved |
| F06-API04 / 04 | Actual API/DB; anonymous, Participant, foreign owner, absent/unrelated record, missing CSRF | 401/403/404 as specified, no private data or writes; foreign/missing response equivalence |
| F06-API05 / 04 | Actual API/DB; bad UUID, nonempty body/actor/time, malformed JSON and report query | 400; unchanged rows |
| F06-API06 / 05 | Actual API/DB; 3 ACTIVE, 1 checked, CANCELLED row | 3/1/2/33.33; after additional check-in66.67; counts from one statement |
| F06-API07 / 05 | Actual API/DB; empty owned event; report auth/foreign restrictions | 0/0/0/0, no NaN;401/403/404 protect report |
| F06-DB01 / 01/06 | Actual migration/DB; populated pre004 data, migrate twice, invalid attendance state | Old data preserved with NULL attendance; new FK/pair/state constraints reject invalid writes |
| F06-DB02 / 03 | Actual PostgreSQL; shared production eligibility predicate, 1 microsecond before / exactly at / 1 microsecond after start | false / true / true without JS Date conversion or timestamp truncation |
| F06-UI01 / 07 | Real browser desktop/mobile; owner, started eligible attendee | Summary→Check in→Checked in, reload persists; responsive controls; API and DB evidence |
| F06-UI02 / 04/07 | Real browser; future event disabled check-in, denied Participant private route | No ineligible action, backend remains authority; no private roster exposed |

Record actual tested SHA, RED/GREEN/build/test/CI counts and selected screenshots in the implementation record. Local seeded credentials are synthetic; no production payload/token is evidence. Pending acceptance stays explicit until reviewed integration/deployment.

Review #102 clarification: DB01 builds a separate disposable database from the actual001–003 files and checksums, seeds ACTIVE/CANCELLED historical registrations before004, then runs the real migrator. It compares original registration fields (including microseconds), users/events and the original ledger; attendance starts NULL, a nonexistent actor is rejected with23503 and a no-op replay preserves the result. DB02 evaluates the same fixed SQL predicate used after the production Event lock; API03 separately proves the actual before-start rejection leaves rows unchanged.
