# PR2 documentation verification and reviewer guide

4 December 2026 · contract [Issue #112](https://github.com/PhraewaS/event-system/issues/112) was opened before implementation; branch `codex/final-coverage-matrix` from accepted staging `fe014650a26a615640b6798aa3505b093e7e5ad8`. Author PhraewaS; independent reviewer guluJa requested when the PR is ready. This is author-side verification, not teammate approval.

| Criterion | Observable author-side check and evidence | Acceptance limit |
| --- | --- | --- |
| COV-01 | [Matrix](final-coverage-results.md): exactly FR01–07/BR01–11/NFR01–05; explicit original contract AC IDs; exact case membership in JSON/catalog | Mapping does not prove all possible inputs covered or original external theme/master confirmation |
| COV-02 | Role/fixture and expected outcomes in each requirement; all416 catalog rows have full executable identity, actual PASS and immutable source/run; browser project/line/attempt retained | Expected assertions are read from the linked tested source; no invented numerical measurements |
| COV-03 | Reconcile370 verbose application names/26files,46 original browser results and5 Python summaries totaling130;113 execution-input hashes checked against immutable Git/original manifest/current checkout | Actual staging run47316993379 is historical inherited execution; new PR CI must record its own head/run |
| COV-04 | [G01–G07](final-coverage-results.md#remaining-measurements-and-acceptance-gaps) disclose missing assessed version, independent UAT, full persistence, manual QA, reproduction, live binding and process/deliverables | All23 finalAssessment cells INCOMPLETE; passing automated subsets are not final requirement acceptance |
| COV-05 | Read-only audit checks23 IDs,416 identities/results, mapping consistency, AC presence, input hashes, local paths/anchors, preserved historical bodies and docs-only diff | It does not execute product tests or automatically verify external facts; original evidence reconciliation requires supplied downloaded log/artifact |
| COV-06 | Complete criteria/results/gaps in PR; independent current-head review plus actual staging integration/post-merge scoped acceptance required before Done/Issue close | Author does not self-approve or merge. #9 remains open; no main merge/deploy |

Run from the repository root with Python3.9+ and Git (Windows `py` is supported):

```sh
python docs/sprints/evidence/final-coverage/check_matrix.py
```

To independently reconcile the original evidence, retrieve run47316993379 (attempt1) with `gh run view 47316993379 --repo PhraewaS/event-system --log` into a UTF-8 file and `gh run download 47316993379 --repo PhraewaS/event-system --name lab5-ci-evidence --dir <artifact-dir>`, then run:

```sh
python docs/sprints/evidence/final-coverage/check_matrix.py --ci-log <log-path> --artifact-dir <artifact-dir>
```

The ordinary audit checks derivative consistency and Git binding. The optional original mode additionally compares every verbose case, original source manifest/hash and browser project/title/line/result/attempt plus summary counts. It performs no network access itself. The original GitHub artifact has30-day retention; the compact snapshot retains the reconciled identities/results and hashes, not a permanent copy of all original screenshots/logs. Final evidence packaging must preserve required artifacts before expiry.

The inherited [PR1 baseline checker](evidence/final-baseline-audit/check_baseline.py) also checks historical content preservation, whitespace and current links. Its frozen `static-result.json` belongs to the old PR1 source; PR2 adds navigation, so its new link count/README/baseline hashes must not be claimed identical to the PR1 snapshot. The new PR2 audit/result is separate.

Review focus: inspect exact case-to-requirement relevance (not just totals), source/version binding and actual statuses, remaining measurements/ownership, ACTIVE semantics/negative access/concurrency boundaries, and distinction between independent UAT and developer/CI evidence. Product/DB/browser tests are not rerun locally for documentation-only changes; the existing hosted PR workflow runs the complete suites on the submitted head/candidate. Record actual head/run and any failures in the PR after execution, without relabeling inherited evidence.
