# Part C - Requirements and verification traceability [20 points]

## C1. Final integrated specification and design

The complete integrated SRS/feature inventory/System SDS is embedded in APP-01, with Sprint1's complete baseline/contracts in APP-02, accepted quota change and every feature/operational contract/AC/STS in the following appendices. Later lifecycle/ACTIVE-only quota, owner capacity and F06 attendance contracts extend the original S1 model. Historical proposal/status text is preserved as a source snapshot, not a current implementation claim. This PartC synopsis and PartD disposition govern the report's current status; no requirement is silently removed.

Current actors are Participant, owning Organizer, foreign Organizer and anonymous caller. Express owns identity/role/ownership, CSRF and authoritative transaction rules; React menus do not grant access. PostgreSQL persists users/events/registrations/server sessions; participant/event pair is unique, lifecycle keeps ID/createdAt, registration/capacity operations serialize through locks and recheck DB time. ACTIVE counts drive seats/quota/reports; check-in preserves first actor/time. Cookie-session state, migrations001-004, Node24/React/Express/PostgreSQL17 and current disabled deployment guard are specified in the source appendices.

<figure><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 780 205" role="img" aria-label="Current React Express PostgreSQL architecture"><rect x="5" y="20" width="205" height="130" rx="8" fill="#e0eeed" stroke="#154f53"/><rect x="285" y="20" width="205" height="130" rx="8" fill="#e0eeed" stroke="#154f53"/><rect x="565" y="20" width="205" height="130" rx="8" fill="#e0eeed" stroke="#154f53"/><path d="M211 83H282 M490 83H562" stroke="#17617a" stroke-width="4"/><text x="107" y="48" text-anchor="middle" font-size="19">React browser</text><text x="107" y="78" text-anchor="middle" font-size="15">Role UI / private history</text><text x="107" y="104" text-anchor="middle" font-size="15">CSRF + session cookie</text><text x="387" y="48" text-anchor="middle" font-size="19">Express API</text><text x="387" y="78" text-anchor="middle" font-size="15">Auth / role / ownership</text><text x="387" y="104" text-anchor="middle" font-size="15">Transactions / DB time</text><text x="667" y="48" text-anchor="middle" font-size="19">PostgreSQL17</text><text x="667" y="78" text-anchor="middle" font-size="15">Durable state + sessions</text><text x="667" y="104" text-anchor="middle" font-size="15">Unique participant/event</text><text x="390" y="187" text-anchor="middle" font-size="15">Cloud Run recorded image / lifecycle flag is version-bound; current readback remains unverified.</text></svg><figcaption>Current integrated design synopsis; complete entity/API/transaction contracts follow in the source appendices.</figcaption></figure>

## C2. Current requirement-result bridge

The following23 FR/BR/importantNFR entries retain every ID in the accepted coverage packet. All66 AC mappings and416 application/browser case records appear in the full appendices. Case IDs map to exact files/titles there. Latest source-bound automated verification: assessed main CI48786127128 atd3911aa and actual staging CI48804189195 atd5d153b; runtime/test inputs113 and application/browser identities agree. Historical fe01465/run47316993379 cells are retained unchanged in source appendices; they are not falsely relabeled as new executions.

**PASS below means listed executable assertions passed, not every final acceptance outcome.** Final deployed/restart/independent scope limits remain explicit; no new latency/throughput target is invented.

### FR-01 - Seeded login/logout/current identity; durable server session and CSRF

AC/target: AC-01, AC-02, AC-03. Preconditions: Synthetic Participant/Organizer, invalid/expired/revoked sessions, fresh app/pool.

Expected: Valid identity survives recreation; logout/expiry revoke; spoofed role/CSRF/credentials denied

Actual: **PASS_FOR_LISTED_ASSERTIONS** at assessed main d3911aa/run48786127128 and unchanged-source actual staging d5d153b/run48804189195. Case inventory: APP-001, APP-002, APP-003, APP-228, APP-229, APP-230, APP-231, APP-232, APP-233, APP-249, APP-250, APP-251, APP-252, APP-253, APP-254, APP-255, APP-256, APP-257, APP-317, APP-318, APP-319, UI-038, UI-044. Exact file/title assertions and expected basis are embedded in the full catalog. Overall final acceptance: **INCOMPLETE** where final deployed/independent/restart requirements remain; historical gap IDs G01, G02 retain their original capture context, while current dispositions are in PartD.

