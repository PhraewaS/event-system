# F-05A targeted live cancellation/reactivation acceptance

4 December 2026, UTC+7. Source main 89d0d065dddfe015c74c001c76da47981ceb4bf1; deployed revision gather-00017-6hd; lifecycle=true. Operator guluJa, with AI-assisted browser execution and evidence collection. Synthetic Participant account participant@example.test. This is targeted developer verification, not a newly claimed independent UAT.

Starting condition: future synthetic event 844754ff-a174-4917-b70a-cb480013edee, capacity 4, one ACTIVE registration 12007d79-e2b6-43aa-9ab4-7bd1fb738434, deadline 17 December 18:00 UTC+7.

| AC | Action / expected | Actual |
| --- | --- | --- |
| S2-A-02, S2-A-10 | Cancel own ACTIVE registration before deadline; reload. | HTTP 200 at 00:07:11; CANCELLED after reload and independent own-record GET; place returned (3 to 4 available), daily quota 0/2. |
| S2-A-05, S2-A-10 | Reserve the same event again; reload. | HTTP 200 at 00:08:02; ACTIVE with same registration ID and createdAt; registeredAt updated and cancelledAt NULL. |
| S2-A-07, S2-A-11 | Read the persisted final record/counts using a new read-only SQL connection. | Capacity 4, ACTIVE 1, remaining 3, participant active daily count 1; exactly one participant/event row; future attendance remains unset. |

Revision-bound request logs include exact methods, paths, HTTP status, insert IDs and query scope. The SQL collector starts a READ ONLY transaction and does not mutate data. Saved UI/API dumps and screenshots corroborate the two real business operations. The fixture description was created during the earlier gate=false candidate phase and is retained unchanged; actual current flag is true as confirmed from service metadata.

No fence or historical UAT was repeated. No additional activation PATCH, deploy, migration, password/role/session/IAM/WIF/variable change was performed. The separately approved historical manual recovery is unchanged and is not relabelled as automatic coordinator success.

The activation postcheck correction and regression tests are prepared in a separate feature/fix PR to sprint2-staging. Teammate review and passing CI are required before integration; this acceptance packet does not authorize self-approval, merge or a new deployment.
