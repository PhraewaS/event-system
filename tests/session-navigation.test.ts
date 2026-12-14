import { afterEach, expect, test, vi } from 'vitest';
import type {User} from '../client/src/api.js';

const participant: User = {id:'p1',name:'Sam',email:'p1@example.test',role:'PARTICIPANT'};
const organizer: User = {id:'o1',name:'Alex',email:'o1@example.test',role:'ORGANIZER'};
afterEach(()=>{vi.unstubAllGlobals();vi.resetModules();});
function backend(initial: User | null) {
  let identity=initial;
  const events=new EventTarget();
  vi.stubGlobal('window',Object.assign(events,{Event}));
  const fetcher=vi.fn(async (url:string)=>{
    if(url==='/api/auth/me') return identity ? Response.json({data:identity}) : Response.json({error:{code:'UNAUTHENTICATED',message:'Sign in to continue.'}},{status:401});
    if(url==='/api/auth/csrf')return Response.json({data:{csrfToken:`token-${identity?.id??'anonymous'}`}});
    throw new Error(`Unexpected ${url}`);
  });
  vi.stubGlobal('fetch',fetcher);
  return {events,fetcher,change:(next:User|null)=>{identity=next;}};
}
for(const [from,to] of [[participant,organizer],[organizer,participant],[participant,{...participant,id:'p2',name:'Riley',email:'p2@example.test'}]] as const){
  test(`session sync replaces stale ${from.id} with actual ${to.id}, including same-role accounts`,async()=>{
    const server=backend(from);
    const {createSessionSync}=await import('../client/src/session-sync.js');
    const applied=vi.fn(); const checking=vi.fn();const error=vi.fn();
    const sync=createSessionSync({onIdentity:applied,onChecking:checking,onError:error});
    await sync.refresh(true);
    expect(applied).toHaveBeenLastCalledWith(from,true);
    server.change(to);
    await sync.refresh(true);
    expect(applied).toHaveBeenLastCalledWith(to,true);
    expect(checking).toHaveBeenLastCalledWith(false);
    expect(error).not.toHaveBeenCalled();
  });
}
test('unchanged identity on focus preserves forms and does not reset session or CSRF',async()=>{
  const server=backend(organizer);
  const {createSessionSync}=await import('../client/src/session-sync.js');
  const applied=vi.fn();const checking=vi.fn();
  const sync=createSessionSync({onIdentity:applied,onChecking:checking,onError:vi.fn()});
  await sync.refresh(true);applied.mockClear();checking.mockClear();server.fetcher.mockClear();
  await sync.refresh();
  expect(applied).toHaveBeenCalledWith(organizer,false);
  expect(checking).not.toHaveBeenCalledWith(true);
  expect(server.fetcher.mock.calls.map(([path])=>path)).toEqual(['/api/auth/me']);
});
test('cross-tab logout clears the old identity without replaying any mutation',async()=>{
  const server=backend(participant);
  const {createSessionSync}=await import('../client/src/session-sync.js');
  const applied=vi.fn();const expired=vi.fn();const sync=createSessionSync({onIdentity:applied,onChecking:vi.fn(),onError:vi.fn(),onExpired:expired});
  await sync.refresh(true);server.change(null);sync.invalidate('logout');await sync.refresh(true);
  expect(applied).toHaveBeenLastCalledWith(null,true);
  expect(expired).not.toHaveBeenCalled();
  expect(server.fetcher.mock.calls.every(([path])=>path.startsWith('/api/auth/'))).toBe(true);
});
test('identity change fences a pending private response from the previous account',async()=>{
  const server=backend(participant);
  const {createSessionSync}=await import('../client/src/session-sync.js');
  const client=await import('../client/src/api.js');
  const sync=createSessionSync({onIdentity:vi.fn(),onChecking:vi.fn(),onError:vi.fn()});
  await sync.refresh(true);
  let release!:(response:Response)=>void;
  const held=new Promise<Response>(resolve=>{release=resolve;});
  const original=server.fetcher.getMockImplementation()!;
  server.fetcher.mockImplementation(async (path:string)=>path==='/api/private-old'?held:original(path));
  const old=client.api('/private-old').catch(e=>e);
  server.change(organizer);await sync.refresh(true);
  release(Response.json({data:{private:'old participant data'}}));
  expect(await old).toMatchObject({code:'STALE_SESSION_RESPONSE'});
});
test('an obsolete identity read cannot overwrite a later login',async()=>{
  const server=backend(participant);
  const {createSessionSync}=await import('../client/src/session-sync.js');
  const applied=vi.fn();const sync=createSessionSync({onIdentity:applied,onChecking:vi.fn(),onError:vi.fn()});
  await sync.refresh(true);applied.mockClear();
  let release!:(response:Response)=>void;
  server.fetcher.mockImplementationOnce(()=>new Promise(resolve=>{release=resolve;}));
  const old=sync.refresh();
  sync.accept(organizer);
  release(Response.json({data:participant}));await old;
  expect(applied).not.toHaveBeenCalled();
});
test('overlapping focus/navigation checks share one identity read',async()=>{
  const server=backend(participant);
  const {createSessionSync}=await import('../client/src/session-sync.js');
  const sync=createSessionSync({onIdentity:vi.fn(),onChecking:vi.fn(),onError:vi.fn()});
  await Promise.all([sync.refresh(),sync.refresh(true),sync.refresh()]);
  expect(server.fetcher.mock.calls.filter(([path])=>path==='/api/auth/me')).toHaveLength(1);
});
test('server/network error blocks a new route instead of treating it as a valid session',async()=>{
  const server=backend(participant);
  const {createSessionSync}=await import('../client/src/session-sync.js');
  const applied=vi.fn();const checking=vi.fn();const error=vi.fn();
  const sync=createSessionSync({onIdentity:applied,onChecking:checking,onError:error});
  server.fetcher.mockRejectedValueOnce(new Error('Network unavailable'));
  await sync.refresh(true);
  expect(applied).not.toHaveBeenCalled();expect(error).toHaveBeenCalled();
  expect(checking).toHaveBeenLastCalledWith(false);
});
test('disposing the app ignores late identity results',async()=>{
  const server=backend(participant);
  const {createSessionSync}=await import('../client/src/session-sync.js');
  const applied=vi.fn();const sync=createSessionSync({onIdentity:applied,onChecking:vi.fn(),onError:vi.fn()});
  let release!:(response:Response)=>void;
  server.fetcher.mockImplementationOnce(()=>new Promise(resolve=>{release=resolve;}));
  const pending=sync.refresh(true);sync.dispose();release(Response.json({data:participant}));await pending;
  expect(applied).not.toHaveBeenCalled();
});

