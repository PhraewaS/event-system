# Current candidate independent UAT protocol

Candidate `7a986794008beeebdc5759c2d3f52f1d38c7dd18` · Issue #116 · **NOT VERIFIED**. These21 cases are a proposed affected-journey protocol, not21 executed UAT results.

Independent testers must report their name/team/date, exact tested source and environment, steps and expected/actual, outcome, evidence and defect/retest versions. Historical CrustCraft testers are recorded below as historical identities; current participation/availability is unconfirmed. Local author/CI checks cannot fill these acceptance fields. Do not disclose credentials or use the current cloud URL as if it ran this staging commit.

## Historical evidence recovered from Issues

- [Normal round #75](https://github.com/PhraewaS/event-system/issues/75): Group04/CrustCraft; meebotsompurin-stack and poom2548;9/9PASS on `7c3f5d82ea72fcdd752c2bb7c049ddaebb63e617` /gather-00011-24v,22November2026 20:38:44–20:48:19+07; Accepted for Sprint1.
- [Blind test #76](https://github.com/PhraewaS/event-system/issues/76): local source `3b2b7c3cbfef18753c3494ad7e8e6e9566ea85e3` /localhost3106,23November2026 from08:11+07;17cases/16PASS/1FAIL. UAT-SP-02 found original Major location500 and Minor long-description overflow; this failure is preserved, not replaced by later green results.
- [Independent retest #76](https://github.com/PhraewaS/event-system/issues/76#issuecomment-7102627014): TH-035/CrustCraft; same testers;3/3PASS on `da02edd0258aed2aaf6847f87577a717e8f533e9` /gather-00012-7lx,23November2026 20:11:32–20:12:40+07; Accepted with documented minor limitations. #76-D1/D2 fixed, wording1 places left retained.
- #81/#8/#9 later developer/live checks support their stated versions but are not new cross-team final UAT. Search of issue titles/bodies and UAT/independent comments found no later independent current-candidate acceptance. This is a bounded repository search, not a claim no external record exists.

## Current cases and results

### CQA-UAT-01
- Origin: #75/UAT-01; roles: O1/V/P1
- Preconditions: Dedicated synthetic role accounts and case-specific events/Thai dates with known empty quota/capacity state; record fixture IDs and isolate/reset only operator-owned local test data before a case. Never assume previous cases left eligible state.
- Steps: Owner publishes future valid event; visitor finds it; participant reserves; owner reloads roster.
- Expected: Publish201/reserve201, same persisted event/registration, correct owner count and remaining places.
- Change/retest rationale: Quota/lifecycle/attendance integration changes warrant current-version confirmation.
- Tested candidate target: `7a986794008beeebdc5759c2d3f52f1d38c7dd18`
- Status: **NOT_VERIFIED**; actual/tester/team/date/evidence/retest version: **not recorded**.

### CQA-UAT-02
- Origin: #75/UAT-02 + #76/UAT-SP-01 + #76-D1/UAT-SP-02; roles: O1
- Preconditions: Dedicated synthetic role accounts and case-specific events/Thai dates with known empty quota/capacity state; record fixture IDs and isolate/reset only operator-owned local test data before a case. Never assume previous cases left eligible state.
- Steps: Try UI capacity0 and backend capacities0/-1/1.5/999999999/non-numeric, deadline after start and blank/whitespace location; verify no new event; correct fields, including deadline==start, and publish.
- Expected: HTML bound or backend400 as appropriate, field feedback and unchanged DB on rejection; valid publication201 including deadline==start.
- Change/retest rationale: Repeat prior validation defect regression; distinguish UI validation from backend request.
- Tested candidate target: `7a986794008beeebdc5759c2d3f52f1d38c7dd18`
- Status: **NOT_VERIFIED**; actual/tester/team/date/evidence/retest version: **not recorded**.

### CQA-UAT-03
- Origin: #75/UAT-03 + #76/UAT-SP-06(full); roles: P1/P2/O1
- Preconditions: Dedicated synthetic role accounts and case-specific events/Thai dates with known empty quota/capacity state; record fixture IDs and isolate/reset only operator-owned local test data before a case. Never assume previous cases left eligible state.
- Steps: Two participants load a one-place event and compete; inspect both outcomes/owner roster and repeat losing backend request while full.
- Expected: Exactly one new201, loser409 EVENT_FULL including direct API, one ACTIVE row, consistent winner/loser/owner screens.
- Change/retest rationale: Capacity and lifecycle now use ACTIVE counts; current-version independent retest required.
- Tested candidate target: `7a986794008beeebdc5759c2d3f52f1d38c7dd18`
- Status: **NOT_VERIFIED**; actual/tester/team/date/evidence/retest version: **not recorded**.

### CQA-UAT-04
- Origin: #75/UAT-04; roles: V/P2/O2/O1
- Preconditions: Dedicated synthetic role accounts and case-specific events/Thai dates with known empty quota/capacity state; record fixture IDs and isolate/reset only operator-owned local test data before a case. Never assume previous cases left eligible state.
- Steps: Attempt owner roster using visitor, wrong role and foreign owner; owner reads unchanged roster.
- Expected: 401/403/404 respectively, no private disclosure or domain mutation.
- Change/retest rationale: Recheck new roster/attendance paths as well as old private roster.
- Tested candidate target: `7a986794008beeebdc5759c2d3f52f1d38c7dd18`
- Status: **NOT_VERIFIED**; actual/tester/team/date/evidence/retest version: **not recorded**.

### CQA-UAT-05
- Origin: #75/UAT-05; roles: P1
- Preconditions: Dedicated synthetic role accounts and case-specific events/Thai dates with known empty quota/capacity state; record fixture IDs and isolate/reset only operator-owned local test data before a case. Never assume previous cases left eligible state.
- Steps: Save registration; sign out; open isolated context, sign in and retrieve saved registration.
- Expected: Logged-out private access denied; same IDs and current status survive re-login.
- Change/retest rationale: ACTIVE/CANCELLED state and own history changed after Sprint1.
- Tested candidate target: `7a986794008beeebdc5759c2d3f52f1d38c7dd18`
- Status: **NOT_VERIFIED**; actual/tester/team/date/evidence/retest version: **not recorded**.

### CQA-UAT-06
- Origin: #75/UAT-06 + #76/UAT-SP-06(closed); roles: P1/O1
- Preconditions: Dedicated synthetic role accounts and case-specific events/Thai dates with known empty quota/capacity state; record fixture IDs and isolate/reset only operator-owned local test data before a case. Never assume previous cases left eligible state.
- Steps: Observe event just before and after registration deadline; attempt direct backend reservation after cutoff.
- Expected: Closed/unavailable UI and409 REGISTRATION_CLOSED after server cutoff; no new registration.
- Change/retest rationale: Capacity editing/cancellation cutoff must agree with authoritative backend time.
- Tested candidate target: `7a986794008beeebdc5759c2d3f52f1d38c7dd18`
- Status: **NOT_VERIFIED**; actual/tester/team/date/evidence/retest version: **not recorded**.

### CQA-UAT-07
- Origin: #75/UAT-07; roles: V/P1
- Preconditions: Dedicated synthetic role accounts and case-specific events/Thai dates with known empty quota/capacity state; record fixture IDs and isolate/reset only operator-owned local test data before a case. Never assume previous cases left eligible state.
- Steps: Try wrong password and unknown email; compare generic response; sign in correctly.
- Expected: Both401 INVALID_CREDENTIALS with no enumeration; correct login200 and current identity.
- Change/retest rationale: Recheck session/CSRF handling with current lifecycle journeys.
- Tested candidate target: `7a986794008beeebdc5759c2d3f52f1d38c7dd18`
- Status: **NOT_VERIFIED**; actual/tester/team/date/evidence/retest version: **not recorded**.

### CQA-UAT-08
- Origin: #75/UAT-08; roles: P1/V
- Preconditions: Dedicated synthetic role accounts and case-specific events/Thai dates with known empty quota/capacity state; record fixture IDs and isolate/reset only operator-owned local test data before a case. Never assume previous cases left eligible state.
- Steps: Visit publish and attempt backend event creation as participant/visitor.
- Expected: No organizer form; backend403/401 and no created event.
- Change/retest rationale: Authentication/role restrictions remain required across all sprints.
- Tested candidate target: `7a986794008beeebdc5759c2d3f52f1d38c7dd18`
- Status: **NOT_VERIFIED**; actual/tester/team/date/evidence/retest version: **not recorded**.

### CQA-UAT-09
- Origin: #75/UAT-09; roles: P1/P2/V
- Preconditions: Dedicated synthetic role accounts and case-specific events/Thai dates with known empty quota/capacity state; record fixture IDs and isolate/reset only operator-owned local test data before a case. Never assume previous cases left eligible state.
- Steps: Read P1 saved registration as owner, another participant and visitor.
- Expected: 200/404/401 with no private disclosure and same persisted row.
- Change/retest rationale: Include active and cancelled personal history.
- Tested candidate target: `7a986794008beeebdc5759c2d3f52f1d38c7dd18`
- Status: **NOT_VERIFIED**; actual/tester/team/date/evidence/retest version: **not recorded**.

### CQA-UAT-10
- Origin: #76-D2; roles: O1/V
- Preconditions: Dedicated synthetic role accounts and case-specific events/Thai dates with known empty quota/capacity state; record fixture IDs and isolate/reset only operator-owned local test data before a case. Never assume previous cases left eligible state.
- Steps: Publish3000 unbroken description; inspect complete detail at1440 and390px.
- Expected: Text wraps/readable, document scrollWidth<=viewport, valid publish201.
- Change/retest rationale: Previously fixed overflow; recheck current responsive component layout.
- Tested candidate target: `7a986794008beeebdc5759c2d3f52f1d38c7dd18`
- Status: **NOT_VERIFIED**; actual/tester/team/date/evidence/retest version: **not recorded**.

### CQA-UAT-11
- Origin: CR-L7-01/Q01–Q05; roles: P1/P2
- Preconditions: Dedicated synthetic role accounts and case-specific events/Thai dates with known empty quota/capacity state; record fixture IDs and isolate/reset only operator-owned local test data before a case. Never assume previous cases left eligible state.
- Steps: Create3 events sharing Thai start date and one next-day event; reserve2, try third, then next day and separate participant.
- Expected: Third same-day409 DAILY_REGISTRATION_LIMIT with no writes; next day and P2 separate quota; UI reflects2/2.
- Change/retest rationale: New quota behavior not independently accepted by #75/#76.
- Tested candidate target: `7a986794008beeebdc5759c2d3f52f1d38c7dd18`
- Status: **NOT_VERIFIED**; actual/tester/team/date/evidence/retest version: **not recorded**.

### CQA-UAT-12
- Origin: F05A lifecycle; roles: P1/O1
- Preconditions: Dedicated synthetic role accounts and case-specific events/Thai dates with known empty quota/capacity state; record fixture IDs and isolate/reset only operator-owned local test data before a case. Never assume previous cases left eligible state.
- Steps: Reserve, cancel, reload cancelled history; reactivate while eligible; compare IDs/created_at and owner count/quota.
- Expected: Cancel200, CANCELLED releases ACTIVE place/quota; reactivation200 same row, owner/own/quota reconcile.
- Change/retest rationale: New cancellation/reactivation beyond Sprint1 UAT.
- Tested candidate target: `7a986794008beeebdc5759c2d3f52f1d38c7dd18`
- Status: **NOT_VERIFIED**; actual/tester/team/date/evidence/retest version: **not recorded**.

### CQA-UAT-13
- Origin: F05B capacity; roles: O1/O2/P1
- Preconditions: Dedicated synthetic role accounts and case-specific events/Thai dates with known empty quota/capacity state; record fixture IDs and isolate/reset only operator-owned local test data before a case. Never assume previous cases left eligible state.
- Steps: Owner changes eligible capacity; try below ACTIVE count, foreign owner and post-cutoff edit.
- Expected: Valid update persists; below-count409, foreign404, wrongrole403/cutoff409 without writes.
- Change/retest rationale: New owner capacity workflow beyond prior UAT.
- Tested candidate target: `7a986794008beeebdc5759c2d3f52f1d38c7dd18`
- Status: **NOT_VERIFIED**; actual/tester/team/date/evidence/retest version: **not recorded**.

### CQA-UAT-14
- Origin: F06-AC01/02/05/07; roles: O1
- Preconditions: Dedicated synthetic role accounts and case-specific events/Thai dates with known empty quota/capacity state; record fixture IDs and isolate/reset only operator-owned local test data before a case. Never assume previous cases left eligible state.
- Steps: On started synthetic event with ACTIVE registration, check in, reload report; repeat check-in and compare saved actor/time.
- Expected: Check-in200, persisted first actor/time stable, registered/checked/not/percent correct; no duplicate row.
- Change/retest rationale: Attendance introduced after prior independent acceptance.
- Tested candidate target: `7a986794008beeebdc5759c2d3f52f1d38c7dd18`
- Status: **NOT_VERIFIED**; actual/tester/team/date/evidence/retest version: **not recorded**.

### CQA-UAT-15
- Origin: F06-AC03/04; roles: V/P1/O2/O1
- Preconditions: Dedicated synthetic role accounts and case-specific events/Thai dates with known empty quota/capacity state; record fixture IDs and isolate/reset only operator-owned local test data before a case. Never assume previous cases left eligible state.
- Steps: Try private report/check-in as visitor, participant, foreign owner; owner tries future and cancelled registrations.
- Expected: 401/403/404 role/ownership denials;409 future/cancelled, no attendance change.
- Change/retest rationale: New attendance negative access and business rules require independent retest.
- Tested candidate target: `7a986794008beeebdc5759c2d3f52f1d38c7dd18`
- Status: **NOT_VERIFIED**; actual/tester/team/date/evidence/retest version: **not recorded**.

### CQA-UAT-16
- Origin: NFR03 / affected responsive QA; roles: O1/P1/V
- Preconditions: Dedicated synthetic role accounts and case-specific events/Thai dates with known empty quota/capacity state; record fixture IDs and isolate/reset only operator-owned local test data before a case. Never assume previous cases left eligible state.
- Steps: At1440/390px inspect selected quota/lifecycle/capacity/attendance/loading/error/empty states; navigate login and key actions by keyboard.
- Expected: No horizontal page overflow, observable labels/status/errors and usable focus; record actual viewport and keyboard observations.
- Change/retest rationale: Automated viewports/focus checks are support, not exhaustive accessibility or independent manual UAT.
- Tested candidate target: `7a986794008beeebdc5759c2d3f52f1d38c7dd18`
- Status: **NOT_VERIFIED**; actual/tester/team/date/evidence/retest version: **not recorded**.

### CQA-UAT-17
- Origin: #76/UAT-SP-03; roles: O1/P1/V
- Preconditions: Dedicated synthetic role accounts and case-specific events/Thai dates with known empty quota/capacity state; record fixture IDs and isolate/reset only operator-owned local test data before a case. Never assume previous cases left eligible state.
- Steps: Try empty payload, invalid date, malformed UUID and well-formed missing UUID on relevant endpoints.
- Expected: Validation400 and missing404 as contracted, generic safe errors, no new or changed domain rows.
- Change/retest rationale: Keep strict validation on new lifecycle/capacity/attendance routes.
- Tested candidate target: `7a986794008beeebdc5759c2d3f52f1d38c7dd18`
- Status: **NOT_VERIFIED**; actual/tester/team/date/evidence/retest version: **not recorded**.

### CQA-UAT-18
- Origin: #76/UAT-SP-04; roles: O1/O2/P1/P2/V
- Preconditions: Dedicated synthetic role accounts and case-specific events/Thai dates with known empty quota/capacity state; record fixture IDs and isolate/reset only operator-owned local test data before a case. Never assume previous cases left eligible state.
- Steps: Exercise backend role/ownership protections and missing/invalid CSRF on event and current lifecycle/capacity/check-in mutations.
- Expected: 401/403/404 scope denials, CSRF_INVALID where specified, own-only history and no denied domain writes.
- Change/retest rationale: New protected mutations require current-version independent access checks.
- Tested candidate target: `7a986794008beeebdc5759c2d3f52f1d38c7dd18`
- Status: **NOT_VERIFIED**; actual/tester/team/date/evidence/retest version: **not recorded**.

### CQA-UAT-19
- Origin: #76/UAT-SP-05; roles: P1/O1
- Preconditions: Dedicated synthetic role accounts and case-specific events/Thai dates with known empty quota/capacity state; record fixture IDs and isolate/reset only operator-owned local test data before a case. Never assume previous cases left eligible state.
- Steps: Repeat same-user ACTIVE reservation sequentially and concurrently on an eligible event; inspect IDs and ACTIVE count.
- Expected: First201, duplicate409 DUPLICATE_REGISTRATION, exactly one row/place; cancelled reactivation is separate CQA-UAT-12.
- Change/retest rationale: ACTIVE/CANCELLED lifecycle changes must not weaken duplicate/concurrency controls.
- Tested candidate target: `7a986794008beeebdc5759c2d3f52f1d38c7dd18`
- Status: **NOT_VERIFIED**; actual/tester/team/date/evidence/retest version: **not recorded**.

### CQA-UAT-20
- Origin: #76/UAT-SP-07; roles: V/O1/P1
- Preconditions: Dedicated synthetic role accounts and case-specific events/Thai dates with known empty quota/capacity state; record fixture IDs and isolate/reset only operator-owned local test data before a case. Never assume previous cases left eligible state.
- Steps: Try literal XSS/SQL-like search text, open filter, invalid negative/non-numeric pagination and limit above200; follow continuation.
- Expected: Safe literal response/no script execution, filter correct, invalid pagination400, bounded lists<=200 and complete scoped traversal.
- Change/retest rationale: Preserve original bounded pagination and new scoped roster/history behavior.
- Tested candidate target: `7a986794008beeebdc5759c2d3f52f1d38c7dd18`
- Status: **NOT_VERIFIED**; actual/tester/team/date/evidence/retest version: **not recorded**.

### CQA-UAT-21
- Origin: #76/UAT-SP-08; roles: O1/P1/V
- Preconditions: Dedicated synthetic role accounts and case-specific events/Thai dates with known empty quota/capacity state; record fixture IDs and isolate/reset only operator-owned local test data before a case. Never assume previous cases left eligible state.
- Steps: Sign out, try previous authenticated API reads, then switch role/account in SPA including outstanding quota response.
- Expected: Old identity invalidated401; correct new role/navigation/data, stale response cannot reveal old account data or sign out new user.
- Change/retest rationale: Quota/identity generation guards changed after initial Sprint1 acceptance.
- Tested candidate target: `7a986794008beeebdc5759c2d3f52f1d38c7dd18`
- Status: **NOT_VERIFIED**; actual/tester/team/date/evidence/retest version: **not recorded**.

## Capture and safety

Use isolated synthetic accounts handed off privately, recorded approved source and explicitly agreed environment. Record actual rejected backend responses and persisted IDs/counts as well as UI observations. Do not run seed/fence/activation on shared or production data, and do not execute cloud restart/deploy from this packet. Cross-team testing must be performed by the actual independent testers. Failed cases get defect IDs, severity/affected versions and actual fix/retest evidence; do not overwrite original failures. No independent acceptance decision exists for this candidate yet.

Fixture preparation is a gate, not an assumed seed outcome. For CQA-UAT-14/15, an operator can publish a near-future event through the normal isolated UI, register two synthetic participants while open, cancel one before deadline, observe the future-event check-in denial, then wait for the real event start and inspect ACTIVE versus CANCELLED behavior. Record actual start/deadline/IDs and server outcomes; do not change the system clock or shared/production DB rows. The generic seed alone does not establish this started/cancelled fixture. If suitable fixtures or independent tester availability are missing, record BLOCKED/NOT_VERIFIED with the cause. This packet records no scheduled or completed independent session.
