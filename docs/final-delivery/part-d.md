# Part D - Final QA and Product Definition of Done [20 points]

## D1. Final execution evidence and commands

|Execution|Bound source / actual outcome|Scope|
|---|---|---|
|Assessed main CI48786127128|d3911aa;Python130/application370 in26files/browser46; build/Compose/Docker checks PASS|Actual assessed main push, accepted #121.|
|Actual staging CI48804189195|d5d153b;Python130/application370 in26files/browser46;0skipped/unexpected/flaky,one browser attempt|Actual post-PR124 push; original manifest113runtime+14docs and case identities verified.|
|PR124 original-evidence audit|5 immutable Git records/10authenticated comments/15negative controls/8reuse rows/43local links PASS|Read-only source/dated-evidence consistency, not cloud execution.|
|Independent UAT9-10December|f9f824f,6 scoped sets accepted with limitations|Local Node24+DockerPG,multi-context Playwright/API/DB plus human visual signoff; not all-manual or cloud.|

Actual standard CI commands include `npm ci`, explicit synthetic migrate/seed, `npm run build`, `npm test -- --reporter=verbose`, `npm run test:e2e`, offline Python deployment checks, `docker compose --env-file .env.example config --quiet` and `docker build -t gather:ci .`. The complete workflow, source receipt and selected authentic stdout are embedded in execution appendices; passwords/tokens are excluded. Local checks in historical records keep their own environment and versions.

## D2. Two actual automated test excerpts

These are exact accepted source excerpts, verified against the source file before embedding; assertion identities are in the current370-case catalog and passed main/staging CI. They are not invented pseudocode or new manual outcomes.

### L7-Q-API-01 / Q01,Q02 primary domain RED: third same-day registration is rejected without writes

Source: `tests/daily-quota.test.ts` from line53; same assertion text at assessed d3911aa and staging d5d153b. Actual result PASS in current application catalog.

```typescript
test("L7-Q-API-01 / Q01,Q02 primary domain RED: third same-day registration is rejected without writes", async () => {
  const p = await actor(); await two(p); const c = await event(); const before = await snapshot();
  const response = await post(p, c.id);
  expect(response.status).toBe(409);
  expect(response.body.error.code).toBe("DAILY_REGISTRATION_LIMIT");
  expect(await snapshot()).toEqual(before);
  expect((await request(app).get(`/api/events/${c.id}`)).body.data).toMatchObject({ registeredCount: 0, remainingPlaces: 10 });
});
```

### F06-API04/07: backend enforces authentication, role, ownership and registration scope

Source: `tests/attendance.test.ts` from line60; same assertion text at assessed d3911aa and staging d5d153b. Actual result PASS in current application catalog.

```typescript
test('F06-API04/07: backend enforces authentication, role, ownership and registration scope',async()=>{
 const f=await fixture(),g=await fixture(),a=await actor(),foreign=await actor('organizer2@example.test'),p=await actor('participant@example.test');
 await request(app).post(`/api/events/${f.id}/registrations/${f.reg}/check-in`).send({}).expect(401);
 await request(app).get(`/api/organizer/events/${f.id}/attendance`).expect(401);
 await check(p,f).expect(403);await p.agent.get(`/api/organizer/events/${f.id}/attendance`).expect(403);
 const denied=await check(foreign,f).expect(404),missing=await check(a,{id:randomUUID(),reg:f.reg}).expect(404);expect(denied.body).toEqual(missing.body);
 await foreign.agent.get(`/api/organizer/events/${f.id}/attendance`).expect(404);
 await check(a,{id:f.id,reg:g.reg}).expect(404);await check(a,{id:randomUUID(),reg:f.reg}).expect(404);
 await a.agent.post(`/api/events/${f.id}/registrations/${f.reg}/check-in`).send({}).expect(403);
 expect((await pool.query('SELECT checked_in_at FROM registrations WHERE id=$1',[f.reg])).rows[0].checked_in_at).toBeNull();
});
```

## D3. Meaningful RED/GREEN and process limitations

The S1 browser defect chain preserves original RED main42819320782 (11/12browser) and corrected GREEN main42829070132 (12/12browser) with exact release/fix IDs in PartB and historical source records. The accepted quota contract/implementation evidence records the primary domain RED for third same-day registration without writes and subsequent GREEN, plus access negatives; its actual RED/GREEN artifacts/versions are embedded in Appendix TDD-EVIDENCE. These historical runs are not relabeled as current main CI. Earlier S1 Git initialization and missing same-team pre-merge-review gaps remain in the full Sprint1 source; later review does not recreate them.

## D4. Independent UAT and relevant retest evidence

