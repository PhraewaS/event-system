import 'dotenv/config';
import {test,expect} from 'vitest';
import {Pool} from 'pg';
import {randomUUID,createHash} from 'node:crypto';
import {readFile} from 'node:fs/promises';
import {migrate} from '../server/src/migrate.js';
import {seed,demoIds} from '../server/src/seed.js';

const url=process.env.TEST_DATABASE_URL;
if(!url||!['127.0.0.1','localhost'].includes(new URL(url).hostname)||!new URL(url).pathname.endsWith('_test'))throw Error('Isolated local *_test DB required');

test('F06-DB01 / review102: populated 003 upgrades to 004 preserving history, NULL attendance and actor FK',async()=>{
 const name=`f06_upgrade_${randomUUID().replaceAll('-','')}_test`;
 const adminUrl=new URL(url);adminUrl.pathname='/postgres';
 const admin=new Pool({connectionString:adminUrl.href});
 const target=new URL(url);target.pathname='/'+name;
 const db=new Pool({connectionString:target.href});let created=false;
 try{
  await admin.query(`CREATE DATABASE "${name}"`);created=true;
  await db.query('CREATE TABLE schema_migrations(name text PRIMARY KEY,checksum text NOT NULL,applied_at timestamptz NOT NULL DEFAULT now())');
  // Actual immutable files/checksums, not a reconstructed schema or rollback of004.
  for(const file of ['001_initial.sql','002_login_rate_limits.sql','003_registration_lifecycle.sql']){
   const sql=await readFile(new URL('../server/migrations/'+file,import.meta.url),'utf8');
   await db.query(sql);await db.query('INSERT INTO schema_migrations(name,checksum) VALUES($1,$2)',[file,createHash('sha256').update(sql).digest('hex')]);
  }
  await seed(db,'Upgrade-synthetic-password-only!');
  const event='20000000-0000-4000-8000-000000000001',active=randomUUID(),cancelled=randomUUID();
  await db.query(`INSERT INTO registrations(id,event_id,participant_id,status,created_at,registered_at,cancelled_at) VALUES
    ($1,$3,$4,'ACTIVE','2026-11-01T10:00:00.123456Z','2026-11-01T10:00:00.234567Z',NULL),
    ($2,$3,$5,'CANCELLED','2026-11-01T11:00:00.345678Z','2026-11-01T11:01:00.456789Z','2026-11-01T11:02:00.567890Z')`,[active,cancelled,event,demoIds.participant,demoIds.participant2]);
  expect((await db.query("SELECT column_name FROM information_schema.columns WHERE table_schema='public' AND table_name='registrations' AND column_name LIKE 'checked_in_%'")).rows).toEqual([]);
  const snapshot=async(table:string)=> (await db.query(`SELECT to_jsonb(t) AS row FROM ${table} t ORDER BY id`)).rows;
  const registrations=await snapshot('registrations'),users=await snapshot('users'),events=await snapshot('events');
  const ledger=(await db.query('SELECT * FROM schema_migrations ORDER BY name')).rows;expect(ledger).toHaveLength(3);
  await migrate(db);
  expect((await db.query(`SELECT to_jsonb(r)-'checked_in_at'-'checked_in_by' AS row FROM registrations r ORDER BY id`)).rows).toEqual(registrations);
  expect(await snapshot('users')).toEqual(users);expect(await snapshot('events')).toEqual(events);
  const upgraded=(await db.query('SELECT * FROM schema_migrations ORDER BY name')).rows;
  expect(upgraded).toHaveLength(4);expect(upgraded.slice(0,3)).toEqual(ledger);expect(upgraded[3].name).toBe('004_attendance.sql');
  expect((await db.query('SELECT checked_in_at,checked_in_by FROM registrations ORDER BY id')).rows).toEqual([{checked_in_at:null,checked_in_by:null},{checked_in_at:null,checked_in_by:null}]);
  await expect(db.query('UPDATE registrations SET checked_in_at=clock_timestamp(),checked_in_by=$2 WHERE id=$1',[active,randomUUID()])).rejects.toMatchObject({code:'23503'});
  expect((await db.query('SELECT checked_in_at,checked_in_by FROM registrations WHERE id=$1',[active])).rows[0]).toEqual({checked_in_at:null,checked_in_by:null});
  const beforeReplay=await snapshot('registrations');await migrate(db);
  expect(await snapshot('registrations')).toEqual(beforeReplay);expect((await db.query('SELECT * FROM schema_migrations ORDER BY name')).rows).toEqual(upgraded);
 }finally{
  await db.end();if(created)await admin.query(`DROP DATABASE "${name}"`);await admin.end();
 }
});
