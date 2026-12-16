# Gather — Event Registration and Attendance System

## Current product and final-delivery documentation

Product release **F=f52be2d56d1ab7183d803b6ce979472cdd8741f7** is the immutable app baseline already on main through PR129, with recorded15December CloudRun deployment. [Application](https://gather-75thi3dqbq-as.a.run.app), [actual productmainCI49345398367](https://github.com/PhraewaS/event-system/actions/runs/49345398367)130Python/395applicationAPI/50browser. The v1.0.0tag points to olderM d3911aa and is retained as history, not silently relabelled F.

[Current documentation promotion packet](docs/final-demo/main-promotion-20261216/README.md) includes the self-contained213-pageR8reviewPDF, actual PR128approval/merge/stagingCI, scoped peer evidence, source/rebuild recipe and current missing-evidence register. PR128 merged to sprint3-staging4bd6b63 with actualpushCI49803403035PASS130/370/46. Those staging results are separate from F's product results.

This docs candidate is prepared from mainF plus actualstaging. All294non-documentation inputs retain F's exact Git blobs/modes; only docs/rootREADME change. A later docs commit identifies the document revision; productF and its prior deployment remain separately pinned. Promotionmainmerge/newdeployment/course submission are not claimed in the report snapshot. Issue118/127 remain open for actual remaining criteria.

## Reproduce the product locally

Use Node24.x, PostgreSQL17 and an isolated local dev database plus a separate disposable database ending `_test`. For exact product reproduction, checkout immutableF above; review-document sources live at the promotion/review commit. [Detailed current-compatible setup/CI/deployment guide](docs/sprints/final-reproduction-guide.md), [.env.example](.env.example), [finalFsource](https://github.com/PhraewaS/event-system/tree/f52be2d56d1ab7183d803b6ce979472cdd8741f7).

From the repository root, copy .env.example to .env and set DATABASE_URL, TEST_DATABASE_URL, SESSION_SECRET and a private local DEMO_PASSWORD using local synthetic accounts. Keep production credentials out of Git/PDF. On fresh disposable local databases:

```powershell
npm ci
npm run db:migrate
npm run db:seed
npm run dev
```

After compatible local schema/data setup, explicitly enable REGISTRATION_LIFECYCLE_WRITES_ENABLED=true locally to exercise cancel/reactivate; defaultfalse/503 is an intentional upgrade gate. Do not infer Cloud configuration from localdefaults. NODE_ENV=development locally; production uses securecookies/HTTPS. Build with `npm run build`, run with `npm start`; run `npm test` and `npm run test:e2e` only with the isolated disposable testDB configured. For Docker use `docker compose --env-file .env up --build -d` and the detailed guide's port/volume/lifecycle instructions. No production migration/seed/activation is executed by documentation preparation.

## Current acceptance boundaries

PR128's formal approval covers AI-assisted docs/automatedfixture evidence; humanAttestation remainsfalse, not new manual/production/externalUAT. ClipH3248728 remains3:47/spokenv1.0.0 and differs from F; video access/joint/rejection limits and missingpersonalreport/submission evidence are disclosed. Existing UAT/Compose/persistence acceptance retains its originalversion/scope. [Current remaining-evidence register](docs/final-demo/main-promotion-20261216/remaining-evidence.json).

<details><summary>Historical README snapshots — earlier main/tag/count/pending/setup references retain their original context; currentstatus is above</summary>

# Gather - Event registration

## Final delivery report - review draft

[PR7 self-contained PDF and editable report](docs/final-delivery/README.md), tracked in [#125](https://github.com/PhraewaS/event-system/issues/125), compiles PartsA-E and22 complete source appendices from accepted evidence staging d5d153b. Assessed app remains v1.0.0/main d3911aa. The report includes the user-confirmed roster, selected independent-local-UAT images, complete requirement/case mapping and source-bound CI/history. **Submission readiness INCOMPLETE:** actual PartE video is pending PR8; final cloud/persistence/Compose and final human confirmation limits remain explicit. #9/#118 stay open. No merge/deploy or new product/UAT/cloud execution is performed by report assembly.

## Final release evidence — v1.0.0

[PR6 source/image/GCP lineage and reuse matrix](docs/sprints/final-release-evidence.md), tracked in [#123](https://github.com/PhraewaS/event-system/issues/123), binds protected tag v1.0.0/main d3911aa to dated deployment records for image source89d0d06. All37 explicit Docker inputs match; this does not claim the tag was deployed. Current cloud/registry metadata was not re-queried; final cloud acceptance and controlled restart persistence remain incomplete. [#118](https://github.com/PhraewaS/event-system/issues/118) and [#9](https://github.com/PhraewaS/event-system/issues/9) stay open. Older proposal/status snapshots below preserve their original dates.

## Proposed assessed app release — 11 December 2026

[PR5 assessment and source/QA binding](docs/sprints/final-assessed-app-release.md), tracked in [#119](https://github.com/PhraewaS/event-system/issues/119), prepares the assessed release into sprint3-staging first, based on accepted f9f824f; a separate reviewed main promotion follows staging acceptance. All 113 product inputs equal current main a34e2a0; changes are documentation/evidence only. [#116 scoped independent acceptance](https://github.com/PhraewaS/event-system/issues/116#issuecomment-7616579181) is accepted with documented limitations; proposed tag v1.0.0 and actual final main release remain pending. No merge/tag/deploy is performed by this proposal. [#118](https://github.com/PhraewaS/event-system/issues/118) tracks remaining final work; #9 remains open.

The dated snapshots below preserve earlier statuses; current local-UAT disposition is in the assessment above, separate from incomplete final release/cloud acceptance.

## Current product baseline - 4 December 2026

PR4: [candidate QA/defects/DoD](docs/sprints/final-candidate-qa.md) and [independent UAT history/retest protocol](docs/sprints/final-candidate-uat.md), tracked in [Issue #116](https://github.com/PhraewaS/event-system/issues/116), bind new isolated local verification to staging `7a98679`. PR1–3 are accepted; final independent UAT/release acceptance remains incomplete. The QA packet does not authorize main merge or deployment.

PR3 documentation: [current reproduction guide](docs/sprints/final-reproduction-guide.md) and [actual verification/limits](docs/sprints/final-reproduction-review.md) are tracked in [Issue #114](https://github.com/PhraewaS/event-system/issues/114). PR2 #112/#113 is accepted into sprint3-staging at3bc030a; local setup evidence and current review status are separate from final assessed-version/UAT/deployment acceptance.

PR2 documentation: the [requirement coverage/results matrix](docs/sprints/final-coverage-results.md) and [full recorded case catalog](docs/sprints/final-coverage-cases.md) bind their historical automated evidence to actual staging source `fe01465`. Baseline #110/#111 and matrix #112/#113 are accepted into sprint3-staging. Final assessed-version/UAT gaps remain explicit.

The integrated product contains F-01-04 (Sprint 1), F-05A cancellation/reactivation and F-05B owner capacity (Sprint 2), and F-06 check-in/attendance (Sprint 3), including accepted CR-L7-01 daily quota. The [consolidated final-product baseline](docs/sprints/final-product-baseline.md) contains current SRS/feature status, FR/BR/NFR mapping, System SDS, accepted-change lineage, source-specific evidence and remaining final-delivery work. Baseline [Issue #110](https://github.com/PhraewaS/event-system/issues/110) is completed with its original versioned evidence preserved.

Accepted repository main is `a34e2a0a5b50c9ade7e6b8ed86e6eb66a7b3a181` after reviewed release #109. [Actual main CI](https://github.com/PhraewaS/event-system/actions/runs/47270524931) passed 130 Python deployment checks, 370 application tests and 46 desktop/mobile browser cases plus build/Compose/Docker. Those are existing results for that source; this documentation PR's CI and the final assessed release's verification are separate.

[F-05 / Issue #8 is accepted and closed](https://github.com/PhraewaS/event-system/issues/8#issuecomment-7402093601). [F-06 / Issue #9](https://github.com/PhraewaS/event-system/issues/9) records completed technical implementation, reviewed integration and selected GCP acceptance; it remains open for final submission/evidence status. Final independent UAT/retests, full assessed-version traceability/DoD, self-contained PDF and video remain to be verified/completed.

The [4 December deployment record](https://github.com/PhraewaS/event-system/issues/8#issuecomment-7402019155) identifies deployed app source `89d0d065dddfe015c74c001c76da47981ceb4bf1`, revision `gather-00017-6hd`, lifecycle=true. Its explicit Docker inputs match accepted main; #109 changed operator tooling/tests/docs/evidence. Do not describe the newer main commit as newly deployed. Historical activation remains MANUAL_RECOVERY_VERIFIED_ENABLED; targeted developer checks are not independent UAT.

New final-delivery work follows feature/docs branch -> protected `sprint3-staging` -> separately reviewed release PR -> main. CI already covers `sprint*-staging`. Deploy demo remains recorded disabled_manually; this documentation PR performs no merge, deployment, activation or database/configuration changes. Use the [baseline's current configuration/design](docs/sprints/final-product-baseline.md#6-system-level-sds---current-integrated-design), [.env.example](.env.example) and [deployment guide](docs/labs/lab-05/deployment.md); the dated setup/verification records below do not supersede them.

## Historical Sprint 1 / cloud records

**Historical section:** all subsequent dated release, planned/pending, test-count and staging statements retain their original source/time. They are not the current completion or deployment status. Read the current baseline above first; do not use earlier results alone as final-release evidence.

The dated snapshots below retain their original test counts, release references and process findings; they are not results of this F-05A branch. Current feature evidence is linked above.

Gather is a React → Express → PostgreSQL event registration app. Organizers publish capacity-limited events and inspect owned rosters; Participants reserve places and view private registrations. This branch has 47 unit/API/DB/client tests and 12 desktop/mobile browser cases. Hosted PR #39 CI passed 47/47 and 12/12 at 7ea91c9; the reviewer's separate local browser run passed 11 with one Desktop INT-UI-01 timeout, detailed below.

The [engineering baseline](docs/sprint-1.md) combines the SRS, feature inventory/traceability, System and feature SDS, AC and STS. The accepted application release is [v0.1.0](https://github.com/PhraewaS/event-system/releases/tag/v0.1.0) at main `7532716bbe96b8d7d9cea33b3b063ba16bf746d2`, published on 10 November 2026 after guluJa reviewed, approved and merged [release PR #29](https://github.com/PhraewaS/event-system/pull/29). [Issue #6](https://github.com/PhraewaS/event-system/issues/6) and the original Sprint 1 milestone are closed/Done. The documentation correction tracked in [Issue #30](https://github.com/PhraewaS/event-system/issues/30) supplements that accepted release; it does not change its tag, original source archive or evidence.

## Accepted release and evidence

| Record | Exact source / actual result | Evidence |
| --- | --- | --- |
| Accepted main / tag | `v0.1.0` → `7532716bbe96b8d7d9cea33b3b063ba16bf746d2`; 59 tracked source hashes match | [Release](https://github.com/PhraewaS/event-system/releases/tag/v0.1.0), [acceptance record](https://github.com/PhraewaS/event-system/issues/6) |
| Actual main push CI | Production build, 43/43 tests, 12/12 desktop/mobile browser cases; zero failures/skips/retries; Compose config and Docker image build passed | [Main CI](https://github.com/PhraewaS/event-system/actions/runs/42829070132/job/129873990822) |
| Corrected staging | `6db75f1544dd648b1818bbcf876f2b9b3daf9490`; local build/43 tests/12 browser and hosted checks passed before release review | [Staging CI](https://github.com/PhraewaS/event-system/actions/runs/42825944757/job/129863142516), [fix acceptance #27](https://github.com/PhraewaS/event-system/issues/27) |
| Independent release review | guluJa approved staging 6db75f1 before merging #29 into main; release CI tested integration with the then-current main | [Actual approval](https://github.com/PhraewaS/event-system/pull/29#pullrequestreview-5842989660), [release CI](https://github.com/PhraewaS/event-system/actions/runs/42826991379/job/129866787385) |

Permanent release assets: [source/review/CI evidence](https://github.com/PhraewaS/event-system/releases/download/v0.1.0/sprint-1-release-evidence.json), [full main CI output](https://github.com/PhraewaS/event-system/releases/download/v0.1.0/sprint-1-main-ci.log), [actual browser results](https://github.com/PhraewaS/event-system/releases/download/v0.1.0/sprint-1-browser-results.json). These results describe the accepted source above. Checks for this later documentation revision are recorded separately in Issue #30 and its linked PR.

## Deliverable 1 documents and three-sprint scope

The existing [combined engineering baseline](docs/sprint-1.md#srs-actors-scope-and-decisions) contains the whole-product SRS, [feature/requirement traceability](docs/sprint-1.md#feature-inventory-and-requirements-traceability), System/feature SDS, AC/STS/DoD and [three-sprint plan](docs/sprint-1.md#three-sprint-plan). The 11 November supplement is tracked in [Issue #34](https://github.com/PhraewaS/event-system/issues/34); its docs PR still requires independent review/integration. Sprint 1 F-01–04 is the accepted v0.1.0 application; Sprint 2 F-05 cancellation/re-registration/capacity and Sprint 3 F-06 check-in/attendance are planned, not implemented. Future rules are proposed decisions to confirm in their feature contracts before coding.

The [29 November checkpoint plan](docs/sprint-1.md#29-november-integrated-checkpoint-and-remaining-work), refined after guluJa's PR #35 review, requires all Sprint 2 work plus a real implemented/tested F-06 owner-check-in/idempotence slice in an integrated main candidate actually deployed on GCP through [Issue #7](https://github.com/PhraewaS/event-system/issues/7), with version/CI and post-deployment journey/persistence evidence. This is the later Deliverable 2 gate; Deliverable 1 still requires deployment design only. Full F-06 reporting and remaining verification have bounded targets before 13 December. All are plans, not current feature/deployment completion.

[Team allocation](docs/sprint-1.md#team-allocation-and-review-responsibilities): Sprint 1 development PhraewaS / review guluJa; Sprint 2 development guluJa / review PhraewaS. Sprint 3 check-in/report development and reviewer are **TBC**, to be agreed before feature work starts; the eventual reviewer must be the other non-author teammate. Shared deployment ownership is also TBC in Issue #7. This records the confirmed split and open decisions, not completed future work.

The supplied Deliverable 1 rubric requires **one self-contained PDF with complete Parts A–E and selected execution/process evidence in Part F**, A–F page navigation, both students' names/IDs, contributor/AI-use disclosure and the immutable release reference. GitHub/ZIP links do not replace PDF contents. See [evidence/submission preparation](docs/sprint-1.md#deliverable-1-evidence-and-submission-preparation) for the actual AC/test-file mapping, test excerpts, reviewed workflow samples, verified contributor roles and outstanding PDF/identity confirmation. This docs follow-up does not claim PDF assembly/LEB2 submission or change v0.1.0.

## Local setup for this branch

Use Node 24 and PostgreSQL 15+. React/TypeScript/Vite → Express API → persistent PostgreSQL follows the lab stack. Versioned SQL and `pg` make database constraints and transactions explicit.

1. Clone [this repository](https://github.com/PhraewaS/event-system). Use `git checkout v0.1.0` to reproduce the accepted application, or `main` for accepted main history. `sprint1-staging` holds subsequent integration work. This documentation revision is tracked separately in Issue #30 and is not retroactively included in the v0.1.0 archive.
2. Create separate disposable development/test databases once in `psql`:

   ```sql
   CREATE ROLE event_app LOGIN PASSWORD 'local-demo-password';
   CREATE DATABASE event_system_dev OWNER event_app;
   CREATE DATABASE event_system_test OWNER event_app;
   ```

3. Copy the root `.env.example` to the root `.env` (an identical example is provided at `server/.env.example`), adjust the connection URLs and replace `SESSION_SECRET` using random output from:

   ```sh
   node -e "console.log(require('node:crypto').randomBytes(48).toString('hex'))"
   ```

4. Set `DEMO_PASSWORD` in `.env` to your own 12–256 character secret, then run:

   ```sh
   npm ci
   npm run db:migrate
   npm run db:seed
   npm run dev
   ```

Open http://localhost:5173. Sign in as Organizer, publish a capacity-1 event, sign out and register as Participant. View My registrations, then sign in as the owning Organizer to inspect the roster.

For the built application run `npm run build` then `npm start` and open http://localhost:3000. `GET /api/health` runs a real database query and returns `{ "data": { "status": "ok" } }`; database failure returns 503. Stop/restart the server: the seeded data remains in PostgreSQL.

## Seed and configuration

Four synthetic accounts are seeded: `organizer@example.test`, `organizer2@example.test`, `participant@example.test`, and `participant2@example.test`. Their initial password is `DEMO_PASSWORD` from the local environment. Passwords use Argon2id. Seed reruns preserve existing accounts, hashes, dates and registrations; three sample events are inserted once. Production seeding is blocked unless an explicit UAT job sets `ALLOW_DEMO_SEED=true`; keep that flag and `DEMO_PASSWORD` off the web service.

| Variable | Purpose |
| --- | --- |
| DATABASE_URL | Persistent application PostgreSQL connection |
| TEST_DATABASE_URL | Separate disposable database ending in `_test` |
| SESSION_SECRET | Random value of at least 32 characters; reserve for session signing |
| DEMO_PASSWORD | Secret of 12–256 characters; required only for explicit demo seeding |
| ALLOW_DEMO_SEED | Defaults false; explicit opt-in for production UAT seed jobs |
| DB_POOL_MAX | PostgreSQL connections per instance, 1–100; defaults to 10 |
| POSTGRES_PASSWORD | Local Compose only; URL-safe password, defaults to the synthetic local example |
| PORT | Application port; defaults to 3000 |
| NODE_ENV | Development locally; production for deployed builds |

Local sample credentials are synthetic. Never commit `.env` or real credentials. Migration names/checksums are stored in PostgreSQL; add new numbered migrations rather than changing applied files. Relationships and constraints are defined in [001_initial.sql](server/migrations/001_initial.sql).

## Cloud Run preparation

See the [Cloud Run audit and deployment checklist](docs/cloud-run-readiness.md) for the six lab checks, extra GCP gates, migration/seed commands and smoke test. `GET /api/ready` returns `{ "status": "ready", "db": "connected" }` only when PostgreSQL responds, otherwise HTTP 503. Login throttling is stored in PostgreSQL across instances and restarts. Run `npm run smoke -- https://YOUR-SERVICE-URL` after deployment. Cloud resources and deployment evidence remain pending.

## Verification for this snapshot

```sh
npm run build
npm test -- --reporter=verbose
npx playwright install chromium
npm run test:e2e
node scripts/evidence.mjs
```

The current branch suite contains **47 unit/API/database/client tests**: the 43 inherited v0.1.0 cases plus CLOUD-01–04. The accepted v0.1.0 release retains its original 43-test evidence. The **12 browser cases** comprise UI-REVIEW-01–04 at desktop 1440×1000/mobile 390×844 (eight cases) plus INT-UI-01/02 at both sizes (four cases), with zero configured retries. They run the built UI against the real API/disposable PostgreSQL database. Only UI-REVIEW-04 explicitly injects list responses for loading/empty/503 states; its session-expiry/re-login scenario uses a real stored session and the in-app link without reload. See the [UI contract and mapping](docs/sprint-1.md#ui-review-contract--issue-12--pr-19) and [verification contract](docs/sprint-1.md#verification-review-contract--issue-13--pr-20).

INT-UI-01 checks two actual Participant sessions competing for the last place: 201/409 API outcomes, the sole saved SQL row, persistent winner view, loser error/disabled state and owner roster must agree. INT-UI-02 uses 201 real owned-event fixtures plus foreign events and observes actual offset 0/200 responses. The old six-case `sprint1.spec.ts` is superseded by the accepted suites; original domain/security assertions and default timeout/retry settings are retained. The [organizer baseline](evidence/sprint-1/organizer-integration-baseline-2026-11-02.json), [CSRF RED](evidence/sprint-1/csrf-red.txt)/[GREEN](evidence/sprint-1/csrf-green.txt) and [expiry RED](evidence/sprint-1/ui-expiry-red-2026-11-04.json) remain source-specific historical evidence.

[Actual staging revalidation](evidence/sprint-1/staging-ui-revalidation-2026-11-06.json) records build/43 tests/eight browser cases at merged UI source `484027e`, before accepting UI Issues #12/#22/#23. The older `tdd-red.txt`, `test-results.txt`, `browser-results.txt` and `source-manifest.json` in evidence/sprint-1 retain their original implementation identities/counts; they are historical evidence, not current-source execution. Current accepted main results and source hashes are linked in the release/evidence index above; PR #20 / Issue #13 retain their earlier verification results.

### Cloud Run preparation — source-specific verification

[PR #39](https://github.com/PhraewaS/event-system/pull/39), source 7ea91c98b7797465cf349aaf083b7b4cb36e8275, adds four tests and PostgreSQL-shared login counters. Its [hosted CI](https://github.com/PhraewaS/event-system/actions/runs/43718365737/job/132824718905) passed build, 47/47 tests, all 12/12 browser cases, Compose validation and Docker image build. Detailed [AC/test/manual-check mapping](docs/cloud-run-pr.md#acceptance-criteria-and-verification-mapping) separates readiness/shared-counter automation from operator-invoked seed/pool/smoke checks and pending cloud gates.

| Runner at 7ea91c9 | Actual result |
| --- | --- |
| Assistant local Windows runs | Build/47 tests and full browser 12/12 passed in separate recorded runs. |
| guluJa local review | Build/47 tests, built-server smoke and seed checks passed; default browser run had 11 passes and Desktop INT-UI-01 timeout at 30 seconds. The [review](https://github.com/PhraewaS/event-system/pull/39#pullrequestreview-5911000444) reports substantial browser/page startup time in the trace; this does not establish an application defect. |
| Hosted PR CI | Build/47 tests, browser 12/12 (17.4 seconds), Compose configuration and Docker image build passed. |

These are separate executions. The reviewer timeout is retained, not replaced by CI or the assistant's local passes; browser assertions, default timeouts and zero retries are unchanged. This documentation follow-up awaits exact-head CI/re-review in the live PR; the original 43-test v0.1.0 records below remain historical evidence for that release.

### Execution records by source and runner

The release/evidence index above records current accepted results. The following are **historical, separate runs of d04ed58**; they are not a combined success claim or substitutes for the accepted main run:

| Execution | Unit/API tests and build | Browser outcome / limits | Evidence |
| --- | --- | --- | --- |
| Assistant, Final staging on 9 November | Build and 43 tests passed | Full default suite: 12/12 passed, zero retries | Issue #6 source/log hashes; staging/release CI links below |
| guluJa local release review | Build and 43 tests reported passed | Default full run: 8 passes and 4 timeouts at 30 seconds; focused rerun of two Desktop journeys with 120 seconds passed unchanged assertions. This is not a full local 12/12 pass. | [Reviewer report](https://github.com/PhraewaS/event-system/pull/24#pullrequestreview-5826613204) |
| Hosted CI at d04ed58 | Build and 43 tests passed; Compose config and image build passed | Full suite: 12/12 passed | [Staging CI](https://github.com/PhraewaS/event-system/actions/runs/42618680936), [Release CI](https://github.com/PhraewaS/event-system/actions/runs/42618689044) |

[First main CI at 0fb7e11](https://github.com/PhraewaS/event-system/actions/runs/42819320782) remains historical RED: build/43 tests passed, browser 11/12, Docker checks skipped. The trace showed Logout interrupted by Login navigation and a stale signed-in UI check. [Issue #27](https://github.com/PhraewaS/event-system/issues/27) / [PR #28](https://github.com/PhraewaS/event-system/pull/28) are accepted/Done after actual guluJa approval, staging merge and integrated checks. [Release #29](https://github.com/PhraewaS/event-system/pull/29) then brought the reviewed fix into accepted main `7532716`; its main CI passed 43/43 tests and 12/12 browser cases. Original assertions, default budgets, failed execution and historical reviewer-timeout results are preserved.

Tests intentionally clear only `TEST_DATABASE_URL`, whose database name must end in `_test`. Use a separate disposable database and run database/browser suites sequentially. Build before running browser tests. Generated local logs/manifests are under ignored `artifacts/`; hosted CI artifacts identify the submitted head. Required CI builds the application, runs the tests available on this branch, builds the Docker image and uploads evidence. Compose configuration is already included through accepted PR #21. [Episode 3 local container startup/recreation/persistence checks](docs/docker-episode3.md) passed on 15 November 2026; independent review/integration and completed GCP delivery remain Lab 5 Issue #7 gates.

## Repository branches and release archives

The repository homepage displays its selected branch. The accepted main release includes README, client, server, tests, docs/evidence, scripts, migrations/seed, .github workflow/templates, Dockerfile, compose.yaml and package/configuration examples. Local .env, node_modules, dist, artifacts, .local and Windows desktop.ini stay ignored. A release archive contains files at its tag: later documentation changes on another branch do not update the original v0.1.0 archive. Use Issue #30 and its linked PR to identify the supplementary documentation revision; promoting it to main or a new tagged archive follows separate review. See [GitHub release/archive semantics](https://docs.github.com/en/repositories/releasing-projects-on-github/about-releases).

## Review and integration workflow

Verification PR #20 / Issue #13, delivery PR #21 / Issue #5, README correction #26 / Issue #25 and synchronization fix #28 / Issue #27 are accepted/Done. guluJa separately approved release #29 at 6db75f1 before merging into main `7532716` on 10 November 2026. Main checks and release/tag evidence are recorded in closed Issue #6. Initial release #24 and its failed first main check retain their history; they were resolved through reviewed follow-up #29. Earlier foundation/authentication process deviations remain recorded.

The [Kanban](https://github.com/users/PhraewaS/projects/3/views/2) tracks Issues and their linked PRs. New work starts with an Issue/contract, then a feature/fix/docs branch from current staging and a PR into staging. Ready work uses PR Review; findings use Fixing; Done requires actual review, merge and scoped integration evidence. Both main and staging require one independent teammate approval, stale-approval dismissal, passing strict `build-and-test`, resolved conversations and admin enforcement. The owner-authorized last-push option is false on both branches; force pushes/deletions remain disabled. Use Reviewers for the teammate request, not Assignees. Review must identify actual checks/findings; authors cannot approve their own PRs.

PR review is performed by the other developer in the same team: PhraewaS and guluJa review each other's changes. Cross-team accounts do not substitute for that course gate, even if GitHub grants Write access. Cross-team UAT begins in Lab 6 on an actual released version: the other group executes the linked cases, records the release/commit and results, raises defect Issues, and retests the relevant released version after fixes. Existing cross-team code approvals are additional historical feedback, not completed UAT. No UAT result is claimed now.

After a reviewed staging merge, record scoped integration evidence before closing that work item. The documentation correction in Issue #30 follows this workflow and does not reopen accepted product Issue #6 or move v0.1.0. A subsequent main update/new release needs its own reviewed promotion. Release acceptance and released-version UAT are distinct events.

The original implementation branch `feat/sprint-1` and superseded PR #10 preserve the earlier history. This series reconstructs bounded review units from that implementation; it does not invent an earlier issue-first/TDD sequence. Follow the official [issue linking](https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/linking-a-pull-request-to-an-issue) and [protected branch review](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches) guidance.


## Local containers and delivery

Lab 5 Episode 4 CI preparation is tracked in [Issue #44](https://github.com/PhraewaS/event-system/issues/44).
The [deployment/CI procedure](docs/labs/lab-05/deployment.md) describes the reusable
CI & Docker Build workflow, its test-and-docker job and the dependent build-and-test
compatibility gate required by the existing protected branches. The imported,
Gather-adapted [deployment scripts](deploy/README.md) are checked with offline
stubs and mocked HTTP; this preparation performs no GCP deployment. Review and
staging-to-main release acceptance remain explicit gates in #44.

Docker Compose uses PostgreSQL 17 with a named event-data volume. A healthy database precedes migration; app starts only after migration succeeds. Set a random SESSION_SECRET in the ignored .env and optionally a URL-safe POSTGRES_PASSWORD (it is interpolated into the local connection URL). Then run:

~~~sh
docker compose up --build -d
docker compose ps -a
~~~

Open http://localhost:3000. No accounts are seeded automatically. In another terminal, set `DEMO_PASSWORD` to your own secret in the terminal environment without printing it, then seed only the local Compose database:

~~~sh
docker compose exec -e DEMO_PASSWORD app node dist/server/seed.js
~~~

Local Compose uses HTTP/development cookie mode; the runtime image defaults to production for HTTPS deployments. Production rejects demo seeding unless the separate UAT seed job explicitly opts in. `docker compose down` preserves the named database volume; adding `-v` deletes the local database. Hosted CI validates Compose configuration and builds the image.

On 15 November 2026, actual Linux Docker build/start, health/readiness, built UI smoke and organizer publish → participant registration → owner roster checks passed. After `down`/`up -d`, fresh browser logins and direct SQL confirmed the same event and registration, with recreated containers and the retained database volume. See the [Episode 3 procedure and scoped evidence](docs/docker-episode3.md), including Windows PATH/seed setup and source/image/container identities. Local secrets remained in the ignored `.env`; none needed changing. These operator-invoked checks are separate from the existing regression suites and historical CI runs.

Feature/bug Issue forms and the PR template are present on accepted main and require stable AC/test traceability, full criteria in PR descriptions and same-team review. Independent review/integration of this local verification, completed GCP delivery and released-version UAT retain their separate Lab 5/6 gates.

## Recorded process and assessment limits

- PR #14/#15 retain missing pre-merge same-team reviews and later retrospective checks in [foundation Issue #11](https://github.com/PhraewaS/event-system/issues/11) and [authentication Issue #1](https://github.com/PhraewaS/event-system/issues/1). Retrospective acceptance does not recreate pre-merge review.
- Git was initialized after the initial red/green cycle; original failing output is retained, but no earlier test commit/Issue/PR history is invented. The reconstructed review series does not create a new historical TDD sequence.
- Target: **8 November 2026**. Actual v0.1.0 release publication: **10 November 2026, 14:00:37 UTC**. Repository release/milestone acceptance does not prove an actual submission time or determine how the course assesses that timing. Dates are not backdated.
- Docker image/config checks passed in hosted CI; [local Compose startup/recreation/persistence](docs/docker-episode3.md) passed on 15 November 2026 and awaits independent review/integration. GCP delivery remains [Lab 5 #7](https://github.com/PhraewaS/event-system/issues/7). Released-version cross-team UAT is Lab 6. Cancellation/capacity editing (#8) and check-in/attendance (#9) remain later scope.

See the engineering baseline for original contracts, source-specific review/provenance records and the current acceptance index. The Cloud Run preparation changes on this branch add readiness and deployment safeguards; they do not alter the original accepted tag or its historical evidence.


</details>
