import 'dotenv/config';
import {test,expect,type Page} from '@playwright/test';
import {Pool} from 'pg';
import {randomUUID} from 'node:crypto';
import {seed,demoIds} from '../../server/src/seed.js';
const url=process.env.TEST_DATABASE_URL;
if(!url||!['127.0.0.1','localhost'].includes(new URL(url).hostname)||!new URL(url).pathname.endsWith('_test'))throw Error('Isolated local *_test DB required');
const pool=new Pool({connectionString:url}),password='Attendance-browser-synthetic-password!';
test.beforeEach(async()=>{await pool.query('TRUNCATE registrations,events,users,session,login_rate_limits CASCADE');await seed(pool,password);});
test.afterAll(async()=>{await pool.end();});
async function login(page:Page,email='organizer@example.test'){
 await page.goto('/login');await page.getByLabel('Email address',{exact:true}).fill(email);await page.getByLabel('Password',{exact:true}).fill(password);
 await page.getByRole('button',{name:'Sign in',exact:true}).click();await expect(page).toHaveURL(/\/events$/);
}
async function fixture(started=true){
 const id=randomUUID(),reg=randomUUID(),start=new Date(Date.now()+(started?-60000:86400000));
 await pool.query(`INSERT INTO events(id,organizer_id,title,description,location,capacity,starts_at,registration_deadline) VALUES($1,$2,'Attendance workshop','Synthetic attendance workflow.','Test room',10,$3,$4)`,[id,demoIds.organizer,start,new Date(+start-60000)]);
 await pool.query('INSERT INTO registrations(id,event_id,participant_id) VALUES($1,$2,$3)',[reg,id,demoIds.participant]);return {id,reg};
}
test('F06-UI01: owner check-in, report and persistence after reload',async({page},info)=>{
 const f=await fixture();await login(page);await page.goto(`/organizer/events/${f.id}`);
 await expect(page.getByRole('cell',{name:'participant@example.test',exact:true})).toBeVisible();
 const summary=page.getByRole('region',{name:'Attendance summary'});await expect(summary).toContainText('0.00%');
 await page.getByRole('button',{name:'Check in',exact:true}).click();await expect(page.getByText('Participant checked in. Attendance has been refreshed.',{exact:true})).toBeVisible();
 await expect(page.locator('tbody').getByText('Checked in',{exact:true})).toBeVisible();await expect(summary).toContainText('100.00%');
 await page.reload();await expect(summary).toContainText('100.00%');await expect(page.getByRole('button',{name:'Check in',exact:true})).toHaveCount(0);
 expect((await pool.query('SELECT checked_in_at,checked_in_by FROM registrations WHERE id=$1',[f.reg])).rows[0]).toMatchObject({checked_in_by:demoIds.organizer,checked_in_at:expect.any(Date)});
 expect((await (await page.request.get(`/api/organizer/events/${f.id}/attendance`)).json()).data).toMatchObject({activeRegistered:1,checkedIn:1,notCheckedIn:0,attendancePercent:100});
 expect(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth)).toBe(true);
 const attendanceCell=page.locator('td[data-label="Attendance"]');const box=await attendanceCell.boundingBox();expect(box).not.toBeNull();
 expect(box!.x).toBeGreaterThanOrEqual(0);expect(box!.x+box!.width).toBeLessThanOrEqual(page.viewportSize()!.width);
 await page.screenshot({path:`artifacts/screenshots/f06-attendance-${info.project.name}.png`,fullPage:true});
});
test('F06-UI02: before-start check-in is disabled and Participant cannot read or change attendance',async({page})=>{
 const f=await fixture(false);await login(page);await page.goto(`/organizer/events/${f.id}`);await expect(page.getByRole('button',{name:'Check in',exact:true})).toBeDisabled();
 await page.getByRole('button',{name:'Sign out',exact:true}).click();await expect(page.getByRole('button',{name:'Sign out',exact:true})).toHaveCount(0);
 await login(page,'participant@example.test');const csrf=(await (await page.request.get('/api/auth/csrf')).json()).data.csrfToken;
 expect((await page.request.get(`/api/organizer/events/${f.id}/attendance`)).status()).toBe(403);
 expect((await page.request.post(`/api/events/${f.id}/registrations/${f.reg}/check-in`,{headers:{'X-CSRF-Token':csrf},data:{}})).status()).toBe(403);
 await page.goto(`/organizer/events/${f.id}`);await expect(page.getByRole('button',{name:'Check in',exact:true})).toHaveCount(0);
 expect((await pool.query('SELECT checked_in_at FROM registrations WHERE id=$1',[f.reg])).rows[0].checked_in_at).toBeNull();
});
