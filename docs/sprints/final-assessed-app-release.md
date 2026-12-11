# Proposed assessed app release — PR5

11 December 2026 · [Issue #119](https://github.com/PhraewaS/event-system/issues/119) · codex/final-assessed-app-release → sprint3-staging · reviewer guluJa requested after CI/author checks.

**Status: PROPOSED_PENDING_REVIEW_AND_TEAMMATE_MERGE.** No final tag, GitHub release, main merge, image, cloud revision or deployment is created by this packet. Proposed tag `v1.0.0` is subject to teammate review and actual post-merge source/CI evidence. Final release acceptance remains incomplete.

## Ordered workflow and source assessment

**PR120 → sprint3-staging first → staging review/teammate merge/CI → separate reviewed main promotion → actual main CI/tag disposition.** No step is skipped. The initial main-target proposal was corrected in the same PR on 11 December 2026 before any merge; its old CI record remains historical.

Main `a34e2a0a5b50c9ade7e6b8ed86e6eb66a7b3a181` is the merge base/ancestor of accepted staging `f9f824f8af4247cb4dd2fe4d38c9b199b905779e`. Staging adds 14 commits and 42 README/docs/evidence files from PR1–4; all 113 application/test/config/lockfile inputs are byte-identical in Git objects on both inputs and match the accepted catalog. These 42 files/14 commits describe the historical main-to-staging difference, **not the diff of PR120**. PR120 adds only the five preparation files to sprint3-staging, with **no new product behavior**. Future main promotion requires a separate reviewed PR after staging acceptance. Product code already exists on main; this does not claim a fresh feature deployment.

This PR adds this assessment, a [source/decision/evidence packet](evidence/final-release/release-packet.json), a [read-only checker](evidence/final-release/check_release.py), saved audit, and README navigation. Original 41 inherited evidence files are frozen. Source identities:

| Identity | Meaning |
| --- | --- |
| a34e2a0 | actual main at preparation, not a newly accepted final tag |
| 7a98679 | historical PR4 local QA runtime source |
| f9f824f | actual staging merge and CrustCraft tested product SHA |
| 629511d support branch | original UAT image distribution only, not product release source |
| this PR head / CI synthetic merge | source under review/integration test; recorded in PR after it exists |
| eventual actual main merge / proposed v1.0.0 | pending teammate review/integration and post-merge CI; no actual tag target yet |

No product-input change is allowed in this PR. If main/staging/runtime changes, stop, refresh source binding and determine affected retests; do not silently carry UAT to changed code.

## Accepted QA and limits

[PR4 closure audit](https://github.com/PhraewaS/event-system/issues/116#issuecomment-7616858043), [CrustCraft report](https://github.com/PhraewaS/event-system/issues/116#issuecomment-7559373977), [impact mapping](https://github.com/PhraewaS/event-system/issues/116#issuecomment-7416011122), [guluJa acceptance](https://github.com/PhraewaS/event-system/issues/116#issuecomment-7616579181), and [all original images/reconciliation](https://github.com/PhraewaS/event-system/blob/629511de3460775c158f08c02c01ad6a6b303906/docs/uat-handoff/crustcraft-2026-12-09-10/README.md) bind acceptance to f9f824f, local execution 9–10 December 2026, **Accepted with documented limitations**.

- 30 PNG files, 28 distinct contents, 2 duplicate pairs in R2; images alone do not establish separate re-login/reactivation steps or id/createdAt invariance.
- R5.2 **NOT_MANUALLY_TESTED**, automated support only. R6 covers inspected changed layouts/basic focus, not exhaustive accessibility/screen readers.
- Report discloses multi-context Playwright/API/DB readback followed by independent human visual review/sign-off; do not call every subcheck manual execution.
- ZIP contains no raw API/DB trace/source receipt; HTTP/concurrency/access/repeat assertions not visible in images remain attributed to the independent report.
- Local Node + Docker PostgreSQL is not full product Compose or final cloud/persistence acceptance. Historical #75/#76 remain historical support; historical 21 NOT_VERIFIED candidate snapshots are not rewritten.

Original evidence ZIP SHA256: `f842c92091fa48de71df58ee35dd42cbffebc56f97ac2a31a17db3c8a22d7b0e`. Packet includes the actual independent/reviewer comment bodies with source IDs, authors, dates and SHA256 for offline consistency; authenticated retrieval is recorded in Issue/PR, not independently proven by a self-hash alone.

## CI and source verification

Inherited actual staging [run47361135581](https://github.com/PhraewaS/event-system/actions/runs/47361135581)/[artifact15853558938](https://github.com/PhraewaS/event-system/actions/runs/47361135581/artifacts/15853558938) passed Python130/application370 in26files/browser46, zero skips/unexpected/flaky. It is **not this PR's CI**. New PR head CI must target sprint3-staging with synthetic merge parents [f9f824f, revised PR head]; source manifest and case identities must be recorded and checked separately in the PR/Issue. Historical main-target run48762018549 is preserved and cannot prove the revised staging-target head. Do not attach old run IDs to a new head. Future actual main push CI is a separate post-merge record.

Read-only audit: `py docs/sprints/evidence/final-release/check_release.py --self-test`. It checks both frozen Git sources, working tree inputs, all inherited evidence, QA/source binding and proposed release/gate state. Eight in-memory controls reject wrong UAT source, runtime manifest drift, premature tag claims, enabled/wrong deployment workflow snapshots, premature main targeting, accepted-limit drift and wrong acceptance-source URLs. It does not contact GitHub/DB/cloud or run product tests. [Saved result](evidence/final-release/audit-result.json) records this limited mode.

## Review and future teammate procedure

Both sprint3-staging (current target) and main (future separate promotion) require one approval, stale-review dismissal, strict `build-and-test`, conversation resolution and admin enforcement; force pushes/deletions disabled. At preparation deploy.yml is `disabled_manually`. **The unchanged deploy workflow listens to main pushes if re-enabled**; the disabled state is an observed server setting, not a permanent guarantee. Keep disabled and recheck live state before any separately authorized teammate merge; no dispatch/enabling in this task.

1. Reviewer verifies source-only docs diff, acceptance scope, exact-head CI and source artifact; resolves comments on the same PR.
2. Only the teammate merges PR120 into **sprint3-staging** after approval/checks/current-base and authorization; assistant does not merge.
3. After actual staging merge, verify staging push CI/artifact/runtime hashes. Only then prepare a **separate reviewed sprint3-staging → main promotion** under the release workflow. After actual main merge, bind main SHA/parents/main CI to the assessed identity; do not infer actual integration from PR synthetic merges.
4. Team confirms assessed tag name/target and authorization after the separate main promotion before creating a real tag/release. Proposed `v1.0.0` is not an existing release. Image digest/cloud revision remain separate PR6 evidence; use existing bound evidence when applicable, no automatic deployment/reseed/fence/activation.
5. Complete RLS-01–07/#119 with actual staging integration evidence and reviewer disposition; leave open while those are pending. #118/FD-01 tracks the future separate main promotion and actual assessed tag disposition. Closing the staging-preparation Issue later does not complete those final release obligations.

## Remaining work / scope boundaries

[#118 FD-01–10](https://github.com/PhraewaS/event-system/issues/118) tracks final version binding, product Compose authenticated journey/reseed/restart NOT VERIFIED, PR3 shutdown NOT CONFIRMED, remaining justified UI scope, PDF/video/process/handoff/known defects and Kanban access limitation. PR6 final release evidence, PR7 PDF, PR8 demo audit and PR9 evidence promotion follow the [accepted plan](final-product-baseline.md#8-final-delivery-a-e-checklist-and-remaining-work). Do not treat this release preparation as closing these gaps. #9 and its F06-CLOSE-01–04 remain OPEN; local UAT does not automatically complete F-06 final-version acceptance.

Historical candidate/matrix/reproduction documents retain their original dates/results. This assessment supplies the current proposal/acceptance navigation without altering historical tested commits or results. No new UAT, live DB, Docker runtime, deployment, release tag or activation performed here. Kanban scope is still unavailable; no successful board update claimed.