### FR-02 - Organizer publishes validated owned event

AC/target: AC-04, AC-05, AC-PUB-01. Preconditions: Owner/other roles; valid bounds and malformed/blank/offset payloads.

Expected: Valid publish persists owner from session; invalid publication has field/domain errors and no write

Actual: **PASS_FOR_LISTED_ASSERTIONS** at assessed main d3911aa/run48786127128 and unchanged-source actual staging d5d153b/run48804189195. Case inventory: APP-004, APP-005, APP-006, APP-007, APP-008, APP-009, APP-010, APP-011, APP-012, APP-013, APP-014, UI-035, UI-037, UI-039, UI-041, UI-043, UI-045. Exact file/title assertions and expected basis are embedded in the full catalog. Overall final acceptance: **INCOMPLETE** where final deployed/independent/restart requirements remain; historical gap IDs G01, G02 retain their original capture context, while current dispositions are in PartD.

### FR-03 - Public discovery/detail with ACTIVE count and open state

AC/target: AC-PUB-01, AC-06, S2-A-11, S2-B-08. Preconditions: Anonymous/owner/Participant; ACTIVE/CANCELLED and >200 events.

Expected: Public pages contain permitted fields, complete pagination and authoritative ACTIVE counts

Actual: **PASS_FOR_LISTED_ASSERTIONS** at assessed main d3911aa/run48786127128 and unchanged-source actual staging d5d153b/run48804189195. Case inventory: APP-012, APP-129, UI-017, UI-020, UI-024, UI-026, UI-039, UI-045. Exact file/title assertions and expected basis are embedded in the full catalog. Overall final acceptance: **INCOMPLETE** where final deployed/independent/restart requirements remain; historical gap IDs G01, G02 retain their original capture context, while current dispositions are in PartD.

### FR-04 - Private persistent reservation and domain constraints including reactivation

AC/target: AC-06, AC-07, AC-08, AC-09, S2-A-05, S2-A-06, S2-A-09, AC-L7-Q01, AC-L7-Q02, AC-L7-Q08. Preconditions: Participant; open/full/closed/duplicate/cancelled/quota fixtures; competing pools.

Expected: New201/reactivate200 same row; persistence/ownership; duplicate→deadline→capacity→quota; rejected writes absent

Actual: **PASS_FOR_LISTED_ASSERTIONS** at assessed main d3911aa/run48786127128 and unchanged-source actual staging d5d153b/run48804189195. Case inventory: APP-015, APP-016, APP-017, APP-018, APP-019, APP-020, APP-021, APP-022, APP-043, APP-119, APP-120, APP-121, APP-122, APP-123, APP-124, APP-125, APP-126, APP-127, APP-128, APP-129, APP-130, APP-131, APP-132, APP-133, APP-134, APP-135, APP-136, APP-137, APP-138, APP-139, UI-023, UI-025. Exact file/title assertions and expected basis are embedded in the full catalog. Overall final acceptance: **INCOMPLETE** where final deployed/independent/restart requirements remain; historical gap IDs G01, G02 retain their original capture context, while current dispositions are in PartD.

### FR-05 - Owned event list/detail and private ACTIVE roster/attendance state

AC/target: AC-10, AC-11, S2-A-11, F06-AC04, F06-AC05, F06-AC07. Preconditions: Owner and foreign organizer; private roster/attendance; pagination.

Expected: Only owner reads correct persisted roster/counts/eligibility; foreign/absent private records denied

Actual: **PASS_FOR_LISTED_ASSERTIONS** at assessed main d3911aa/run48786127128 and unchanged-source actual staging d5d153b/run48804189195. Case inventory: APP-023, APP-024, APP-025, APP-026, APP-027, APP-028, APP-129, APP-219, APP-224, APP-226, UI-001, UI-002, UI-003, UI-004, UI-037, UI-043. Exact file/title assertions and expected basis are embedded in the full catalog. Overall final acceptance: **INCOMPLETE** where final deployed/independent/restart requirements remain; historical gap IDs G01, G02 retain their original capture context, while current dispositions are in PartD.

