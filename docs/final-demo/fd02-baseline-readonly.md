# FD-02 database/record baseline - prepared read-only query

Refs #118. **PREPARED_NOT_EXECUTED. No DB/OID, raw timestamp, checkedInBy or survival result is claimed.** The [accepted UI readback](https://github.com/PhraewaS/event-system/pull/128#pullrequestreview-6319004004) stays accepted within its scope; it does not supply these DB fields.

## Concrete blocker and next action

Cloud SQL Console showed gather-pg Runnable/PostgreSQL17.12 and connection name cpe334-omega-3:asia-southeast1:gather-pg. The existing Cloud SQL Studio navigation was opened, but local browser access became unavailable before a database connection/query result could be inspected. No SQL connection/profile/password/grant was created, no SQL was executed and no runtime/DB configuration was changed. This is a tool-access blocker, not evidence that Cloud SQL is down. Docker container/volume queries also still failed because the local engine pipe was unavailable; resource state remains unknown.

The next operator with the **existing verified** SQL Studio/profile may inspect [fd02-baseline-readonly.sql](fd02-baseline-readonly.sql). The file is source preparation only. It uses a single REPEATABLE READ READ ONLY transaction, bounded query time, synthetic account aliases O1/O2/P1/P2, allowlisted registration/event/attendance fields, a migration-ledger SELECT and ROLLBACK. It contains no connection string, credential or data-changing statement. It does not create a role/profile, grant permission, seed fixtures or perform the persistence operation.

## Before executing or publishing output

1. Verify the existing profile targets project cpe334-omega-3, region asia-southeast1, Cloud SQL gather-pg and the database used by the serving revision. An existing role must already have SELECT access. If unavailable, stop and record the gap; do not grant access or retrieve unrelated Secret payloads under this packet.
2. Review the three query groups against the current schema. Execute the whole file in one session. If the UI cannot preserve a single transaction/session, stop; do not split the script into independently executed selections. On error, ROLLBACK/close only the query session; do not reset/migrate/fix privileges.
3. Keep external instance/profile binding alongside the DB name+OID fingerprint. The fingerprint alone is not global same-DB proof; a name/OID can collide across instances. It is a comparator tied to the verified connection. No raw DB name or address is emitted by this query.
4. Inspect `output_truncated`, role aliases, actor scope and counts. The query outputs at most100 matching synthetic registrations. A checked-in actor outside the four synthetic accounts is withheld and flagged; such a row is not sufficient actor proof. Zero rows/zero eligible checked-in or CANCELLED rows is a fixture blocker, not PASS or authorization to create data. Aggregates describe all registrations of each selected event; only synthetic participant rows are listed.
5. For the eventual authorized operation choose existing eligible records and preserve original IDs, UTC timestamps, state, capacity and first actor/time. Keep credentials, names/emails, cookies/session data and raw query traces out of public evidence. Bind the sanitized result to actual observation time, operator and verified target. Do not fill before/after fields from this prepared file.

The current instruction forbids restart/deploy/merge. No persistence operation may follow automatically even if this baseline is collected. A preflight must be fresh at the later authorized window; operator/tester/time/exact supported operation/config diff and approval remain unresolved in [the integrated protocol](https://github.com/PhraewaS/event-system/issues/118#issuecomment-7651489182).

Source alignment: migrations001_initial.sql,003_registration_lifecycle.sql,004_attendance.sql and server/src/migrate.ts (ledger name/checksum/applied_at). Only source inspection was used; no database parser/execution result is claimed. Schema changes or missing privileges must be resolved explicitly before use.

Keep PR128 Draft and #118/#127 OPEN. No restart, merge, deploy, SQL writes, seed/migration/fence/activation, credential or permission changes.
