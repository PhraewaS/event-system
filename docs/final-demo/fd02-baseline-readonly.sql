-- PREPARED ONLY / NOT EXECUTED. Use the existing verified Cloud SQL profile.
-- Do not run migrations, grants, seed, reset, restart or deployment with this file.
-- Execute as one session; read-only snapshot; ends with rollback.
BEGIN ISOLATION LEVEL REPEATABLE READ READ ONLY;
SET LOCAL statement_timeout = '10s';
SET LOCAL lock_timeout = '2s';
SET LOCAL TIME ZONE 'UTC';

-- This local DB fingerprint must be bound to the independently verified
-- Cloud SQL instance/profile. It is not standalone proof of global DB identity.
SELECT transaction_timestamp() AS observed_at,
       current_setting('transaction_read_only') AS transaction_read_only,
       md5(current_database() || ':' || d.oid::text) AS database_name_oid_fingerprint,
       current_setting('server_version') AS server_version
FROM pg_database d WHERE d.datname = current_database();

-- Ledger reads only; absent table/permissions are a blocker, not permission
-- to invoke migration code or grant access.
SELECT name, checksum, applied_at
FROM schema_migrations
ORDER BY name;

-- Synthetic-account rows only. No emails, names, password hashes, session data
-- or connection/Secret payloads are returned. Do not infer missing data as PASS.
WITH account_alias(email, alias, expected_role) AS (
  VALUES ('organizer@example.test','O1','ORGANIZER'),
         ('organizer2@example.test','O2','ORGANIZER'),
         ('participant@example.test','P1','PARTICIPANT'),
         ('participant2@example.test','P2','PARTICIPANT')
), scoped AS (
  SELECT r.id AS registration_id, e.id AS event_id,
         pa.alias AS participant_alias, oa.alias AS owner_alias,
         r.created_at, r.registered_at, r.status, r.cancelled_at,
         r.checked_in_at,
         CASE WHEN ca.expected_role='ORGANIZER' AND actor.role='ORGANIZER'
              THEN ca.alias END AS checked_in_by_alias,
         CASE WHEN ca.expected_role='ORGANIZER' AND actor.role='ORGANIZER'
              THEN r.checked_in_by END AS checked_in_by_synthetic_id,
         (r.checked_in_by IS NULL OR
           COALESCE(ca.expected_role='ORGANIZER' AND actor.role='ORGANIZER', FALSE))
           AS actor_within_synthetic_scope,
         e.capacity, e.starts_at, e.registration_deadline,
         e.created_at AS event_created_at,
         totals.active_registered, totals.checked_in,
         totals.active_registered - totals.checked_in AS not_checked_in,
         e.capacity - totals.active_registered AS remaining_places,
         CASE WHEN totals.active_registered=0 THEN 0::numeric
              ELSE round(100.0 * totals.checked_in / totals.active_registered, 2)
              END AS attendance_percent
  FROM registrations r
  JOIN users participant ON participant.id=r.participant_id
  JOIN account_alias pa ON pa.email=participant.email
       AND pa.expected_role='PARTICIPANT' AND participant.role=pa.expected_role
  JOIN events e ON e.id=r.event_id
  JOIN users owner_account ON owner_account.id=e.organizer_id
  JOIN account_alias oa ON oa.email=owner_account.email
       AND oa.expected_role='ORGANIZER' AND owner_account.role=oa.expected_role
  LEFT JOIN users actor ON actor.id=r.checked_in_by
  LEFT JOIN account_alias ca ON ca.email=actor.email
  CROSS JOIN LATERAL (
    SELECT count(*) FILTER (WHERE rr.status='ACTIVE') AS active_registered,
           count(*) FILTER (WHERE rr.status='ACTIVE' AND rr.checked_in_at IS NOT NULL)
             AS checked_in
    FROM registrations rr WHERE rr.event_id=e.id
  ) totals
), limited AS (
  SELECT * FROM scoped ORDER BY event_id, registration_id LIMIT 100
)
SELECT (SELECT count(*) FROM scoped) AS total_matching_synthetic_rows,
       (SELECT count(*) FROM scoped)>100 AS output_truncated,
       count(*) FILTER (WHERE status='ACTIVE' AND checked_in_at IS NOT NULL)
         AS returned_active_with_attendance,
       count(*) FILTER (WHERE status='CANCELLED') AS returned_cancelled,
       COALESCE(jsonb_agg(to_jsonb(limited) ORDER BY event_id, registration_id),
                '[]'::jsonb) AS synthetic_registration_baseline
FROM limited;

ROLLBACK;
