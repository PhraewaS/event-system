# FD-06 offline working preview - 13 December 2026

Refs #118 and #127. Keep PR #128 Draft and both issues OPEN. This packet progresses report preparation while human confirmations and actual final evidence remain pending. No restart, merge, deployment, login, business write or container operation was performed.

## What was prepared

- `report-preview.patch` applies to base **208441b61f7566f6385a9d92069754310f3213b0** in an isolated source copy only. Eight report source/tool files change; it is deliberately not applied to the accepted `docs/final-delivery/` snapshot in this PR.
- The patch inserts the current concise B3 once, corrects scoped #9/#125 completion versus open #118/#127, separates report integration ca6d988 from immutable appendix source d5d153b, and records bounded, dated public observations.
- `readonly-receipt.json` preserves the 05:06-05:08 +07 observations already collected on 13 December. It is not a fresh preflight for later operations, authenticated acceptance, same-database proof or persistence execution. The configured SQL reference alone does not prove database identity.
- `preview-receipt.json` binds the exact patch, normalized edited-source hashes, preview PDF hash, page map and offline audit. The **local preview has 215 pages, 22 complete source documents, 2,292 links and 20 rejected negative controls**. These are compilation checks, not new product test runs or human signatures.

The extra controls reject stale current follow-ups, false issue closure and invented contribution confirmation. The original featureAcceptance snapshot retains its historical issueRemainsOpen field; a separate currentStatus records scoped closures and pending human confirmation. All original 17 audit controls remain. A small isolated Part A table-spacing adjustment prevents a reference-only overflow page. Thai B3 and changed front/QA pages were visually inspected; page mapping was regenerated and stabilized.

The accepted PDF stays byte-identical at SHA256 `c677b29e64af43a6ed58dc6b51c88e79a4dfdb98ecc0876a48037500d4b7a3ed`; its original 17-control audit still passes. Part E is unchanged/PENDING_PR8. Submission and final cloud acceptance remain INCOMPLETE. Runtime, tests, dependencies and workflow definitions are unchanged.

## Reproduce the draft sources

From this repository, use Python 3.12+:

```powershell
py -3 docs/final-demo/report-preview/prepare_preview.py --output-root output/fd118-isolated-preview
```

The destination must not already exist. This reads tracked base files with `git archive`, checks the patch digest, applies it only to that new directory and verifies all eight normalized hashes. No .env, untracked file or secret archive is copied. It does not create another Git worktree, render a PDF or run the product.

For the offline renderer and pagination/audit sequence, use the report README **inside the isolated copy**, with external marked 17.0.5, playwright 1.62.1, Chromium and pypdf 6.21.4. Set REPORT_ROOT and GIT_WORK_TREE to the isolated copy, and GIT_DIR to the original repository's `git rev-parse --absolute-git-dir` output for read-only historical source checks. Render with network blocked, record the actual page map, render again, require stable indexing, inspect changed PDF pages, then run the isolated checker with `--self-test --record`. Rebuilt PDF bytes may differ due to browser metadata; compare sources and substantive checks, not an expected binary match.

## Still required

This preview is for review and preparation. Confirm each person's contribution/AI use and the final shared-product disposition, obtain actual video and authorized operational results, then assemble and audit the eventual final revision. Do not apply this patch directly to the accepted snapshot merely to replace its old receipt, or label this preview ready for submission. Old review/CI results remain evidence only for their recorded heads. Later final revision review/integration/promotion remain separate.
