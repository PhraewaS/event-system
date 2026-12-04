# Final requirement coverage and recorded results

4 December 2026 · [Issue #112](https://github.com/PhraewaS/event-system/issues/112) · proposed PR2, independent review/integration pending. Accepted input: #110 / #111; current [baseline](final-product-baseline.md).

This matrix has all23 stable requirements and an exact416-case automated catalog (370 application +46 browser), plus130 grouped offline Python checks. **It is not100% code/branch coverage and does not declare any requirement finally accepted.** PASS_FOR_LISTED_CASES describes the listed automated assertions only. Every finalAssessment is INCOMPLETE until the assessed version and relevant final measurements/UAT are established. No tests, product rules or historical contracts are changed.

## Evidence identity and interpretation

- Actual **staging push** [CI47316993379](https://github.com/PhraewaS/event-system/actions/runs/47316993379), attempt1, commit `fe014650a26a615640b6798aa3505b093e7e5ad8`, tree `62b492f0bdf58d57dcdad17a3650b124cdb1ae8f`. guluJa merged #111 at17:33:08 Asia/Bangkok; CI both checks SUCCESS. This is inherited source-bound execution, separate from this PR's hosted checks and future final candidate.
- Application370 PASS/26files; browser46 expected,0 skipped/0 unexpected/0 flaky, exactly1 attempt each; Python6+7+14+91+12=130. Installation/migration/explicit synthetic seed/build/Compose/no-push Docker and offline helper steps passed.
- [Original artifact](https://github.com/PhraewaS/event-system/actions/runs/47316993379/artifacts/15831477639) contains source-manifest.json, e2e-results.json and screenshots (30-day retention). Compact [checked snapshot](evidence/final-coverage/staging-results.json) preserves case identities/results/provenance/input hashes without cookies, credentials or raw logs. [Case catalog](final-coverage-cases.md) includes full names, source paths and exact group membership.
- Catalog APP/UI numbers identify rows in this frozen snapshot; original stable test IDs/full titles remain visible. A grouped requirement row expands to exact cases below; reused cases are counted once in run totals, never once per requirement. Expected outcomes refer to assertions at the source hash, actual outcomes are PASS from that run; no response latency or new live measurements are invented.
- Source inspection: `server/src/attendance.ts` computes report via one aggregate SQL; locks/guards/counts in registrations/capacity/attendance and bounded query/body validation in app/validation were checked against contracts. Passing cases support specific assertions, not every possible schedule, payload or security attack.

## Requirement and acceptance matrix

All rows: listed automated subset PASS at the above commit/run; **final requirement result INCOMPLETE**. Role/fixtures, expected result and outstanding work are explicit. Referenced AC lists retain their exact contracts, including dated planned wording as historical chronology.

The [AC-to-case bridge](final-coverage-acceptance.md) expands all66 AC IDs referenced here with bounded expected/actual outcomes and exact case membership. Q14 is explicitly PROCESS_EVIDENCE_PENDING, with no automated PASS; source-bound regression cannot establish its process/review/deployment chain. The [original run metadata](evidence/final-coverage/staging-run.json) binds the recorded run ID/attempt/event/branch/source/conclusion separately from a case count.

After [guluJa's review](https://github.com/PhraewaS/event-system/pull/113#pullrequestreview-6188297036), the [mapping corrections](evidence/final-coverage/review-mapping-corrections.json) include the missing real UI/bootstrap/unit support and synchronized reverse mappings. Totals are725 requirement-case and416 AC-case references; neither is a distinct execution count or final acceptance. The unchanged execution catalog contains370 application +46 browser cases. See the [review response and format/regression evidence](final-coverage-review.md#guluja-requested-changes--review6188297036).

### FR-01

Seeded login/logout/current identity; durable server session and CSRF

- Contract: [sprint-1.md](../../docs/sprint-1.md)
- AC: AC-01, AC-02, AC-03
- Preconditions / actor: Synthetic Participant/Organizer, invalid/expired/revoked sessions, fresh app/pool
- Expected: Valid identity survives recreation; logout/expiry revoke; spoofed role/CSRF/credentials denied
- Actual: **PASS_FOR_LISTED_CASES**, 23 recorded cases; exact full titles/outcomes in the [catalog](final-coverage-cases.md). **Final: INCOMPLETE.**
- Cases: [APP-001](final-coverage-cases.md#app-001), [APP-002](final-coverage-cases.md#app-002), [APP-003](final-coverage-cases.md#app-003), [APP-228](final-coverage-cases.md#app-228), [APP-229](final-coverage-cases.md#app-229), [APP-230](final-coverage-cases.md#app-230), [APP-231](final-coverage-cases.md#app-231), [APP-232](final-coverage-cases.md#app-232), [APP-233](final-coverage-cases.md#app-233), [APP-249](final-coverage-cases.md#app-249), [APP-250](final-coverage-cases.md#app-250), [APP-251](final-coverage-cases.md#app-251), [APP-252](final-coverage-cases.md#app-252), [APP-253](final-coverage-cases.md#app-253), [APP-254](final-coverage-cases.md#app-254), [APP-255](final-coverage-cases.md#app-255), [APP-256](final-coverage-cases.md#app-256), [APP-257](final-coverage-cases.md#app-257), [APP-317](final-coverage-cases.md#app-317), [APP-318](final-coverage-cases.md#app-318), [APP-319](final-coverage-cases.md#app-319), [UI-038](final-coverage-cases.md#ui-038), [UI-044](final-coverage-cases.md#ui-044)
- Remaining: [G01](#g01), [G02](#g02)

### FR-02

Organizer publishes validated owned event

- Contract: [sprint-1.md](../../docs/sprint-1.md)
- AC: AC-04, AC-05, AC-PUB-01
- Preconditions / actor: Owner/other roles; valid bounds and malformed/blank/offset payloads
- Expected: Valid publish persists owner from session; invalid publication has field/domain errors and no write
- Actual: **PASS_FOR_LISTED_CASES**, 17 recorded cases; exact full titles/outcomes in the [catalog](final-coverage-cases.md). **Final: INCOMPLETE.**
- Cases: [APP-004](final-coverage-cases.md#app-004), [APP-005](final-coverage-cases.md#app-005), [APP-006](final-coverage-cases.md#app-006), [APP-007](final-coverage-cases.md#app-007), [APP-008](final-coverage-cases.md#app-008), [APP-009](final-coverage-cases.md#app-009), [APP-010](final-coverage-cases.md#app-010), [APP-011](final-coverage-cases.md#app-011), [APP-012](final-coverage-cases.md#app-012), [APP-013](final-coverage-cases.md#app-013), [APP-014](final-coverage-cases.md#app-014), [UI-035](final-coverage-cases.md#ui-035), [UI-037](final-coverage-cases.md#ui-037), [UI-039](final-coverage-cases.md#ui-039), [UI-041](final-coverage-cases.md#ui-041), [UI-043](final-coverage-cases.md#ui-043), [UI-045](final-coverage-cases.md#ui-045)
- Remaining: [G01](#g01), [G02](#g02)

### FR-03

Public discovery/detail with ACTIVE count and open state

- Contract: [sprint-1.md](../../docs/sprint-1.md), [F-05A-registration-lifecycle.md](../../docs/features/F-05A-registration-lifecycle.md), [F-05B-event-capacity.md](../../docs/features/F-05B-event-capacity.md)
- AC: AC-PUB-01, AC-06, S2-A-11, S2-B-08
- Preconditions / actor: Anonymous/owner/Participant; ACTIVE/CANCELLED and >200 events
- Expected: Public pages contain permitted fields, complete pagination and authoritative ACTIVE counts
- Actual: **PASS_FOR_LISTED_CASES**, 8 recorded cases; exact full titles/outcomes in the [catalog](final-coverage-cases.md). **Final: INCOMPLETE.**
- Cases: [APP-012](final-coverage-cases.md#app-012), [APP-129](final-coverage-cases.md#app-129), [UI-017](final-coverage-cases.md#ui-017), [UI-020](final-coverage-cases.md#ui-020), [UI-024](final-coverage-cases.md#ui-024), [UI-026](final-coverage-cases.md#ui-026), [UI-039](final-coverage-cases.md#ui-039), [UI-045](final-coverage-cases.md#ui-045)
- Remaining: [G01](#g01), [G02](#g02)

### FR-04

Private persistent reservation and domain constraints including reactivation

- Contract: [sprint-1.md](../../docs/sprint-1.md), [F-05A-registration-lifecycle.md](../../docs/features/F-05A-registration-lifecycle.md), [daily-quota-contract.md](../../docs/labs/lab-07/daily-quota-contract.md)
- AC: AC-06, AC-07, AC-08, AC-09, S2-A-05, S2-A-06, S2-A-09, AC-L7-Q01, AC-L7-Q02, AC-L7-Q08
- Preconditions / actor: Participant; open/full/closed/duplicate/cancelled/quota fixtures; competing pools
- Expected: New201/reactivate200 same row; persistence/ownership; duplicate→deadline→capacity→quota; rejected writes absent
- Actual: **PASS_FOR_LISTED_CASES**, 32 recorded cases; exact full titles/outcomes in the [catalog](final-coverage-cases.md). **Final: INCOMPLETE.**
- Cases: [APP-015](final-coverage-cases.md#app-015), [APP-016](final-coverage-cases.md#app-016), [APP-017](final-coverage-cases.md#app-017), [APP-018](final-coverage-cases.md#app-018), [APP-019](final-coverage-cases.md#app-019), [APP-020](final-coverage-cases.md#app-020), [APP-021](final-coverage-cases.md#app-021), [APP-022](final-coverage-cases.md#app-022), [APP-043](final-coverage-cases.md#app-043), [APP-119](final-coverage-cases.md#app-119), [APP-120](final-coverage-cases.md#app-120), [APP-121](final-coverage-cases.md#app-121), [APP-122](final-coverage-cases.md#app-122), [APP-123](final-coverage-cases.md#app-123), [APP-124](final-coverage-cases.md#app-124), [APP-125](final-coverage-cases.md#app-125), [APP-126](final-coverage-cases.md#app-126), [APP-127](final-coverage-cases.md#app-127), [APP-128](final-coverage-cases.md#app-128), [APP-129](final-coverage-cases.md#app-129), [APP-130](final-coverage-cases.md#app-130), [APP-131](final-coverage-cases.md#app-131), [APP-132](final-coverage-cases.md#app-132), [APP-133](final-coverage-cases.md#app-133), [APP-134](final-coverage-cases.md#app-134), [APP-135](final-coverage-cases.md#app-135), [APP-136](final-coverage-cases.md#app-136), [APP-137](final-coverage-cases.md#app-137), [APP-138](final-coverage-cases.md#app-138), [APP-139](final-coverage-cases.md#app-139), [UI-023](final-coverage-cases.md#ui-023), [UI-025](final-coverage-cases.md#ui-025)
- Remaining: [G01](#g01), [G02](#g02)

### FR-05

Owned event list/detail and private ACTIVE roster/attendance state

- Contract: [sprint-1.md](../../docs/sprint-1.md), [F-05A-registration-lifecycle.md](../../docs/features/F-05A-registration-lifecycle.md), [F-06-attendance.md](../../docs/features/F-06-attendance.md)
- AC: AC-10, AC-11, S2-A-11, F06-AC04, F06-AC05, F06-AC07
- Preconditions / actor: Owner and foreign organizer; private roster/attendance; pagination
- Expected: Only owner reads correct persisted roster/counts/eligibility; foreign/absent private records denied
- Actual: **PASS_FOR_LISTED_CASES**, 16 recorded cases; exact full titles/outcomes in the [catalog](final-coverage-cases.md). **Final: INCOMPLETE.**
- Cases: [APP-023](final-coverage-cases.md#app-023), [APP-024](final-coverage-cases.md#app-024), [APP-025](final-coverage-cases.md#app-025), [APP-026](final-coverage-cases.md#app-026), [APP-027](final-coverage-cases.md#app-027), [APP-028](final-coverage-cases.md#app-028), [APP-129](final-coverage-cases.md#app-129), [APP-219](final-coverage-cases.md#app-219), [APP-224](final-coverage-cases.md#app-224), [APP-226](final-coverage-cases.md#app-226), [UI-001](final-coverage-cases.md#ui-001), [UI-002](final-coverage-cases.md#ui-002), [UI-003](final-coverage-cases.md#ui-003), [UI-004](final-coverage-cases.md#ui-004), [UI-037](final-coverage-cases.md#ui-037), [UI-043](final-coverage-cases.md#ui-043)
- Remaining: [G01](#g01), [G02](#g02)

### FR-06

Own lifecycle changes and owner capacity with consistent allocations

- Contract: [F-05A-registration-lifecycle.md](../../docs/features/F-05A-registration-lifecycle.md), [F-05B-event-capacity.md](../../docs/features/F-05B-event-capacity.md)
- AC: S2-A-01, S2-A-02, S2-A-03, S2-A-04, S2-A-05, S2-A-06, S2-A-07, S2-A-08, S2-A-09, S2-A-10, S2-A-11, S2-A-12, S2-B-01, S2-B-02, S2-B-03, S2-B-04, S2-B-05, S2-B-06, S2-B-07, S2-B-08, S2-B-09
- Preconditions / actor: Lifecycle true/false; own/foreign records; deadline waits; new pools/upgrade; both viewports
- Expected: Idempotent cancellation/reactivation and legal capacity changes preserve IDs, ACTIVE quota/counts and serialized invariants
- Actual: **PASS_FOR_LISTED_CASES**, 49 recorded cases; exact full titles/outcomes in the [catalog](final-coverage-cases.md). **Final: INCOMPLETE.**
- Cases: [APP-029](final-coverage-cases.md#app-029), [APP-030](final-coverage-cases.md#app-030), [APP-031](final-coverage-cases.md#app-031), [APP-032](final-coverage-cases.md#app-032), [APP-033](final-coverage-cases.md#app-033), [APP-034](final-coverage-cases.md#app-034), [APP-035](final-coverage-cases.md#app-035), [APP-036](final-coverage-cases.md#app-036), [APP-037](final-coverage-cases.md#app-037), [APP-038](final-coverage-cases.md#app-038), [APP-039](final-coverage-cases.md#app-039), [APP-040](final-coverage-cases.md#app-040), [APP-041](final-coverage-cases.md#app-041), [APP-042](final-coverage-cases.md#app-042), [APP-043](final-coverage-cases.md#app-043), [APP-119](final-coverage-cases.md#app-119), [APP-120](final-coverage-cases.md#app-120), [APP-121](final-coverage-cases.md#app-121), [APP-122](final-coverage-cases.md#app-122), [APP-123](final-coverage-cases.md#app-123), [APP-124](final-coverage-cases.md#app-124), [APP-125](final-coverage-cases.md#app-125), [APP-126](final-coverage-cases.md#app-126), [APP-127](final-coverage-cases.md#app-127), [APP-128](final-coverage-cases.md#app-128), [APP-129](final-coverage-cases.md#app-129), [APP-234](final-coverage-cases.md#app-234), [APP-235](final-coverage-cases.md#app-235), [APP-236](final-coverage-cases.md#app-236), [APP-350](final-coverage-cases.md#app-350), [APP-351](final-coverage-cases.md#app-351), [APP-366](final-coverage-cases.md#app-366), [APP-367](final-coverage-cases.md#app-367), [APP-368](final-coverage-cases.md#app-368), [APP-369](final-coverage-cases.md#app-369), [UI-017](final-coverage-cases.md#ui-017), [UI-018](final-coverage-cases.md#ui-018), [UI-019](final-coverage-cases.md#ui-019), [UI-020](final-coverage-cases.md#ui-020), [UI-021](final-coverage-cases.md#ui-021), [UI-022](final-coverage-cases.md#ui-022), [UI-027](final-coverage-cases.md#ui-027), [UI-028](final-coverage-cases.md#ui-028), [UI-029](final-coverage-cases.md#ui-029), [UI-030](final-coverage-cases.md#ui-030), [UI-031](final-coverage-cases.md#ui-031), [UI-032](final-coverage-cases.md#ui-032), [UI-033](final-coverage-cases.md#ui-033), [UI-034](final-coverage-cases.md#ui-034)
- Remaining: [G01](#g01), [G02](#g02), [G03](#g03), [G06](#g06)

### FR-07

Owner check-in and attendance reporting

- Contract: [F-06-attendance.md](../../docs/features/F-06-attendance.md), [attendance-sts.md](../../docs/tests/attendance-sts.md)
- AC: F06-AC01, F06-AC02, F06-AC03, F06-AC04, F06-AC05, F06-AC06, F06-AC07
- Preconditions / actor: Owner/foreign roles; started/future; ACTIVE/CANCELLED; upgrade003→004
- Expected: First mark persists actor/time; repeat unchanged; precise start eligibility; private ACTIVE totals and UI reload
- Actual: **PASS_FOR_LISTED_CASES**, 15 recorded cases; exact full titles/outcomes in the [catalog](final-coverage-cases.md). **Final: INCOMPLETE.**
- Cases: [APP-218](final-coverage-cases.md#app-218), [APP-219](final-coverage-cases.md#app-219), [APP-220](final-coverage-cases.md#app-220), [APP-221](final-coverage-cases.md#app-221), [APP-222](final-coverage-cases.md#app-222), [APP-223](final-coverage-cases.md#app-223), [APP-224](final-coverage-cases.md#app-224), [APP-225](final-coverage-cases.md#app-225), [APP-226](final-coverage-cases.md#app-226), [APP-227](final-coverage-cases.md#app-227), [APP-320](final-coverage-cases.md#app-320), [UI-001](final-coverage-cases.md#ui-001), [UI-002](final-coverage-cases.md#ui-002), [UI-003](final-coverage-cases.md#ui-003), [UI-004](final-coverage-cases.md#ui-004)
- Remaining: [G01](#g01), [G02](#g02), [G03](#g03)

### BR-01

Capacity integer1–1,000,000; ACTIVE allocation never oversubscribes

- Contract: [sprint-1.md](../../docs/sprint-1.md), [F-05B-event-capacity.md](../../docs/features/F-05B-event-capacity.md)
- AC: AC-05, AC-08, S2-B-01, S2-B-03, S2-B-04, S2-B-07
- Preconditions / actor: Bounds/equal/full; competing registration and capacity/lifecycle schedules
- Expected: Bounds and lower limit enforced; legal serialized outcomes keep ACTIVE≤capacity
- Actual: **PASS_FOR_LISTED_CASES**, 17 recorded cases; exact full titles/outcomes in the [catalog](final-coverage-cases.md). **Final: INCOMPLETE.**
- Cases: [APP-014](final-coverage-cases.md#app-014), [APP-017](final-coverage-cases.md#app-017), [APP-021](final-coverage-cases.md#app-021), [APP-030](final-coverage-cases.md#app-030), [APP-031](final-coverage-cases.md#app-031), [APP-032](final-coverage-cases.md#app-032), [APP-035](final-coverage-cases.md#app-035), [APP-036](final-coverage-cases.md#app-036), [APP-037](final-coverage-cases.md#app-037), [APP-038](final-coverage-cases.md#app-038), [APP-039](final-coverage-cases.md#app-039), [APP-040](final-coverage-cases.md#app-040), [APP-041](final-coverage-cases.md#app-041), [APP-365](final-coverage-cases.md#app-365), [APP-366](final-coverage-cases.md#app-366), [UI-023](final-coverage-cases.md#ui-023), [UI-025](final-coverage-cases.md#ui-025)
- Remaining: [G01](#g01), [G02](#g02)

### BR-02

Unique participant/event; ACTIVE duplicate409; CANCELLED reuses row

- Contract: [sprint-1.md](../../docs/sprint-1.md), [F-05A-registration-lifecycle.md](../../docs/features/F-05A-registration-lifecycle.md)
- AC: AC-07, S2-A-05, S2-A-06, S2-A-09
- Preconditions / actor: Existing ACTIVE/CANCELLED pair; concurrent mutation
- Expected: One row; duplicate rejected; reactivation preserves ID/createdAt and concurrent repeats serialize
- Actual: **PASS_FOR_LISTED_CASES**, 9 recorded cases; exact full titles/outcomes in the [catalog](final-coverage-cases.md). **Final: INCOMPLETE.**
- Cases: [APP-016](final-coverage-cases.md#app-016), [APP-123](final-coverage-cases.md#app-123), [APP-124](final-coverage-cases.md#app-124), [APP-127](final-coverage-cases.md#app-127), [APP-234](final-coverage-cases.md#app-234), [APP-235](final-coverage-cases.md#app-235), [APP-236](final-coverage-cases.md#app-236), [UI-027](final-coverage-cases.md#ui-027), [UI-031](final-coverage-cases.md#ui-031)
- Remaining: [G01](#g01), [G02](#g02)

### BR-03

Future qualified publication; DB time cutoff after locks

- Contract: [sprint-1.md](../../docs/sprint-1.md), [F-05A-registration-lifecycle.md](../../docs/features/F-05A-registration-lifecycle.md), [F-05B-event-capacity.md](../../docs/features/F-05B-event-capacity.md)
- AC: AC-05, AC-07, S2-A-04, S2-A-06, S2-B-05
- Preconditions / actor: Offset inputs; deadline equality and real lock waits
- Expected: Publish order/time valid; register/reactivate/cancel/capacity respect authoritative deadline after lock
- Actual: **PASS_FOR_LISTED_CASES**, 16 recorded cases; exact full titles/outcomes in the [catalog](final-coverage-cases.md). **Final: INCOMPLETE.**
- Cases: [APP-004](final-coverage-cases.md#app-004), [APP-012](final-coverage-cases.md#app-012), [APP-013](final-coverage-cases.md#app-013), [APP-014](final-coverage-cases.md#app-014), [APP-021](final-coverage-cases.md#app-021), [APP-033](final-coverage-cases.md#app-033), [APP-042](final-coverage-cases.md#app-042), [APP-122](final-coverage-cases.md#app-122), [APP-124](final-coverage-cases.md#app-124), [APP-128](final-coverage-cases.md#app-128), [APP-362](final-coverage-cases.md#app-362), [APP-363](final-coverage-cases.md#app-363), [APP-364](final-coverage-cases.md#app-364), [APP-365](final-coverage-cases.md#app-365), [APP-367](final-coverage-cases.md#app-367), [APP-368](final-coverage-cases.md#app-368)
- Remaining: [G01](#g01), [G02](#g02)

### BR-04

Backend identity/role/ownership is authoritative

- Contract: [sprint-1.md](../../docs/sprint-1.md), [F-05A-registration-lifecycle.md](../../docs/features/F-05A-registration-lifecycle.md), [F-05B-event-capacity.md](../../docs/features/F-05B-event-capacity.md), [F-06-attendance.md](../../docs/features/F-06-attendance.md)
- AC: AC-03, AC-04, AC-09, AC-10, S2-A-08, S2-B-06, F06-AC04
- Preconditions / actor: Visitor, wrong role, changed/deleted user, foreign object, spoofed identity/CSRF
- Expected: Denials enforced by API independent of hidden UI; no private leak or unauthorized write
- Actual: **PASS_FOR_LISTED_CASES**, 15 recorded cases; exact full titles/outcomes in the [catalog](final-coverage-cases.md). **Final: INCOMPLETE.**
- Cases: [APP-003](final-coverage-cases.md#app-003), [APP-019](final-coverage-cases.md#app-019), [APP-025](final-coverage-cases.md#app-025), [APP-034](final-coverage-cases.md#app-034), [APP-126](final-coverage-cases.md#app-126), [APP-224](final-coverage-cases.md#app-224), [APP-225](final-coverage-cases.md#app-225), [APP-228](final-coverage-cases.md#app-228), [APP-229](final-coverage-cases.md#app-229), [APP-230](final-coverage-cases.md#app-230), [APP-231](final-coverage-cases.md#app-231), [APP-232](final-coverage-cases.md#app-232), [APP-233](final-coverage-cases.md#app-233), [UI-038](final-coverage-cases.md#ui-038), [UI-044](final-coverage-cases.md#ui-044)
- Remaining: [G01](#g01), [G02](#g02)

### BR-05

Own ACTIVE cancellation before cutoff; repeat cancellation unchanged

- Contract: [F-05A-registration-lifecycle.md](../../docs/features/F-05A-registration-lifecycle.md)
- AC: S2-A-02, S2-A-03, S2-A-04, S2-A-08
- Preconditions / actor: Lifecycle enabled/disabled; ACTIVE/CANCELLED, before/after cutoff, foreign ID
- Expected: First cancellation releases allocation; already CANCELLED returns200 unchanged even after cutoff/gatefalse
- Actual: **PASS_FOR_LISTED_CASES**, 15 recorded cases; exact full titles/outcomes in the [catalog](final-coverage-cases.md). **Final: INCOMPLETE.**
- Cases: [APP-119](final-coverage-cases.md#app-119), [APP-120](final-coverage-cases.md#app-120), [APP-121](final-coverage-cases.md#app-121), [APP-122](final-coverage-cases.md#app-122), [APP-126](final-coverage-cases.md#app-126), [APP-128](final-coverage-cases.md#app-128), [APP-368](final-coverage-cases.md#app-368), [UI-027](final-coverage-cases.md#ui-027), [UI-028](final-coverage-cases.md#ui-028), [UI-029](final-coverage-cases.md#ui-029), [UI-030](final-coverage-cases.md#ui-030), [UI-031](final-coverage-cases.md#ui-031), [UI-032](final-coverage-cases.md#ui-032), [UI-033](final-coverage-cases.md#ui-033), [UI-034](final-coverage-cases.md#ui-034)
- Remaining: [G01](#g01), [G02](#g02)

### BR-06

Eligible reactivation reuses row and rechecks ACTIVE allocations

- Contract: [F-05A-registration-lifecycle.md](../../docs/features/F-05A-registration-lifecycle.md)
- AC: S2-A-05, S2-A-06, S2-A-07, S2-A-09, S2-A-11
- Preconditions / actor: CANCELLED with eligible/ineligible domain state; gatefalse; legacy quota
- Expected: Same ID/createdAt, new registeredAt, NULL cancelledAt; reject/no write when disabled or ineligible
- Actual: **PASS_FOR_LISTED_CASES**, 8 recorded cases; exact full titles/outcomes in the [catalog](final-coverage-cases.md). **Final: INCOMPLETE.**
- Cases: [APP-123](final-coverage-cases.md#app-123), [APP-124](final-coverage-cases.md#app-124), [APP-125](final-coverage-cases.md#app-125), [APP-127](final-coverage-cases.md#app-127), [APP-129](final-coverage-cases.md#app-129), [APP-236](final-coverage-cases.md#app-236), [UI-027](final-coverage-cases.md#ui-027), [UI-031](final-coverage-cases.md#ui-031)
- Remaining: [G01](#g01), [G02](#g02)

### BR-07

Owner capacity before deadline, ≥ACTIVE, serialized allocation

- Contract: [F-05B-event-capacity.md](../../docs/features/F-05B-event-capacity.md)
- AC: S2-B-01, S2-B-02, S2-B-03, S2-B-04, S2-B-05, S2-B-06, S2-B-07, S2-B-08, S2-B-09
- Preconditions / actor: Owner/foreign; no-op/equal/lower limit; cutoff wait; all6 serial schedules
- Expected: Persist permitted value; reject lower/late/unauthorized without writes; do not change quota/history
- Actual: **PASS_FOR_LISTED_CASES**, 23 recorded cases; exact full titles/outcomes in the [catalog](final-coverage-cases.md). **Final: INCOMPLETE.**
- Cases: [APP-029](final-coverage-cases.md#app-029), [APP-030](final-coverage-cases.md#app-030), [APP-031](final-coverage-cases.md#app-031), [APP-032](final-coverage-cases.md#app-032), [APP-033](final-coverage-cases.md#app-033), [APP-034](final-coverage-cases.md#app-034), [APP-035](final-coverage-cases.md#app-035), [APP-036](final-coverage-cases.md#app-036), [APP-037](final-coverage-cases.md#app-037), [APP-038](final-coverage-cases.md#app-038), [APP-039](final-coverage-cases.md#app-039), [APP-040](final-coverage-cases.md#app-040), [APP-041](final-coverage-cases.md#app-041), [APP-042](final-coverage-cases.md#app-042), [APP-043](final-coverage-cases.md#app-043), [APP-366](final-coverage-cases.md#app-366), [APP-367](final-coverage-cases.md#app-367), [UI-017](final-coverage-cases.md#ui-017), [UI-018](final-coverage-cases.md#ui-018), [UI-019](final-coverage-cases.md#ui-019), [UI-020](final-coverage-cases.md#ui-020), [UI-021](final-coverage-cases.md#ui-021), [UI-022](final-coverage-cases.md#ui-022)
- Remaining: [G01](#g01), [G02](#g02)

### BR-08

Owner checks in ACTIVE at/after DB start; repeat preserves first mark

- Contract: [F-06-attendance.md](../../docs/features/F-06-attendance.md)
- AC: F06-AC01, F06-AC02, F06-AC03
- Preconditions / actor: Before/equal/after start by microseconds; CANCELLED; repeated/concurrent owner
- Expected: 200 first mark/repeat unchanged; premature/cancelled409; seats/quota unchanged
- Actual: **PASS_FOR_LISTED_CASES**, 9 recorded cases; exact full titles/outcomes in the [catalog](final-coverage-cases.md). **Final: INCOMPLETE.**
- Cases: [APP-218](final-coverage-cases.md#app-218), [APP-220](final-coverage-cases.md#app-220), [APP-221](final-coverage-cases.md#app-221), [APP-222](final-coverage-cases.md#app-222), [APP-223](final-coverage-cases.md#app-223), [UI-001](final-coverage-cases.md#ui-001), [UI-002](final-coverage-cases.md#ui-002), [UI-003](final-coverage-cases.md#ui-003), [UI-004](final-coverage-cases.md#ui-004)
- Remaining: [G01](#g01), [G02](#g02)

### BR-09

Private ACTIVE report; rounded2 decimals; zero denominator; one snapshot

- Contract: [F-06-attendance.md](../../docs/features/F-06-attendance.md)
- AC: F06-AC05
- Preconditions / actor: 3 ACTIVE/1 checked plus CANCELLED; then2 checked; empty event
- Expected: 3/1/2/33.33 then66.67; empty0/0/0/0; caller scoped. Single aggregate statement is source-inspected, not a separate runtime isolation proof
- Actual: **PASS_FOR_LISTED_CASES**, 5 recorded cases; exact full titles/outcomes in the [catalog](final-coverage-cases.md). **Final: INCOMPLETE.**
- Cases: [APP-219](final-coverage-cases.md#app-219), [APP-224](final-coverage-cases.md#app-224), [APP-226](final-coverage-cases.md#app-226), [UI-001](final-coverage-cases.md#ui-001), [UI-003](final-coverage-cases.md#ui-003)
- Remaining: [G01](#g01), [G02](#g02)

### BR-10

Stored owner scoping; no public roster/report;401/403/404

- Contract: [sprint-1.md](../../docs/sprint-1.md), [F-05A-registration-lifecycle.md](../../docs/features/F-05A-registration-lifecycle.md), [F-05B-event-capacity.md](../../docs/features/F-05B-event-capacity.md), [F-06-attendance.md](../../docs/features/F-06-attendance.md)
- AC: AC-09, AC-10, S2-A-08, S2-B-06, F06-AC04
- Preconditions / actor: Anonymous/wrong-role/foreign owner/absent object; mutation snapshots
- Expected: Private denials indistinguishable where contracted; no foreign data or forbidden mutation
- Actual: **PASS_FOR_LISTED_CASES**, 12 recorded cases; exact full titles/outcomes in the [catalog](final-coverage-cases.md). **Final: INCOMPLETE.**
- Cases: [APP-018](final-coverage-cases.md#app-018), [APP-019](final-coverage-cases.md#app-019), [APP-025](final-coverage-cases.md#app-025), [APP-026](final-coverage-cases.md#app-026), [APP-027](final-coverage-cases.md#app-027), [APP-028](final-coverage-cases.md#app-028), [APP-034](final-coverage-cases.md#app-034), [APP-126](final-coverage-cases.md#app-126), [APP-224](final-coverage-cases.md#app-224), [APP-225](final-coverage-cases.md#app-225), [UI-002](final-coverage-cases.md#ui-002), [UI-004](final-coverage-cases.md#ui-004)
- Remaining: [G01](#g01), [G02](#g02)

### BR-11

≤2 ACTIVE per Participant/event-start Thai day; legacy rows retained

- Contract: [daily-quota-contract.md](../../docs/labs/lab-07/daily-quota-contract.md), [F-05A-registration-lifecycle.md](../../docs/features/F-05A-registration-lifecycle.md)
- AC: AC-L7-Q01, AC-L7-Q02, AC-L7-Q03, AC-L7-Q04, AC-L7-Q05, AC-L7-Q06, AC-L7-Q07, AC-L7-Q08, AC-L7-Q09, AC-L7-Q10, AC-L7-Q11, AC-L7-Q12, AC-L7-Q13, AC-L7-Q14, S2-A-07, S2-A-09
- Preconditions / actor: Thai midnight/offsets; identities/dates; >200/legacy>2; competing pools; client identity race
- Expected: Third eligible activation409/no writes; cancel frees quota; reactivate rechecks; all rows counted; old identities never overwrite current UI
- Actual: **PASS_FOR_LISTED_CASES**, 34 recorded cases; exact full titles/outcomes in the [catalog](final-coverage-cases.md). **Final: INCOMPLETE.**
- Cases: [APP-120](final-coverage-cases.md#app-120), [APP-125](final-coverage-cases.md#app-125), [APP-126](final-coverage-cases.md#app-126), [APP-127](final-coverage-cases.md#app-127), [APP-129](final-coverage-cases.md#app-129), [APP-130](final-coverage-cases.md#app-130), [APP-131](final-coverage-cases.md#app-131), [APP-132](final-coverage-cases.md#app-132), [APP-133](final-coverage-cases.md#app-133), [APP-134](final-coverage-cases.md#app-134), [APP-135](final-coverage-cases.md#app-135), [APP-136](final-coverage-cases.md#app-136), [APP-137](final-coverage-cases.md#app-137), [APP-138](final-coverage-cases.md#app-138), [APP-139](final-coverage-cases.md#app-139), [APP-254](final-coverage-cases.md#app-254), [APP-255](final-coverage-cases.md#app-255), [APP-256](final-coverage-cases.md#app-256), [APP-257](final-coverage-cases.md#app-257), [APP-357](final-coverage-cases.md#app-357), [APP-358](final-coverage-cases.md#app-358), [APP-359](final-coverage-cases.md#app-359), [UI-005](final-coverage-cases.md#ui-005), [UI-006](final-coverage-cases.md#ui-006), [UI-007](final-coverage-cases.md#ui-007), [UI-008](final-coverage-cases.md#ui-008), [UI-009](final-coverage-cases.md#ui-009), [UI-010](final-coverage-cases.md#ui-010), [UI-011](final-coverage-cases.md#ui-011), [UI-012](final-coverage-cases.md#ui-012), [UI-013](final-coverage-cases.md#ui-013), [UI-014](final-coverage-cases.md#ui-014), [UI-015](final-coverage-cases.md#ui-015), [UI-016](final-coverage-cases.md#ui-016)
- Remaining: [G01](#g01), [G02](#g02), [G07](#g07)

### NFR-01

Committed state survives fresh app/pool/restart using same durable DB

- Contract: [sprint-1.md](../../docs/sprint-1.md), [F-05A-registration-lifecycle.md](../../docs/features/F-05A-registration-lifecycle.md), [F-05B-event-capacity.md](../../docs/features/F-05B-event-capacity.md), [F-06-attendance.md](../../docs/features/F-06-attendance.md)
- AC: AC-FOUND-01, AC-02, AC-06, S2-A-01, S2-B-09, F06-AC01, F06-AC06
- Preconditions / actor: Disposable real PostgreSQL; recreate app/pool; populated upgrade; reload
- Expected: Listed API/upgrade/reload tests retain sessions/domain/attendance. Final actual app restart/persistence measurement remains missing
- Actual: **PASS_FOR_LISTED_CASES**, 12 recorded cases; exact full titles/outcomes in the [catalog](final-coverage-cases.md). **Final: INCOMPLETE.**
- Cases: [APP-002](final-coverage-cases.md#app-002), [APP-015](final-coverage-cases.md#app-015), [APP-043](final-coverage-cases.md#app-043), [APP-218](final-coverage-cases.md#app-218), [APP-233](final-coverage-cases.md#app-233), [APP-234](final-coverage-cases.md#app-234), [APP-235](final-coverage-cases.md#app-235), [APP-236](final-coverage-cases.md#app-236), [APP-320](final-coverage-cases.md#app-320), [APP-361](final-coverage-cases.md#app-361), [UI-001](final-coverage-cases.md#ui-001), [UI-003](final-coverage-cases.md#ui-003)
- Remaining: [G01](#g01), [G03](#g03), [G06](#g06)

### NFR-02

Auth/role/ownership negatives and real PostgreSQL state/concurrency

- Contract: [sprint-1.md](../../docs/sprint-1.md), [F-05A-registration-lifecycle.md](../../docs/features/F-05A-registration-lifecycle.md), [F-05B-event-capacity.md](../../docs/features/F-05B-event-capacity.md), [F-06-attendance.md](../../docs/features/F-06-attendance.md)
- AC: AC-03, AC-07, AC-08, AC-09, AC-10, S2-A-08, S2-A-09, S2-B-06, S2-B-07, F06-AC02, F06-AC04
- Preconditions / actor: Independent pools and role accounts, barriers/observed locks, exact before/after snapshots
- Expected: Critical negative/domain/concurrency checks PASS in isolated DB; no assertion that all possible security attacks are tested
- Actual: **PASS_FOR_LISTED_CASES**, 63 recorded cases; exact full titles/outcomes in the [catalog](final-coverage-cases.md). **Final: INCOMPLETE.**
- Cases: [APP-019](final-coverage-cases.md#app-019), [APP-020](final-coverage-cases.md#app-020), [APP-021](final-coverage-cases.md#app-021), [APP-022](final-coverage-cases.md#app-022), [APP-025](final-coverage-cases.md#app-025), [APP-026](final-coverage-cases.md#app-026), [APP-027](final-coverage-cases.md#app-027), [APP-028](final-coverage-cases.md#app-028), [APP-029](final-coverage-cases.md#app-029), [APP-030](final-coverage-cases.md#app-030), [APP-031](final-coverage-cases.md#app-031), [APP-032](final-coverage-cases.md#app-032), [APP-033](final-coverage-cases.md#app-033), [APP-034](final-coverage-cases.md#app-034), [APP-035](final-coverage-cases.md#app-035), [APP-036](final-coverage-cases.md#app-036), [APP-037](final-coverage-cases.md#app-037), [APP-038](final-coverage-cases.md#app-038), [APP-039](final-coverage-cases.md#app-039), [APP-040](final-coverage-cases.md#app-040), [APP-041](final-coverage-cases.md#app-041), [APP-042](final-coverage-cases.md#app-042), [APP-043](final-coverage-cases.md#app-043), [APP-119](final-coverage-cases.md#app-119), [APP-120](final-coverage-cases.md#app-120), [APP-121](final-coverage-cases.md#app-121), [APP-122](final-coverage-cases.md#app-122), [APP-123](final-coverage-cases.md#app-123), [APP-124](final-coverage-cases.md#app-124), [APP-125](final-coverage-cases.md#app-125), [APP-126](final-coverage-cases.md#app-126), [APP-127](final-coverage-cases.md#app-127), [APP-128](final-coverage-cases.md#app-128), [APP-129](final-coverage-cases.md#app-129), [APP-130](final-coverage-cases.md#app-130), [APP-131](final-coverage-cases.md#app-131), [APP-132](final-coverage-cases.md#app-132), [APP-133](final-coverage-cases.md#app-133), [APP-134](final-coverage-cases.md#app-134), [APP-135](final-coverage-cases.md#app-135), [APP-136](final-coverage-cases.md#app-136), [APP-137](final-coverage-cases.md#app-137), [APP-138](final-coverage-cases.md#app-138), [APP-139](final-coverage-cases.md#app-139), [APP-218](final-coverage-cases.md#app-218), [APP-219](final-coverage-cases.md#app-219), [APP-220](final-coverage-cases.md#app-220), [APP-221](final-coverage-cases.md#app-221), [APP-222](final-coverage-cases.md#app-222), [APP-223](final-coverage-cases.md#app-223), [APP-224](final-coverage-cases.md#app-224), [APP-225](final-coverage-cases.md#app-225), [APP-226](final-coverage-cases.md#app-226), [APP-227](final-coverage-cases.md#app-227), [APP-228](final-coverage-cases.md#app-228), [APP-229](final-coverage-cases.md#app-229), [APP-230](final-coverage-cases.md#app-230), [APP-231](final-coverage-cases.md#app-231), [APP-232](final-coverage-cases.md#app-232), [APP-233](final-coverage-cases.md#app-233), [APP-317](final-coverage-cases.md#app-317), [APP-318](final-coverage-cases.md#app-318), [APP-319](final-coverage-cases.md#app-319)
- Remaining: [G01](#g01), [G02](#g02)

### NFR-03

390/1440 critical journeys; readable/status/loading/error/busy labels

- Contract: [sprint-1.md](../../docs/sprint-1.md), [F-05A-registration-lifecycle.md](../../docs/features/F-05A-registration-lifecycle.md), [F-05B-event-capacity.md](../../docs/features/F-05B-event-capacity.md), [F-06-attendance.md](../../docs/features/F-06-attendance.md), [daily-quota-contract.md](../../docs/labs/lab-07/daily-quota-contract.md)
- AC: AC-12-01, AC-12-02, AC-12-03, AC-12-04, AC-12-05, AC-12-06, AC-12-07, AC-12-08, AC-VER-02, AC-VER-03, S2-A-10, S2-B-08, F06-AC07, AC-L7-Q13
- Preconditions / actor: Chromium desktop1440×1000/mobile390×844; quota UTC project override; real API/DB
- Expected: All46 browser cases pass, no skip/failure/flaky; selected overflow/label/error checks are automated, not full accessibility certification
- Actual: **PASS_FOR_LISTED_CASES**, 46 recorded cases; exact full titles/outcomes in the [catalog](final-coverage-cases.md). **Final: INCOMPLETE.**
- Cases: [UI-001](final-coverage-cases.md#ui-001), [UI-002](final-coverage-cases.md#ui-002), [UI-003](final-coverage-cases.md#ui-003), [UI-004](final-coverage-cases.md#ui-004), [UI-005](final-coverage-cases.md#ui-005), [UI-006](final-coverage-cases.md#ui-006), [UI-007](final-coverage-cases.md#ui-007), [UI-008](final-coverage-cases.md#ui-008), [UI-009](final-coverage-cases.md#ui-009), [UI-010](final-coverage-cases.md#ui-010), [UI-011](final-coverage-cases.md#ui-011), [UI-012](final-coverage-cases.md#ui-012), [UI-013](final-coverage-cases.md#ui-013), [UI-014](final-coverage-cases.md#ui-014), [UI-015](final-coverage-cases.md#ui-015), [UI-016](final-coverage-cases.md#ui-016), [UI-017](final-coverage-cases.md#ui-017), [UI-018](final-coverage-cases.md#ui-018), [UI-019](final-coverage-cases.md#ui-019), [UI-020](final-coverage-cases.md#ui-020), [UI-021](final-coverage-cases.md#ui-021), [UI-022](final-coverage-cases.md#ui-022), [UI-023](final-coverage-cases.md#ui-023), [UI-024](final-coverage-cases.md#ui-024), [UI-025](final-coverage-cases.md#ui-025), [UI-026](final-coverage-cases.md#ui-026), [UI-027](final-coverage-cases.md#ui-027), [UI-028](final-coverage-cases.md#ui-028), [UI-029](final-coverage-cases.md#ui-029), [UI-030](final-coverage-cases.md#ui-030), [UI-031](final-coverage-cases.md#ui-031), [UI-032](final-coverage-cases.md#ui-032), [UI-033](final-coverage-cases.md#ui-033), [UI-034](final-coverage-cases.md#ui-034), [UI-035](final-coverage-cases.md#ui-035), [UI-036](final-coverage-cases.md#ui-036), [UI-037](final-coverage-cases.md#ui-037), [UI-038](final-coverage-cases.md#ui-038), [UI-039](final-coverage-cases.md#ui-039), [UI-040](final-coverage-cases.md#ui-040), [UI-041](final-coverage-cases.md#ui-041), [UI-042](final-coverage-cases.md#ui-042), [UI-043](final-coverage-cases.md#ui-043), [UI-044](final-coverage-cases.md#ui-044), [UI-045](final-coverage-cases.md#ui-045), [UI-046](final-coverage-cases.md#ui-046)
- Remaining: [G01](#g01), [G02](#g02), [G04](#g04)

### NFR-04

Body≤16KiB; lists≤200 with complete caller-scoped pagination

- Contract: [sprint-1.md](../../docs/sprint-1.md), [daily-quota-contract.md](../../docs/labs/lab-07/daily-quota-contract.md), [F-05A-registration-lifecycle.md](../../docs/features/F-05A-registration-lifecycle.md)
- AC: AC-03, AC-09, AC-10, AC-VER-03, AC-L7-Q07, AC-L7-Q10, S2-A-11
- Preconditions / actor: Oversized body, invalid offsets, >200 own/event fixtures, foreign rows
- Expected: 413/bounded pages and complete continuation; quota aggregates all rows; non-strict pagination extras stripped, strict quota/report queries rejected
- Actual: **PASS_FOR_LISTED_CASES**, 10 recorded cases; exact full titles/outcomes in the [catalog](final-coverage-cases.md). **Final: INCOMPLETE.**
- Cases: [APP-022](final-coverage-cases.md#app-022), [APP-026](final-coverage-cases.md#app-026), [APP-027](final-coverage-cases.md#app-027), [APP-129](final-coverage-cases.md#app-129), [APP-138](final-coverage-cases.md#app-138), [APP-139](final-coverage-cases.md#app-139), [APP-225](final-coverage-cases.md#app-225), [APP-319](final-coverage-cases.md#app-319), [UI-024](final-coverage-cases.md#ui-024), [UI-026](final-coverage-cases.md#ui-026)
- Remaining: [G01](#g01), [G02](#g02)

### NFR-05

Reproducible lockfile/migration/seed/secure configuration and delivery

- Contract: [sprint-1.md](../../docs/sprint-1.md), [F-05A-registration-lifecycle.md](../../docs/features/F-05A-registration-lifecycle.md), [F-05B-event-capacity.md](../../docs/features/F-05B-event-capacity.md), [F-06-attendance.md](../../docs/features/F-06-attendance.md), [deployment.md](../../docs/labs/lab-05/deployment.md), [lifecycle-release.md](../../deploy/lifecycle-release.md)
- AC: AC-FOUND-01, AC-FOUND-03, AC-11, S2-A-01, S2-B-09, F06-AC06
- Preconditions / actor: CI synthetic isolated DB, explicit seed, production build and no-push Docker; fake cloud adapters
- Expected: Recorded installation/migration/build/tests/Compose/image and offline gates pass; clean human reproduction, actual deploy and corrected-coordinator live success not established
- Actual: **PASS_FOR_LISTED_CASES**, 271 recorded cases; exact full titles/outcomes in the [catalog](final-coverage-cases.md). **Final: INCOMPLETE.**
- Cases: [APP-043](final-coverage-cases.md#app-043), [APP-044](final-coverage-cases.md#app-044), [APP-045](final-coverage-cases.md#app-045), [APP-046](final-coverage-cases.md#app-046), [APP-047](final-coverage-cases.md#app-047), [APP-048](final-coverage-cases.md#app-048), [APP-049](final-coverage-cases.md#app-049), [APP-050](final-coverage-cases.md#app-050), [APP-051](final-coverage-cases.md#app-051), [APP-052](final-coverage-cases.md#app-052), [APP-053](final-coverage-cases.md#app-053), [APP-054](final-coverage-cases.md#app-054), [APP-055](final-coverage-cases.md#app-055), [APP-056](final-coverage-cases.md#app-056), [APP-057](final-coverage-cases.md#app-057), [APP-058](final-coverage-cases.md#app-058), [APP-059](final-coverage-cases.md#app-059), [APP-060](final-coverage-cases.md#app-060), [APP-061](final-coverage-cases.md#app-061), [APP-062](final-coverage-cases.md#app-062), [APP-063](final-coverage-cases.md#app-063), [APP-064](final-coverage-cases.md#app-064), [APP-065](final-coverage-cases.md#app-065), [APP-066](final-coverage-cases.md#app-066), [APP-067](final-coverage-cases.md#app-067), [APP-068](final-coverage-cases.md#app-068), [APP-069](final-coverage-cases.md#app-069), [APP-070](final-coverage-cases.md#app-070), [APP-071](final-coverage-cases.md#app-071), [APP-072](final-coverage-cases.md#app-072), [APP-073](final-coverage-cases.md#app-073), [APP-074](final-coverage-cases.md#app-074), [APP-075](final-coverage-cases.md#app-075), [APP-076](final-coverage-cases.md#app-076), [APP-077](final-coverage-cases.md#app-077), [APP-078](final-coverage-cases.md#app-078), [APP-079](final-coverage-cases.md#app-079), [APP-080](final-coverage-cases.md#app-080), [APP-081](final-coverage-cases.md#app-081), [APP-082](final-coverage-cases.md#app-082), [APP-083](final-coverage-cases.md#app-083), [APP-084](final-coverage-cases.md#app-084), [APP-085](final-coverage-cases.md#app-085), [APP-086](final-coverage-cases.md#app-086), [APP-087](final-coverage-cases.md#app-087), [APP-088](final-coverage-cases.md#app-088), [APP-089](final-coverage-cases.md#app-089), [APP-090](final-coverage-cases.md#app-090), [APP-091](final-coverage-cases.md#app-091), [APP-092](final-coverage-cases.md#app-092), [APP-093](final-coverage-cases.md#app-093), [APP-094](final-coverage-cases.md#app-094), [APP-095](final-coverage-cases.md#app-095), [APP-096](final-coverage-cases.md#app-096), [APP-097](final-coverage-cases.md#app-097), [APP-098](final-coverage-cases.md#app-098), [APP-099](final-coverage-cases.md#app-099), [APP-100](final-coverage-cases.md#app-100), [APP-101](final-coverage-cases.md#app-101), [APP-102](final-coverage-cases.md#app-102), [APP-103](final-coverage-cases.md#app-103), [APP-104](final-coverage-cases.md#app-104), [APP-105](final-coverage-cases.md#app-105), [APP-106](final-coverage-cases.md#app-106), [APP-107](final-coverage-cases.md#app-107), [APP-108](final-coverage-cases.md#app-108), [APP-109](final-coverage-cases.md#app-109), [APP-110](final-coverage-cases.md#app-110), [APP-111](final-coverage-cases.md#app-111), [APP-112](final-coverage-cases.md#app-112), [APP-113](final-coverage-cases.md#app-113), [APP-114](final-coverage-cases.md#app-114), [APP-115](final-coverage-cases.md#app-115), [APP-116](final-coverage-cases.md#app-116), [APP-117](final-coverage-cases.md#app-117), [APP-118](final-coverage-cases.md#app-118), [APP-140](final-coverage-cases.md#app-140), [APP-141](final-coverage-cases.md#app-141), [APP-142](final-coverage-cases.md#app-142), [APP-143](final-coverage-cases.md#app-143), [APP-144](final-coverage-cases.md#app-144), [APP-145](final-coverage-cases.md#app-145), [APP-146](final-coverage-cases.md#app-146), [APP-147](final-coverage-cases.md#app-147), [APP-148](final-coverage-cases.md#app-148), [APP-149](final-coverage-cases.md#app-149), [APP-150](final-coverage-cases.md#app-150), [APP-151](final-coverage-cases.md#app-151), [APP-152](final-coverage-cases.md#app-152), [APP-153](final-coverage-cases.md#app-153), [APP-154](final-coverage-cases.md#app-154), [APP-155](final-coverage-cases.md#app-155), [APP-156](final-coverage-cases.md#app-156), [APP-157](final-coverage-cases.md#app-157), [APP-158](final-coverage-cases.md#app-158), [APP-159](final-coverage-cases.md#app-159), [APP-160](final-coverage-cases.md#app-160), [APP-161](final-coverage-cases.md#app-161), [APP-162](final-coverage-cases.md#app-162), [APP-163](final-coverage-cases.md#app-163), [APP-164](final-coverage-cases.md#app-164), [APP-165](final-coverage-cases.md#app-165), [APP-166](final-coverage-cases.md#app-166), [APP-167](final-coverage-cases.md#app-167), [APP-168](final-coverage-cases.md#app-168), [APP-169](final-coverage-cases.md#app-169), [APP-170](final-coverage-cases.md#app-170), [APP-171](final-coverage-cases.md#app-171), [APP-172](final-coverage-cases.md#app-172), [APP-173](final-coverage-cases.md#app-173), [APP-174](final-coverage-cases.md#app-174), [APP-175](final-coverage-cases.md#app-175), [APP-176](final-coverage-cases.md#app-176), [APP-177](final-coverage-cases.md#app-177), [APP-178](final-coverage-cases.md#app-178), [APP-179](final-coverage-cases.md#app-179), [APP-180](final-coverage-cases.md#app-180), [APP-181](final-coverage-cases.md#app-181), [APP-182](final-coverage-cases.md#app-182), [APP-183](final-coverage-cases.md#app-183), [APP-184](final-coverage-cases.md#app-184), [APP-185](final-coverage-cases.md#app-185), [APP-186](final-coverage-cases.md#app-186), [APP-187](final-coverage-cases.md#app-187), [APP-188](final-coverage-cases.md#app-188), [APP-189](final-coverage-cases.md#app-189), [APP-190](final-coverage-cases.md#app-190), [APP-191](final-coverage-cases.md#app-191), [APP-192](final-coverage-cases.md#app-192), [APP-193](final-coverage-cases.md#app-193), [APP-194](final-coverage-cases.md#app-194), [APP-195](final-coverage-cases.md#app-195), [APP-196](final-coverage-cases.md#app-196), [APP-197](final-coverage-cases.md#app-197), [APP-198](final-coverage-cases.md#app-198), [APP-199](final-coverage-cases.md#app-199), [APP-200](final-coverage-cases.md#app-200), [APP-201](final-coverage-cases.md#app-201), [APP-202](final-coverage-cases.md#app-202), [APP-203](final-coverage-cases.md#app-203), [APP-204](final-coverage-cases.md#app-204), [APP-205](final-coverage-cases.md#app-205), [APP-206](final-coverage-cases.md#app-206), [APP-207](final-coverage-cases.md#app-207), [APP-208](final-coverage-cases.md#app-208), [APP-209](final-coverage-cases.md#app-209), [APP-210](final-coverage-cases.md#app-210), [APP-211](final-coverage-cases.md#app-211), [APP-212](final-coverage-cases.md#app-212), [APP-213](final-coverage-cases.md#app-213), [APP-214](final-coverage-cases.md#app-214), [APP-215](final-coverage-cases.md#app-215), [APP-216](final-coverage-cases.md#app-216), [APP-217](final-coverage-cases.md#app-217), [APP-232](final-coverage-cases.md#app-232), [APP-234](final-coverage-cases.md#app-234), [APP-235](final-coverage-cases.md#app-235), [APP-236](final-coverage-cases.md#app-236), [APP-237](final-coverage-cases.md#app-237), [APP-238](final-coverage-cases.md#app-238), [APP-239](final-coverage-cases.md#app-239), [APP-240](final-coverage-cases.md#app-240), [APP-241](final-coverage-cases.md#app-241), [APP-242](final-coverage-cases.md#app-242), [APP-243](final-coverage-cases.md#app-243), [APP-244](final-coverage-cases.md#app-244), [APP-245](final-coverage-cases.md#app-245), [APP-246](final-coverage-cases.md#app-246), [APP-247](final-coverage-cases.md#app-247), [APP-248](final-coverage-cases.md#app-248), [APP-253](final-coverage-cases.md#app-253), [APP-258](final-coverage-cases.md#app-258), [APP-259](final-coverage-cases.md#app-259), [APP-260](final-coverage-cases.md#app-260), [APP-261](final-coverage-cases.md#app-261), [APP-262](final-coverage-cases.md#app-262), [APP-263](final-coverage-cases.md#app-263), [APP-264](final-coverage-cases.md#app-264), [APP-265](final-coverage-cases.md#app-265), [APP-266](final-coverage-cases.md#app-266), [APP-267](final-coverage-cases.md#app-267), [APP-268](final-coverage-cases.md#app-268), [APP-269](final-coverage-cases.md#app-269), [APP-270](final-coverage-cases.md#app-270), [APP-271](final-coverage-cases.md#app-271), [APP-272](final-coverage-cases.md#app-272), [APP-273](final-coverage-cases.md#app-273), [APP-274](final-coverage-cases.md#app-274), [APP-275](final-coverage-cases.md#app-275), [APP-276](final-coverage-cases.md#app-276), [APP-277](final-coverage-cases.md#app-277), [APP-278](final-coverage-cases.md#app-278), [APP-279](final-coverage-cases.md#app-279), [APP-280](final-coverage-cases.md#app-280), [APP-281](final-coverage-cases.md#app-281), [APP-282](final-coverage-cases.md#app-282), [APP-283](final-coverage-cases.md#app-283), [APP-284](final-coverage-cases.md#app-284), [APP-285](final-coverage-cases.md#app-285), [APP-286](final-coverage-cases.md#app-286), [APP-287](final-coverage-cases.md#app-287), [APP-288](final-coverage-cases.md#app-288), [APP-289](final-coverage-cases.md#app-289), [APP-290](final-coverage-cases.md#app-290), [APP-291](final-coverage-cases.md#app-291), [APP-292](final-coverage-cases.md#app-292), [APP-293](final-coverage-cases.md#app-293), [APP-294](final-coverage-cases.md#app-294), [APP-295](final-coverage-cases.md#app-295), [APP-296](final-coverage-cases.md#app-296), [APP-297](final-coverage-cases.md#app-297), [APP-298](final-coverage-cases.md#app-298), [APP-299](final-coverage-cases.md#app-299), [APP-300](final-coverage-cases.md#app-300), [APP-301](final-coverage-cases.md#app-301), [APP-302](final-coverage-cases.md#app-302), [APP-303](final-coverage-cases.md#app-303), [APP-304](final-coverage-cases.md#app-304), [APP-305](final-coverage-cases.md#app-305), [APP-306](final-coverage-cases.md#app-306), [APP-307](final-coverage-cases.md#app-307), [APP-308](final-coverage-cases.md#app-308), [APP-309](final-coverage-cases.md#app-309), [APP-310](final-coverage-cases.md#app-310), [APP-311](final-coverage-cases.md#app-311), [APP-312](final-coverage-cases.md#app-312), [APP-313](final-coverage-cases.md#app-313), [APP-314](final-coverage-cases.md#app-314), [APP-315](final-coverage-cases.md#app-315), [APP-316](final-coverage-cases.md#app-316), [APP-320](final-coverage-cases.md#app-320), [APP-321](final-coverage-cases.md#app-321), [APP-322](final-coverage-cases.md#app-322), [APP-323](final-coverage-cases.md#app-323), [APP-324](final-coverage-cases.md#app-324), [APP-325](final-coverage-cases.md#app-325), [APP-326](final-coverage-cases.md#app-326), [APP-327](final-coverage-cases.md#app-327), [APP-328](final-coverage-cases.md#app-328), [APP-329](final-coverage-cases.md#app-329), [APP-330](final-coverage-cases.md#app-330), [APP-331](final-coverage-cases.md#app-331), [APP-332](final-coverage-cases.md#app-332), [APP-333](final-coverage-cases.md#app-333), [APP-334](final-coverage-cases.md#app-334), [APP-335](final-coverage-cases.md#app-335), [APP-336](final-coverage-cases.md#app-336), [APP-337](final-coverage-cases.md#app-337), [APP-338](final-coverage-cases.md#app-338), [APP-339](final-coverage-cases.md#app-339), [APP-340](final-coverage-cases.md#app-340), [APP-341](final-coverage-cases.md#app-341), [APP-342](final-coverage-cases.md#app-342), [APP-343](final-coverage-cases.md#app-343), [APP-344](final-coverage-cases.md#app-344), [APP-345](final-coverage-cases.md#app-345), [APP-346](final-coverage-cases.md#app-346), [APP-347](final-coverage-cases.md#app-347), [APP-348](final-coverage-cases.md#app-348), [APP-349](final-coverage-cases.md#app-349), [APP-350](final-coverage-cases.md#app-350), [APP-351](final-coverage-cases.md#app-351), [APP-352](final-coverage-cases.md#app-352), [APP-353](final-coverage-cases.md#app-353), [APP-354](final-coverage-cases.md#app-354), [APP-355](final-coverage-cases.md#app-355), [APP-356](final-coverage-cases.md#app-356), [APP-360](final-coverage-cases.md#app-360), [APP-361](final-coverage-cases.md#app-361), [APP-369](final-coverage-cases.md#app-369), [APP-370](final-coverage-cases.md#app-370)
- Remaining: [G01](#g01), [G03](#g03), [G05](#g05), [G06](#g06), [G07](#g07)

## Remaining measurements and acceptance gaps

Owner names below are proposals, not newly agreed commitments. No gap is marked PASS from mere source presence.

### G01

**Final assessed version binding — INCOMPLETE**

No immutable final assessed tag/commit/image/revision has been selected by PR2. fe01465 is an accepted staging source, not the submitted final release.

- Proposed owner: Team; author/reviewer to confirm
- Next action: PR4/5/6: select candidate, bind immutable versions and repeat affected checks; then update actual result cells.

### G02

**Independent final UAT and affected behavior retests — NOT_VERIFIED**

Automated CI and developer checks are not independent acceptance. #76 accepted only da02edd / gather-00012-7lx before quota/lifecycle/attendance.

- Proposed owner: Team coordinates; independent cross-team testers TBC
- Next action: PR4: confirm testers, test current included behaviors/roles, record date/steps/expected/actual/version/decision and defect retests.

### G03

**Final restart and full-state persistence — INCOMPLETE**

Fresh pools/migration/reload passed; no new final deployed restart/persistence experiment performed here.

- Proposed owner: Proposed PhraewaS; authorized operator TBC
- Next action: PR3/6: same durable DB; capture before/after IDs/states/sessions where required on authorized actual restart and verify access. No deploy executed by PR2.

### G04

**Final manual responsive/accessibility and wording review — INCOMPLETE**

46 Chromium cases exercise390/1440; not exhaustive keyboard/screen-reader/browser coverage. Known minor wording "1 places left" remains; no fix claimed.

- Proposed owner: Team / independent QA
- Next action: PR4: selected manual critical journeys, labels/loading/error/focus/overflow, disposition and retest of actual findings.

### G05

**Fresh clean reproduction — INCOMPLETE**

Hosted install/migrate/seed/build/image is recorded, but no fresh human final-version setup/container runtime reproduction in PR2.

- Proposed owner: Proposed PhraewaS; reviewer guluJa
- Next action: PR3: execute documented clean setup and safe idempotent/upgrade procedures in isolation; record environment/commands/results/version.

### G06

**Final deployed source/configuration and corrected coordinator — NOT_VERIFIED**

Existing #8 live acceptance on89d0d06/gather-00017-6hd is historical scoped developer evidence. Activation outcome stays MANUAL_RECOVERY_VERIFIED_ENABLED, not corrected coordinator production success.

- Proposed owner: Separately authorized operator/team TBC
- Next action: PR6: authorized live binding and selected journeys/persistence/access; no new cloud action, credentials, seed or activation from this matrix.

### G07

**External baseline/process evidence and final deliverables — INCOMPLETE**

Original theme/master source not resupplied here; full process-chain/RED-GREEN/contributions/DoD/PDF/video audit not completed by requirement execution catalog. Q14 is process, not a new automated product test.

- Proposed owner: Both students; source confirmations TBC
- Next action: Confirm original scope; preserve actual #81-84/#86-109 history and missing pre-code approval limits; PR4/7/8 complete relevant DoD, two sprint chains, PDF/video. Issue9 close criteria remain separate.

## Historic external evidence boundaries

- Independent Lab6 [acceptance #76](https://github.com/PhraewaS/event-system/issues/76#issuecomment-7102627014): TH035/CrustCraft, meebotsompurin-stack and poom2548;23 Nov20:11:32–20:12:40+07; source da02edd0258aed2aaf6847f87577a717e8f533e9/revision gather-00012-7lx;3/3 accepted with minor limitations. This predates quota/lifecycle/F06 and cannot accept those later changes.
- Existing [4Dec live source record](https://github.com/PhraewaS/event-system/issues/8#issuecomment-7402019155) and [F05 acceptance](https://github.com/PhraewaS/event-system/issues/8#issuecomment-7402093601) concern app89d0d06/revision gather-00017-6hd/lifecycle=true. They are scoped developer checks; no fresh cloud inspection performed by PR2. main a34e2a0 / staging fe01465 are not claimed newly deployed.
- [Issue9](https://github.com/PhraewaS/event-system/issues/9) F06-CLOSE-01–04 remains separate/open. This documentation cannot close feature acceptance, authorize deployment or complete final PDF/video.

## Reproduce the read-only evidence audit

The [verification/reviewer guide](final-coverage-review.md) maps COV-01–06 and explains how to retrieve and reconcile the original CI evidence.

From repo root, Python3.9+ and Git (Windows may use `py`):

```sh
python docs/sprints/evidence/final-coverage/check_matrix.py
```

This verifies exact23 requirements, case/reference totals, two-viewports and one-attempt results, local links/AC IDs/source paths, tested-source hashes and unchanged execution inputs; checks docs-only diff and preserved historical bodies. It does not recreate the hosted execution, fetch external records or execute product/DB/cloud tests. The checked JSON is a derivative snapshot of the linked original evidence, not a cryptographically signed attestation.

## Review and integration gate

- COV-01–06 in #112 govern this PR. Author-side matrix verification is not independent reviewer approval. Request guluJa on current head, successful current PR CI, reviewed actual staging integration and post-merge checks before closing #112/Done.
- Static audit and actual PR head/run/results are recorded in the PR description after they exist. Source-bound staging evidence above remains at fe01465; never rewrite it to claim the future PR ran those historic results.
- Release/main integration, deployment, clean reproduction, final QA/UAT and PDF/video remain separate work. No self-merge, auto-merge, credential/config/DB/cloud mutation or Issue9 close.