### FR-06 - Own lifecycle changes and owner capacity with consistent allocations

AC/target: S2-A-01, S2-A-02, S2-A-03, S2-A-04, S2-A-05, S2-A-06, S2-A-07, S2-A-08, S2-A-09, S2-A-10, S2-A-11, S2-A-12, S2-B-01, S2-B-02, S2-B-03, S2-B-04, S2-B-05, S2-B-06, S2-B-07, S2-B-08, S2-B-09. Preconditions: Lifecycle true/false; own/foreign records; deadline waits; new pools/upgrade; both viewports.

Expected: Idempotent cancellation/reactivation and legal capacity changes preserve IDs, ACTIVE quota/counts and serialized invariants

Actual: **PASS_FOR_LISTED_ASSERTIONS** at assessed main d3911aa/run48786127128 and unchanged-source actual staging d5d153b/run48804189195. Case inventory: APP-029, APP-030, APP-031, APP-032, APP-033, APP-034, APP-035, APP-036, APP-037, APP-038, APP-039, APP-040, APP-041, APP-042, APP-043, APP-119, APP-120, APP-121, APP-122, APP-123, APP-124, APP-125, APP-126, APP-127, APP-128, APP-129, APP-234, APP-235, APP-236, APP-350, APP-351, APP-366, APP-367, APP-368, APP-369, UI-017, UI-018, UI-019, UI-020, UI-021, UI-022, UI-027, UI-028, UI-029, UI-030, UI-031, UI-032, UI-033, UI-034. Exact file/title assertions and expected basis are embedded in the full catalog. Overall final acceptance: **INCOMPLETE** where final deployed/independent/restart requirements remain; historical gap IDs G01, G02, G03, G06 retain their original capture context, while current dispositions are in PartD.

### FR-07 - Owner check-in and attendance reporting

AC/target: F06-AC01, F06-AC02, F06-AC03, F06-AC04, F06-AC05, F06-AC06, F06-AC07. Preconditions: Owner/foreign roles; started/future; ACTIVE/CANCELLED; upgrade003→004.

Expected: First mark persists actor/time; repeat unchanged; precise start eligibility; private ACTIVE totals and UI reload

Actual: **PASS_FOR_LISTED_ASSERTIONS** at assessed main d3911aa/run48786127128 and unchanged-source actual staging d5d153b/run48804189195. Case inventory: APP-218, APP-219, APP-220, APP-221, APP-222, APP-223, APP-224, APP-225, APP-226, APP-227, APP-320, UI-001, UI-002, UI-003, UI-004. Exact file/title assertions and expected basis are embedded in the full catalog. Overall final acceptance: **INCOMPLETE** where final deployed/independent/restart requirements remain; historical gap IDs G01, G02, G03 retain their original capture context, while current dispositions are in PartD.

### BR-01 - Capacity integer1–1,000,000; ACTIVE allocation never oversubscribes

AC/target: AC-05, AC-08, S2-B-01, S2-B-03, S2-B-04, S2-B-07. Preconditions: Bounds/equal/full; competing registration and capacity/lifecycle schedules.

Expected: Bounds and lower limit enforced; legal serialized outcomes keep ACTIVE≤capacity

Actual: **PASS_FOR_LISTED_ASSERTIONS** at assessed main d3911aa/run48786127128 and unchanged-source actual staging d5d153b/run48804189195. Case inventory: APP-014, APP-017, APP-021, APP-030, APP-031, APP-032, APP-035, APP-036, APP-037, APP-038, APP-039, APP-040, APP-041, APP-365, APP-366, UI-023, UI-025. Exact file/title assertions and expected basis are embedded in the full catalog. Overall final acceptance: **INCOMPLETE** where final deployed/independent/restart requirements remain; historical gap IDs G01, G02 retain their original capture context, while current dispositions are in PartD.

### BR-02 - Unique participant/event; ACTIVE duplicate409; CANCELLED reuses row

AC/target: AC-07, S2-A-05, S2-A-06, S2-A-09. Preconditions: Existing ACTIVE/CANCELLED pair; concurrent mutation.

