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