test('revalidation of a genuinely expired identity preserves the session-expired notice',async()=>{
  const server=backend(participant);
  const {createSessionSync}=await import('../client/src/session-sync.js');
  const expired=vi.fn();
  const sync=createSessionSync({onIdentity:vi.fn(),onChecking:vi.fn(),onError:vi.fn(),onExpired:expired});
  await sync.refresh(true);expect(expired).not.toHaveBeenCalled();
  server.change(null);await sync.refresh(true);
  expect(expired).toHaveBeenCalledTimes(1);
  await sync.refresh();expect(expired).toHaveBeenCalledTimes(1);
});
test('anonymous startup and intentional logout do not claim unexpected expiry',async()=>{
  const server=backend(null);
  const {createSessionSync}=await import('../client/src/session-sync.js');
  const expired=vi.fn();
  const sync=createSessionSync({onIdentity:vi.fn(),onChecking:vi.fn(),onError:vi.fn(),onExpired:expired});
  await sync.refresh(true);
  sync.accept(participant);sync.accept(null);server.change(null);await sync.refresh(true);
  expect(expired).not.toHaveBeenCalled();
});

test('private 401 during a blocking navigation releases Loading and fences the older identity read', async () => {
  const server = backend(participant);
  const {createSessionSync} = await import('../client/src/session-sync.js');
  const client = await import('../client/src/api.js');
  const checking = vi.fn();
  const applied = vi.fn();
  const sync = createSessionSync({onIdentity:applied,onChecking:checking,onError:vi.fn()});
  // Same expiry adapter used by App: accept the authoritative anonymous session.
  server.events.addEventListener('gather:expired', () => sync.accept(null));
  await sync.refresh(true);
  let release!: (response: Response) => void;
  server.fetcher.mockImplementationOnce(() => new Promise(resolve => { release = resolve; }));
  const navigation = sync.refresh(true);
  expect(checking).toHaveBeenLastCalledWith(true);
  server.fetcher.mockResolvedValueOnce(Response.json({error:{code:'UNAUTHENTICATED'}},{status:401}));
  await expect(client.api('/private')).rejects.toMatchObject({status:401});
  expect(checking).toHaveBeenLastCalledWith(false);
  applied.mockClear();
  release(Response.json({data:participant}));
  await navigation;
  expect(applied).not.toHaveBeenCalled();
  expect(checking).toHaveBeenLastCalledWith(false);
});

