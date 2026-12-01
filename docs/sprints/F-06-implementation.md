# F-06 — Implementation and verification

1 December 2026 · Issue [#9](https://github.com/PhraewaS/event-system/issues/9)

Current PR #102 review corrections and their updated verification are recorded in [F-06 review revision](F-06-review102.md); the initial implementation/source-specific results below remain historical evidence.

## Delivered behavior

The owning Organizer can check in an ACTIVE registration after the event starts and retrieve private attendance totals. Repeated/concurrent check-in preserves the original actor and timestamp. The roster displays persisted status and a report; mobile attendee cards keep the action/status visible without horizontal scrolling. Existing registration, cancellation, capacity and daily-quota behavior is retained.

Contract/STS commit `7f21e63` precedes implementation `a0154fd`; mobile visibility refinement `6cb0c4b` follows actual screenshot inspection. This sequence records design/tests before code, not prior independent approval. Source review, CI, integration and live acceptance are tracked on the feature PR.

## Executed verification

| Scope | Actual result / source | Evidence |
| --- | --- | --- |
| RED before implementation | Two API tests failed: expected200, actual404 because check-in/report routes were absent; contract/test source7f21e63 | [RED output](evidence/F-06/red-api.txt) |
| Build | TypeScript API/UI and production Vite build passed at6cb0c4b | Repeated by PR CI |
| Unit/API/real PostgreSQL/client regression | 25 files, 366 tests passed; includes F06 and inherited S1/S2/quota/fence behavior. API/schema implementation corresponds to a0154fd; subsequent changes are responsive UI/test refinements | [Regression](evidence/F-06/green-regression.txt) |
| Focused attendance | 7 API/DB tests passed, including persisted concurrent check-in, 33.33→66.67 report, empty case, time boundary, invalid/access rejection and migration replay | [Attendance](evidence/F-06/green-attendance.txt) |
| Browser regression | All46 desktop/mobile cases reported successful assertions on a0154fd | [Case output](evidence/F-06/browser-regression-cases.txt) |
| Final mobile/desktop refinement | All4 F06 browser cases reported successful assertions at6cb0c4b, including attendance-cell viewport bounds; screenshots visually inspected | [Cases](evidence/F-06/browser-attendance-cases.txt), [desktop](evidence/F-06/f06-attendance-desktop.png), [mobile](evidence/F-06/f06-attendance-mobile.png) |

Local database/server: disposable PostgreSQL17 on127.0.0.1, separate API and browser *_test databases, synthetic users only. API tests use two independent pools for concurrent/reloaded persistence. Browser tests execute actual UI/API/database operations rather than mocked successful responses. On this Windows host the browser assertions completed but runner/server cleanup did not exit; the local process was stopped after case completion. The PR's Linux CI is the authoritative complete browser-command result. Local offline deployment tests also encountered Windows/Bash path incompatibility; deployment scripts are unchanged and the existing Linux CI checks them separately. These environment limits are not recorded as product PASS or concealed as deployment evidence.

## AC trace and remaining acceptance

F06-AC01/02 → API01/02; AC03 → API03; AC04 → API04/05 and UI02; AC05 → API06/07; AC06 → DB01 plus the inherited populated pre003→current migration-owner checks; AC07 → UI01/02. Exact inputs and expected results are in the [STS](../tests/attendance-sts.md).

The only inherited assertion changes are the current migration count (four) and the owner-roster field allowlist (adds attendance eligibility/state; permitted participant fields remain unchanged). No previous migration is edited.

Independent review and successful PR CI are required before integration. GCP migration004/deployment and selected live S1/S2/F06 acceptance remain release work; local results do not satisfy those checks. Production lifecycle activation and F-05A cancel/reactivate acceptance remain under Issue #8. No Cloud SQL/IAM/secret/password/session, GitHub deployment variable, or production lifecycle change was performed for this increment.