Expected: One row; duplicate rejected; reactivation preserves ID/createdAt and concurrent repeats serialize

Actual: **PASS_FOR_LISTED_ASSERTIONS** at assessed main d3911aa/run48786127128 and unchanged-source actual staging d5d153b/run48804189195. Case inventory: APP-016, APP-123, APP-124, APP-127, APP-234, APP-235, APP-236, UI-027, UI-031. Exact file/title assertions and expected basis are embedded in the full catalog. Overall final acceptance: **INCOMPLETE** where final deployed/independent/restart requirements remain; historical gap IDs G01, G02 retain their original capture context, while current dispositions are in PartD.

### BR-03 - Future qualified publication; DB time cutoff after locks

AC/target: AC-05, AC-07, S2-A-04, S2-A-06, S2-B-05. Preconditions: Offset inputs; deadline equality and real lock waits.

Expected: Publish order/time valid; register/reactivate/cancel/capacity respect authoritative deadline after lock

Actual: **PASS_FOR_LISTED_ASSERTIONS** at assessed main d3911aa/run48786127128 and unchanged-source actual staging d5d153b/run48804189195. Case inventory: APP-004, APP-012, APP-013, APP-014, APP-021, APP-033, APP-042, APP-122, APP-124, APP-128, APP-362, APP-363, APP-364, APP-365, APP-367, APP-368. Exact file/title assertions and expected basis are embedded in the full catalog. Overall final acceptance: **INCOMPLETE** where final deployed/independent/restart requirements remain; historical gap IDs G01, G02 retain their original capture context, while current dispositions are in PartD.

### BR-04 - Backend identity/role/ownership is authoritative

AC/target: AC-03, AC-04, AC-09, AC-10, S2-A-08, S2-B-06, F06-AC04. Preconditions: Visitor, wrong role, changed/deleted user, foreign object, spoofed identity/CSRF.

Expected: Denials enforced by API independent of hidden UI; no private leak or unauthorized write

Actual: **PASS_FOR_LISTED_ASSERTIONS** at assessed main d3911aa/run48786127128 and unchanged-source actual staging d5d153b/run48804189195. Case inventory: APP-003, APP-019, APP-025, APP-034, APP-126, APP-224, APP-225, APP-228, APP-229, APP-230, APP-231, APP-232, APP-233, UI-038, UI-044. Exact file/title assertions and expected basis are embedded in the full catalog. Overall final acceptance: **INCOMPLETE** where final deployed/independent/restart requirements remain; historical gap IDs G01, G02 retain their original capture context, while current dispositions are in PartD.

### BR-05 - Own ACTIVE cancellation before cutoff; repeat cancellation unchanged

AC/target: S2-A-02, S2-A-03, S2-A-04, S2-A-08. Preconditions: Lifecycle enabled/disabled; ACTIVE/CANCELLED, before/after cutoff, foreign ID.

Expected: First cancellation releases allocation; already CANCELLED returns200 unchanged even after cutoff/gatefalse

Actual: **PASS_FOR_LISTED_ASSERTIONS** at assessed main d3911aa/run48786127128 and unchanged-source actual staging d5d153b/run48804189195. Case inventory: APP-119, APP-120, APP-121, APP-122, APP-126, APP-128, APP-368, UI-027, UI-028, UI-029, UI-030, UI-031, UI-032, UI-033, UI-034. Exact file/title assertions and expected basis are embedded in the full catalog. Overall final acceptance: **INCOMPLETE** where final deployed/independent/restart requirements remain; historical gap IDs G01, G02 retain their original capture context, while current dispositions are in PartD.

### BR-06 - Eligible reactivation reuses row and rechecks ACTIVE allocations

AC/target: S2-A-05, S2-A-06, S2-A-07, S2-A-09, S2-A-11. Preconditions: CANCELLED with eligible/ineligible domain state; gatefalse; legacy quota.

Expected: Same ID/createdAt, new registeredAt, NULL cancelledAt; reject/no write when disabled or ineligible

