# Final product baseline - Gather

> **PR3 navigation update, 4 December2026:** #112/#113 coverage matrix is accepted into staging3bc030a. The [reproduction guide](final-reproduction-guide.md) and [verification/limits](final-reproduction-review.md), tracked by #114 pending independent review/integration, provide local installation/repeat/restart evidence. Older proposed statuses/dates below remain historical; final assessed-version/cloud/UAT/PDF/video work is not declared complete.

> **PR2 navigation update, 4 December 2026:** baseline #110 is completed after guluJa merged #111 into sprint3-staging at `fe014650a26a615640b6798aa3505b093e7e5ad8` and push CI47316993379 passed. The [coverage/results matrix](final-coverage-results.md) and [case catalog](final-coverage-cases.md), tracked by #112 pending review/integration, record exact source-bound automated evidence and remaining final gaps. The original snapshot and proposed work dates below are preserved as chronology; no assessed release/deployment/UAT completion is inferred.

Status snapshot: **4 December 2026 (Asia/Bangkok)**. Documentation contract: [Issue #110](https://github.com/PhraewaS/event-system/issues/110). Proposed for independent review through `codex/final-product-baseline` -> `sprint3-staging`; this document is not itself an accepted final release.

## 1. Authority, scope and how to read the records

The supplied **CPE 334 Final Project Delivery, project_final_delivery_v1.pdf** (6 pages, due 13 December 2026 at 23:59) requires the complete agreed product across Sprints 1-3 and approved changes. It supplies assessment requirements, not authorization to deploy, change credentials or submit work. Product policy comes from the team's recorded baseline and accepted feature/change contracts. The original Group Work Specifications/theme assignment is referenced by the baseline but was not independently supplied again for this audit; verify that source before declaring external-baseline coverage complete.

This is the current consolidated SRS, inventory and System SDS snapshot for accepted source `a34e2a0a5b50c9ade7e6b8ed86e6eb66a7b3a181`. Detailed feature AC/STS remain at the linked versioned contracts; this snapshot does not invent new business rules or replace their review history. Dated proposal/planned/pending passages in older documents describe their original dates. Use this document for present status, and the older records for chronology. A link to a test is coverage evidence, not proof of a new passing execution.

The [validation and second-pass review record](final-baseline-review.md) includes the reproducible static audit command, source checks, initial PR CI identity and remaining review gates.

Status vocabulary: **implemented** means source exists; **reviewed/integrated** requires actual teammate review/merge; **accepted** refers to the recorded scoped acceptance; **final verification pending** means the assessed final-version result still has to be bound and recorded. These states must not be conflated.

## 2. Product context and actors

Gather coordinates capacity-limited university/community events using synthetic demonstration data. The integrated journey is publish -> discover -> reserve -> retrieve saved registration -> cancel/reactivate when eligible -> manage owner capacity/roster -> check in -> inspect attendance.

| Actor | Allowed responsibilities and boundaries |
| --- | --- |
| Visitor | Read public events/details and sign in; no private registrations, quota, rosters or attendance |
| Participant | Authenticate; reserve; read only own registrations/quota; cancel/reactivate only own eligible record |
| Organizer | Authenticate; publish; read/manage only owned events/rosters; change owned capacity; check in and report only owned events |
| Developers / independent testers | Engineering and acceptance responsibilities, not extra application roles or authorization bypasses |

One role per account; no self-service account creation/recovery. Complete-scope exclusions retained from the original baseline: payments, messaging/email integration, multi-role/admin accounts, public attendee lists, drafts/deletion/general title/date editing, QR scanning, check-out, attendance undo/backdating and report export. No event end time or automatic check-in closing cutoff is defined. These exclusions do not excuse incomplete included requirements.

## 3. Version and acceptance ledger

| Record | Exact version / recorded result | Limits |
| --- | --- | --- |
| Original Sprint 1 release | [v0.1.0](https://github.com/PhraewaS/event-system/releases/tag/v0.1.0), main `7532716bbe96b8d7d9cea33b3b063ba16bf746d2`; release #29 | Historical 43 application tests / 12 browser cases; not a final-release rerun |
| Accepted quota change CR-L7-01 | [Issue #81](https://github.com/PhraewaS/event-system/issues/81), contract #82, implementation #83, [release #84](https://github.com/PhraewaS/event-system/pull/84) -> `e2b9842edef525b2e72f040c9f64fa99dbe0f2c2` | Approved change maintained in later source; older all-row quota wording is superseded by F-05 ACTIVE-only semantics |
| F-06 reviewed integration | [Issue #9](https://github.com/PhraewaS/event-system/issues/9), feature #102 / release #103; subsequent accepted app source `89d0d065dddfe015c74c001c76da47981ceb4bf1` includes release #107 | Issue records selected GCP acceptance on 2 December at revision `gather-00016-wvx`, lifecycle=false at that date; not today's configuration |
| Accepted repository main after #109 | `a34e2a0a5b50c9ade7e6b8ed86e6eb66a7b3a181`; [main CI 47270524931](https://github.com/PhraewaS/event-system/actions/runs/47270524931): 130 Python deployment, 370 application/unit/API/DB/client, 46 browser tests; build/Compose/Docker passed | Source-bound existing result, not this docs PR's hosted CI or final UAT |
| F-05 acceptance | [Owner acceptance / completed #8](https://github.com/PhraewaS/event-system/issues/8#issuecomment-7402093601); reviewed fix #108 / release #109; actual cancel/reload/reactivate and capacity/access/persistence recorded | Acceptance is F-05 only; does not complete the final PDF/video or independent UAT |
| Existing deployed application, recorded 4 December | Source `89d0d065dddfe015c74c001c76da47981ceb4bf1`, revision `gather-00017-6hd`, lifecycle=true, traffic100% in the [read-only completion record](https://github.com/PhraewaS/event-system/issues/8#issuecomment-7402019155) | Explicit Docker inputs match accepted main per that record; main #109 changes operator tooling/tests/docs/evidence. No deployment of a34e2a0 is claimed |
| New final integration base | `sprint3-staging` created at `a34e2a0a5b50c9ade7e6b8ed86e6eb66a7b3a181` on 4 December | No feature history moved; this PR targets this protected branch; main/deployment unchanged |

Historical activation remains **MANUAL_RECOVERY_VERIFIED_ENABLED**. Actual app checks in #8 are targeted developer verification, not newly independent UAT or a retrospective successful production run of the corrected coordinator. The completion record links supporting evidence on a separate evidence commit; it does not mean those assets were already part of accepted main.

## 4. Current feature inventory and functional requirements

All rows below exist in accepted source; the final-release verification column remains pending until the actual assessed version is selected and tested. F-05A/B are bounded parts of F-05, not invented extra product features.

| Feature / sprint / responsibility | Current requirement and behavior | Contract / actual verification source | Recorded status and final work |
| --- | --- | --- | --- |
| F-01 / Sprint 1 / identity | FR-01: login/logout/current identity using seeded role accounts, server-owned durable sessions and CSRF | [Sprint 1 AC-01-03 and auth contracts](../sprint-1.md); [auth tests](../../tests/auth-boundaries.test.ts), [security](../../tests/security.test.ts), [client CSRF](../../tests/client-csrf.test.ts) | S1 accepted; final auth/session/access regression pending |
| F-02 / Sprint 1 / publication | FR-02: Organizer publishes validated title/description/location/start/deadline/integer capacity; server assigns owner | [S1 AC-04/05 and AC-PUB-01](../sprint-1.md); [S1 API](../../tests/sprint1.test.ts), [rules](../../tests/rules.test.ts), [browser](../../tests/e2e/ui-review.spec.ts) | Accepted and retained; final publication/validation/access checks pending |
| F-03 / Sprint 1 + CR-L7-01 + Sprint 2 / registration | FR-03: public discovery with ACTIVE counts/open state. FR-04: private persistent reservations, capacity/duplicate/deadline and daily quota, new201/reactivation200 | [S1 AC-06-09](../sprint-1.md), [quota AC-L7-Q01-14](../labs/lab-07/daily-quota-contract.md), [F-05A](../features/F-05A-registration-lifecycle.md); [quota tests](../../tests/daily-quota.test.ts), [integration browser](../../tests/e2e/integration.spec.ts) | Original feature and quota change accepted; lifecycle accepted through #8; final combined-result binding pending |
| F-04 / Sprint 1 extended 2/3 / owner management | FR-05: owned event lists/detail and ACTIVE roster/counts, with attendance eligibility/state; private records never public | [S1 AC-10/11](../sprint-1.md), [F-06](../features/F-06-attendance.md); [S1 API](../../tests/sprint1.test.ts), [attendance API](../../tests/attendance.test.ts) | Implemented/reviewed/integrated; final pagination, state consistency and owner access checks pending |
| F-05A / Sprint 2 / lifecycle | FR-06: cancel own ACTIVE before cutoff; repeat cancellation idempotent; reactivate same row when eligible; release seat/quota atomically | [12 AC + STS](../features/F-05A-registration-lifecycle.md), [actual mapping](F-05A-implementation.md); [API](../../tests/registration-lifecycle.test.ts), [upgrade](../../tests/registration-lifecycle-upgrade.test.ts), [UI](../../tests/e2e/registration-lifecycle.spec.ts) | #8 accepted/completed 4 December; final-version regression/UAT pending |
| F-05B / Sprint 2 / capacity | FR-06: owner changes integer capacity before deadline, never below ACTIVE count; equal count valid, quota unchanged | [S2-B-01-09](../features/F-05B-event-capacity.md), [actual mapping](F-05B-implementation.md); [API](../../tests/event-capacity.test.ts), [UI](../../tests/e2e/event-capacity.spec.ts) | #85 / parent #8 accepted; final cross-feature/access verification pending |
| F-06 / Sprint 3 / attendance | FR-07: owning Organizer checks in ACTIVE at/after start; repeat/concurrent result preserves first actor/time; private consistent attendance totals | [F06-AC01-07](../features/F-06-attendance.md), [STS](../tests/attendance-sts.md), [review102](F-06-review102.md); [API](../../tests/attendance.test.ts), [upgrade](../../tests/attendance-upgrade.test.ts), [UI](../../tests/e2e/attendance.spec.ts) | #102/#103 reviewed/integrated and selected cloud acceptance recorded; #9 remains open for final submission/evidence status |
| SYS-DELIVERY / all sprints | NFR-05: reproducible configuration/migrations, reviewed release, CI/Docker and GCP version binding | [Deployment guide](../labs/lab-05/deployment.md), [runbook](../../deploy/lifecycle-release.md), [CI](../../.github/workflows/ci-docker.yml) | Existing scoped evidence available; final assessed deployment/reproduction record pending |
| SYS-QUALITY / all sprints | NFR-01-04: regression, independent acceptance, persistence, privacy and responsive behavior | Linked suites above; [actual Lab 6 independent retest/acceptance](https://github.com/PhraewaS/event-system/issues/76#issuecomment-7102627014); final work register below | Historical UAT is version-specific; latest affected independent UAT/retests and final DoD remain to be verified |

Historical independent acceptance is specific: TH-035 (CrustCraft), @meebotsompurin-stack and @poom2548, tested commit `da02edd0258aed2aaf6847f87577a717e8f533e9` / revision `gather-00012-7lx` on 23 November, 20:11:32-20:12:40 +07:00. Three retest/regression/access rows passed; the decision was Accepted with documented minor limitations. It predates quota/lifecycle/attendance changes and does not accept the final version. The [Blind Test guide](../labs/lab-06/BLIND-TEST-TH.md) is exercise setup, not the acceptance result.

## 5. Current business rules and decision lineage

| Stable ID | Current released rule | Lineage / verification target |
| --- | --- | --- |
| BR-01 | Integer capacity1-1,000,000; ACTIVE count never exceeds capacity, including competing mutations | S1 + S2-B-01/03/04/07; registration/capacity race tests |
| BR-02 | UNIQUE participant/event row; ACTIVE duplicate409; CANCELLED may reactivate same ID; never two active rows | S1 + S2-A-05/06/09; lifecycle API/DB tests |
| BR-03 | Publication requires future timezone-qualified start/deadline and deadline<=start. Registration/reactivation closes at DB now>=deadline after locks | S1 + S2-A-04/06, S2-B-05; equality/lock-wait tests |
| BR-04 | Identity/role/ownership enforced on backend; client IDs/hidden menus do not grant access | S1 auth boundaries, S2-A-08, S2-B-06, F06-AC04 |
| BR-05 | Own ACTIVE cancellation only before deadline with lifecycle enabled; already CANCELLED returns200 unchanged even after cutoff/gatefalse | DEC-02 resolved in accepted #86/F-05A; S2-A-02/03/04 |
| BR-06 | Reactivate only when enabled and eligible; reuse ID/createdAt, update registeredAt, clear cancelledAt; CANCELLED consumes no seat/quota | F-05A accepted #87/#8; S2-A-05/06/07/11 |
| BR-07 | Owner capacity only before deadline; new>=ACTIVE count, including no-op/equal-count rules; serialize with allocation | DEC-03/#86/#88; S2-B-01-09 |
| BR-08 | Only owner checks in ACTIVE at/after DB start; repeats preserve original result; no extra end cutoff/undo/backdate | DEC-04 resolved in F-06 contract/review #102; F06-AC01/02/03 |
| BR-09 | Private report ACTIVE denominator; checkedIn/notCheckedIn totals; percentage rounded2 decimals, zero when denominator0; one SQL snapshot | DEC-05/F-06; F06-AC05 / API06/07 |
| BR-10 | Registration scope follows stored event owner; no public roster/report; anonymous401, wrong-role403, foreign/absent private record404 | F-05A/B and F-06 contracts; access/no-write tests |
| BR-11 | Per Participant, at most2 ACTIVE registrations per event-start date in Asia/Bangkok; cancellation frees quota, reactivation rechecks it; retain legacy rows even if >2 | CR-L7-01/DEC-08 accepted #81-84, then F-05 ACTIVE-only extension; AC-L7-Q01-14 / S2-A-07/09 |

With lifecycle enabled, registration rejection precedence remains duplicate -> deadline -> capacity -> quota. When disabled, an attempted reactivation returns503 REGISTRATION_CHANGES_DISABLED before domain eligibility; normal new registration remains available. Cancellation checks ownership/state before disabled-write rejection, preserving idempotent repeated cancellation. Check-in does not change seats/quota.

Approved change/decision record: CR-L7-01 extends F-03/FR-04 with BR-11; F-05 confirms DEC-02/03 and ACTIVE-only lifecycle/counting; F-06 confirms DEC-04/05 with nullable attendance columns rather than the earlier proposed attendance entity. These are established implementation/contract decisions, not new approvals made by this document. F-06 contract/test commit7f21e63 predates implementation, but its implementation record explicitly does **not** claim prior independent contract approval. Preserve that process limit.

DEC-01 keeps original rejection/time decisions, with capacity immutability superseded only by F-05B. DEC-06 keeps same-team independent code review and honest AI/contribution disclosure. DEC-07 now uses the supplied Final Delivery A-E rubric for this checkpoint; the earlier Deliverable1 A-F description remains historical. No new stakeholder confirmation or identity/theme assignment is inferred from GitHub metadata. CP-v1/RG-v2 deployment amendments remain governed by their [credential-retirement contract](../features/F-05A-cloudsql-credential-retirement.md), [release-gate contract](../features/F-05A-release-gate-v2.md), STS and dated review records.

## 6. System-Level SDS - current integrated design

### Components and trust boundaries

React/TypeScript/Vite client -> same-origin Express API -> persistent PostgreSQL (Cloud SQL on GCP). Client state is feedback only; server validates session, role, CSRF, payload/UUID/query and record ownership. Login/publication/registration/cancellation/capacity/check-in bodies and quota/attendance queries reject extra fields; pagination validates offset but its current Zod object is not strict and strips unknown keys. Do not claim every query rejects extra fields. Parameterized queries derive actors from the session. API responses use no-store; private information is not embedded in public event responses.

Identity uses Argon2id password hashes and PostgreSQL-backed sessions. Cookies are HttpOnly, SameSite=Lax, Path=/, Secure in production, with an eight-hour fixed lifetime; login regenerates session identity/CSRF and logout destroys the session. Every protected request reloads the stored user/role. Login permits 20 failed attempts per IP per 15-minute window using the shared PostgreSQL limiter; successful requests do not consume failed-attempt quota. See [auth implementation](../../server/src/app.ts), [boundary tests](../../tests/auth-boundaries.test.ts) and [shared-counter tests](../../tests/cloud-run.test.ts).

Publication's trimmed title is 3-120 characters, description 10-4,000 and location 2-200; capacity is an integer 1-1,000,000. Start/deadline are timezone-qualified ISO instants, both future at publication, with deadline <= start. Login email is validated/lowercased (<=254 characters); strict login bodies reject extra fields. These are existing [validation.ts](../../server/src/validation.ts) limits, not a scope change.

The application is containerized for Cloud Run and binds PORT on0.0.0.0. PostgreSQL stores sessions, domain state and shared login rate-limit counters. The client receives no server secrets. No upload subsystem exists; no durable domain state is stored in the container filesystem.

### Data and upgrade contract

| Schema / file | Responsibility and preserved invariants |
| --- | --- |
| [001](../../server/migrations/001_initial.sql) | users, events, registrations, session; role/owner FKs, capacity bounds, deadline<=start, UNIQUE participant/event |
| [002](../../server/migrations/002_login_rate_limits.sql) | Shared database login-rate-limit state |
| [003](../../server/migrations/003_registration_lifecycle.sql) | ACTIVE/CANCELLED status, latest registered_at, nullable cancelled_at; backfill registered_at=created_at; preserve IDs/history; state constraints and defaults |
| [004](../../server/migrations/004_attendance.sql) | Nullable checked_in_at/checked_in_by on registrations; both NULL or both set and ACTIVE; actor FK. **No separate attendance table** |

Migrations are additive, numbered and checksummed by [migrator](../../server/src/migrate.ts); applied files are not edited. Seed is explicit/idempotent and preserves existing data. Local DEMO_PASSWORD differs from production UAT's distinct-account DEMO_PASSWORDS_JSON; production seed/reset opt-ins are job-only, not web-service settings. Use synthetic data; detailed reproduction follow-up must verify fresh setup/upgrade against the selected final version.

### Transactions and derived values

[Registration/cancellation](../../server/src/registrations.ts) uses one client with BEGIN/COMMIT/ROLLBACK and Participant -> Event locks. [Capacity](../../server/src/capacity.ts) and [check-in](../../server/src/attendance.ts) take Event only and never acquire Participant afterwards. Reads used for authorization/state are revalidated under the relevant transaction. No stored mutable seat/quota/attendance counters; [quota](../../server/src/quota.ts) and event counts derive from ACTIVE rows, while attendance uses one aggregate query. DB time is authoritative after lock acquisition; check-in compares timestamps in PostgreSQL to preserve microseconds.

### API / access inventory

Routes and middleware are implemented in [app.ts](../../server/src/app.ts); detailed payload/error precedence stays in feature contracts.

| API surface | Actor / ownership / behavior |
| --- | --- |
| GET /api/events, GET /api/events/:id | Public event fields, ACTIVE counts and open state; no private quota/roster/report |
| POST /api/auth/login; GET /api/auth/me; POST /api/auth/logout; GET /api/auth/csrf | Session/CSRF lifecycle, throttled login; protected identity/logout |
| POST /api/events | Organizer+CSRF; strict publication; server assigns organizer |
| POST /api/events/:id/registrations | Participant+CSRF; new201 / reactivate200; capacity/deadline/quota transaction |
| GET /api/registrations/mine; GET /api/registrations/:id; GET /api/registrations/quota | Participant's own records or own Thai-date quota only; ACTIVE and CANCELLED visible in own history |
| POST /api/registrations/:id/cancel | Participant+CSRF; own record;200/409/503 state rules |
| GET /api/organizer/events; GET /api/organizer/events/:id; GET /api/events/:id/registrations | Organizer owner only; private management, server eligibility and ACTIVE roster |
| PATCH /api/events/:id/capacity | Organizer owner+CSRF; strict capacity, cutoff and ACTIVE lower bound |
| POST /api/events/:id/registrations/:registrationId/check-in | Organizer owner+CSRF; registration must belong to event and be ACTIVE |
| GET /api/organizer/events/:id/attendance | Organizer owner only; deterministic private totals |
| GET /api/health; GET /api/ready | Actual database-backed probes; database failure503 |

JSON bodies <=16KiB. Paginated list responses <=200 rows with continuation; quota/report aggregates inspect the relevant full data set, not the first page. Protected-route anonymous/wrong-role/foreign record failures follow 401/403/404. Validation or malformed JSON returns 400; oversized JSON returns 413 BODY_TOO_LARGE; login throttling returns 429 LOGIN_RATE_LIMIT. Business conflicts return 409, disabled lifecycle writes 503, probe database failures 503, and unexpected errors a generic 500 without internal details. Authentication/CSRF/payload/domain ordering is endpoint-specific and remains defined by its contract. Returned server eligibility can become stale; backend checks again on mutation.

### UI and deployment design

Role-specific navigation shares the same authoritative backend. Participant detail/My registrations handle ACTIVE/CANCELLED, quota and conflicts; owner event/roster handles capacity and check-in/report. Loading/empty/error/busy feedback, labels, identity/route generation guards and390/1440 responsive layouts remain part of the contract.

[CI](../../.github/workflows/ci-docker.yml) matches PR/push to sprint*-staging and main, runs disposable PostgreSQL tests, browser cases, offline deployment checks, Compose validation and Docker build without pushing. build-and-test depends on test-and-docker success. sprint3-staging protection requires1 approval, stale-approval dismissal, strict build-and-test from GitHub Actions, conversation resolution and admin enforcement; force pushes/deletions are disabled. Last-push approval remains false, matching existing staging policy. GitHub's generic approval gate does not restrict the reviewer to the two course teammates; the PR must explicitly request the other teammate.

Deploy demo's workflow file targets main/manual release; its recorded state remains disabled_manually. Source integration is separate from authorized pipeline/deployment execution. After lifecycle activation, use only verified state-aware compatible rollback targets; no migration downgrade, destructive seed/reset or old pre-lifecycle image. Exact cutover, secret/identity barriers and recovery remain in the runbook; this PR executes none of them.

## 7. Important NFR targets and final-verification allocation

| ID / unchanged target | Current evidence/measurement method | Final status |
| --- | --- | --- |
| NFR-01: committed users/events/registrations/sessions and later states survive new app/pool/restart using same durable DB | [foundation](../../tests/foundation.test.ts), lifecycle upgrade/persistence, attendance upgrade and existing recorded cloud journeys; compare saved IDs/states after expected restart/redeploy | Existing scoped results; final assessed-version persistence result pending |
| NFR-02: each protected workflow has auth/role/ownership negatives; real PostgreSQL for state/concurrency | auth/security/S1, daily quota, lifecycle, capacity and attendance API suites; record denied response and unchanged DB state | Coverage sources present; complete final FR/BR/access result audit pending |
| NFR-03: critical journeys usable at390 and1440px, no horizontal page overflow, observable labels/loading/empty/error/status | Six [browser suites](../../tests/e2e), especially lifecycle/capacity/attendance; record exact cases and screenshots | Historical runs available; selected final responsive/accessibility checks pending |
| NFR-04: body<=16KiB, each list<=200 with complete caller-scoped pagination | [security](../../tests/security.test.ts), [S1](../../tests/sprint1.test.ts), [integration UI](../../tests/e2e/integration.spec.ts), quota aggregate/API and owner scopes | Current source limits inspected; final execution mapping pending |
| NFR-05: reproducible lockfile/migrations/idempotent synthetic seed, no secrets, durable storage and approved repeatable delivery | [foundation](../../tests/foundation.test.ts), [migration-owner](../../tests/migration-owner-profile.test.ts), [.env example](../../.env.example), Docker/CI and deployment guides | Existing source-specific evidence; final clean reproduction/deployment record pending |

No invented latency/throughput threshold is introduced. Measure the existing defined target or actual access condition. The full final matrix must retain every FR/BR/important NFR and include AC, actual test ID/file or measurement, expected/actual, PASS/FAIL/SKIPPED/INCOMPLETE and final commit. This PR supplies the current inventory and source mapping, not completed final execution cells.

## 8. Final Delivery A-E checklist and remaining work

Rubric mapping: A35, B15, C20, D20, E10 =100. Supply one self-contained PDF with complete documents/appendices, navigation and internal page references; repository links cannot replace required content.

| Work / proposed follow-up | Achieved status / missing evidence | Owner / dependency / next action | Observable completion / target |
| --- | --- | --- | --- |
| Accept this baseline / PR1 | PR #111 open; initial c753885 CI passed; revised-head CI/review/integration still required | Author PhraewaS; reviewer guluJa; #110; inspect revisions and current-head checks | Substantive independent review and accepted staging integration; target 6 Dec |
| Coverage/results matrix / PR2 | Inventory/source mapping present; complete final case/result/version matrix not yet produced | Proposed PhraewaS, reviewer guluJa; accepted baseline; audit every FR/BR/NFR against executable cases and list gaps | Full matrix with honest result cells; target 8 Dec |
| Reproduction guide / PR3 | Existing guides/config present; no fresh final-version reproduction recorded here | Proposed PhraewaS, reviewer guluJa; select isolated environment and execute current instructions | Verified setup/Docker/migrate/seed/build/test/deploy procedures; target 9 Dec |
| Candidate QA/UAT/defects/DoD / PR4 | Earlier regression/UAT available; final candidate/tester/results/DoD outstanding | Team coordinates; independent cross-team testers TBC; allocate testers, run cases, log defects and retest fixes | Exact candidate/results/tester plus severity/fix/retest versions and blockers; target 11 Dec |
| Assessed app release / PR5 | Existing main accepted; no new assessed final tag selected by this PR | Actual author/other reviewer TBC; accepted staging and QA; prepare reviewed release and record main CI | Immutable assessed tag/commit with successful release checks; target 11 Dec subject to QA |
| Final release evidence / PR6 | Older version-bound cloud records available; final candidate/post-deploy/persistence proof outstanding | Operator/team TBC; separately authorized pipeline execution; bind versions and perform relevant final checks | Tag/commit/image/revision and actual post-deploy journey/access/restart-persistence evidence; target 12 Dec |
| Self-contained PDF / PR7 | Required content/checklist identified; final PDF not assembled by PR1 | Both supply verified identity/contribution/theme; proposed author PhraewaS/reviewer guluJa; resolve source confirmations and assemble reviewed evidence | Full A-E/appendices plus readable internal references; target 12 Dec |
| Demo/submission audit / PR8 | Demo criteria listed; no final recording/link/access/timestamps verified here | Both present together; uploader TBC; record actual assessed app, verify access and audit PDF/video version match | Actual journeys, saved result/rule rejection, YouTube link and Part E timestamps; target 12 Dec |
| Evidence/docs promotion / PR9 | No final asset promotion performed | Actual author/other reviewer; PR6-8 complete; verify docs-only diff and prepare separate promotion | Assessed app tag distinguished from evidence commit; no silent replacement; before 13 Dec 23:59 |

Targets are proposed coordination dates, not evidence of completion or teammate commitments. Assign unconfirmed operators/testers before dependent work. Defects discovered later get bounded Issues/fix PRs and relevant retests; do not guarantee a fixed PR count or relabel unfinished required features as debt. No unresolved critical blocker is declared absent merely because this audit did not run final QA.

Required evidence selection:
- PartA: complete feature/completion table; captioned actual journeys, persistence, rule rejection and backend access evidence with role/preconditions/steps/expected/actual/version.
- PartB: history across all3 sprints; two actual Issue/PR chains from different sprints including branch/author/reviewer/substantive review/staging/release; both students' contributions and brief AI-use disclosure.
- PartC: complete SRS/inventory/System SDS and all linked feature/change contracts/AC/STS copied into the same PDF appendices, plus final requirement-result matrix.
- PartD: actual final build/tests/CI counts and commands; two short real test excerpts (domain/cross-feature and access); meaningful historical RED/GREEN with versions; independent UAT/retests, defects/debt/DoD, reproducible setup/deployment and restart persistence.
- PartE: video title, assessed version, YouTube access link and timestamps. Page2 says <=10min but the specific PartE heading on page4 says maximum4min; plan <=4min to satisfy both unless the instructor clarifies. Both students present together; program execution is required.
- Front matter: verified student names/IDs, theme, repo, immutable assessed tag/commit, deployed URL/version and page navigation. Identity/theme confirmation and actual LEB2 submission remain team actions. Keep deployment/repo available through the announced grading period; no secrets in PDF/Git.

## 9. Known limits and honest process history

- The [Lab 6 independent acceptance](https://github.com/PhraewaS/event-system/issues/76#issuecomment-7102627014) records Accepted with documented minor limitations on its own released version. Current UI still contains the wording "1 places left"; treat it as a minor wording limitation and re-evaluate in final QA, not a completed fix.
- Final independent UAT/retest availability/results, final assessed tag, final DoD/PDF/video and grading-access verification are not established by this docs PR. F-06 Issue#9 remains open.
- Original S1 foundation/auth pre-merge-review gaps and Git initialization after the first RED/GREEN are preserved in [S1 process history](../sprint-1.md). Retrospective checks do not recreate missing pre-merge approval/TDD commits.
- Historical local Windows browser cleanup/timeouts and Linux CI successes remain separate in feature records; no test run is silently replaced.
- AI assistance prepares/reconciles this documentation. Human teammates must verify substantive correctness and review independently; no equal contribution, new stakeholder approval, course grade or submission outcome is inferred.
- No runtime, schema, test assertions, workflow, production data/configuration, secrets, roles or release tag changes are part of this baseline PR. App build inputs remain those of the base commit. Docs checks and this PR's CI/review results must be recorded separately.
