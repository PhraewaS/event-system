// Explicit local-only reproduction probe. Run from repository root after build.
// capture writes one synthetic event/registration via HTTP; verify uses reads.
// The private session receipt is ignored and must never be committed/shared.
import {createRequire} from 'node:module';
import {createHash,randomUUID} from 'node:crypto';
import {readFile,writeFile,mkdir} from 'node:fs/promises';
import path from 'node:path';
import assert from 'node:assert/strict';
const root=process.cwd(),require=createRequire(path.join(root,'package.json'));
require('dotenv').config({quiet:true});
const {Pool}=require('pg');
const mode=process.argv[2],base=new URL(process.env.REPRO_BASE_URL??'http://127.0.0.1:3173');
assert(['capture','verify'].includes(mode),'Use capture or verify');
assert(process.env.REPRODUCTION_LOCAL_ACK==='synthetic-isolated-db','Explicit local acknowledgement required');
assert(['127.0.0.1','localhost'].includes(base.hostname)&&base.protocol==='http:'&&!base.username&&!base.password,'Loopback HTTP only');
const db=new URL(process.env.DATABASE_URL??'');
assert(['127.0.0.1','localhost'].includes(db.hostname)&&/repro.*_dev$/.test(db.pathname),'Dedicated local repro*_dev database required');
assert(process.env.NODE_ENV!=='production','Never run against production');
const folder=path.join(root,'.local','reproduction-receipts');
await mkdir(folder,{recursive:true});
const privatePath=path.join(folder,`private-${base.port}.json`);
const pool=new Pool({connectionString:db.href});
const hash=value=>createHash('sha256').update(JSON.stringify(value)).digest('hex');
async function snapshot(){
 const state={};
 for(const table of ['users','events','registrations','schema_migrations']){
  const order=table==='schema_migrations'?'name':'id';
  state[table]=(await pool.query(`SELECT * FROM ${table} ORDER BY ${order}`)).rows;
 }
 return {digest:hash(state),counts:Object.fromEntries(Object.entries(state).map(([k,v])=>[k,v.length])),migrations:state.schema_migrations.map(x=>x.name)};
}
async function call(actor,route,method='GET',body,status=200){
 const headers={};
 if(actor?.cookie)headers.Cookie=actor.cookie;
 if(body!==undefined){headers['Content-Type']='application/json';if(actor?.token)headers['X-CSRF-Token']=actor.token;}
 const response=await fetch(new URL(route,base),{method,headers,body:body===undefined?undefined:JSON.stringify(body),redirect:'error',signal:AbortSignal.timeout(15000)});
 const cookie=response.headers.getSetCookie?.()[0];
 if(actor&&cookie)actor.cookie=cookie.split(';')[0];
 assert.equal(response.status,status,`${method} ${route}: unexpected HTTP status`);
 return response.json();
}
async function login(email){
 const actor={cookie:'',token:''};
 actor.token=(await call(actor,'/api/auth/csrf')).data.csrfToken;
 const reply=await call(actor,'/api/auth/login','POST',{email,password:process.env.DEMO_PASSWORD});
 actor.token=reply.data.csrfToken;actor.id=reply.data.user.id;actor.role=reply.data.user.role;
 return actor;
}
try{
 assert.equal((await call(null,'/api/health')).data.status,'ok');
 const ready=await call(null,'/api/ready');assert.equal(ready.status,'ready');assert.equal(ready.db,'connected');
 const html=await (await fetch(base,{redirect:'error',signal:AbortSignal.timeout(15000)})).text();assert(html.includes('id="root"'),'Built UI missing');
 if(mode==='capture'){
  const before=await snapshot();assert.equal(before.counts.schema_migrations,4,'Expected migrations001–004');
  const owner=await login('organizer@example.test'),participant=await login('participant@example.test'),foreign=await login('organizer2@example.test');
  const now=Date.now(),payload={title:'Reproduction '+randomUUID().slice(0,8),description:'Synthetic isolated installation and persisted journey verification.',location:'Local reproduction room',capacity:2,startsAt:new Date(now+30*86400000).toISOString(),registrationDeadline:new Date(now+29*86400000).toISOString()};
  const event=(await call(owner,'/api/events','POST',payload,201)).data;
  const reg=(await call(participant,`/api/events/${event.id}/registrations`,'POST',{},201)).data;
  assert.equal((await call(participant,`/api/registrations/${reg.id}`)).data.id,reg.id);
  const roster=(await call(owner,`/api/events/${event.id}/registrations`)).data;
  assert(roster.some(row=>row.id===reg.id));
  const deniedBefore=await snapshot();
  await call(null,`/api/registrations/${reg.id}`,'GET',undefined,401);
  await call(participant,`/api/events/${event.id}/registrations`,'GET',undefined,403);
  await call(foreign,`/api/events/${event.id}/registrations`,'GET',undefined,404);
  assert.equal((await snapshot()).digest,deniedBefore.digest,'Denied reads changed domain data');
  const after=await snapshot();
  await writeFile(privatePath,JSON.stringify({base:base.href,eventId:event.id,registrationId:reg.id,participant,owner,expected:after},null,2));
  const result={result:'PASS',mode,localOnly:true,checks:['health','readiness','built UI','three synthetic role logins','publish201','register201','saved personal detail','owner roster','401/403/404 access no domain writes'],counts:after.counts,migrations:after.migrations,domainDigest:after.digest,limits:'One synthetic HTTP journey, not browser accessibility/UAT/final cloud acceptance. Private cookies remain in ignored .local only.'};
  await writeFile(path.join(folder,`capture-${base.port}.json`),JSON.stringify(result,null,2)+'\n');
  console.log(JSON.stringify(result,null,2));
 }else{
  const saved=JSON.parse(await readFile(privatePath,'utf8'));assert.equal(saved.base,base.href);
  const current=await snapshot();assert.equal(current.digest,saved.expected.digest,'Migrate/seed/restart altered domain rows/ledger/password hashes');
  assert.equal((await call(saved.participant,'/api/auth/me')).data.id,saved.participant.id,'Existing signed session did not survive restart');
  const reg=(await call(saved.participant,`/api/registrations/${saved.registrationId}`)).data;
  assert.equal(reg.id,saved.registrationId);assert.equal(reg.event.id,saved.eventId);
  assert((await call(saved.owner,`/api/events/${saved.eventId}/registrations`)).data.some(row=>row.id===saved.registrationId));
  const result={result:'PASS',mode,localOnly:true,domainRowsLedgerPasswordHashesUnchanged:true,existingSessionAndRolesPreserved:true,savedRegistrationAndRosterPersisted:true,counts:current.counts,domainDigest:current.digest,limits:'Operator must actually restart the process/container between capture and verify; probe does not assert a restart merely from successful reads.'};
  await writeFile(path.join(folder,`verify-${base.port}.json`),JSON.stringify(result,null,2)+'\n');
  console.log(JSON.stringify(result,null,2));
 }
}finally{await pool.end();}
