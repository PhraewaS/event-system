import 'dotenv/config';
import {beforeAll,beforeEach,afterAll,test,expect} from 'vitest';
import {Pool} from 'pg';
import request from 'supertest';
import {randomUUID} from 'node:crypto';
import {createApp} from '../server/src/app.js';
import {migrate} from '../server/src/migrate.js';
import {seed,demoIds} from '../server/src/seed.js';
import {checkInOpenPredicate} from '../server/src/attendance.js';
const url=process.env.TEST_DATABASE_URL;
if(!url||!['127.0.0.1','localhost'].includes(new URL(url).hostname)||!new URL(url).pathname.endsWith('_test'))throw Error('Isolated local *_test DB required');
const pool=new Pool({connectionString:url,max:12});
const other=new Pool({connectionString:url,max:12});
const secret='attendance-synthetic-session-secret-at-least-32';
const password='Attendance-synthetic-password!';
const app=createApp(pool,secret,false,true),rival=createApp(other,secret,false,true);
async function actor(email='organizer@example.test',target=app){const agent=request.agent(target);const c=await agent.get('/api/auth/csrf');const r=await agent.post('/api/auth/login').set('X-CSRF-Token',c.body.data.csrfToken).send({email,password}).expect(200);return {agent,token:r.body.data.csrfToken};}
async function fixture(started=true,status='ACTIVE'){
 const id=randomUUID(),reg=randomUUID();const start=new Date(Date.now()+(started?-60000:60000));
 await pool.query(`INSERT INTO events(id,organizer_id,title,description,location,capacity,starts_at,registration_deadline) VALUES($1,$2,'Attendance fixture','Synthetic attendance fixture.','Test room',10,$3,$4)`,[id,demoIds.organizer,start,new Date(+start-60000)]);
 await pool.query('INSERT INTO registrations(id,event_id,participant_id,status,cancelled_at) VALUES($1,$2,$3,$4,$5)',[reg,id,demoIds.participant,status,status==='CANCELLED'?new Date():null]);return {id,reg};
}
const check=(a:Awaited<ReturnType<typeof actor>>,f:{id:string;reg:string},body:unknown={})=>a.agent.post(`/api/events/${f.id}/registrations/${f.reg}/check-in`).set('X-CSRF-Token',a.token).send(body);
beforeAll(async()=>{await migrate(pool);});
beforeEach(async()=>{await pool.query('TRUNCATE registrations,events,users,session,login_rate_limits CASCADE');await seed(pool,password);});
afterAll(async()=>{await Promise.all([pool.end(),other.end()]);});
test('F06-API01/02: owner check-in persists and concurrent repeats preserve first attendance',async()=>{
 const f=await fixture();const a=await actor(),b=await actor('organizer@example.test',rival);const before=(await pool.query('SELECT * FROM registrations WHERE id=$1',[f.reg])).rows[0];
 const results=await Promise.all([check(a,f),check(b,f)]);for(const r of results)expect(r.status).toBe(200);
 expect(results[0].body.data).toEqual(results[1].body.data);expect(results[0].body.data).toMatchObject({id:f.reg,checkedInBy:demoIds.organizer});
 expect((await check(a,f).expect(200)).body.data).toEqual(results[0].body.data);
 const row=(await other.query('SELECT * FROM registrations WHERE id=$1',[f.reg])).rows[0];expect(row.checked_in_at.toISOString()).toBe(results[0].body.data.checkedInAt);expect(row.checked_in_by).toBe(demoIds.organizer);
 for(const key of ['id','created_at','status','registered_at','cancelled_at'])expect(row[key]).toEqual(before[key]);
 expect((await pool.query('SELECT count(*)::int AS n FROM registrations')).rows[0].n).toBe(1);
});
test('F06-API06: private report counts ACTIVE and rounds percentages from persisted attendance',async()=>{
 const f=await fixture();const a=await actor();await check(a,f).expect(200);
 for(let i=0;i<3;i++){const p=randomUUID();await pool.query("INSERT INTO users(id,email,name,role,password_hash) VALUES($1,$2,'Fixture','PARTICIPANT','synthetic')",[p,p+'@example.test']);await pool.query('INSERT INTO registrations(id,event_id,participant_id,status,cancelled_at) VALUES($1,$2,$3,$4,$5)',[randomUUID(),f.id,p,i===2?'CANCELLED':'ACTIVE',i===2?new Date():null]);}
 const r=await a.agent.get(`/api/organizer/events/${f.id}/attendance`).expect(200);expect(r.body.data).toEqual({eventId:f.id,activeRegistered:3,checkedIn:1,notCheckedIn:2,attendancePercent:33.33});
 const next=(await pool.query("SELECT id FROM registrations WHERE event_id=$1 AND status='ACTIVE' AND checked_in_at IS NULL ORDER BY id LIMIT 1",[f.id])).rows[0];
 await check(a,{id:f.id,reg:next.id}).expect(200);expect((await a.agent.get(`/api/organizer/events/${f.id}/attendance`).expect(200)).body.data).toMatchObject({activeRegistered:3,checkedIn:2,notCheckedIn:1,attendancePercent:66.67});
});
test('F06-API03: before-start and cancelled registrations reject without changing attendance',async()=>{
 const a=await actor();const early=await fixture(false),cancelled=await fixture(true,'CANCELLED');
 const before=(await pool.query('SELECT * FROM registrations ORDER BY id')).rows;
 expect((await check(a,early).expect(409)).body.error.code).toBe('CHECK_IN_NOT_OPEN');
 expect((await check(a,cancelled).expect(409)).body.error.code).toBe('REGISTRATION_NOT_ACTIVE');
 expect((await pool.query('SELECT checked_in_at,checked_in_by FROM registrations')).rows.every(r=>r.checked_in_at===null&&r.checked_in_by===null)).toBe(true);
 expect((await pool.query('SELECT * FROM registrations ORDER BY id')).rows).toEqual(before);
});
test.each([
 ['one microsecond before','2026-12-01T12:00:00.000099Z',false],
 ['exactly at start','2026-12-01T12:00:00.000100Z',true],
 ['one microsecond after','2026-12-01T12:00:00.000101Z',true],
])('F06-DB02 / review102: PostgreSQL start predicate %s',async(_name,observedAt,expected)=>{
 const result=await pool.query(`SELECT ${checkInOpenPredicate} AS open FROM
   (SELECT $1::timestamptz AS observed_at,$2::timestamptz AS starts_at) AS boundary`,[observedAt,'2026-12-01T12:00:00.000100Z']);
 expect(result.rows[0].open).toBe(expected);
});
test('F06-API04/07: backend enforces authentication, role, ownership and registration scope',async()=>{
 const f=await fixture(),g=await fixture(),a=await actor(),foreign=await actor('organizer2@example.test'),p=await actor('participant@example.test');
 await request(app).post(`/api/events/${f.id}/registrations/${f.reg}/check-in`).send({}).expect(401);
 await request(app).get(`/api/organizer/events/${f.id}/attendance`).expect(401);
 await check(p,f).expect(403);await p.agent.get(`/api/organizer/events/${f.id}/attendance`).expect(403);
 const denied=await check(foreign,f).expect(404),missing=await check(a,{id:randomUUID(),reg:f.reg}).expect(404);expect(denied.body).toEqual(missing.body);
 await foreign.agent.get(`/api/organizer/events/${f.id}/attendance`).expect(404);
 await check(a,{id:f.id,reg:g.reg}).expect(404);await check(a,{id:randomUUID(),reg:f.reg}).expect(404);
 await a.agent.post(`/api/events/${f.id}/registrations/${f.reg}/check-in`).send({}).expect(403);
 expect((await pool.query('SELECT checked_in_at FROM registrations WHERE id=$1',[f.reg])).rows[0].checked_in_at).toBeNull();
});
test('F06-API05: strict inputs reject malformed IDs, extra fields, invalid JSON and report queries',async()=>{
 const f=await fixture(),a=await actor();await check(a,{...f,id:'bad'}).expect(400);await check(a,f,{checkedInBy:demoIds.organizer2}).expect(400);
 await a.agent.post(`/api/events/${f.id}/registrations/${f.reg}/check-in`).set('X-CSRF-Token',a.token).set('Content-Type','application/json').send('{').expect(400);
 await a.agent.get(`/api/organizer/events/${f.id}/attendance?owner=${demoIds.organizer2}`).expect(400);
 await a.agent.post(`/api/events/${f.id}/registrations/${f.reg}/check-in?override=true`).set('X-CSRF-Token',a.token).send({}).expect(400);
 await a.agent.get('/api/organizer/events/bad/attendance').expect(400);
 expect((await pool.query('SELECT checked_in_at FROM registrations WHERE id=$1',[f.reg])).rows[0].checked_in_at).toBeNull();
});
test('F06-API07: empty owner report is zero and roster exposes server eligibility',async()=>{
 const f=await fixture(false),a=await actor();let r=await a.agent.get(`/api/events/${f.id}/registrations`).expect(200);expect(r.body.data[0]).toMatchObject({checkedInAt:null,canCheckIn:false});
 await pool.query('DELETE FROM registrations WHERE event_id=$1',[f.id]);r=await a.agent.get(`/api/organizer/events/${f.id}/attendance`).expect(200);
 expect(r.body.data).toEqual({eventId:f.id,activeRegistered:0,checkedIn:0,notCheckedIn:0,attendancePercent:0});
});
test('F06-DB01: migration replay preserves registration and attendance constraints reject partial or cancelled marks',async()=>{
 const f=await fixture();const before=(await pool.query('SELECT * FROM registrations WHERE id=$1',[f.reg])).rows[0];
 await migrate(pool);await migrate(pool);expect((await pool.query('SELECT * FROM registrations WHERE id=$1',[f.reg])).rows[0]).toEqual(before);
 await expect(pool.query('UPDATE registrations SET checked_in_at=clock_timestamp() WHERE id=$1',[f.reg])).rejects.toMatchObject({code:'23514'});
 await check(await actor(),f).expect(200);
 await expect(pool.query("UPDATE registrations SET status='CANCELLED',cancelled_at=clock_timestamp() WHERE id=$1",[f.reg])).rejects.toMatchObject({code:'23514'});
});
