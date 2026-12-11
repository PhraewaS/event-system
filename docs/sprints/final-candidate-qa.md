# Candidate QA, defects and Product DoD assessment

4 December2026 · [Issue #116](https://github.com/PhraewaS/event-system/issues/116) · PR4 codex/final-candidate-qa → sprint3-staging. Author PhraewaS; independent reviewer guluJa requested only after author audit and current-head CI. **Release decision: BLOCKED_PENDING_INDEPENDENT_UAT_AND_FINAL_RELEASE_EVIDENCE. Final acceptance: INCOMPLETE.**

Immutable local QA candidate: `7a986794008beeebdc5759c2d3f52f1d38c7dd18` (actual #115 merge by guluJa), [staging CI47347995226](https://github.com/PhraewaS/event-system/actions/runs/47347995226). This is the runtime input for new local execution, not a final assessed tag/main promotion/image/deployed revision.113 product inputs equal the accepted PR2 catalog. New documentation head/CI test-merge is a separate identity recorded in the PR after it exists.

## Contract and evidence boundaries

[CQA-01–07 contract](https://github.com/PhraewaS/event-system/issues/116) was opened before branch/implementation. [Results](evidence/final-candidate/candidate-results.json), [UAT protocol](final-candidate-uat.md), [accepted baseline](final-product-baseline.md), [coverage/AC matrix](final-coverage-acceptance.md) and [reproduction guide](final-reproduction-guide.md) must be read together. This package is reviewable candidate verification and UAT readiness, not completed independent final QA. CQA-05 stays open until real current-version independent acceptance.

Final Delivery pages3/4/6 require truthful requirement/result/version mapping, meaningful regression, real independent testers/retests, severity/fix/retest/blockers, reproducible setup and actual durable data evidence. Deployment/final release/PDF/video remain separately authorized planned work. The PDF is a requirements source, not permission to deploy or impersonate independent testers.

## New isolated execution at the candidate

Fresh worktree contained no node_modules/.env/dist/data directory; full Git history retained for upgrade fixtures. Windows/PowerShell7, Node24.19.0/npm11.17.0, PostgreSQL17.11 loopback55473, new SCRAM role repro_local, separate pr3_reproduction_dev/pr3_reproduction_test DBs in this new cluster. Names/ports follow the accepted guide exactly, but data/config/dependencies are fresh and private in this checkout. Host3173, browser-managed3100; do not share test DB fixtures or run suites concurrently.

| Actual command / operation | Result and observed scope |
| --- | --- |
| `npm ci --no-audit --no-fund` | PASS: 213packages;14s; pending install-script notices retained, build and real authentication succeeded |
| `initdb --auth=scram-sha-256 --pwfile; own loopback pg_ctl start; createdb dev/_test` | PASS: New own cluster55473; exact PR3 guide .env here-string executed with exclusive write |
| `npm run db:migrate; npm run db:seed; npm run build` | PASS: 001–004 migrate; explicit4users/3events seed; API/UI build |
| `npm run smoke -- http://127.0.0.1:3173; verify_local.mjs capture` | PASS: Database readiness/built UI/asset and real publish/reserve/read/owner/access journey |
| `npm run db:migrate; npm run db:seed; verify_local.mjs verify` | PASS: Same domain/ledger/passwordhash digest and counts |
| `Verified own app PID stop/start; verify_local.mjs verify` | PASS: 46756→34104, same DB/env/session secret; existing signed sessions and saved records survive |
| `node --env-file=.env node_modules/vitest/vitest.mjs run --reporter=verbose` | PASS: Exit0;26files/370passed;94.43s; exact source case identities |
| `npx playwright install chromium; node --env-file=.env node_modules/@playwright/test/cli.js test` | PASS: Exit0;46passed/0skip/0unexpected/0flaky,1attempt each; actual report duration retained |
| `verify_local.mjs verify after suites; own app stop; own pg_ctl -m fast -w stop` | PASS: Dev data/session unchanged; no3173/55473listeners; data retained; no Docker operation |

Full ordered domain/ledger/passwordhash digest `d23cbb994dda43a9484350c3cf4225cc0255dc56998bacd3bcfc136b3d367a30` matches before/after repeat/restart and after both suites:4users/4events/1registration/4migrations. Existing owner/Participant sessions and saved access survived actual PID replacement. Raw private cookies/rows/passwords are not published; receipts/log hashes are derivative evidence, not signed attestations.

Initial launcher blocked after cluster start before DB/config/dependency creation; only own new cluster was interrupted/resumed using explicit executable paths/hidden process launch. Initial/restart logs retained. Optional pg_config diagnostic was blocked by host Application Control and was not bypassed; actual server log identifies17.11. No product assertions, timeout, runtime, schema or workflow changed. Fresh npm pending install-script notices retained; no blanket script approval used.

Repeat using the accepted reproduction guide on a fresh checkout at this candidate and the exact private environment snippet; same Node env-preload and sequential test commands above. Use the approved PR head if new audit/report files are needed, while verifying product inputs remain bound to7a98679. Stop only the resources created for the repetition; keep data and avoid shared/production DBs. Docker command correctness is covered by PR3 exact-example check, while its container runtime limitations remain unverified; PR4 does not rerun Docker/cloud.

## Selected author QA observations and automated support

The actual370 application and46 browser identities match every accepted catalog key; the existing23-requirement/66-AC bridge remains the source mapping. PASS here means the executed assertions held, not all final FR/NFR/independent acceptance. Selected suite paths below identify exact roles, steps, backend response/DB assertions and expected outcomes:

| Current source suite | Selected expected/actual assertion scope |
| --- | --- |
| [integration](../../tests/e2e/integration.spec.ts) | INT-UI-01 winner201/loser409/owner reconciliation; INT-UI-02 bounded200pagination/traversal/no overflow, both viewports |
| [quota](../../tests/e2e/daily-quota.spec.ts) | Thai-day2/2 rejection/next-day/identity and retry boundaries; author automated checks |
| [lifecycle](../../tests/e2e/registration-lifecycle.spec.ts) | S2-A-UI-01 cancel/reload/reactivate same row/owner/own/quota, actual persisted DB assertions |
| [capacity](../../tests/e2e/event-capacity.spec.ts) | Owner eligible capacity changes, lower bound/cutoff/role constraints and retained rows |
| [attendance](../../tests/e2e/attendance.spec.ts) | F06-UI01 checked-in/reload/report/DB, F06-UI02 future-disabled and Participant403/no writes |
| [UI review](../../tests/e2e/ui-review.spec.ts) | Existing LAB6-D1/D2 regressions, navigation, focus-to-main assertion, loading/empty/error/expired identity; not an exhaustive manual keyboard/screen-reader audit |

Four actual screenshots from this completed run were inspected by the author. This checks selected readable labels/state and visible wrapping only. CSS viewport differs from image pixel width under mobile device DPR. No independent tester, screen-reader result or manually executed keyboard test is inferred.

- CQA-V01 / F06-UI01/desktop / O1 / CSS width1440: expected Owner report and persisted roster readable; checked1/not0/100%. Actual: Attendance workshop, registered1, checked1, not0,100.00%, Confirmed/Checked in row visible; no visible truncation. **PASS_SELECTED_AUTHOR_OBSERVATION** [exact image](evidence/final-candidate/f06-attendance-desktop.png).
- CQA-V02 / F06-UI01/mobile / O1 / CSS width390: expected Owner report and roster adapt to390px viewport. Actual: Summary wraps into mobile layout; named row labels/email/Confirmed/Checked in visible; no visible clipping. **PASS_SELECTED_AUTHOR_OBSERVATION** [exact image](evidence/final-candidate/f06-attendance-mobile.png).
- CQA-V03 / S2-A-UI-01/desktop / P1 / CSS width1440: expected Cancelled own registration remains visible after reload alongside active booking. Actual: Confirmed and Cancelled cards retain registration IDs; cancelled guidance readable; cancel control only on eligible active card. **PASS_SELECTED_AUTHOR_OBSERVATION** [exact image](evidence/final-candidate/s2-cancelled-desktop.png).
- CQA-V04 / S2-A-UI-01/mobile / P1 / CSS width390: expected Cancelled/active history adapts to390px viewport. Actual: Long synthetic title and registration ID wrap; Confirmed/Cancelled and guidance visible without visible clipping. **PASS_SELECTED_AUTHOR_OBSERVATION** [exact image](evidence/final-candidate/s2-cancelled-mobile.png).

## Historical UAT and current independent acceptance

Recovered original #75 normal9/9PASS, #76 initial blind17cases/16PASS/1FAIL and later independent retest3/3PASS, with versions/testers/dates. Initial UAT-SP-02 failure and original Major/Minor classifications are preserved. Current candidate has21 proposed affected-journey cases, all NOT_VERIFIED with no invented actual/tester/date/decision. Historical CrustCraft participation is not confirmation of a new appointment. See the protocol for every case and recording fields.

## Defects, limitations and remaining debt

Severity below preserves original #76 labels. These are observed defects/evidence gaps, not invented product bugs or a claim that no other defect exists. Incomplete required behavior/acceptance is not relabeled technical debt. No separate design/implementation debt was established by these limited checks; broader team disposition remains pending.

### CQA-D01
- Kind/severity: historical defect / Major (original #76 classification)
- Behavior/affected: Blank location formerly caused500 / 3b2b7c3cbfef18753c3494ad7e8e6e9566ea85e3 reported in #76
- Status: **HISTORICAL_FIXED_RETESTED**
- Fix: Reviewed #77/#78/#79, release #80; retest version: da02edd0258aed2aaf6847f87577a717e8f533e9
- Evidence: [CQA-D01 source](https://github.com/PhraewaS/event-system/issues/76#issuecomment-7102627014)
- Current evidence: Existing LAB6-76-D1 application/browser assertions pass at candidate; not a new independent UAT decision
- Next action: Include CQA-UAT-02 independent current-version confirmation
- Responsible follow-up: team/feature owner; independent testers for actual acceptance/retests.

### CQA-D02
- Kind/severity: historical defect / Minor (original #76 classification)
- Behavior/affected: Long unbroken detail description overflowed horizontally / 3b2b7c3cbfef18753c3494ad7e8e6e9566ea85e3 reported in #76
- Status: **HISTORICAL_FIXED_RETESTED**
- Fix: Reviewed #77/#78/#79, release #80; retest version: da02edd0258aed2aaf6847f87577a717e8f533e9
- Evidence: [CQA-D02 source](https://github.com/PhraewaS/event-system/issues/76#issuecomment-7102627014)
- Current evidence: Existing LAB6-76-D2 application/browser assertions pass at candidate; selected image observations concern attendance/cancellation only
- Next action: CQA-UAT-10 current-version independent responsive confirmation
- Responsible follow-up: team/feature owner; independent testers for actual acceptance/retests.

### CQA-D03
- Kind/severity: known wording defect / Minor
- Behavior/affected: UI uses plural places left for remaining1 / 7a986794008beeebdc5759c2d3f52f1d38c7dd18
- Status: **OPEN_KNOWN_LIMITATION**
- Fix: none recorded; retest version: not recorded
- Evidence: [CQA-D03 source](https://github.com/PhraewaS/event-system/issues/76#issuecomment-7102627014)
- Current evidence: Source client/src/App.tsx contains unconditional places left; no fix in this documentation PR
- Next action: Team disposition and later reviewed wording fix/retest if required; not debt replacing missing functionality
- Responsible follow-up: team/feature owner; independent testers for actual acceptance/retests.

### CQA-L01
- Kind/severity: local tooling/evidence limitation / Unverified container route
- Behavior/affected: PR3 container seed/authenticated/reseed/restart not verified; project shutdown not confirmed / PR3 local Windows Docker session
- Status: **NOT_VERIFIED**
- Fix: Guide command corrected at d20b3c9; in-memory check is not runtime success; retest version: not recorded
- Evidence: [CQA-L01 source](https://github.com/PhraewaS/event-system/issues/114#issuecomment-7413640471)
- Current evidence: No Docker command rerun by PR4
- Next action: Separately record own-project cleanup/runtime checks on responsive engine before claiming that route
- Responsible follow-up: team/feature owner; independent testers for actual acceptance/retests.

## Product Definition of Done

| ID / area | Current disposition | Evidence / remaining action |
| --- | --- | --- |
| CQA-DOD-01 / behavior | **AUTOMATED_SUBSET_PASS** | 370application/46browser cases;23FR/BR/NFR and66AC mapping retained; not all final acceptance |
| CQA-DOD-02 / build_tests | **PASS** | Fresh lockfile/migrate/seed/build and completed sequential local suites |
| CQA-DOD-03 / review_integration | **PENDING** | PR4 independent review/teammate integration/post-merge checks not yet performed |
| CQA-DOD-04 / independent_acceptance | **NOT_VERIFIED** | 21 current-candidate cases await independent testers; historical75/76 not rebadged |
| CQA-DOD-05 / assessed_final_version | **INCOMPLETE** | Local QA commit selected, final release tag/main/image/revision not selected by this PR |
| CQA-DOD-06 / deployment_persistence | **NOT_VERIFIED** | New local repeat/restart passed; final live binding/coordinator/restart not executed |
| CQA-DOD-07 / documents_configuration | **PARTIAL** | PR1–3 accepted; candidate packet now prepared; final self-contained PDF/video/handoff pending |
| CQA-DOD-08 / defects_debt | **PARTIAL** | Actual historical/current limitations disclosed; final tester findings and disposition remain pending |

G01 remains assessed-version binding pending; G02 independent UAT pending; G03 local same-DB restart verified here but final deployed persistence pending; G04 selected browser/author image observations only; G05 new fresh host reproduction supports local candidate only, container/final-version route limited; G06 live binding/corrected coordinator not verified; G07 process/handoff/PDF/video incomplete. [Historical gap register](final-coverage-results.md#remaining-measurements-and-acceptance-gaps) is preserved. #9 F06-CLOSE-01–04 remains open.

## Two actual test excerpts (candidate source)

These are existing tests executed in the370-pass local run, not new RED/GREEN claims. Real PostgreSQL fixtures are migrated/seeded; actor helpers authenticate and supply CSRF, and tests check persisted domain state. For historical RED/GREEN and process limits see [quota implementation](../labs/lab-07/implementation-evidence.md) and [attendance review corrections](F-06-review102.md); current green runs do not recreate missing historical pre-code approval.

### L7-Q-API-01 / Q01,Q02 primary domain RED: third same-day registration is rejected without writes
Source [tests/daily-quota.test.ts](../../tests/daily-quota.test.ts) line53; actual source-case identity is included in local application fingerprint.
```ts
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
Source [tests/attendance.test.ts](../../tests/attendance.test.ts) line60; actual source-case identity is included in local application fingerprint.
```ts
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

## Reviewer audit and acceptance gate

From repository root (Python3.9+/Git; Windows may use py):
```sh
python docs/sprints/evidence/final-candidate/check_candidate.py --self-test
node docs/sprints/evidence/final-reproduction/check_guide_examples.mjs
```

Optional original local reconciliation when the retained sanitized log folder and original browser report are available:
```sh
python docs/sprints/evidence/final-candidate/check_candidate.py --self-test --local-log-dir /path/to/retained/logs --browser-report /path/to/e2e-results.json
```

Audit checks source inventory/case fingerprints/results/process exits, UAT/DoD non-acceptance, unchanged historical evidence, exact rendered UAT fields, screenshot hashes and local references. Optional mode verifies recorded raw-log hashes and original application/browser identities; default derivative consistency does not assert original runtime execution. Nothing connects to DB/cloud or runs product tests. Saved audit identifies mode explicitly.

Before closing #116/final QA: actual independent UAT/retests and agreed defect disposition are required, followed by reviewer approval, teammate staging merge and scoped post-merge checks. This packet may be reviewed while those work items remain pending; no green CI implies release authorization. New-head CI/source artifact, author re-review and workflow evidence belong in PR/Issue after they exist. Kanban status must reflect actual completed updates or a concrete pending-access limit. No assistant merge/auto-merge/main merge/deploy/activation or #9 closure.
