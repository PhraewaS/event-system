# PR #97 — contract review disposition

Reviewer: `PhraewaS` · [CHANGES_REQUESTED on c836568](https://github.com/PhraewaS/event-system/pull/97#pullrequestreview-6111905394) · 30 November 2026, 19:10:26 UTC+7. Revision author: `guluJa`.

| Review request | Disposition and reason | Revised specification |
| --- | --- | --- |
| Stop before PATCH when execution approval belongs to another target, hash or window | **ACCEPT.** Execution flags or an earlier check-only decision do not authorize a different action. Require a separately trusted authorization record bound to target, proof/history/config hashes, execution SHA, operator and exact window; compare at entry, under barrier and immediately before PATCH. | [Contract §3.4.1](../features/F-05A-release-gate-v2.md#341-trusted-execution-approval-must-bind-the-intended-action), [runbook steps 7–8](../../deploy/release-gate-v2.md), [RG-21](../tests/release-gate-v2-sts.md) |
| Specify how external maintenance remains effective; stop if it is lost after check-only even with DB locks held | **ACCEPT.** Public-entry isolation and database locks protect different paths. Bind the initial supported internal-ingress policy/service UID/route inventory to reviewed proof, then GET authoritative current service metadata at each execution boundary. Loss or unknown state before send means zero PATCH; loss after possible send uses existing exact-operation recovery. The reader cannot mutate ingress. | [Contract §3.4.2](../features/F-05A-release-gate-v2.md#342-external-maintenance-is-a-live-precondition-independent-of-db-locks), [runbook steps 4/6/8](../../deploy/release-gate-v2.md), [RG-22 and retained RG-20](../tests/release-gate-v2-sts.md) |

No request rejected. Both clarify RG-AC-05 without changing business rules or weakening PR #96 recovery. The contract, runbook, STS and generated design index now describe 22 design IDs, all **planned, not executed**. Independent review/acceptance remains pending; this revision is not execution approval.

Validation is limited to document/design consistency: unique RG-01–22, all five AC mappings, matching machine-readable rows, relative file links and whitespace checks. No runtime/cloud test result is claimed. Deliverable 2's contract-before-code sequence and actual-result traceability remain unchanged; implementation, RED/GREEN and live acceptance belong to later authorized stages.

This revision changes no implementation, hosted workflow, IAM, WIF SHA, GitHub variables, database, credentials, sessions or lifecycle state, and performs no deployment. Keep #8 open.