Actual: **PASS_FOR_LISTED_ASSERTIONS** at assessed main d3911aa/run48786127128 and unchanged-source actual staging d5d153b/run48804189195. Case inventory: APP-123, APP-124, APP-125, APP-127, APP-129, APP-236, UI-027, UI-031. Exact file/title assertions and expected basis are embedded in the full catalog. Overall final acceptance: **INCOMPLETE** where final deployed/independent/restart requirements remain; historical gap IDs G01, G02 retain their original capture context, while current dispositions are in PartD.

### BR-07 - Owner capacity before deadline, ≥ACTIVE, serialized allocation

AC/target: S2-B-01, S2-B-02, S2-B-03, S2-B-04, S2-B-05, S2-B-06, S2-B-07, S2-B-08, S2-B-09. Preconditions: Owner/foreign; no-op/equal/lower limit; cutoff wait; all6 serial schedules.

Expected: Persist permitted value; reject lower/late/unauthorized without writes; do not change quota/history

Actual: **PASS_FOR_LISTED_ASSERTIONS** at assessed main d3911aa/run48786127128 and unchanged-source actual staging d5d153b/run48804189195. Case inventory: APP-029, APP-030, APP-031, APP-032, APP-033, APP-034, APP-035, APP-036, APP-037, APP-038, APP-039, APP-040, APP-041, APP-042, APP-043, APP-366, APP-367, UI-017, UI-018, UI-019, UI-020, UI-021, UI-022. Exact file/title assertions and expected basis are embedded in the full catalog. Overall final acceptance: **INCOMPLETE** where final deployed/independent/restart requirements remain; historical gap IDs G01, G02 retain their original capture context, while current dispositions are in PartD.

### BR-08 - Owner checks in ACTIVE at/after DB start; repeat preserves first mark

AC/target: F06-AC01, F06-AC02, F06-AC03. Preconditions: Before/equal/after start by microseconds; CANCELLED; repeated/concurrent owner.

Expected: 200 first mark/repeat unchanged; premature/cancelled409; seats/quota unchanged

Actual: **PASS_FOR_LISTED_ASSERTIONS** at assessed main d3911aa/run48786127128 and unchanged-source actual staging d5d153b/run48804189195. Case inventory: APP-218, APP-220, APP-221, APP-222, APP-223, UI-001, UI-002, UI-003, UI-004. Exact file/title assertions and expected basis are embedded in the full catalog. Overall final acceptance: **INCOMPLETE** where final deployed/independent/restart requirements remain; historical gap IDs G01, G02 retain their original capture context, while current dispositions are in PartD.

### BR-09 - Private ACTIVE report; rounded2 decimals; zero denominator; one snapshot

AC/target: F06-AC05. Preconditions: 3 ACTIVE/1 checked plus CANCELLED; then2 checked; empty event.

Expected: 3/1/2/33.33 then66.67; empty0/0/0/0; caller scoped. Single aggregate statement is source-inspected, not a separate runtime isolation proof

Actual: **PASS_FOR_LISTED_ASSERTIONS** at assessed main d3911aa/run48786127128 and unchanged-source actual staging d5d153b/run48804189195. Case inventory: APP-219, APP-224, APP-226, UI-001, UI-003. Exact file/title assertions and expected basis are embedded in the full catalog. Overall final acceptance: **INCOMPLETE** where final deployed/independent/restart requirements remain; historical gap IDs G01, G02 retain their original capture context, while current dispositions are in PartD.

### BR-10 - Stored owner scoping; no public roster/report;401/403/404

AC/target: AC-09, AC-10, S2-A-08, S2-B-06, F06-AC04. Preconditions: Anonymous/wrong-role/foreign owner/absent object; mutation snapshots.

Expected: Private denials indistinguishable where contracted; no foreign data or forbidden mutation

Actual: **PASS_FOR_LISTED_ASSERTIONS** at assessed main d3911aa/run48786127128 and unchanged-source actual staging d5d153b/run48804189195. Case inventory: APP-018, APP-019, APP-025, APP-026, APP-027, APP-028, APP-034, APP-126, APP-224, APP-225, UI-002, UI-004. Exact file/title assertions and expected basis are embedded in the full catalog. Overall final acceptance: **INCOMPLETE** where final deployed/independent/restart requirements remain; historical gap IDs G01, G02 retain their original capture context, while current dispositions are in PartD.

### BR-11 - ≤2 ACTIVE per Participant/event-start Thai day; legacy rows retained

