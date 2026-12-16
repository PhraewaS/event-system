# FD-06 offline working preview - 13 December 2026

Refs #118 and #127. Keep PR #128 Draft and both issues OPEN. This packet progresses report preparation after both members personally confirmed their own B3 contribution/AI-use; human final report sign-off and actual final evidence remain pending. No restart, merge, deployment, login, business write or container operation was performed.

## What was prepared

- `report-preview.patch` applies to base **208441b61f7566f6385a9d92069754310f3213b0** in an isolated source copy only. Eight report source/tool files change; it is deliberately not applied to the accepted `docs/final-delivery/` snapshot in this PR.
- The patch inserts the current concise B3 once, corrects scoped #9/#125 completion versus open #118/#127, separates report integration ca6d988 from immutable appendix source d5d153b, and records bounded, dated public observations.
- `readonly-receipt.json` preserves the 05:06-05:08 +07 observations already collected on 13 December. It is not a fresh preflight for later operations, authenticated acceptance, same-database proof or persistence execution. The configured SQL reference alone does not prove database identity.
- `preview-receipt.json` binds the exact patch, normalized edited-source hashes, preview PDF hash, page map and offline audit. The **local preview has 215 pages, 22 complete source documents, 2,295 links and 27 rejected negative controls**. These are compilation checks, not new product test runs or human signatures.

The extra controls reject stale current follow-ups, false issue closure, invented overall/final report acceptance, inferred PhraewaS confirmation provenance, wrong guluJa provenance and false automatic-core PASS or expanded authenticated-readback review scope. The original featureAcceptance snapshot retains its historical issueRemainsOpen field; a separate currentStatus records scoped closures, both personal B3 confirmations, confirmed guluJa limitation scope and pending human final report sign-off. All original 17 audit controls remain. A small isolated Part A table-spacing adjustment prevents a reference-only overflow page. Thai B3 and changed front/QA pages were visually inspected; page mapping was regenerated and stabilized.

The accepted PDF stays byte-identical at SHA256 `c677b29e64af43a6ed58dc6b51c88e79a4dfdb98ecc0876a48037500d4b7a3ed`; its original 17-control audit still passes. Part E is unchanged/PENDING_PR8. Submission and final cloud acceptance remain INCOMPLETE. Runtime, tests, dependencies and workflow definitions are unchanged.

## Reproduce the draft sources

From this repository, use Python 3.12+:

```powershell
py -3 docs/final-demo/report-preview/prepare_preview.py --output-root output/fd118-isolated-preview
```

The destination must not already exist. This reads tracked base files with `git archive`, checks the patch digest, applies it only to that new directory and verifies all eight normalized hashes. No .env, untracked file or secret archive is copied. It does not create another Git worktree, render a PDF or run the product.

For the offline renderer and pagination/audit sequence, use the report README **inside the isolated copy**, with external marked 17.0.5, playwright 1.62.1, Chromium and pypdf 6.21.4. Set REPORT_ROOT and GIT_WORK_TREE to the isolated copy, and GIT_DIR to the original repository's `git rev-parse --absolute-git-dir` output for read-only historical source checks. Render with network blocked, record the actual page map, render again, require stable indexing, inspect changed PDF pages, then run the isolated checker with `--self-test --record`. Rebuilt PDF bytes may differ due to browser metadata; compare sources and substantive checks, not an expected binary match.

## Still required

This preview is for review and preparation. The [guluJa confirmation/limitation receipt](../human-confirmation.json) now records the received personal confirmation and named decisions; no repeat confirmation is needed for that unchanged scope. PhraewaS has also confirmed own B3 contribution/AI use directly in chat on13December2026; both personal B3 confirmations are now recorded. Obtain actual video and authorized operational results, then assemble and audit the eventual final revision. Do not apply this patch directly to the accepted snapshot merely to replace its old receipt, or label this preview ready for submission. Old review/CI results remain evidence only for their recorded heads. Later final revision review/integration/promotion remain separate.

## Confirmation incorporated in the isolated revision

B3 records both personal confirmations in one concise boundary sentence; D5/D6 record accepted Minor wording and the R2/R5.2/R6/manual-recovery limits. The original comment is not copied in full. FD-02/03 remain missing required evidence, automatic coordinator/core verification remains not established and final sign-off stays pending. The current receipt links the previous preview at immutable5664391; that older24-control receipt remains historical. The preparer still recreates the eight edited-source hashes from base208441b. The fresh local Docker reads recorded in the receipt also failed because the engine pipe was unavailable; no start/stop/restart or volume deletion occurred. No new cloud readback is claimed.

The PhraewaS source is an explicit direct user chat statement, not a fabricated GitHub comment/review. The receipt records date and B3-only scope. A negative control rejects turning these personal confirmations into whole Final report approval. This follow-up makes no new Docker/cloud/application observations or operations; the local prerequisite observation retains its original date.

## Accepted authenticated availability incorporated

Review6319004004 accepts reported Organizer/Participant UI observations at5664391. The updated cover/D1/D5/D6/D7 records that accepted scope while preserving original appendix history and the original readback JSON. The checker binds the source JSON Git-byte hash to5664391 and the real review; extra controls reject a wrong review, invented reviewer product execution and false final-cloud PASS. It does not re-run logins or UAT. Existing0bba0db preview review and5664391 readback review retain their scope; only this new editorial/SQL-preparation delta is new work.

The [read-only SQL baseline packet](../fd02-baseline-readonly.md) is PREPARED_NOT_EXECUTED. It is checked against source columns/ledger and a static statement inventory, not a live SQL parser/execution. Cloud SQL Studio access became unavailable before querying; no same-DB/record/actor result was obtained. No new account, profile, grant, Secret read or runtime mutation was performed. The current instruction still excludes restart/deploy/merge; collecting a baseline later does not authorize an operation automatically.

## Preview delta accepted - review6319135795

[guluJa review6319135795](https://github.com/PhraewaS/event-system/pull/128#pullrequestreview-6319135795), COMMENTED on exact5041b42 at13December16:55:39+07, accepts the PDF-preview delta within scope:8/8normalized source hashes,215pages/22sources/2,295links/27negative controls and stable map. The reviewer rebuilt their own PDF and did not claim author-local binary identity. No preview patch, source hash, receipt or approved PDF is changed in the SQL/metadata follow-up, so that preview does not need repeat review or rendering. Whole Final acceptance, actual operational results/video/sign-off remain pending.

The same review found one SQL actor-flag NULL case; the [SQL guide](../fd02-baseline-readonly.md) records its source correction and offline expression check, pending independent recheck. The new metadata-only Secret observation in the [access receipt](../fd02-access-check.json) does not prove a DB connection or baseline execution and is outside the earlier PDF acceptance. Historical access-blocker wording above describes the earlier preparation, not a fresh Secret/DB result.
