# RG-3 proposed operator sequence

1 ธันวาคม 2026 · [Contract](../docs/features/F-05A-release-gate-v3.md) · [STS](../docs/tests/release-gate-v3-sts.md) · Issue #8

**Design only. No runnable command or production approval. RG-v2 remains the implemented path until RG-3 is separately implemented/reviewed/released.**

## ก่อน implementation

1. `PhraewaS` review exact contract/STS revision in this docs PR → merge into `sprint2-staging`
2. Implement bounded explicit RG-3 dispatch/plan verifier + coordinator changes in a feature branch from accepted staging; meaningful RED/GREEN; preserve existing V1/V2 and safety regressions
3. Same PR handles review corrections; reviewed integration/CI → release PR to main. No automatic workflow enable/deploy/variables/SHA/IAM/DB operation is included

## เมื่อ implementation accepted แล้ว

4. Assemble **one release plan**: exact candidate/config/DB+identity+secret/profile, immutable original fence/workflow and candidate verification refs/checksums, scoped controller record, backup/recovery responsibility/risk limits. Reviewer checks actual evidence and plan hash once through trusted channel before the live window; no review of every 60-second readback
5. User may request read-only preflight on accepted source/exact authorized target **before maintenance**. Before plan review is ready, target-bound collection may fill missing facts but returns BLOCKED/PLAN_REVIEW_REQUIRED. READY_FOR_MAINTENANCE requires completed reviewed plan/current checks. No explicit write-freeze barrier/ingress/flag/data change; no execution authority or promise
6. Close only material missing controls/decisions. Reuse completed fence/normal workflow evidence; do not re-run because historical window expired or unrelated code changed. Candidate compatibility differences need targeted tests with actual source, not relabelled old results
7. Agree current operator/reviewer availability, explicit target-bound user window and maintenance/recovery/public-restoration scope และระบุ selected synthetic acceptance writes หากจะทำในรอบเดียวกัน. Same user authorization binds planHash + accepted execution SHA + operator + exact window. Do not use a broad source-PR approval, author-written receipt or preflight result as operation approval
8. Under that approval only: operator establishes temporary external maintenance, coordinator executes accepted fresh read/barrier/one-PATCH/exact-operation protocol. Preserve secret-version freeze; verify SESSION_SECRET resolved version/state and Scheduler disabled control. Known unsafe/unknown critical facts stop before send; no automatic repair/fence/job/backup/restore
9. On uncertain send/outcome keep the accepted recovery behavior; no timed automatic public restore or lock release. On verified success record new revision/traffic/lifecycle and authorized restoration outcome, then end only the operator's own transaction/connection as the accepted coordinator permits
10. ภายใต้ actual authorization ของ synthetic-data acceptance (ถ้าอนุมัติเฉพาะ flag ให้ขอ scope เพิ่มก่อน data writes): run the remaining [F-05A live acceptance](../docs/sprints/F-05A-closeout.md), record results/revision/source and obtain scoped acceptance before closing #8. Sprint3/Deliverable2 remain separate requirements

## รายการเอกสารที่จำเป็น

- reviewed plan + source/evidence references/checksums; one bounded controller/recovery record with actual acknowledgments
- preflight result as diagnostic, actual execution authorization, fresh execution observations/operation outcome
- selected business acceptance evidence and current feature matrix

No requirement to attach the entire internal ZIP, all-org IAM inventory, full chat or repeated forms to the course PDF. The report still needs complete required engineering documents and selected actual evidence; open material findings remain disclosed