AC/target: AC-L7-Q01, AC-L7-Q02, AC-L7-Q03, AC-L7-Q04, AC-L7-Q05, AC-L7-Q06, AC-L7-Q07, AC-L7-Q08, AC-L7-Q09, AC-L7-Q10, AC-L7-Q11, AC-L7-Q12, AC-L7-Q13, AC-L7-Q14, S2-A-07, S2-A-09. Preconditions: Thai midnight/offsets; identities/dates; >200/legacy>2; competing pools; client identity race.

Expected: Third eligible activation409/no writes; cancel frees quota; reactivate rechecks; all rows counted; old identities never overwrite current UI

Actual: **PASS_FOR_LISTED_ASSERTIONS** at assessed main d3911aa/run48786127128 and unchanged-source actual staging d5d153b/run48804189195. Case inventory: APP-120, APP-125, APP-126, APP-127, APP-129, APP-130, APP-131, APP-132, APP-133, APP-134, APP-135, APP-136, APP-137, APP-138, APP-139, APP-254, APP-255, APP-256, APP-257, APP-357, APP-358, APP-359, UI-005, UI-006, UI-007, UI-008, UI-009, UI-010, UI-011, UI-012, UI-013, UI-014, UI-015, UI-016. Exact file/title assertions and expected basis are embedded in the full catalog. Overall final acceptance: **INCOMPLETE** where final deployed/independent/restart requirements remain; historical gap IDs G01, G02, G07 retain their original capture context, while current dispositions are in PartD.

### NFR-01 - Committed state survives fresh app/pool/restart using same durable DB

AC/target: AC-FOUND-01, AC-02, AC-06, S2-A-01, S2-B-09, F06-AC01, F06-AC06. Preconditions: Disposable real PostgreSQL; recreate app/pool; populated upgrade; reload.

Expected: Listed API/upgrade/reload tests retain sessions/domain/attendance. Final actual app restart/persistence measurement remains missing

Actual: **PASS_FOR_LISTED_ASSERTIONS** at assessed main d3911aa/run48786127128 and unchanged-source actual staging d5d153b/run48804189195. Case inventory: APP-002, APP-015, APP-043, APP-218, APP-233, APP-234, APP-235, APP-236, APP-320, APP-361, UI-001, UI-003. Exact file/title assertions and expected basis are embedded in the full catalog. Overall final acceptance: **INCOMPLETE** where final deployed/independent/restart requirements remain; historical gap IDs G01, G03, G06 retain their original capture context, while current dispositions are in PartD.

### NFR-02 - Auth/role/ownership negatives and real PostgreSQL state/concurrency

AC/target: AC-03, AC-07, AC-08, AC-09, AC-10, S2-A-08, S2-A-09, S2-B-06, S2-B-07, F06-AC02, F06-AC04. Preconditions: Independent pools and role accounts, barriers/observed locks, exact before/after snapshots.

Expected: Critical negative/domain/concurrency checks PASS in isolated DB; no assertion that all possible security attacks are tested

Actual: **PASS_FOR_LISTED_ASSERTIONS** at assessed main d3911aa/run48786127128 and unchanged-source actual staging d5d153b/run48804189195. Case inventory: APP-019, APP-020, APP-021, APP-022, APP-025, APP-026, APP-027, APP-028, APP-029, APP-030, APP-031, APP-032, APP-033, APP-034, APP-035, APP-036, APP-037, APP-038, APP-039, APP-040, APP-041, APP-042, APP-043, APP-119, APP-120, APP-121, APP-122, APP-123, APP-124, APP-125, APP-126, APP-127, APP-128, APP-129, APP-130, APP-131, APP-132, APP-133, APP-134, APP-135, APP-136, APP-137, APP-138, APP-139, APP-218, APP-219, APP-220, APP-221, APP-222, APP-223, APP-224, APP-225, APP-226, APP-227, APP-228, APP-229, APP-230, APP-231, APP-232, APP-233, APP-317, APP-318, APP-319. Exact file/title assertions and expected basis are embedded in the full catalog. Overall final acceptance: **INCOMPLETE** where final deployed/independent/restart requirements remain; historical gap IDs G01, G02 retain their original capture context, while current dispositions are in PartD.

