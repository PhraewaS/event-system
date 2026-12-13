import {api, bootstrap, ApiError, invalidateClientSession, type User} from './api';

export const SESSION_CHANGE_KEY = 'gather:session-change';
type Callbacks = {
  onIdentity: (identity: User | null, changed: boolean) => void;
  onChecking: (checking: boolean) => void;
  onError: (error: unknown) => void;
  onExpired?: () => void;
};

// Cookies are shared by tabs; React state and CSRF tokens are not.
// Reconcile from the server, and never retry a protected mutation.
export function createSessionSync(callbacks: Callbacks) {
  let identity: User | null | undefined;
  let version = 0;
  let active = true;
  let pending: Promise<void> | null = null;
  const same = (next: User | null) => identity === null ? next === null :
    !!identity && !!next && identity.id === next.id && identity.role === next.role &&
    identity.email === next.email && identity.name === next.name;

  function accept(next: User | null) {
    version++;
    identity = next;
    pending = null;
  }
  function invalidate() {
    version++;
    pending = null;
    invalidateClientSession();
    if (active) callbacks.onChecking(true);
  }
  function refresh(blocking = false): Promise<void> {
    if (!active) return Promise.resolve();
    if (blocking) callbacks.onChecking(true);
    if (pending) return pending;
    const requestVersion = version;
    const current = () => active && requestVersion === version;
    const work = (async () => {
      try {
        let next: User | null;
        try { next = await api<User>('/auth/me'); }
        catch (error) {
          if (!(error instanceof ApiError) || error.status !== 401) throw error;
          next = null;
        }
        if (!current()) return;
        const expired = !!identity && next === null;
        const changed = !same(next);
        if (changed) {
          callbacks.onChecking(true);
          invalidateClientSession();
          identity = next;
        }
        callbacks.onIdentity(next, changed);
        if (expired) callbacks.onExpired?.();
        if (changed && next) await bootstrap();
      } catch (error) {
        if (current() && !(error instanceof ApiError && error.code === 'STALE_SESSION_RESPONSE'))
          callbacks.onError(error);
      } finally {
        if (current()) callbacks.onChecking(false);
      }
    })();
    pending = work;
    void work.finally(() => { if (pending === work) pending = null; });
    return work;
  }
  return {refresh, accept, invalidate, dispose() {active=false; version++; pending=null;}};
}
