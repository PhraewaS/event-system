import {expect,test} from 'vitest';
// @ts-expect-error operator-only native JS
import {collectCloudConfiguration} from '../deploy/read-cloud-configuration.mjs';
import {cloudFixture} from './fixtures/cloud-config-readback.js';

test('RG-01 exact short Revision.service passes all remaining metadata guards',async()=>{
 const f=cloudFixture();f.data.revision.service=f.expected.service.split('/').at(-1)!;
 const r=await collectCloudConfiguration(f);
 expect(r.cloudFieldsMatch).toBe(true);expect(r.releaseActivationAllowed).toBe(false);
 expect(f.calls).toContain('secret');expect(f.calls).toContain('executions');
});