test('intentional logout broadcast clears another tab without an expiry notice or mutation replay', async () => {
  const server = backend(participant);
  const storage = vi.fn();
  Object.assign(window, {localStorage:{setItem:storage}});
  const client = await import('../client/src/api.js');
  const {createSessionSync, sessionChangeReason} = await import('../client/src/session-sync.js');
  const applied = vi.fn();
  const expired = vi.fn();
  const sync = createSessionSync({onIdentity:applied,onChecking:vi.fn(),onError:vi.fn(),onExpired:expired});
  await sync.refresh(true);
  server.fetcher.mockResolvedValueOnce(new Response(null,{status:204}));
  await client.logout();
  expect(storage).toHaveBeenCalledTimes(1);
  const [key, value] = storage.mock.calls[0];
  expect(key).toBe('gather:session-change');
  expect(sessionChangeReason(value)).toBe('logout');
  expect(Object.keys(JSON.parse(value)).sort()).toEqual(['id','reason']);
  server.change(null);
  sync.invalidate(sessionChangeReason(value));
  await sync.refresh(true);
  expect(applied).toHaveBeenLastCalledWith(null,true);
  expect(expired).not.toHaveBeenCalled();
  expect(server.fetcher.mock.calls.filter(([path]) => path === '/api/auth/logout')).toHaveLength(1);
  expect(server.fetcher.mock.calls.every(([path]) => path.startsWith('/api/auth/'))).toBe(true);
});

for (const value of [null, '', 'old-random-id', 'null', '{}', '{"reason":"login"}']) {
  test(`untrusted or legacy storage hint does not suppress genuine expiry: ${value}`, async () => {
    const server = backend(participant);
    const {createSessionSync, sessionChangeReason} = await import('../client/src/session-sync.js');
    const expired = vi.fn();
    const sync = createSessionSync({onIdentity:vi.fn(),onChecking:vi.fn(),onError:vi.fn(),onExpired:expired});
    await sync.refresh(true);
    server.change(null);
    sync.invalidate(sessionChangeReason(value));
    await sync.refresh(true);
    expect(expired).toHaveBeenCalledTimes(1);
  });
}

test('logout hint cannot log out a server-confirmed identity or suppress a later real expiry', async () => {
  const server = backend(participant);
  const {createSessionSync} = await import('../client/src/session-sync.js');
  const applied = vi.fn(); const expired = vi.fn(); const checking = vi.fn();
  const sync = createSessionSync({onIdentity:applied,onChecking:checking,onError:vi.fn(),onExpired:expired});
  await sync.refresh(true);
  sync.invalidate('logout'); await sync.refresh(true);
  expect(applied).toHaveBeenLastCalledWith(participant,false);
  expect(checking).toHaveBeenLastCalledWith(false);
  server.change(null); await sync.refresh(true);
  expect(expired).toHaveBeenCalledTimes(1);
});

test('a superseded expiry read cannot clear Loading owned by a newer navigation', async () => {
  const server = backend(participant);
  const {createSessionSync} = await import('../client/src/session-sync.js');
  const checking = vi.fn(); const applied = vi.fn();
  const sync = createSessionSync({onIdentity:applied,onChecking:checking,onError:vi.fn()});
  await sync.refresh(true);
  let oldRelease!: (response:Response) => void;
  server.fetcher.mockImplementationOnce(() => new Promise(resolve => { oldRelease=resolve; }));
  const old = sync.refresh(true); sync.accept(null);
  let newRelease!: (response:Response) => void;
  server.fetcher.mockImplementationOnce(() => new Promise(resolve => { newRelease=resolve; }));
  const current = sync.refresh(true);
  oldRelease(Response.json({data:participant})); await old;
  expect(checking).toHaveBeenLastCalledWith(true);
  newRelease(Response.json({data:organizer})); await current;
  expect(applied).toHaveBeenLastCalledWith(organizer,true);
  expect(checking).toHaveBeenLastCalledWith(false);
});
