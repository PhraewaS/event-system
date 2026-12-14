import {expect, test} from '@playwright/test';

const participant = {id:'p1',name:'Synthetic Participant',email:'p1@example.test',role:'PARTICIPANT'};

test('session expiry during navigation leaves Loading and ignores the older identity response', async ({page}) => {
  let holdIdentity = false;
  let release!: () => void;
  const held = new Promise<void>(resolve => { release = resolve; });
  let identityRequested!: () => void;
  const requested = new Promise<void>(resolve => { identityRequested = resolve; });
  await page.route('**/api/**', async route => {
    const path = new URL(route.request().url()).pathname;
    if (path === '/api/auth/me') {
      if (holdIdentity) { identityRequested(); await held; }
      return route.fulfill({json:{data:participant}});
    }
    if (path === '/api/auth/csrf') return route.fulfill({json:{data:{csrfToken:'synthetic-token'}}});
    return route.fulfill({json:{data:[],page:{nextOffset:null}}});
  });
  await page.goto('/events');
  await expect(page.getByRole('button',{name:'Sign out'})).toBeVisible();
  await expect(page.locator('.loading')).toHaveCount(0);
  holdIdentity = true;
  await page.getByRole('link',{name:'My registrations'}).click();
  await requested;
  await expect(page.locator('.loading')).toBeVisible();
  // Exercise App's real global-expiry adapter while its navigation read is pending.
  await page.evaluate(() => window.dispatchEvent(new Event('gather:expired')));
  await expect(page.locator('.loading')).toHaveCount(0);
  await expect(page.getByText('Your session has expired. Sign in again to continue.')).toBeVisible();
  await expect(page.getByRole('heading',{name:'A little introduction first'})).toBeVisible();
  release();
  await expect(page.getByRole('button',{name:'Sign out'})).toHaveCount(0);
});

test('actual logout in another tab clears private UI without claiming session expiry', async ({context, page}) => {
  let signedIn = true;
  let logoutRequests = 0;
  await context.route('**/api/**', async route => {
    const path = new URL(route.request().url()).pathname;
    if (path === '/api/auth/logout') {
      logoutRequests++;
      signedIn = false;
      return route.fulfill({status:204});
    }
    if (path === '/api/auth/me') return signedIn
      ? route.fulfill({json:{data:participant}})
      : route.fulfill({status:401,json:{error:{code:'UNAUTHENTICATED',message:'Sign in to continue.'}}});
    if (path === '/api/auth/csrf') return route.fulfill({json:{data:{csrfToken:'synthetic-token'}}});
    return route.fulfill({json:{data:[],page:{nextOffset:null}}});
  });
  await page.goto('/my-registrations');
  await expect(page.getByRole('button',{name:'Sign out'})).toBeVisible();
  await expect(page.locator('.loading')).toHaveCount(0);
  const other = await context.newPage();
  await other.goto('/events');
  await other.getByRole('button',{name:'Sign out'}).click();
  await expect(page.getByRole('heading',{name:'A little introduction first'})).toBeVisible();
  await expect(page.locator('.loading')).toHaveCount(0);
  await expect(page.getByText('Your session has expired. Sign in again to continue.')).toHaveCount(0);
  await expect(page.getByRole('button',{name:'Sign out'})).toHaveCount(0);
  expect(logoutRequests).toBe(1);
});
