import {expect,test} from 'vitest';
// @ts-expect-error operator-only native JS
import {readCloudForRelease} from '../deploy/read-cloud-for-release.mjs';
import {cloudFixture} from './fixtures/cloud-config-readback.js';

function fixture(){
 const f=cloudFixture();const id=f.expected.job.split('/').at(-1)!+'-latest';
 const latest:any={name:f.expected.job+'/executions/'+id,uid:'latest-uid',job:f.expected.job.split('/').at(-1),
  completionTime:'2026-11-28T15:36:33.226229Z'};
 const older:any={name:f.expected.job+'/executions/older',uid:'older-uid',job:f.expected.job,
  completionTime:'2026-11-27T15:36:33Z'};
 const job:any=f.data.job;job.executionCount=2;job.latestCreatedExecution={name:id,
  completionTime:latest.completionTime,completionStatus:'EXECUTION_SUCCEEDED'};
 f.client.listExecutions=(async(token='')=>token?{executions:[older]}:{executions:[latest],nextPageToken:'older'}) as any;
 return {...f,latest,older};
}

function atScan(f:ReturnType<typeof fixture>,scan:number,mutate:(entry:any,older:boolean)=>void){
 let scans=0;
 f.client.listExecutions=(async(token='')=>{
  if(!token)scans++;
  const row=structuredClone(token?f.older:f.latest);
  if(scans===scan)mutate(row,!!token);
  return token?{executions:[row]}:{executions:[row],nextPageToken:'older'};
 }) as any;
}

async function rejects(f:ReturnType<typeof fixture>){
 const r=await readCloudForRelease(f);
 expect(r.cloudFieldsMatch).toBe(false);expect(r.configReviewHash).toBeUndefined();expect(r.observed).toBeUndefined();
 expect(r.releaseActivationAllowed).toBe(false);expect(JSON.stringify(r)).not.toContain('NEVER_RETURN_THIS_SENTINEL');
 return r;
}

test('RB-14 / review100: malformed completionTime on a later page blocks the hash after a valid match',async()=>{
 const f=fixture();f.older.completionTime='unreadable-time';
 const r=await readCloudForRelease(f);
 expect(r.cloudFieldsMatch).toBe(false);expect(r.configReviewHash).toBeUndefined();expect(r.releaseActivationAllowed).toBe(false);
});

test('RB-14 / review100: matched entry parent job contradicting its full name blocks the hash',async()=>{
 const f=fixture();f.latest.job='foreign-job';
 const r=await readCloudForRelease(f);
 expect(r.cloudFieldsMatch).toBe(false);expect(r.configReviewHash).toBeUndefined();expect(r.releaseActivationAllowed).toBe(false);
});

test.each([1,2].flatMap(scan=>[undefined,null,'','unreadable-time','2026-13-40T25:99:00Z','Infinity',1,false,{}].map(time=>[scan,time])))
 ('RB-14 / review100: scan %s rejects unreadable time %j after the matching page',async(scan,time)=>{
 const f=fixture();atScan(f,scan as number,(row,older)=>{if(older)row.completionTime=time;});
 expect((await rejects(f)).reasons).toEqual(['JOB_EXECUTION_ACTIVE_OR_UNKNOWN']);
});

const invalidParents=['other-job','projects/cp-fixture-project/locations/asia-southeast1/jobs/other',
 'projects/foreign-project/locations/asia-southeast1/jobs/cp-migrate',
 'projects/99999999999/locations/asia-southeast1/jobs/cp-migrate',
 'projects/cp-fixture-project/locations/other-region/jobs/cp-migrate','',null,undefined,42,{},' cp-migrate','cp-migrate ',
 'projects/cp-fixture-project/locations/asia-southeast1/jobs/cp-migrate/extra'];
test.each([1,2].flatMap(scan=>invalidParents.map(job=>[scan,job])))
 ('RB-14 / review100: scan %s rejects contradictory matched parent %j',async(scan,job)=>{
 const f=fixture();atScan(f,scan as number,(row,older)=>{if(!older)row.job=job;});
 await rejects(f);
});

test.each([1,2])('RB-14 / review100: contradictory non-matched parent on scan %s also blocks',async(scan)=>{
 const f=fixture();atScan(f,scan,(row,older)=>{if(older)row.job='other-job';});
 expect((await rejects(f)).reasons).toEqual(['EXECUTION_PARENT_JOB_MISMATCH']);
});

test.each(['short','full','project-number'].flatMap(parent=>['short','full'].map(reference=>[parent,reference])))
 ('RB-14 / review100: valid %s parent with %s reference remains metadata-only',async(parent,reference)=>{
 const f=fixture();const value=parent==='short'?f.expected.job.split('/').at(-1):
  parent==='full'?f.expected.job:f.expected.job.replace(f.expected.project,'12345678901');
 f.latest.job=value;f.older.job=value;
 if(reference==='full')(f.data.job as any).latestCreatedExecution.name=f.latest.name;
 const r=await readCloudForRelease(f);
 expect(r.cloudFieldsMatch).toBe(true);expect(r.configReviewHash).toMatch(/^sha256:[0-9a-f]{64}$/);expect(r.releaseActivationAllowed).toBe(false);
});

test.each(['short','full'])('RB-14 / review100: absent optional parent retains full-name binding for %s reference',async(reference)=>{
 const f=fixture();delete f.latest.job;delete f.older.job;
 if(reference==='full')(f.data.job as any).latestCreatedExecution.name=f.latest.name;
 expect((await readCloudForRelease(f)).cloudFieldsMatch).toBe(true);
});

test('RB-14 / review100: parent evidence appears during reads and must not be silently mixed',async()=>{
 const f=fixture();delete f.older.job;
 atScan(f,2,(row,older)=>{if(older)row.job=f.expected.job;});
 expect((await rejects(f)).reasons).toEqual(['JOB_EXECUTIONS_CHANGED_DURING_READBACK']);
});

test('RB-14 / review100: equivalent validated parent aliases compare as one canonical identity',async()=>{
 const f=fixture();f.older.job=f.expected.job.split('/').at(-1);
 atScan(f,2,row=>{row.job=f.expected.job.replace(f.expected.project,'12345678901');});
 expect((await readCloudForRelease(f)).cloudFieldsMatch).toBe(true);
});

test('RB-14 / review100: new guard reports no raw invalid time payload',async()=>{
 const f=fixture();f.older.completionTime='NEVER_RETURN_THIS_SENTINEL';
 await rejects(f);
});
