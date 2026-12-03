-- PREPARATION ONLY: do not run without the appropriate read-only/recovery approval.
-- Entire file is for AFTER migration004 in the actual recovered/approved target.
-- Baseline section E may be run independently before004; other sections require004.
-- No INSERT/UPDATE/DELETE, DDL, seed, restore or session termination.
BEGIN TRANSACTION ISOLATION LEVEL REPEATABLE READ READ ONLY;
SET LOCAL statement_timeout = '15s';

-- A. All four migration names/checksums must match, with no unexpected rows.
WITH expected(name,checksum) AS (VALUES
    ('001_initial.sql','ddbbecae46feaeef8d97da2ad32991f7c7e22980f72ab7f1fd2ff1abd6d1efa3'),
    ('002_login_rate_limits.sql','a8f918bd0f95d7c5215954554ef97e4fd135b55081691f46a0d0e4d3c574e314'),
    ('003_registration_lifecycle.sql','f5c8b20b9495cb4f0fb49713d8554e6809a921177c34b3fd51f88cd3169bce6d'),
    ('004_attendance.sql','dc1f46915a7985d4da7645687172292825737db3514e781c9d58ea41bb3c7d26')
)
SELECT COALESCE(e.name,m.name) AS migration,
       e.checksum AS expected_checksum,m.checksum AS actual_checksum,
       COALESCE(e.checksum=m.checksum,false) AS matches
FROM expected e FULL JOIN public.schema_migrations m USING(name)
ORDER BY migration;

-- B. Two nullable attendance columns: timestamptz and uuid.
SELECT attname,format_type(atttypid,atttypmod) AS type,attnotnull
FROM pg_attribute
WHERE attrelid='public.registrations'::regclass AND NOT attisdropped
  AND attname IN ('checked_in_at','checked_in_by') ORDER BY attname;

-- C. Expect the validated attendance-state CHECK and checked_in_by FK to users.
SELECT conname,contype,convalidated,pg_get_constraintdef(oid) AS definition
FROM pg_constraint WHERE conrelid='public.registrations'::regclass
  AND (conname='registrations_attendance_state'
       OR (contype='f' AND pg_get_constraintdef(oid) LIKE '%checked_in_by%'))
ORDER BY conname;

-- D. Must be zero. Existing valid check-ins need not be NULL after reconciliation.
SELECT count(*) AS invalid_attendance_rows FROM public.registrations
WHERE (checked_in_at IS NULL) <> (checked_in_by IS NULL)
   OR (checked_in_at IS NOT NULL AND status <> 'ACTIVE');

-- E. Compare BEFORE/AFTER004 in the SAME restored database at a controlled boundary.
-- These are change-detection hashes, not a data export or complete recovery copy.
SELECT 'users' AS relation,count(*) AS row_count,
 md5(COALESCE(string_agg((to_jsonb(t)-'checked_in_at'-'checked_in_by')::text,',' ORDER BY id),'')) AS old_columns_md5
FROM public.users t
UNION ALL
SELECT 'events',count(*),md5(COALESCE(string_agg((to_jsonb(t)-'checked_in_at'-'checked_in_by')::text,',' ORDER BY id),'')) FROM public.events t
UNION ALL
SELECT 'registrations',count(*),md5(COALESCE(string_agg((to_jsonb(t)-'checked_in_at'-'checked_in_by')::text,',' ORDER BY id),'')) FROM public.registrations t;

-- F. Compare only AFTER separately approved post-backup reconciliation.
-- A missing post-backup ID before reconciliation is not permission to insert/seed.
SELECT id,event_id,participant_id,status,registered_at,cancelled_at,checked_in_at,checked_in_by
FROM public.registrations
WHERE id IN ('44a284b6-32ea-4e7c-8e69-af2bc5f4c4e2',
             'dbf9bcd9-b20e-451d-bd05-6e3101a58656',
             '12007d79-e2b6-43aa-9ab4-7bd1fb738434') ORDER BY id;
ROLLBACK;
