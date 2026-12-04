# Final baseline - documentation validation record

4 December 2026 (Asia/Bangkok) - [Issue #110](https://github.com/PhraewaS/event-system/issues/110).

## Scope and source

This record covers the proposed [final product baseline](final-product-baseline.md) and navigation/status overlays. Base: `a34e2a0a5b50c9ade7e6b8ed86e6eb66a7b3a181`, shared by main and sprint3-staging when work began. Authoring identity: PhraewaS; independent review is requested from guluJa. This record is the author's check, not independent review, UAT or acceptance.

## Acceptance criteria and actual checks

| AC / check | Method and observed result | Limits |
| --- | --- | --- |
| FPB-01 / FPB-DOC-01 | Inspected the inventory against current contracts/source and actual test paths. FR-01-07, BR-01-11, NFR-01-05 are present (23 stable requirement IDs); all six product feature IDs and F-05A/B are covered | Original master/theme assignment not independently re-supplied; full final test execution/results matrix remains follow-up |
| FPB-02 / FPB-DOC-02 | Read app/registration/lifecycle/capacity/quota/attendance code and migrations001-004. Documented current lock order, ACTIVE-only counting, nullable attendance columns, route permissions and lifecycle-disabled exceptions | No runtime assertions or business rules changed |
| FPB-03 / FPB-DOC-03 | Read #8 completion/acceptance, #9 and merged PR #102/#103/#109. Re-read actual main CI47270524931: completed/success at a34e2a0. Distinguished deployed89d0d06/revision00017 from repository main and historical revision00016 | Deployment information is attributed to existing records; no new live app acceptance or coordinator run |
| FPB-04 / FPB-DOC-04 | Confirmed accepted CR-L7-01 (#81 closed, #84 merged to e2b9842), F-05 parent #8 and child #85 completed, and #9 still open. Kept F-06 prior-contract-review limitation and proposed owners/dates explicit | No stakeholder approval, final independent UAT, defect-free status or teammate commitment invented |
| FPB-05 / FPB-DOC-05 | Added current-status overlays to seven dated documents and replaced README's stale current section. Automated text comparison confirmed all seven original document bodies plus README's historical body preserved. Final rubric A-E sums100; video10/4-minute conflict disclosed with <=4-minute proposal | Full final PDF/video/submission not produced or claimed |
| FPB-06 / FPB-DOC-06 | Static local-link/anchor/path audit passed for69 references in the baseline/current README/overlays. Documentation-only path audit and `git diff --check` passed. `npm run build` passed for TypeScript API/UI and Vite | The helper audit is a local static inspection, not a new product test suite or TDD cycle; links in unchanged historical bodies were not revalidated |

The first restricted local build completed TypeScript steps but failed while Vite attempted to spawn a helper (EPERM). The same source/command succeeded when run with the required local process permission: 18 modules transformed; production bundle generated. No source, assertion, timeout or dependency was changed to obtain that result.

No local database/API/browser suite was rerun: this change only edits documentation. Existing main's 130/370/46 counts are historical source-bound results. Initial PR CI [47280488340](https://github.com/PhraewaS/event-system/actions/runs/47280488340) separately passed on submitted head `c753885a088b4f205a4bee612a7e4a3f05e65318`, testing merge candidate `52ab64591536d3bf37a179e8414220a116d41a14`. Its source/counts/commands are preserved in the [initial-CI evidence record](evidence/final-baseline-audit/pr111-initial-ci.json). This is neither a staging/main merge nor a pass for a later revision; the revised head requires fresh hosted CI, recorded in the live PR.

## Second-pass review before teammate review

This author-side second pass was explicitly requested by the owner in the same chat on 4 December. It does not count as guluJa's independent approval. At its start PR #111 had no submitted reviews or inline findings, with guluJa requested and review required.

| Finding | Correction in the same PR | Verification / remaining gate |
| --- | --- | --- |
| UAT entry linked an exercise guide rather than the independent decision | Link the actual #76 retest/acceptance with tester handles, date, commit/revision and scope; keep Blind Test setup distinctly labelled | Read the original decision comment7102627014. Historical 3/3 result predates quota/lifecycle/attendance, so final independent UAT remains pending |
| SDS implied all query validation was strict and all invalid inputs returned400 | Describe actual strict bodies/contracted queries versus non-strict pagination, and distinguish400/413/429/409/503/generic500; add existing publication limits and session/login design | Read validation.ts, app.ts, security/auth/shared-counter tests. No endpoint/rule/test assertion changed |
| Remaining-work table hid achieved status/missing evidence/next action inside prose | Give every PR1-9 row explicit achieved status, missing evidence, owner/dependency/next action and completion target | Unconfirmed tester/operator/ownership and proposed dates remain explicit; no completion inferred |
| Static audit results were described but the helper was not available to the reviewer | Check in the read-only standard-library audit helper and its JSON result below, retaining original69-link check as historical | Re-run the command on the revised worktree; external factual claims still require source review |
| Initial hosted CI existed only in the live PR description | Add the immutable initial head/test-merge/run/count record with links and commands | Fresh CI is required for the revised head; current result belongs in the PR, avoiding a self-referential evidence commit loop |

Reproduce the documentation audit from the repository root (Python3.9+ and Git; no credentials or database needed):

```sh
python docs/sprints/evidence/final-baseline-audit/check_baseline.py
```

On Windows, `py` may be used instead of `python`. The [helper](evidence/final-baseline-audit/check_baseline.py) verifies all 23 stable requirement IDs, seven overlay bodies plus README historical body, local relative references/anchors in current material, and documentation-only changed paths/whitespace against the original base. The [saved result](evidence/final-baseline-audit/static-result.json) identifies audited text by SHA-256 after UTF-8/LF normalization so Windows checkout line endings do not change the comparison. It does not validate external websites, prove the prose's factual assertions automatically, or execute product tests. The diff remains limited to README/docs, including this documentation evidence helper; application build inputs and tests/workflows are unchanged.

## Review focus and completion gate

- Confirm the snapshot's rule definitions against current contracts, especially quota/disabled lifecycle/rejection precedence and attendance schema/locks.
- Confirm source/deployment/acceptance distinctions, retained history and explicit missing final evidence.
- Confirm A-E/PDF/video/independent UAT and remaining-work targets align with the supplied Final Delivery rubric.
- Require successful current-head hosted CI and substantive independent teammate review before integration; close #110 only after actual accepted integration and its evidence.
- No merge, deployment, workflow enable/dispatch, credentials/database/IAM/session changes or release-tag changes are performed by this documentation work.
