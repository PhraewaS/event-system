import 'dotenv/config';
import {beforeAll,beforeEach,afterAll,test,expect} from 'vitest';
import {Pool} from 'pg';
import request from 'supertest';
import {randomUUID} from 'node:crypto';
import {createApp} from '../server/src/app.js';
import {migrate} from '../server/src/migrate.js';
import {seed,demoIds} from '../server/src/seed.js';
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
});
