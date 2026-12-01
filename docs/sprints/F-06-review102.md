# F-06 — PR #102 review revision

1 December 2026 · Reviewer: `PhraewaS` · Developer: `guluJa`

Both requested changes are accepted: they strengthen the existing start-time and migration acceptance criteria without expanding feature scope.

| Review finding | Implemented correction | Verification |
| --- | --- | --- |
| JavaScript Date truncates PostgreSQL microseconds and can admit attendance before the actual start | Compare `observed_at >= starts_at` directly in PostgreSQL after acquiring the Event lock; assign the saved timestamp using `clock_timestamp()` in the UPDATE. No API-supplied clock/actor | F06-DB02: one microsecond before=false, exactly at=true, one microsecond after=true, using the actual production SQL predicate; API03 still checks rejected real requests and unchanged rows |
| Existing DB01 primarily proved a no-op migration replay | New disposable database built from immutable001–003 SQL/checksums, populated before004; actual migrator applies004 | F06-DB01 in `attendance-upgrade.test.ts`: ACTIVE/CANCELLED fields including timestamp microseconds, users/events and original ledger preserved; new attendance fields NULL; unknown actor rejected with23503; replay unchanged |

RED at `a8dcf46`: the one-microsecond-before regression returned true instead of false under the original Date comparison. The final boundary tests execute the same cases in PostgreSQL using the fixed production predicate, rather than converting those timestamps to Date.

Local verification: production API/UI build passed; focused attendance/upgrade **11/11**; complete unit/API/PostgreSQL/client regression **370/370** across26 files. [RED](evidence/F-06/review102-red.txt), [focused GREEN](evidence/F-06/review102-green.txt), [regression](evidence/F-06/review102-regression.txt). The focused RED run intentionally selected one test; other cases were filtered out, not reported as passing.

The public response schema, Event-only lock ordering, idempotence, owner/privacy rules and historical migrations remain unchanged. Changes are limited to source, tests and their engineering record. Latest source-bound CI and independent re-review are recorded in PR #102. No deployment, production database/password/session/configuration change or lifecycle activation is performed.