### NFR-03 - 390/1440 critical journeys; readable/status/loading/error/busy labels

AC/target: AC-12-01, AC-12-02, AC-12-03, AC-12-04, AC-12-05, AC-12-06, AC-12-07, AC-12-08, AC-VER-02, AC-VER-03, S2-A-10, S2-B-08, F06-AC07, AC-L7-Q13. Preconditions: Chromium desktop1440×1000/mobile390×844; quota UTC project override; real API/DB.

Expected: All46 browser cases pass, no skip/failure/flaky; selected overflow/label/error checks are automated, not full accessibility certification

Actual: **PASS_FOR_LISTED_ASSERTIONS** at assessed main d3911aa/run48786127128 and unchanged-source actual staging d5d153b/run48804189195. Case inventory: UI-001, UI-002, UI-003, UI-004, UI-005, UI-006, UI-007, UI-008, UI-009, UI-010, UI-011, UI-012, UI-013, UI-014, UI-015, UI-016, UI-017, UI-018, UI-019, UI-020, UI-021, UI-022, UI-023, UI-024, UI-025, UI-026, UI-027, UI-028, UI-029, UI-030, UI-031, UI-032, UI-033, UI-034, UI-035, UI-036, UI-037, UI-038, UI-039, UI-040, UI-041, UI-042, UI-043, UI-044, UI-045, UI-046. Exact file/title assertions and expected basis are embedded in the full catalog. Overall final acceptance: **INCOMPLETE** where final deployed/independent/restart requirements remain; historical gap IDs G01, G02, G04 retain their original capture context, while current dispositions are in PartD.

### NFR-04 - Body≤16KiB; lists≤200 with complete caller-scoped pagination

AC/target: AC-03, AC-09, AC-10, AC-VER-03, AC-L7-Q07, AC-L7-Q10, S2-A-11. Preconditions: Oversized body, invalid offsets, >200 own/event fixtures, foreign rows.

Expected: 413/bounded pages and complete continuation; quota aggregates all rows; non-strict pagination extras stripped, strict quota/report queries rejected

Actual: **PASS_FOR_LISTED_ASSERTIONS** at assessed main d3911aa/run48786127128 and unchanged-source actual staging d5d153b/run48804189195. Case inventory: APP-022, APP-026, APP-027, APP-129, APP-138, APP-139, APP-225, APP-319, UI-024, UI-026. Exact file/title assertions and expected basis are embedded in the full catalog. Overall final acceptance: **INCOMPLETE** where final deployed/independent/restart requirements remain; historical gap IDs G01, G02 retain their original capture context, while current dispositions are in PartD.

### NFR-05 - Reproducible lockfile/migration/seed/secure configuration and delivery

AC/target: AC-FOUND-01, AC-FOUND-03, AC-11, S2-A-01, S2-B-09, F06-AC06. Preconditions: CI synthetic isolated DB, explicit seed, production build and no-push Docker; fake cloud adapters.

Expected: Recorded installation/migration/build/tests/Compose/image and offline gates pass; clean human reproduction, actual deploy and corrected-coordinator live success not established

