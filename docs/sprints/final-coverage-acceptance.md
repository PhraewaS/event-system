# Acceptance criteria to recorded cases

[Requirement matrix](final-coverage-results.md) · [case catalog](final-coverage-cases.md) · [JSON snapshot](evidence/final-coverage/staging-results.json)

This bridge expands all66 AC IDs referenced by the23 requirement rows. It is not an inventory of every historical process clause in the repository. Shared ACs may list additional supporting assertions beyond a requirement's narrower selected-case set; no whole AC is accepted merely because one listed assertion passes. Per-requirement roles/fixtures and all G01–G07 final gaps still apply.

Source/result for all automated rows: immutable `fe014650a26a615640b6798aa3505b093e7e5ad8`, actual staging push [CI47316993379](https://github.com/PhraewaS/event-system/actions/runs/47316993379). Expected outcomes below are bounded assertion summaries; actual is CI PASS for that exact case set. **Every final AC acceptance remains incomplete.** Q14 is a process criterion and has no automated PASS or product-test allocation.

### AC-01

- Requirements: FR-01
- Contract: [sprint-1.md](../../docs/sprint-1.md)
- Expected: Valid/invalid login and generic errors; hashing/length and role identity
- Actual/status: **AUTOMATED_SUBSET_PASS** — PASS for the listed assertions at fe01465 / CI47316993379 only; final acceptance remains incomplete.
- Cases: [APP-001](final-coverage-cases.md#app-001), [APP-229](final-coverage-cases.md#app-229), [APP-232](final-coverage-cases.md#app-232)
- Remaining: G01, G02

### AC-02

- Requirements: FR-01, NFR-01
- Contract: [sprint-1.md](../../docs/sprint-1.md)
- Expected: Session regeneration/fixed8h expiry/logout/new API persistence and production cookie attributes
- Actual/status: **AUTOMATED_SUBSET_PASS** — PASS for the listed assertions at fe01465 / CI47316993379 only; final acceptance remains incomplete.
- Cases: [APP-002](final-coverage-cases.md#app-002), [APP-231](final-coverage-cases.md#app-231), [APP-233](final-coverage-cases.md#app-233), [APP-318](final-coverage-cases.md#app-318)
- Remaining: G01, G02, G03, G06

### AC-03

- Requirements: FR-01, BR-04, NFR-02, NFR-04
- Contract: [sprint-1.md](../../docs/sprint-1.md)
- Expected: Server auth/role/CSRF and spoofed identity; denied actions do not write
- Actual/status: **AUTOMATED_SUBSET_PASS** — PASS for the listed assertions at fe01465 / CI47316993379 only; final acceptance remains incomplete.
- Cases: [APP-003](final-coverage-cases.md#app-003), [APP-004](final-coverage-cases.md#app-004), [APP-019](final-coverage-cases.md#app-019), [APP-228](final-coverage-cases.md#app-228), [APP-229](final-coverage-cases.md#app-229), [APP-230](final-coverage-cases.md#app-230), [APP-231](final-coverage-cases.md#app-231), [APP-232](final-coverage-cases.md#app-232), [APP-233](final-coverage-cases.md#app-233), [APP-319](final-coverage-cases.md#app-319)
- Remaining: G01, G02

### AC-04

- Requirements: FR-02, BR-04
- Contract: [sprint-1.md](../../docs/sprint-1.md)
- Expected: Organizer permission and server-assigned owner; publication boundary payload
- Actual/status: **AUTOMATED_SUBSET_PASS** — PASS for the listed assertions at fe01465 / CI47316993379 only; final acceptance remains incomplete.
- Cases: [APP-004](final-coverage-cases.md#app-004), [APP-005](final-coverage-cases.md#app-005), [APP-013](final-coverage-cases.md#app-013)
- Remaining: G01, G02

### AC-05

- Requirements: FR-02, BR-01, BR-03
- Contract: [sprint-1.md](../../docs/sprint-1.md)
- Expected: Validated/trimmed text, integer/date/deadline constraints; invalid location no write
- Actual/status: **AUTOMATED_SUBSET_PASS** — PASS for the listed assertions at fe01465 / CI47316993379 only; final acceptance remains incomplete.
- Cases: [APP-006](final-coverage-cases.md#app-006), [APP-007](final-coverage-cases.md#app-007), [APP-008](final-coverage-cases.md#app-008), [APP-009](final-coverage-cases.md#app-009), [APP-010](final-coverage-cases.md#app-010), [APP-011](final-coverage-cases.md#app-011), [APP-013](final-coverage-cases.md#app-013), [APP-014](final-coverage-cases.md#app-014), [UI-035](final-coverage-cases.md#ui-035), [UI-039](final-coverage-cases.md#ui-039), [UI-041](final-coverage-cases.md#ui-041), [UI-045](final-coverage-cases.md#ui-045)
- Remaining: G01, G02

### AC-06

- Requirements: FR-03, FR-04, NFR-01
- Contract: [daily-quota-contract.md](../../docs/labs/lab-07/daily-quota-contract.md), [sprint-1.md](../../docs/sprint-1.md)
- Expected: Publish/discover/register/persisted personal and owner journey across API/pool/reload
- Actual/status: **AUTOMATED_SUBSET_PASS** — PASS for the listed assertions at fe01465 / CI47316993379 only; final acceptance remains incomplete.
- Cases: [APP-015](final-coverage-cases.md#app-015), [UI-037](final-coverage-cases.md#ui-037), [UI-043](final-coverage-cases.md#ui-043)
- Remaining: G01, G02, G03, G06

### AC-07

- Requirements: FR-04, BR-02, BR-03, NFR-02
- Contract: [daily-quota-contract.md](../../docs/labs/lab-07/daily-quota-contract.md), [sprint-1.md](../../docs/sprint-1.md)
- Expected: Duplicate/full/deadline/absent/forged denials, precedence and post-lock cutoff
- Actual/status: **AUTOMATED_SUBSET_PASS** — PASS for the listed assertions at fe01465 / CI47316993379 only; final acceptance remains incomplete.
- Cases: [APP-016](final-coverage-cases.md#app-016), [APP-020](final-coverage-cases.md#app-020), [APP-021](final-coverage-cases.md#app-021), [APP-362](final-coverage-cases.md#app-362), [APP-363](final-coverage-cases.md#app-363), [APP-364](final-coverage-cases.md#app-364), [APP-365](final-coverage-cases.md#app-365)
- Remaining: G01, G02

### AC-08

- Requirements: FR-04, BR-01, NFR-02
- Contract: [daily-quota-contract.md](../../docs/labs/lab-07/daily-quota-contract.md), [sprint-1.md](../../docs/sprint-1.md)
- Expected: Two independent API/DB instances race for last seat; one saved winner, one EVENT_FULL
- Actual/status: **AUTOMATED_SUBSET_PASS** — PASS for the listed assertions at fe01465 / CI47316993379 only; final acceptance remains incomplete.
- Cases: [APP-017](final-coverage-cases.md#app-017), [UI-023](final-coverage-cases.md#ui-023), [UI-025](final-coverage-cases.md#ui-025)
- Remaining: G01, G02

### AC-09

- Requirements: FR-04, BR-04, BR-10, NFR-02, NFR-04
- Contract: [sprint-1.md](../../docs/sprint-1.md)
- Expected: Own-only registration access and complete caller-scoped pagination
- Actual/status: **AUTOMATED_SUBSET_PASS** — PASS for the listed assertions at fe01465 / CI47316993379 only; final acceptance remains incomplete.
- Cases: [APP-018](final-coverage-cases.md#app-018), [APP-019](final-coverage-cases.md#app-019), [APP-022](final-coverage-cases.md#app-022)
- Remaining: G01, G02

### AC-10

- Requirements: FR-05, BR-04, BR-10, NFR-02, NFR-04
- Contract: [sprint-1.md](../../docs/sprint-1.md)
- Expected: Owner/role/changed ownership recheck and complete private events/roster pagination
- Actual/status: **AUTOMATED_SUBSET_PASS** — PASS for the listed assertions at fe01465 / CI47316993379 only; final acceptance remains incomplete.
- Cases: [APP-023](final-coverage-cases.md#app-023), [APP-025](final-coverage-cases.md#app-025), [APP-026](final-coverage-cases.md#app-026), [APP-027](final-coverage-cases.md#app-027), [APP-028](final-coverage-cases.md#app-028)
- Remaining: G01, G02

### AC-11

- Requirements: FR-05, NFR-05
- Contract: [sprint-1.md](../../docs/sprint-1.md)
- Expected: DB constraints, real migration/seed repeatability; selected assertions only
- Actual/status: **AUTOMATED_SUBSET_PASS** — PASS for the listed assertions at fe01465 / CI47316993379 only; final acceptance remains incomplete.
- Cases: [APP-024](final-coverage-cases.md#app-024), [APP-361](final-coverage-cases.md#app-361)
- Remaining: G01, G02, G03, G05, G06, G07

### AC-12-01

- Requirements: NFR-03
- Contract: [sprint-1.md](../../docs/sprint-1.md)
- Expected: Real identity/login/logout/private sign-in
- Actual/status: **AUTOMATED_SUBSET_PASS** — PASS for the listed assertions at fe01465 / CI47316993379 only; final acceptance remains incomplete.
- Cases: [UI-037](final-coverage-cases.md#ui-037), [UI-038](final-coverage-cases.md#ui-038), [UI-043](final-coverage-cases.md#ui-043), [UI-044](final-coverage-cases.md#ui-044)
- Remaining: G01, G02, G04

### AC-12-02

- Requirements: NFR-03
- Contract: [sprint-1.md](../../docs/sprint-1.md)
- Expected: Role navigation/private route and backend ownership denial
- Actual/status: **AUTOMATED_SUBSET_PASS** — PASS for the listed assertions at fe01465 / CI47316993379 only; final acceptance remains incomplete.
- Cases: [APP-003](final-coverage-cases.md#app-003), [APP-023](final-coverage-cases.md#app-023), [APP-025](final-coverage-cases.md#app-025), [UI-038](final-coverage-cases.md#ui-038), [UI-044](final-coverage-cases.md#ui-044)
- Remaining: G01, G02, G04

### AC-12-03

- Requirements: NFR-03
- Contract: [sprint-1.md](../../docs/sprint-1.md)
- Expected: Discovery/search/no-match/full/closed states
- Actual/status: **AUTOMATED_SUBSET_PASS** — PASS for the listed assertions at fe01465 / CI47316993379 only; final acceptance remains incomplete.
- Cases: [UI-037](final-coverage-cases.md#ui-037), [UI-039](final-coverage-cases.md#ui-039), [UI-043](final-coverage-cases.md#ui-043), [UI-045](final-coverage-cases.md#ui-045)
- Remaining: G01, G02, G04

### AC-12-04

- Requirements: NFR-03
- Contract: [sprint-1.md](../../docs/sprint-1.md)
- Expected: Publish confirmation/invalid deadline no write
- Actual/status: **AUTOMATED_SUBSET_PASS** — PASS for the listed assertions at fe01465 / CI47316993379 only; final acceptance remains incomplete.
- Cases: [APP-004](final-coverage-cases.md#app-004), [APP-005](final-coverage-cases.md#app-005), [APP-011](final-coverage-cases.md#app-011), [APP-012](final-coverage-cases.md#app-012), [APP-013](final-coverage-cases.md#app-013), [APP-014](final-coverage-cases.md#app-014), [UI-037](final-coverage-cases.md#ui-037), [UI-039](final-coverage-cases.md#ui-039), [UI-043](final-coverage-cases.md#ui-043), [UI-045](final-coverage-cases.md#ui-045)
- Remaining: G01, G02, G04

### AC-12-05

- Requirements: NFR-03
- Contract: [sprint-1.md](../../docs/sprint-1.md)
- Expected: Persisted reservation and consistent owner roster/full rejection
- Actual/status: **AUTOMATED_SUBSET_PASS** — PASS for the listed assertions at fe01465 / CI47316993379 only; final acceptance remains incomplete.
- Cases: [APP-015](final-coverage-cases.md#app-015), [APP-016](final-coverage-cases.md#app-016), [APP-017](final-coverage-cases.md#app-017), [APP-018](final-coverage-cases.md#app-018), [APP-019](final-coverage-cases.md#app-019), [APP-020](final-coverage-cases.md#app-020), [APP-021](final-coverage-cases.md#app-021), [APP-022](final-coverage-cases.md#app-022), [APP-043](final-coverage-cases.md#app-043), [UI-037](final-coverage-cases.md#ui-037), [UI-043](final-coverage-cases.md#ui-043)
- Remaining: G01, G02, G04

### AC-12-06

- Requirements: NFR-03
- Contract: [sprint-1.md](../../docs/sprint-1.md)
- Expected: Loading/empty/failure and real expired-session in-app re-login; declared list faults injected only
- Actual/status: **AUTOMATED_SUBSET_PASS** — PASS for the listed assertions at fe01465 / CI47316993379 only; final acceptance remains incomplete.
- Cases: [APP-251](final-coverage-cases.md#app-251), [APP-252](final-coverage-cases.md#app-252), [APP-253](final-coverage-cases.md#app-253), [UI-040](final-coverage-cases.md#ui-040), [UI-046](final-coverage-cases.md#ui-046)
- Remaining: G01, G02, G04

### AC-12-07

- Requirements: NFR-03
- Contract: [sprint-1.md](../../docs/sprint-1.md)
- Expected: Selected390/1440 labels/status/focus/no-overflow journeys, not exhaustive accessibility
- Actual/status: **AUTOMATED_SUBSET_PASS** — PASS for the listed assertions at fe01465 / CI47316993379 only; final acceptance remains incomplete.
- Cases: [UI-023](final-coverage-cases.md#ui-023), [UI-024](final-coverage-cases.md#ui-024), [UI-025](final-coverage-cases.md#ui-025), [UI-026](final-coverage-cases.md#ui-026), [UI-037](final-coverage-cases.md#ui-037), [UI-038](final-coverage-cases.md#ui-038), [UI-039](final-coverage-cases.md#ui-039), [UI-040](final-coverage-cases.md#ui-040), [UI-043](final-coverage-cases.md#ui-043), [UI-044](final-coverage-cases.md#ui-044), [UI-045](final-coverage-cases.md#ui-045), [UI-046](final-coverage-cases.md#ui-046)
- Remaining: G01, G02, G04

### AC-12-08

- Requirements: NFR-03
- Contract: [sprint-1.md](../../docs/sprint-1.md)
- Expected: Concurrent CSRF bootstrap/failure retry/login/logout/re-login
- Actual/status: **AUTOMATED_SUBSET_PASS** — PASS for the listed assertions at fe01465 / CI47316993379 only; final acceptance remains incomplete.
- Cases: [APP-249](final-coverage-cases.md#app-249), [APP-250](final-coverage-cases.md#app-250), [UI-037](final-coverage-cases.md#ui-037), [UI-038](final-coverage-cases.md#ui-038), [UI-043](final-coverage-cases.md#ui-043), [UI-044](final-coverage-cases.md#ui-044)
- Remaining: G01, G02, G04

### AC-FOUND-01

- Requirements: NFR-01, NFR-05
- Contract: [sprint-1.md](../../docs/sprint-1.md)
- Expected: Real seed/migration/idempotence and independent connection; full final restart remains G03
- Actual/status: **AUTOMATED_SUBSET_PASS** — PASS for the listed assertions at fe01465 / CI47316993379 only; final acceptance remains incomplete.
- Cases: [APP-024](final-coverage-cases.md#app-024), [APP-237](final-coverage-cases.md#app-237), [APP-238](final-coverage-cases.md#app-238), [APP-239](final-coverage-cases.md#app-239), [APP-240](final-coverage-cases.md#app-240), [APP-241](final-coverage-cases.md#app-241), [APP-242](final-coverage-cases.md#app-242), [APP-243](final-coverage-cases.md#app-243), [APP-244](final-coverage-cases.md#app-244), [APP-245](final-coverage-cases.md#app-245), [APP-246](final-coverage-cases.md#app-246), [APP-247](final-coverage-cases.md#app-247), [APP-248](final-coverage-cases.md#app-248), [APP-361](final-coverage-cases.md#app-361)
- Remaining: G01, G03, G05, G06, G07

### AC-FOUND-03

- Requirements: NFR-05
- Contract: [sprint-1.md](../../docs/sprint-1.md)
- Expected: Health/readiness supports environment check; hosted install/build/image are run-level evidence; clean reproduction remains G05
- Actual/status: **AUTOMATED_SUBSET_PASS** — PASS for the listed assertions at fe01465 / CI47316993379 only; final acceptance remains incomplete.
- Cases: [APP-346](final-coverage-cases.md#app-346), [APP-347](final-coverage-cases.md#app-347), [APP-348](final-coverage-cases.md#app-348), [APP-349](final-coverage-cases.md#app-349), [APP-360](final-coverage-cases.md#app-360)
- Remaining: G01, G03, G05, G06, G07

### AC-L7-Q01

- Requirements: FR-04, BR-11
- Contract: [daily-quota-contract.md](../../docs/labs/lab-07/daily-quota-contract.md), [sprint-1.md](../../docs/sprint-1.md)
- Expected: Two eligible same-day reservations persist, third denied
- Actual/status: **AUTOMATED_SUBSET_PASS** — PASS for the listed assertions at fe01465 / CI47316993379 only; final acceptance remains incomplete.
- Cases: [APP-130](final-coverage-cases.md#app-130), [UI-005](final-coverage-cases.md#ui-005), [UI-011](final-coverage-cases.md#ui-011)
- Remaining: G01, G02, G07

### AC-L7-Q02

- Requirements: FR-04, BR-11
- Contract: [daily-quota-contract.md](../../docs/labs/lab-07/daily-quota-contract.md)
- Expected: Count≥2 including legacy no third write
- Actual/status: **AUTOMATED_SUBSET_PASS** — PASS for the listed assertions at fe01465 / CI47316993379 only; final acceptance remains incomplete.
- Cases: [APP-125](final-coverage-cases.md#app-125), [APP-130](final-coverage-cases.md#app-130), [APP-134](final-coverage-cases.md#app-134)
- Remaining: G01, G02, G07

### AC-L7-Q03

- Requirements: BR-11
- Contract: [daily-quota-contract.md](../../docs/labs/lab-07/daily-quota-contract.md)
- Expected: Different date and different Participant are independent
- Actual/status: **AUTOMATED_SUBSET_PASS** — PASS for the listed assertions at fe01465 / CI47316993379 only; final acceptance remains incomplete.
- Cases: [APP-125](final-coverage-cases.md#app-125), [APP-131](final-coverage-cases.md#app-131)
- Remaining: G01, G02, G07

### AC-L7-Q04

- Requirements: BR-11
- Contract: [daily-quota-contract.md](../../docs/labs/lab-07/daily-quota-contract.md)
- Expected: Thai midnight/UTC-date/offset and browser UTC classification agree
- Actual/status: **AUTOMATED_SUBSET_PASS** — PASS for the listed assertions at fe01465 / CI47316993379 only; final acceptance remains incomplete.
- Cases: [APP-131](final-coverage-cases.md#app-131), [APP-357](final-coverage-cases.md#app-357), [APP-358](final-coverage-cases.md#app-358), [UI-008](final-coverage-cases.md#ui-008), [UI-014](final-coverage-cases.md#ui-014)
- Remaining: G01, G02, G07

### AC-L7-Q05

- Requirements: BR-11
- Contract: [daily-quota-contract.md](../../docs/labs/lab-07/daily-quota-contract.md)
- Expected: Existing duplicate/deadline/capacity precedence retained
- Actual/status: **AUTOMATED_SUBSET_PASS** — PASS for the listed assertions at fe01465 / CI47316993379 only; final acceptance remains incomplete.
- Cases: [APP-124](final-coverage-cases.md#app-124), [APP-132](final-coverage-cases.md#app-132), [APP-136](final-coverage-cases.md#app-136)
- Remaining: G01, G02, G07

### AC-L7-Q06

- Requirements: BR-11
- Contract: [daily-quota-contract.md](../../docs/labs/lab-07/daily-quota-contract.md)
- Expected: Auth/role/CSRF/UUID/body/missing-event denials unchanged
- Actual/status: **AUTOMATED_SUBSET_PASS** — PASS for the listed assertions at fe01465 / CI47316993379 only; final acceptance remains incomplete.
- Cases: [APP-133](final-coverage-cases.md#app-133)
- Remaining: G01, G02, G07

### AC-L7-Q07

- Requirements: BR-11, NFR-04
- Contract: [daily-quota-contract.md](../../docs/labs/lab-07/daily-quota-contract.md)
- Expected: Private validated date aggregate/no writes; remaining floor
- Actual/status: **AUTOMATED_SUBSET_PASS** — PASS for the listed assertions at fe01465 / CI47316993379 only; final acceptance remains incomplete.
- Cases: [APP-134](final-coverage-cases.md#app-134), [APP-138](final-coverage-cases.md#app-138), [APP-359](final-coverage-cases.md#app-359)
- Remaining: G01, G02, G07

### AC-L7-Q08

- Requirements: FR-04, BR-11
- Contract: [daily-quota-contract.md](../../docs/labs/lab-07/daily-quota-contract.md)
- Expected: Competing pools allow only one remaining quota slot; last-seat invariant
- Actual/status: **AUTOMATED_SUBSET_PASS** — PASS for the listed assertions at fe01465 / CI47316993379 only; final acceptance remains incomplete.
- Cases: [APP-127](final-coverage-cases.md#app-127), [APP-135](final-coverage-cases.md#app-135), [APP-136](final-coverage-cases.md#app-136)
- Remaining: G01, G02, G07

### AC-L7-Q09

- Requirements: BR-11
- Contract: [daily-quota-contract.md](../../docs/labs/lab-07/daily-quota-contract.md)
- Expected: Legacy IDs/history/private reads persist after fresh pool; ACTIVE-only extension applies
- Actual/status: **AUTOMATED_SUBSET_PASS** — PASS for the listed assertions at fe01465 / CI47316993379 only; final acceptance remains incomplete.
- Cases: [APP-125](final-coverage-cases.md#app-125), [APP-137](final-coverage-cases.md#app-137)
- Remaining: G01, G02, G07

### AC-L7-Q10

- Requirements: BR-11, NFR-04
- Contract: [daily-quota-contract.md](../../docs/labs/lab-07/daily-quota-contract.md)
- Expected: Aggregate counts all persisted relevant rows beyond first200, ACTIVE-only extension
- Actual/status: **AUTOMATED_SUBSET_PASS** — PASS for the listed assertions at fe01465 / CI47316993379 only; final acceptance remains incomplete.
- Cases: [APP-125](final-coverage-cases.md#app-125), [APP-139](final-coverage-cases.md#app-139)
- Remaining: G01, G02, G07

### AC-L7-Q11

- Requirements: BR-11
- Contract: [daily-quota-contract.md](../../docs/labs/lab-07/daily-quota-contract.md)
- Expected: Own quota/detail, disabled/retry/stale409/navigation
- Actual/status: **AUTOMATED_SUBSET_PASS** — PASS for the listed assertions at fe01465 / CI47316993379 only; final acceptance remains incomplete.
- Cases: [UI-005](final-coverage-cases.md#ui-005), [UI-006](final-coverage-cases.md#ui-006), [UI-008](final-coverage-cases.md#ui-008), [UI-009](final-coverage-cases.md#ui-009), [UI-010](final-coverage-cases.md#ui-010), [UI-011](final-coverage-cases.md#ui-011), [UI-012](final-coverage-cases.md#ui-012), [UI-014](final-coverage-cases.md#ui-014), [UI-015](final-coverage-cases.md#ui-015), [UI-016](final-coverage-cases.md#ui-016)
- Remaining: G01, G02, G07

### AC-L7-Q12

- Requirements: BR-11
- Contract: [daily-quota-contract.md](../../docs/labs/lab-07/daily-quota-contract.md)
- Expected: Switch/logout and late old-account200/401 cannot overwrite new state
- Actual/status: **AUTOMATED_SUBSET_PASS** — PASS for the listed assertions at fe01465 / CI47316993379 only; final acceptance remains incomplete.
- Cases: [APP-254](final-coverage-cases.md#app-254), [APP-255](final-coverage-cases.md#app-255), [APP-256](final-coverage-cases.md#app-256), [APP-257](final-coverage-cases.md#app-257), [UI-006](final-coverage-cases.md#ui-006), [UI-009](final-coverage-cases.md#ui-009), [UI-010](final-coverage-cases.md#ui-010), [UI-012](final-coverage-cases.md#ui-012), [UI-015](final-coverage-cases.md#ui-015), [UI-016](final-coverage-cases.md#ui-016)
- Remaining: G01, G02, G07

### AC-L7-Q13

- Requirements: BR-11, NFR-03
- Contract: [daily-quota-contract.md](../../docs/labs/lab-07/daily-quota-contract.md)
- Expected: 390/1440 quota/error UI and retained S1/Lab6 journeys
- Actual/status: **AUTOMATED_SUBSET_PASS** — PASS for the listed assertions at fe01465 / CI47316993379 only; final acceptance remains incomplete.
- Cases: [APP-006](final-coverage-cases.md#app-006), [APP-007](final-coverage-cases.md#app-007), [APP-008](final-coverage-cases.md#app-008), [APP-009](final-coverage-cases.md#app-009), [APP-010](final-coverage-cases.md#app-010), [UI-005](final-coverage-cases.md#ui-005), [UI-006](final-coverage-cases.md#ui-006), [UI-007](final-coverage-cases.md#ui-007), [UI-008](final-coverage-cases.md#ui-008), [UI-009](final-coverage-cases.md#ui-009), [UI-010](final-coverage-cases.md#ui-010), [UI-011](final-coverage-cases.md#ui-011), [UI-012](final-coverage-cases.md#ui-012), [UI-013](final-coverage-cases.md#ui-013), [UI-014](final-coverage-cases.md#ui-014), [UI-015](final-coverage-cases.md#ui-015), [UI-016](final-coverage-cases.md#ui-016), [UI-035](final-coverage-cases.md#ui-035), [UI-036](final-coverage-cases.md#ui-036), [UI-037](final-coverage-cases.md#ui-037), [UI-038](final-coverage-cases.md#ui-038), [UI-039](final-coverage-cases.md#ui-039), [UI-040](final-coverage-cases.md#ui-040), [UI-041](final-coverage-cases.md#ui-041), [UI-042](final-coverage-cases.md#ui-042), [UI-043](final-coverage-cases.md#ui-043), [UI-044](final-coverage-cases.md#ui-044), [UI-045](final-coverage-cases.md#ui-045), [UI-046](final-coverage-cases.md#ui-046)
- Remaining: G01, G02, G04, G07

### AC-L7-Q14

- Requirements: BR-11
- Contract: [daily-quota-contract.md](../../docs/labs/lab-07/daily-quota-contract.md)
- Expected: Actual Issue→contract→meaningful RED/GREEN→independent review→integration/release/deploy chain
- Actual/status: **PROCESS_EVIDENCE_PENDING** — Historical chain linked; no new automated product-case PASS attributed to this process AC. Final process/assessed-version audit remains G07.
- Cases: None — process evidence, not an automated product case.
- Remaining: G07, G01
- Historical chain: [record1](https://github.com/PhraewaS/event-system/issues/81), [record2](https://github.com/PhraewaS/event-system/pull/82), [record3](https://github.com/PhraewaS/event-system/pull/83), [record4](https://github.com/PhraewaS/event-system/pull/84)

### AC-PUB-01

- Requirements: FR-02, FR-03
- Contract: [sprint-1.md](../../docs/sprint-1.md)
- Expected: Anonymous persisted discovery/detail and pagination without private fields
- Actual/status: **AUTOMATED_SUBSET_PASS** — PASS for the listed assertions at fe01465 / CI47316993379 only; final acceptance remains incomplete.
- Cases: [APP-012](final-coverage-cases.md#app-012)
- Remaining: G01, G02

### AC-VER-02

- Requirements: NFR-03
- Contract: [sprint-1.md](../../docs/sprint-1.md)
- Expected: UI winner/loser/owner/SQL consistency plus real API concurrency
- Actual/status: **AUTOMATED_SUBSET_PASS** — PASS for the listed assertions at fe01465 / CI47316993379 only; final acceptance remains incomplete.
- Cases: [APP-017](final-coverage-cases.md#app-017), [APP-021](final-coverage-cases.md#app-021), [UI-023](final-coverage-cases.md#ui-023), [UI-025](final-coverage-cases.md#ui-025)
- Remaining: G01, G02, G04

### AC-VER-03

- Requirements: NFR-03, NFR-04
- Contract: [sprint-1.md](../../docs/sprint-1.md)
- Expected: Real >200 fixtures and complete caller-scoped continuation; selected no-overflow UI
- Actual/status: **AUTOMATED_SUBSET_PASS** — PASS for the listed assertions at fe01465 / CI47316993379 only; final acceptance remains incomplete.
- Cases: [APP-022](final-coverage-cases.md#app-022), [APP-026](final-coverage-cases.md#app-026), [APP-027](final-coverage-cases.md#app-027), [UI-024](final-coverage-cases.md#ui-024), [UI-026](final-coverage-cases.md#ui-026)
- Remaining: G01, G02, G04

### F06-AC01

- Requirements: FR-07, BR-08, NFR-01
- Contract: [F-06-attendance.md](../../docs/features/F-06-attendance.md)
- Expected: Owner started ACTIVE200 persists first actor/time/ID and preserves allocation
- Actual/status: **AUTOMATED_SUBSET_PASS** — PASS for the listed assertions at fe01465 / CI47316993379 only; final acceptance remains incomplete.
- Cases: [APP-218](final-coverage-cases.md#app-218), [UI-001](final-coverage-cases.md#ui-001), [UI-003](final-coverage-cases.md#ui-003)
- Remaining: G01, G02, G03, G06

### F06-AC02

- Requirements: FR-07, BR-08, NFR-02
- Contract: [F-06-attendance.md](../../docs/features/F-06-attendance.md)
- Expected: Repeated/concurrent owner calls preserve first mark and one row
- Actual/status: **AUTOMATED_SUBSET_PASS** — PASS for the listed assertions at fe01465 / CI47316993379 only; final acceptance remains incomplete.
- Cases: [APP-218](final-coverage-cases.md#app-218)
- Remaining: G01, G02, G03

### F06-AC03

- Requirements: FR-07, BR-08
- Contract: [F-06-attendance.md](../../docs/features/F-06-attendance.md)
- Expected: Before-start/CANCELLED409 no write plus exact PostgreSQL microsecond boundary
- Actual/status: **AUTOMATED_SUBSET_PASS** — PASS for the listed assertions at fe01465 / CI47316993379 only; final acceptance remains incomplete.
- Cases: [APP-220](final-coverage-cases.md#app-220), [APP-221](final-coverage-cases.md#app-221), [APP-222](final-coverage-cases.md#app-222), [APP-223](final-coverage-cases.md#app-223), [UI-002](final-coverage-cases.md#ui-002), [UI-004](final-coverage-cases.md#ui-004)
- Remaining: G01, G02, G03

### F06-AC04

- Requirements: FR-05, FR-07, BR-04, BR-10, NFR-02
- Contract: [F-06-attendance.md](../../docs/features/F-06-attendance.md)
- Expected: 401/403/404, CSRF and strict IDs/body/report query protect private state
- Actual/status: **AUTOMATED_SUBSET_PASS** — PASS for the listed assertions at fe01465 / CI47316993379 only; final acceptance remains incomplete.
- Cases: [APP-224](final-coverage-cases.md#app-224), [APP-225](final-coverage-cases.md#app-225), [UI-002](final-coverage-cases.md#ui-002), [UI-004](final-coverage-cases.md#ui-004)
- Remaining: G01, G02, G03

### F06-AC05

- Requirements: FR-05, FR-07, BR-09
- Contract: [F-06-attendance.md](../../docs/features/F-06-attendance.md)
- Expected: ACTIVE3/checked1/not2/33.33 then66.67, empty denominator0
- Actual/status: **AUTOMATED_SUBSET_PASS** — PASS for the listed assertions at fe01465 / CI47316993379 only; final acceptance remains incomplete.
- Cases: [APP-219](final-coverage-cases.md#app-219), [APP-226](final-coverage-cases.md#app-226), [UI-001](final-coverage-cases.md#ui-001), [UI-003](final-coverage-cases.md#ui-003)
- Remaining: G01, G02, G03

### F06-AC06

- Requirements: FR-07, NFR-01, NFR-05
- Contract: [F-06-attendance.md](../../docs/features/F-06-attendance.md)
- Expected: Populated003→004 preserves history/NULL marks, actorFK and paired/ACTIVE constraints/replay
- Actual/status: **AUTOMATED_SUBSET_PASS** — PASS for the listed assertions at fe01465 / CI47316993379 only; final acceptance remains incomplete.
- Cases: [APP-227](final-coverage-cases.md#app-227), [APP-320](final-coverage-cases.md#app-320)
- Remaining: G01, G02, G03, G05, G06, G07

### F06-AC07

- Requirements: FR-05, FR-07, NFR-03
- Contract: [F-06-attendance.md](../../docs/features/F-06-attendance.md)
- Expected: Owner real check-in/report persists on reload, future disabled and Participant denied in both viewports
- Actual/status: **AUTOMATED_SUBSET_PASS** — PASS for the listed assertions at fe01465 / CI47316993379 only; final acceptance remains incomplete.
- Cases: [UI-001](final-coverage-cases.md#ui-001), [UI-002](final-coverage-cases.md#ui-002), [UI-003](final-coverage-cases.md#ui-003), [UI-004](final-coverage-cases.md#ui-004)
- Remaining: G01, G02, G03, G04

### S2-A-01

- Requirements: FR-06, NFR-01, NFR-05
- Contract: [F-05A-registration-lifecycle.md](../../docs/features/F-05A-registration-lifecycle.md)
- Expected: Populated upgrade/old-new API coexistence/state-aware rollback and local fencing/config; no new live cutover
- Actual/status: **AUTOMATED_SUBSET_PASS** — PASS for the listed assertions at fe01465 / CI47316993379 only; final acceptance remains incomplete.
- Cases: [APP-234](final-coverage-cases.md#app-234), [APP-235](final-coverage-cases.md#app-235), [APP-236](final-coverage-cases.md#app-236), [APP-350](final-coverage-cases.md#app-350), [APP-351](final-coverage-cases.md#app-351), [APP-369](final-coverage-cases.md#app-369)
- Remaining: G01, G02, G03, G05, G06, G07

### S2-A-02

- Requirements: FR-06, BR-05
- Contract: [F-05A-registration-lifecycle.md](../../docs/features/F-05A-registration-lifecycle.md)
- Expected: Cancel own ACTIVE releases one seat/quota and preserves saved row
- Actual/status: **AUTOMATED_SUBSET_PASS** — PASS for the listed assertions at fe01465 / CI47316993379 only; final acceptance remains incomplete.
- Cases: [APP-120](final-coverage-cases.md#app-120)
- Remaining: G01, G02, G03, G06

### S2-A-03

- Requirements: FR-06, BR-05
- Contract: [F-05A-registration-lifecycle.md](../../docs/features/F-05A-registration-lifecycle.md)
- Expected: Repeated CANCELLED remains unchanged including after cutoff/gatefalse
- Actual/status: **AUTOMATED_SUBSET_PASS** — PASS for the listed assertions at fe01465 / CI47316993379 only; final acceptance remains incomplete.
- Cases: [APP-121](final-coverage-cases.md#app-121)
- Remaining: G01, G02, G03, G06

### S2-A-04

- Requirements: FR-06, BR-03, BR-05
- Contract: [F-05A-registration-lifecycle.md](../../docs/features/F-05A-registration-lifecycle.md)
- Expected: Exact deadline boundaries and observed event-lock-wait rejection without writes
- Actual/status: **AUTOMATED_SUBSET_PASS** — PASS for the listed assertions at fe01465 / CI47316993379 only; final acceptance remains incomplete.
- Cases: [APP-122](final-coverage-cases.md#app-122), [APP-128](final-coverage-cases.md#app-128), [APP-368](final-coverage-cases.md#app-368)
- Remaining: G01, G02, G03, G06

### S2-A-05

- Requirements: FR-04, FR-06, BR-02, BR-06
- Contract: [F-05A-registration-lifecycle.md](../../docs/features/F-05A-registration-lifecycle.md)
- Expected: Reactivate200 same ID/createdAt, new activation fields; normal insert201
- Actual/status: **AUTOMATED_SUBSET_PASS** — PASS for the listed assertions at fe01465 / CI47316993379 only; final acceptance remains incomplete.
- Cases: [APP-123](final-coverage-cases.md#app-123)
- Remaining: G01, G02, G03, G06

### S2-A-06

- Requirements: FR-04, FR-06, BR-02, BR-03, BR-06
- Contract: [F-05A-registration-lifecycle.md](../../docs/features/F-05A-registration-lifecycle.md)
- Expected: Duplicate→deadline→capacity→quota and no rejected writes
- Actual/status: **AUTOMATED_SUBSET_PASS** — PASS for the listed assertions at fe01465 / CI47316993379 only; final acceptance remains incomplete.
- Cases: [APP-124](final-coverage-cases.md#app-124)
- Remaining: G01, G02, G03, G06

### S2-A-07

- Requirements: FR-06, BR-06, BR-11
- Contract: [F-05A-registration-lifecycle.md](../../docs/features/F-05A-registration-lifecycle.md)
- Expected: ACTIVE-only Thai-date/person aggregate beyond200, legacy retained
- Actual/status: **AUTOMATED_SUBSET_PASS** — PASS for the listed assertions at fe01465 / CI47316993379 only; final acceptance remains incomplete.
- Cases: [APP-125](final-coverage-cases.md#app-125), [APP-130](final-coverage-cases.md#app-130), [APP-131](final-coverage-cases.md#app-131), [APP-132](final-coverage-cases.md#app-132), [APP-133](final-coverage-cases.md#app-133), [APP-134](final-coverage-cases.md#app-134), [APP-135](final-coverage-cases.md#app-135), [APP-136](final-coverage-cases.md#app-136), [APP-137](final-coverage-cases.md#app-137), [APP-138](final-coverage-cases.md#app-138), [APP-139](final-coverage-cases.md#app-139), [APP-357](final-coverage-cases.md#app-357), [APP-358](final-coverage-cases.md#app-358), [APP-359](final-coverage-cases.md#app-359), [UI-005](final-coverage-cases.md#ui-005), [UI-006](final-coverage-cases.md#ui-006), [UI-007](final-coverage-cases.md#ui-007), [UI-008](final-coverage-cases.md#ui-008), [UI-009](final-coverage-cases.md#ui-009), [UI-010](final-coverage-cases.md#ui-010), [UI-011](final-coverage-cases.md#ui-011), [UI-012](final-coverage-cases.md#ui-012), [UI-013](final-coverage-cases.md#ui-013), [UI-014](final-coverage-cases.md#ui-014), [UI-015](final-coverage-cases.md#ui-015), [UI-016](final-coverage-cases.md#ui-016)
- Remaining: G01, G02, G03, G06, G07

### S2-A-08

- Requirements: FR-06, BR-04, BR-05, BR-10, NFR-02
- Contract: [F-05A-registration-lifecycle.md](../../docs/features/F-05A-registration-lifecycle.md)
- Expected: Auth/role/foreign owner/CSRF/UUID/strict-body denial no write
- Actual/status: **AUTOMATED_SUBSET_PASS** — PASS for the listed assertions at fe01465 / CI47316993379 only; final acceptance remains incomplete.
- Cases: [APP-126](final-coverage-cases.md#app-126)
- Remaining: G01, G02, G03, G06

### S2-A-09

- Requirements: FR-04, FR-06, BR-02, BR-06, BR-11, NFR-02
- Contract: [F-05A-registration-lifecycle.md](../../docs/features/F-05A-registration-lifecycle.md)
- Expected: Concurrent cancel/reactivate/quota serialized through independent pools
- Actual/status: **AUTOMATED_SUBSET_PASS** — PASS for the listed assertions at fe01465 / CI47316993379 only; final acceptance remains incomplete.
- Cases: [APP-127](final-coverage-cases.md#app-127)
- Remaining: G01, G02, G03, G06, G07

### S2-A-10

- Requirements: FR-06, NFR-03
- Contract: [F-05A-registration-lifecycle.md](../../docs/features/F-05A-registration-lifecycle.md)
- Expected: Cancel/reload/reactivate plus stale deadline, clock and navigation behavior in both viewports
- Actual/status: **AUTOMATED_SUBSET_PASS** — PASS for the listed assertions at fe01465 / CI47316993379 only; final acceptance remains incomplete.
- Cases: [UI-027](final-coverage-cases.md#ui-027), [UI-028](final-coverage-cases.md#ui-028), [UI-029](final-coverage-cases.md#ui-029), [UI-030](final-coverage-cases.md#ui-030), [UI-031](final-coverage-cases.md#ui-031), [UI-032](final-coverage-cases.md#ui-032), [UI-033](final-coverage-cases.md#ui-033), [UI-034](final-coverage-cases.md#ui-034)
- Remaining: G01, G02, G03, G04, G06

### S2-A-11

- Requirements: FR-03, FR-05, FR-06, BR-06, NFR-04
- Contract: [F-05A-registration-lifecycle.md](../../docs/features/F-05A-registration-lifecycle.md)
- Expected: Owner/public/own/quota agree; disabled active mutations503 without changing persisted state
- Actual/status: **AUTOMATED_SUBSET_PASS** — PASS for the listed assertions at fe01465 / CI47316993379 only; final acceptance remains incomplete.
- Cases: [APP-129](final-coverage-cases.md#app-129), [APP-236](final-coverage-cases.md#app-236)
- Remaining: G01, G02, G03, G06

### S2-A-12

- Requirements: FR-06
- Contract: [F-05A-registration-lifecycle.md](../../docs/features/F-05A-registration-lifecycle.md)
- Expected: Inherited S1/Lab6/Lab7 automated regression; no retrospective RED/GREEN or independent approval implied
- Actual/status: **AUTOMATED_SUBSET_PASS** — PASS for the listed assertions at fe01465 / CI47316993379 only; final acceptance remains incomplete.
- Cases: [APP-001](final-coverage-cases.md#app-001), [APP-002](final-coverage-cases.md#app-002), [APP-003](final-coverage-cases.md#app-003), [APP-004](final-coverage-cases.md#app-004), [APP-005](final-coverage-cases.md#app-005), [APP-006](final-coverage-cases.md#app-006), [APP-007](final-coverage-cases.md#app-007), [APP-008](final-coverage-cases.md#app-008), [APP-009](final-coverage-cases.md#app-009), [APP-010](final-coverage-cases.md#app-010), [APP-011](final-coverage-cases.md#app-011), [APP-012](final-coverage-cases.md#app-012), [APP-013](final-coverage-cases.md#app-013), [APP-014](final-coverage-cases.md#app-014), [APP-015](final-coverage-cases.md#app-015), [APP-016](final-coverage-cases.md#app-016), [APP-017](final-coverage-cases.md#app-017), [APP-018](final-coverage-cases.md#app-018), [APP-019](final-coverage-cases.md#app-019), [APP-020](final-coverage-cases.md#app-020), [APP-021](final-coverage-cases.md#app-021), [APP-022](final-coverage-cases.md#app-022), [APP-023](final-coverage-cases.md#app-023), [APP-024](final-coverage-cases.md#app-024), [APP-025](final-coverage-cases.md#app-025), [APP-026](final-coverage-cases.md#app-026), [APP-027](final-coverage-cases.md#app-027), [APP-028](final-coverage-cases.md#app-028), [APP-130](final-coverage-cases.md#app-130), [APP-131](final-coverage-cases.md#app-131), [APP-132](final-coverage-cases.md#app-132), [APP-133](final-coverage-cases.md#app-133), [APP-134](final-coverage-cases.md#app-134), [APP-135](final-coverage-cases.md#app-135), [APP-136](final-coverage-cases.md#app-136), [APP-137](final-coverage-cases.md#app-137), [APP-138](final-coverage-cases.md#app-138), [APP-139](final-coverage-cases.md#app-139), [APP-228](final-coverage-cases.md#app-228), [APP-229](final-coverage-cases.md#app-229), [APP-230](final-coverage-cases.md#app-230), [APP-231](final-coverage-cases.md#app-231), [APP-232](final-coverage-cases.md#app-232), [APP-233](final-coverage-cases.md#app-233), [APP-249](final-coverage-cases.md#app-249), [APP-250](final-coverage-cases.md#app-250), [APP-251](final-coverage-cases.md#app-251), [APP-252](final-coverage-cases.md#app-252), [APP-253](final-coverage-cases.md#app-253), [APP-254](final-coverage-cases.md#app-254), [APP-255](final-coverage-cases.md#app-255), [APP-256](final-coverage-cases.md#app-256), [APP-257](final-coverage-cases.md#app-257), [APP-317](final-coverage-cases.md#app-317), [APP-318](final-coverage-cases.md#app-318), [APP-319](final-coverage-cases.md#app-319), [APP-357](final-coverage-cases.md#app-357), [APP-358](final-coverage-cases.md#app-358), [APP-359](final-coverage-cases.md#app-359), [UI-001](final-coverage-cases.md#ui-001), [UI-002](final-coverage-cases.md#ui-002), [UI-003](final-coverage-cases.md#ui-003), [UI-004](final-coverage-cases.md#ui-004), [UI-005](final-coverage-cases.md#ui-005), [UI-006](final-coverage-cases.md#ui-006), [UI-007](final-coverage-cases.md#ui-007), [UI-008](final-coverage-cases.md#ui-008), [UI-009](final-coverage-cases.md#ui-009), [UI-010](final-coverage-cases.md#ui-010), [UI-011](final-coverage-cases.md#ui-011), [UI-012](final-coverage-cases.md#ui-012), [UI-013](final-coverage-cases.md#ui-013), [UI-014](final-coverage-cases.md#ui-014), [UI-015](final-coverage-cases.md#ui-015), [UI-016](final-coverage-cases.md#ui-016), [UI-017](final-coverage-cases.md#ui-017), [UI-018](final-coverage-cases.md#ui-018), [UI-019](final-coverage-cases.md#ui-019), [UI-020](final-coverage-cases.md#ui-020), [UI-021](final-coverage-cases.md#ui-021), [UI-022](final-coverage-cases.md#ui-022), [UI-023](final-coverage-cases.md#ui-023), [UI-024](final-coverage-cases.md#ui-024), [UI-025](final-coverage-cases.md#ui-025), [UI-026](final-coverage-cases.md#ui-026), [UI-027](final-coverage-cases.md#ui-027), [UI-028](final-coverage-cases.md#ui-028), [UI-029](final-coverage-cases.md#ui-029), [UI-030](final-coverage-cases.md#ui-030), [UI-031](final-coverage-cases.md#ui-031), [UI-032](final-coverage-cases.md#ui-032), [UI-033](final-coverage-cases.md#ui-033), [UI-034](final-coverage-cases.md#ui-034), [UI-035](final-coverage-cases.md#ui-035), [UI-036](final-coverage-cases.md#ui-036), [UI-037](final-coverage-cases.md#ui-037), [UI-038](final-coverage-cases.md#ui-038), [UI-039](final-coverage-cases.md#ui-039), [UI-040](final-coverage-cases.md#ui-040), [UI-041](final-coverage-cases.md#ui-041), [UI-042](final-coverage-cases.md#ui-042), [UI-043](final-coverage-cases.md#ui-043), [UI-044](final-coverage-cases.md#ui-044), [UI-045](final-coverage-cases.md#ui-045), [UI-046](final-coverage-cases.md#ui-046)
- Remaining: G01, G02, G03, G06

### S2-B-01

- Requirements: FR-06, BR-01, BR-07
- Contract: [F-05B-event-capacity.md](../../docs/features/F-05B-event-capacity.md)
- Expected: Strict integer1..1,000,000 and payload/UUID/JSON validation no write
- Actual/status: **AUTOMATED_SUBSET_PASS** — PASS for the listed assertions at fe01465 / CI47316993379 only; final acceptance remains incomplete.
- Cases: [APP-030](final-coverage-cases.md#app-030), [APP-366](final-coverage-cases.md#app-366)
- Remaining: G01, G02, G03, G06

### S2-B-02

- Requirements: FR-06, BR-07
- Contract: [F-05B-event-capacity.md](../../docs/features/F-05B-event-capacity.md)
- Expected: Owner increases/decreases without changing registrations/quota
- Actual/status: **AUTOMATED_SUBSET_PASS** — PASS for the listed assertions at fe01465 / CI47316993379 only; final acceptance remains incomplete.
- Cases: [APP-029](final-coverage-cases.md#app-029)
- Remaining: G01, G02, G03, G06

### S2-B-03

- Requirements: FR-06, BR-01, BR-07
- Contract: [F-05B-event-capacity.md](../../docs/features/F-05B-event-capacity.md)
- Expected: Equal ACTIVE count/no-op and minimum capacity preserve history
- Actual/status: **AUTOMATED_SUBSET_PASS** — PASS for the listed assertions at fe01465 / CI47316993379 only; final acceptance remains incomplete.
- Cases: [APP-031](final-coverage-cases.md#app-031)
- Remaining: G01, G02, G03, G06

### S2-B-04

- Requirements: FR-06, BR-01, BR-07
- Contract: [F-05B-event-capacity.md](../../docs/features/F-05B-event-capacity.md)
- Expected: Below ACTIVE409 CAPACITY_BELOW_ACTIVE_COUNT with exact unchanged snapshot
- Actual/status: **AUTOMATED_SUBSET_PASS** — PASS for the listed assertions at fe01465 / CI47316993379 only; final acceptance remains incomplete.
- Cases: [APP-032](final-coverage-cases.md#app-032)
- Remaining: G01, G02, G03, G06

### S2-B-05

- Requirements: FR-06, BR-03, BR-07
- Contract: [F-05B-event-capacity.md](../../docs/features/F-05B-event-capacity.md)
- Expected: Closed no-op/deadline precedence and DB clock after observed lock wait
- Actual/status: **AUTOMATED_SUBSET_PASS** — PASS for the listed assertions at fe01465 / CI47316993379 only; final acceptance remains incomplete.
- Cases: [APP-033](final-coverage-cases.md#app-033), [APP-042](final-coverage-cases.md#app-042), [APP-367](final-coverage-cases.md#app-367)
- Remaining: G01, G02, G03, G06

### S2-B-06

- Requirements: FR-06, BR-04, BR-07, BR-10, NFR-02
- Contract: [F-05B-event-capacity.md](../../docs/features/F-05B-event-capacity.md)
- Expected: Visitor/Participant/foreign owner/CSRF/absent private event denied
- Actual/status: **AUTOMATED_SUBSET_PASS** — PASS for the listed assertions at fe01465 / CI47316993379 only; final acceptance remains incomplete.
- Cases: [APP-034](final-coverage-cases.md#app-034)
- Remaining: G01, G02, G03, G06

### S2-B-07

- Requirements: FR-06, BR-01, BR-07, NFR-02
- Contract: [F-05B-event-capacity.md](../../docs/features/F-05B-event-capacity.md)
- Expected: Independent-pool races and all6 legal serial reduction/cancel/reactivate orders
- Actual/status: **AUTOMATED_SUBSET_PASS** — PASS for the listed assertions at fe01465 / CI47316993379 only; final acceptance remains incomplete.
- Cases: [APP-035](final-coverage-cases.md#app-035), [APP-036](final-coverage-cases.md#app-036), [APP-037](final-coverage-cases.md#app-037), [APP-038](final-coverage-cases.md#app-038), [APP-039](final-coverage-cases.md#app-039), [APP-040](final-coverage-cases.md#app-040), [APP-041](final-coverage-cases.md#app-041)
- Remaining: G01, G02, G03, G06

### S2-B-08

- Requirements: FR-03, FR-06, BR-07, NFR-03
- Contract: [F-05B-event-capacity.md](../../docs/features/F-05B-event-capacity.md)
- Expected: Real form/reload/public/participant/owner counts and unchanged quota
- Actual/status: **AUTOMATED_SUBSET_PASS** — PASS for the listed assertions at fe01465 / CI47316993379 only; final acceptance remains incomplete.
- Cases: [UI-017](final-coverage-cases.md#ui-017), [UI-020](final-coverage-cases.md#ui-020)
- Remaining: G01, G02, G03, G04, G06

### S2-B-09

- Requirements: FR-06, BR-07, NFR-01, NFR-05
- Contract: [F-05B-event-capacity.md](../../docs/features/F-05B-event-capacity.md)
- Expected: Fresh app/pool reads saved capacity and unchanged lifecycle data
- Actual/status: **AUTOMATED_SUBSET_PASS** — PASS for the listed assertions at fe01465 / CI47316993379 only; final acceptance remains incomplete.
- Cases: [APP-043](final-coverage-cases.md#app-043)
- Remaining: G01, G02, G03, G05, G06, G07
