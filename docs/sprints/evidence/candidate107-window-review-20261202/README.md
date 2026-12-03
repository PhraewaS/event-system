# Window / current-proof review / check-only preparation

**Status: proposed only.** No maintenance, current SQL collection or check-only has started. Traffic promotion is already complete and is not requested again.

Source/gate: `89d0d065dddfe015c74c001c76da47981ceb4bf1`. Revision: `gather-00016-wvx`100%, no tags, lifecycle=false. Existing target/identities/numeric DB secret versions remain unchanged. [Actual promotion/config export](https://github.com/PhraewaS/event-system/blob/10ad98fa386a48a0263615d434529e4bf4c76130/docs/sprints/evidence/candidate107-traffic-promotion-20261202/README.md).

## Reuse these completed artifacts

- [Accepted workflow and original fence packet](https://github.com/PhraewaS/event-system/blob/da47ce3d1ac3ebba683be3a7d136e4b3adb29ae8/docs/sprints/evidence/candidate107-release-gate-20261202/README.md).
- Workflow hash `sha256:86bf8e66ce803a621f8950504dbe86f19c9778cb4c30e00a228d6fb3be40a3b5`; retain actual source/time/body. Config hash `sha256:b7f5691efc42d91ff1ae8b3653918af565b0fd9cf67184077a2807b72400ba5d` is a supporting snapshot, not a fresh approved current proof.
- Reviewed implementation/main CI and completed same-candidate publish/book/owner/check-in cases. No new PR, IAM audit, deployment or fence/UAT rerun is requested.

## Recovery amendment — 3 December 2026

PhraewaS [confirmed DB fence/hash consistency and requested recovery details](https://github.com/PhraewaS/event-system/issues/8#issuecomment-7367667475). All requested documentation changes are addressed in [RECOVERY-PLAN-TH.md](RECOVERY-PLAN-TH.md): backup1796180400000, guluJa as decision/reconciliation owner and [READ ONLY post004 verification recipe](POST004-VERIFY.READONLY.sql). Actual004 already passed; do not rerun it now. This supporting reply is not current-proof/check-only/activation approval. Next coordination is a45-minute slot with user/reviewer available; no new fence/hash recheck is requested.

## Before starting the clock

Use the existing supporting review and amended recovery plan; do not request the same fence/hash inspection again. Each responsible operator confirms control of their own writer/admin channels for the actual window, and the user accepts its recovery/downtime scope. The actual normalized proof still needs independent exact-body/hash review inside that window, including the supported migration owner path; no all-true checks or approval is manufactured. No tested restore/PITR or zero-loss promise is inferred.

The user and reviewer must both be available before requesting exact start/end approval. Proposed duration: **45 minutes, Asia/Bangkok**. Start/end remain unset; this document is not an authorization.

## Single-window sequence

1. Minutes0–5: after explicit user approval, ingress-only maintenance to INTERNAL_ONLY on the same service UID. Settle its exact operation and observe stable metadata. Keep traffic/image/template/flag unchanged.
2. Minutes5–15: collect only required current fields in current-proof-field-map.NOT-PROOF.json. Extend inventory/continuity from existing cutoffs, do not restart the old audit. Use SELECT/READ ONLY checks on replacement identities and retain the reviewed registration IDs.
3. Minutes15–25: PhraewaS reviews actual normalized history/current/config bodies and actual canonical hashes. Bind reviewer identity/server time and exact hashes through a trusted channel outside the submitted bundle. User then separately authorizes the **decision-only** check with those hashes.
4. Minutes25–35: fresh readback plus accepted coordinator check-only; proof<=900s/readback<=300s/live<=60s within the approved window. CP_CHECK_ONLY=true; CP_EXECUTE_APPROVED_ACTIVATION=false. Check-only holds no six-table barrier and performs no PATCH.
5. Minutes35–45: restore observed INGRESS_TRAFFIC_ALL only under the paired user authorization, unchanged false flag/config and settled operations. Verify public readiness and record PASS/BLOCKED with exact reasons. An expired proof needs only fresh current observations/review, never relabeling history or repeating the fence/journey.

If reviewer is unavailable, evidence ages expire, SQL roles/sessions/config drift or approval is missing, do not run check-only. If an ingress operation is unsettled, follow its receipt rather than blind retries. No automatic activation or database restore is permitted.

## Requested reviewer reply before a window is booked

Reviewer: PhraewaS. Supporting fence/hash consistency has already been acknowledged in the3December comment; do not repeat that inspection. The remaining coordination is a45-minute UTC+7 availability slot and controls of channels you actually manage for that window. Any additional specific gap must name its field/source. Actual currentProof approval still happens after fresh collection inside the approved window; no maintenance/check-only/activation authorization is implied.

## Actual current-proof review reply — only inside the approved window

Record reviewer identity, actual currentProofHash, fence/workflow hashes, full configReviewHash, accepted source and exact window endpoints. The record must be posted after the actual bodies are collected/reviewed; use the genuine review time. Do not copy supporting snapshot dates into a current review or pre-approve placeholder hashes. Missing or mismatched fields prevent check-only.

## Approval boundary

First approval: exact window for ingress maintenance, required read-only current observations and paired ingress restoration. This does not authorize check-only yet. Second approval inside that window: decision-only check against actual independently reviewed hashes. Activation later requires its own exact-target/hash/window execution approval. No password/membership change, session termination, deploy/migration/seed, IAM/WIF/variables/SHA change or DB write is included.
