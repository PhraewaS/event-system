import {expect,test} from 'vitest';
// @ts-expect-error operator-only native JS
import {collectCloudConfiguration} from '../deploy/read-cloud-configuration.mjs';
// @ts-expect-error operator-only native JS
import {readCloudForRelease} from '../deploy/read-cloud-for-release.mjs';
import {cloudFixture} from './fixtures/cloud-config-readback.js';

function fixture(short=true){
 const f=cloudFixture();const id=f.expected.job.split('/').at(-1)!+'-6gsd9';
 const execution={name:f.expected.job+'/executions/'+id,uid:'synthetic-execution-uid',
  createTime:'2026-11-28T15:30:00Z',completionTime:'2026-11-28T15:36:33.226229Z'};
 const job:any=f.data.job;job.executionCount=1;
 job.latestCreatedExecution={name:short?id:execution.name,completionTime:execution.completionTime,completionStatus:'EXECUTION_SUCCEEDED'};
 f.data.executions=[execution];return {...f,id,execution,job};
}

test('RB-14 exact short latest reference resolves through the authoritative full list',async()=>{
 const f=fixture();const r=await collectCloudConfiguration(f);
 expect(r.cloudFieldsMatch).toBe(true);expect(r.readOnly).toBe(true);expect(r.releaseActivationAllowed).toBe(false);
 expect(f.calls.filter(x=>x==='executions')).toHaveLength(2);
 expect(JSON.stringify(r)).not.toContain('NEVER_RETURN_THIS_SENTINEL');
});

test('RB-14 short/full references produce identical complete config hash',async()=>{
 const a=await readCloudForRelease(fixture()),b=await readCloudForRelease(fixture(false));
 expect(a.cloudFieldsMatch).toBe(true);expect(b.cloudFieldsMatch).toBe(true);
 expect(a.configReviewHash).toMatch(/^sha256:[0-9a-f]{64}$/);expect(a.configReviewHash).toBe(b.configReviewHash);
});

test('RB-14 short reference can resolve on a later page with authoritative project-number names',async()=>{
 const f=fixture();const number=(v:string)=>v.replace('projects/'+f.expected.project+'/','projects/12345678901/');
 f.job.name=number(f.job.name);const entry={...f.execution,name:number(f.execution.name)};
 const tokens:string[]=[];(f.client as any).listExecutions=async(token:string)=>{tokens.push(token);return token?{executions:[entry]}:{executions:[],nextPageToken:'last'};};
 const r=await collectCloudConfiguration(f);expect(r.cloudFieldsMatch).toBe(true);expect(tokens).toEqual(['','last','','last']);
});

test.each(['EXECUTION_SUCCEEDED','EXECUTION_FAILED','EXECUTION_CANCELLED'])('RB-14 matched short terminal %s remains metadata-only',async(status)=>{
 const f=fixture();f.job.latestCreatedExecution.completionStatus=status;
 const r=await collectCloudConfiguration(f);expect(r.cloudFieldsMatch).toBe(true);expect(r.releaseActivationAllowed).toBe(false);
});

test.each(['empty','different','time-mismatch','uid-missing','short-list-name','foreign-project','foreign-job'])('RB-14 %s list cannot resolve a short reference',async(problem)=>{
 const f=fixture();
 if(problem==='empty')f.data.executions=[];
 if(problem==='different')f.data.executions[0].name+='-other';
 if(problem==='time-mismatch')f.data.executions[0].completionTime='2026-11-28T15:36:33.226230Z';
 if(problem==='uid-missing')f.data.executions[0].uid='';
 if(problem==='short-list-name')f.data.executions[0].name=f.id;
 if(problem==='foreign-project')f.data.executions[0].name=f.execution.name.replace(f.expected.project,'foreign-project');
 if(problem==='foreign-job')f.data.executions[0].name=f.execution.name.replace('/jobs/cp-migrate/','/jobs/foreign/');
 const r=await collectCloudConfiguration(f);expect(r.cloudFieldsMatch).toBe(false);expect(r.releaseActivationAllowed).toBe(false);expect(r.observed).toBeUndefined();
});

test.each([null,undefined,'',' latest','latest ','../latest','https://invalid.test/x','bad/name','bad\\name','latest?query=1',42,{}])('RB-14 malformed reference %j rejects without guessing',async(name)=>{
 const f=fixture();f.job.latestCreatedExecution.name=name;
 expect((await collectCloudConfiguration(f)).cloudFieldsMatch).toBe(false);
});

test.each(['EXECUTION_RUNNING','EXECUTION_PENDING','COMPLETION_STATUS_UNSPECIFIED','UNRECOGNIZED',undefined])('RB-14 status %s rejects even if a completed list entry exists',async(status)=>{
 const f=fixture();f.job.latestCreatedExecution.completionStatus=status;
 const r=await collectCloudConfiguration(f);expect(r.reasons).toEqual(['JOB_LATEST_EXECUTION_ACTIVE_OR_UNKNOWN']);expect(r.releaseActivationAllowed).toBe(false);
});

test.each([2,3])('RB-14 pending short reference on job read %s still rejects',async(at)=>{
 const f=fixture();const read=f.client.readJob;let n=0;
 f.client.readJob=async()=>{const job:any=await read();if(++n===at)job.latestCreatedExecution.completionStatus='EXECUTION_PENDING';return job;};
 expect((await collectCloudConfiguration(f)).reasons).toEqual(['JOB_LATEST_EXECUTION_ACTIVE_OR_UNKNOWN']);
});

test.each(['disappears','changes','unavailable'])('RB-14 final snapshot %s never returns a passing hash',async(problem)=>{
 const f=fixture();let scans=0;(f.client as any).listExecutions=async()=>{
  if(++scans===1)return {executions:[f.execution]};
  if(problem==='unavailable')throw Error('NEVER_RETURN_THIS_SENTINEL');
  return {executions:problem==='disappears'?[]:[{...f.execution,uid:'changed'}]};
 };
 const r=await readCloudForRelease(f);expect(r.cloudFieldsMatch).toBe(false);expect(r.configReviewHash).toBeUndefined();expect(JSON.stringify(r)).not.toContain('NEVER_RETURN_THIS_SENTINEL');
});

test('RB-14 full terminal references retain RB-13 empty-list behavior',async()=>{
 const f=fixture(false);f.data.executions=[];
 expect((await collectCloudConfiguration(f)).cloudFieldsMatch).toBe(true);
});
