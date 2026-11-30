import {expect,test} from 'vitest';
// @ts-expect-error operator-only native JS
import {collectCloudConfiguration} from '../deploy/read-cloud-configuration.mjs';
// @ts-expect-error operator-only native JS
import {readCloudForRelease} from '../deploy/read-cloud-for-release.mjs';
import {cloudFixture} from './fixtures/cloud-config-readback.js';

test('RG-01 exact short Revision.service passes all remaining metadata guards',async()=>{
 const f=cloudFixture();f.data.revision.service=f.expected.service.split('/').at(-1)!;
 const r=await collectCloudConfiguration(f);
 expect(r.cloudFieldsMatch).toBe(true);expect(r.releaseActivationAllowed).toBe(false);
 expect(f.calls).toContain('secret');expect(f.calls).toContain('executions');
});

test.each(['id','number'])('RG-02 exact full service using project %s passes',async(kind)=>{
 const f=cloudFixture();if(kind==='number')f.data.revision.service=f.expected.service.replace(f.expected.project,'12345678901');
 expect((await collectCloudConfiguration(f)).cloudFieldsMatch).toBe(true);
});

test.each([null,undefined,'',' gather','gather ','wrong','prefix-gather','gather-suffix',42,{},
 'projects/foreign-project/locations/asia-southeast1/services/gather',
 'projects/99999999/locations/asia-southeast1/services/gather',
 'projects/cp-fixture-project/locations/other-region/services/gather'])('RG-03 rejects invalid Revision.service %j',async(value)=>{
 const f=cloudFixture();(f.data.revision as any).service=value;
 const r=await collectCloudConfiguration(f);expect(r.cloudFieldsMatch).toBe(false);expect(r.releaseActivationAllowed).toBe(false);
 expect(r.observed).toBeUndefined();expect(JSON.stringify(r)).not.toContain('NEVER_RETURN_THIS_SENTINEL');
});

test.each(['image','parent','mount','secret','job','drift','permission','budget'])('RG-04 short service retains %s guard',async(kind)=>{
 const f=cloudFixture();f.data.revision.service=f.expected.service.split('/').at(-1)!;
 if(kind==='image')f.data.revision.containers[0].image+='bad';
 if(kind==='parent')f.data.revision.name=f.data.revision.name.replace('/services/','/wrong/');
 if(kind==='mount')f.data.revision.containers[0].volumeMounts[0].mountPath='/wrong';
 if(kind==='secret')f.data.secretVersions[f.expected.runtime_secret_version].state='DISABLED';
 if(kind==='job')(f.data.executions as any[]).push({name:'running'});
 if(kind==='drift'){const read=f.client.readService;let n=0;f.client.readService=async()=>{const v=await read();if(++n>1)v.etag+='changed';return v;};}
 if(kind==='permission')f.client.readJob=async()=>{throw Error('NEVER_RETURN_THIS_SENTINEL');};
 if(kind==='budget'){let n=0;f.clock=()=>Date.parse('2026-11-28T08:00:00Z')+(n++>3?60001:0);}
 const r=await collectCloudConfiguration(f);expect(r.cloudFieldsMatch).toBe(false);expect(r.releaseActivationAllowed).toBe(false);
 expect(JSON.stringify(r)).not.toContain('NEVER_RETURN_THIS_SENTINEL');
});

test('RG-01/02 real bridge produces identical full config hash for short and full identities',async()=>{
 const full=cloudFixture();const a=await readCloudForRelease(full);
 const short=cloudFixture();short.data.revision.service=short.expected.service.split('/').at(-1)!;
 const b=await readCloudForRelease(short);
 expect(a.cloudFieldsMatch).toBe(true);expect(b.cloudFieldsMatch).toBe(true);
 expect(a.configReviewHash).toMatch(/^sha256:[0-9a-f]{64}$/);expect(b.configReviewHash).toBe(a.configReviewHash);
});