Actual: **PASS_FOR_LISTED_ASSERTIONS** at assessed main d3911aa/run48786127128 and unchanged-source actual staging d5d153b/run48804189195. Case inventory: APP-043, APP-044, APP-045, APP-046, APP-047, APP-048, APP-049, APP-050, APP-051, APP-052, APP-053, APP-054, APP-055, APP-056, APP-057, APP-058, APP-059, APP-060, APP-061, APP-062, APP-063, APP-064, APP-065, APP-066, APP-067, APP-068, APP-069, APP-070, APP-071, APP-072, APP-073, APP-074, APP-075, APP-076, APP-077, APP-078, APP-079, APP-080, APP-081, APP-082, APP-083, APP-084, APP-085, APP-086, APP-087, APP-088, APP-089, APP-090, APP-091, APP-092, APP-093, APP-094, APP-095, APP-096, APP-097, APP-098, APP-099, APP-100, APP-101, APP-102, APP-103, APP-104, APP-105, APP-106, APP-107, APP-108, APP-109, APP-110, APP-111, APP-112, APP-113, APP-114, APP-115, APP-116, APP-117, APP-118, APP-140, APP-141, APP-142, APP-143, APP-144, APP-145, APP-146, APP-147, APP-148, APP-149, APP-150, APP-151, APP-152, APP-153, APP-154, APP-155, APP-156, APP-157, APP-158, APP-159, APP-160, APP-161, APP-162, APP-163, APP-164, APP-165, APP-166, APP-167, APP-168, APP-169, APP-170, APP-171, APP-172, APP-173, APP-174, APP-175, APP-176, APP-177, APP-178, APP-179, APP-180, APP-181, APP-182, APP-183, APP-184, APP-185, APP-186, APP-187, APP-188, APP-189, APP-190, APP-191, APP-192, APP-193, APP-194, APP-195, APP-196, APP-197, APP-198, APP-199, APP-200, APP-201, APP-202, APP-203, APP-204, APP-205, APP-206, APP-207, APP-208, APP-209, APP-210, APP-211, APP-212, APP-213, APP-214, APP-215, APP-216, APP-217, APP-232, APP-234, APP-235, APP-236, APP-237, APP-238, APP-239, APP-240, APP-241, APP-242, APP-243, APP-244, APP-245, APP-246, APP-247, APP-248, APP-253, APP-258, APP-259, APP-260, APP-261, APP-262, APP-263, APP-264, APP-265, APP-266, APP-267, APP-268, APP-269, APP-270, APP-271, APP-272, APP-273, APP-274, APP-275, APP-276, APP-277, APP-278, APP-279, APP-280, APP-281, APP-282, APP-283, APP-284, APP-285, APP-286, APP-287, APP-288, APP-289, APP-290, APP-291, APP-292, APP-293, APP-294, APP-295, APP-296, APP-297, APP-298, APP-299, APP-300, APP-301, APP-302, APP-303, APP-304, APP-305, APP-306, APP-307, APP-308, APP-309, APP-310, APP-311, APP-312, APP-313, APP-314, APP-315, APP-316, APP-320, APP-321, APP-322, APP-323, APP-324, APP-325, APP-326, APP-327, APP-328, APP-329, APP-330, APP-331, APP-332, APP-333, APP-334, APP-335, APP-336, APP-337, APP-338, APP-339, APP-340, APP-341, APP-342, APP-343, APP-344, APP-345, APP-346, APP-347, APP-348, APP-349, APP-350, APP-351, APP-352, APP-353, APP-354, APP-355, APP-356, APP-360, APP-361, APP-369, APP-370. Exact file/title assertions and expected basis are embedded in the full catalog. Overall final acceptance: **INCOMPLETE** where final deployed/independent/restart requirements remain; historical gap IDs G01, G03, G05, G06, G07 retain their original capture context, while current dispositions are in PartD.

## C3. NFR target comparisons and unresolved acceptance

|NFR|Specified target / actual verification|Disposition|
|---|---|---|
|NFR-01|Durable committed users/events/registrations/sessions survive app/pool/restart using same DB. Automated lifecycle/upgrade/persistence and local host restart support exist.|Controlled final deployed same-DB app restart/redeploy NOT_VERIFIED; reload and old cross-revision ID are not substituted.|
|NFR-02|Backend authentication/role/ownership negatives with real PostgreSQL state/concurrency. Exact access excerpt and current catalog pass.|PASS for listed assertions; selected independent report assertions remain attributed. No invented general security certification.|
|NFR-03|Critical views390/1440px, no horizontal overflow, feedback/labels/basic focus.46 current browser cases plus inspected R6 views.|Inspected layouts/basic focus only; no exhaustive WCAG/screen-reader claim.|
|NFR-04|Body<=16KiB; list<=200 with complete caller-scoped pagination. Security/integration/API/browser assertions in catalog.|PASS for listed checks, including current AC-VER UI mapping; no invented throughput/SLA.|
|NFR-05|Lockfile, explicit migrate/idempotent synthetic seed, safe config and repeatable delivery. Reproduction/CI Docker builds supported.|Full product Compose/authenticated/reseed/restart route NOT_VERIFIED, original cleanup NOT_CONFIRMED; final deployment delivery acceptance incomplete.|