TH-035/CrustCraft, Purin Mebotsom(@meebotsompurin-stack) and Saksorn Buranatananun(@poom2548), reported execution9December23:39 to10December00:00(+07), human visual signoff00:07, on exact local product f9f824f. R1quota,R2lifecycle,R3capacity,R4attendance,R5session,R6UI are6 impact-scoped sets. Historical Lab6 #76 on da02edd/revision12 remains historical support plus current regression, not fresh manual acceptance of unchanged cases.

All30PNG/28unique contents were reviewed; selected originals appear in PartA. R2 duplicates cannot independently establish re-login/reactivation/ID timestamps. R5.2 delayed stale-response race is NOT_MANUALLY_TESTED with automated support. R6 is limited to changed layouts/basic focus. API/DB/concurrency/denial assertions without visible PNG evidence remain attributed to the signed independent report; no raw trace/source receipt was supplied. Acceptance #116 is **Accepted with documented limitations**, not a claim zero defects exist or final cloud/UAT acceptance. The full signed report and human reviewer acceptance are included verbatim in QA-SIGNOFF.

## D5. Defects, limitations and next actions

|Record|Severity / affected behavior|Fix/retest / disposition|
|---|---|---|
|CQA-D01|Historical Major: blank location500, reported #76 on3b2b7c3|Reviewed #77/#78/#79,release #80; independent retest da02edd accepted; current automated regressions pass.|
|CQA-D02|Historical Minor: unbroken description overflow|Same fix/retest chain; current regression support, R6 remains inspected scope only.|
|CQA-D03|Minor known wording: remaining1 still says places left|No fix/retest claimed; team disposition/later bounded fix if required.|
|CQA-L01|Evidence/tooling limitation, not a new severity-classified product defect: full Compose route/cleanup unverified|Keep NOT_VERIFIED/NOT_CONFIRMED; separately authorized isolated reproduction if needed.|
|FINAL-LIVE|Missing required final delivery evidence: current cloud/restart/pipeline acceptance|Do not call unfinished required evidence technical debt; retain #118 action and operator authorization gate.|
|FINAL-VIDEO|Actual joint demo/link/access/timestamps absent|PR8 must supply actual running assessed product, both students presenting together, public-with-link access.|

F-06 current disposition: guluJa accepted CLOSE-01/02/04 with documented limitations on 12December2026; [original scoped decision](https://github.com/PhraewaS/event-system/issues/9#issuecomment-7646796246). CLOSE-03 local UAT remains accepted. This is not PR126 approval, current-cloud acceptance or permission to close #9/#118. Historical source statuses below/in appendices retain their capture dates.

## D6. Product DoD and remaining debt

|DoD item|Evidence-based status|
|---|---|
|Required integrated implementation and reviewed source|F-06 accepted with documented limitations at v1.0.0/d3911aa; #9 remains open by instruction. Whole-report/final operational acceptance remains separate.|
|Automated build/regression and source binding|PASS at assessed main/current staging with exact case identities; not all final operational acceptance.|
|Independent acceptance/retests|Scoped local accepted with documented limitations; historical Lab6 kept separate.|
|Deployment/version/current availability|INCOMPLETE; recorded source/image equivalence and old Ready/traffic are dated evidence only.|
|Durable data after expected final cloud restart/redeploy|NOT_VERIFIED; host restart/SQL reload do not replace it.|
|Container reproduction/cleanup|Full product Compose NOT_VERIFIED; original project shutdown NOT_CONFIRMED.|
|Documents/configuration|Complete engineering-source appendices compiled; identity roster supplied; standard theme title is source-verified; final contribution/human report signoff still require confirmation.|
|Video/submission|PENDING_PR8 and teamLEB2 action; PDF review draft is not final submission.|

No specific architecture compromise is invented as technical debt. Known wording and evidence gaps are disclosed with impact/next action. The separate remaining-work register #118 retains FD02-10; report assembly does not check those outcomes complete.

## D7. Reproduction and safe access

The complete current setup guide is embedded, including Node24/PostgreSQL17/Docker prerequisites, environment-variable names, explicit migration/synthetic seed and build/test instructions. The one-off isolated local Compose seed explicitly sets NODE_ENV=development and passes DEMO_PASSWORD via environment; do not bypass production seed guards. Host .env is not automatically passed into a one-off container. The corrected guide's in-memory checks are not a successful container journey/reseed/restart.

Use local synthetic accounts or private course handoff; no real passwords/tokens/private config in this report. The current deployment workflow is disabled_manually and tag/main remain frozen. Deployment is a separate authorized operation, not an instruction embedded in this PDF. Keep repo/assessed access available through the announced grading period; a fresh availability receipt is still required before submission.
