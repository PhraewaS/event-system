import {afterEach,expect,test,vi} from 'vitest';
afterEach(()=>{vi.unstubAllGlobals();vi.resetModules();});
for(const read of ['api','collection'] as const){
  test(`${read}: permission mismatch requests an identity check without replaying the request`,async()=>{
    const dispatchEvent=vi.fn();vi.stubGlobal('window',{dispatchEvent,Event});
    const fetcher=vi.fn(async()=>Response.json({error:{code:'FORBIDDEN',message:'Your account does not have permission for this action.'}},{status:403}));
    vi.stubGlobal('fetch',fetcher);
    const client=await import('../client/src/api.js');
    await expect(client[read]('/private')).rejects.toMatchObject({status:403,code:'FORBIDDEN'});
    expect(dispatchEvent.mock.calls.map(([e])=>e.type)).toEqual(['gather:permission']);
    expect(fetcher).toHaveBeenCalledTimes(1);
  });
}
test('CSRF rejection does not masquerade as a changed identity',async()=>{
  const dispatchEvent=vi.fn();vi.stubGlobal('window',{dispatchEvent,Event});
  vi.stubGlobal('fetch',vi.fn(async()=>Response.json({error:{code:'CSRF_INVALID',message:'Refresh and try again.'}},{status:403})));
  const {api}=await import('../client/src/api.js');
  await expect(api('/private')).rejects.toMatchObject({code:'CSRF_INVALID'});
  expect(dispatchEvent).not.toHaveBeenCalled();
});
