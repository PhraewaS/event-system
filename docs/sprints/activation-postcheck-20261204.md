# Activation postcheck correction and live acceptance

4 December 2026 (UTC+7). Developer: `guluJa`. Issue: [#8](https://github.com/PhraewaS/event-system/issues/8). Independent code review and staging integration remain pending.

## Defect and bounded correction

During the approved activation, the Cloud Run operation succeeded and revision `gather-00017-6hd` became Ready. The coordinator could not confirm success because it compared Revision containers with Service.template containers. The Service omitted `name`; the immutable Revision contained the generated name `gather-1`. An independently reviewed, separately approved manual recovery restored public access. That historical result remains `MANUAL_RECOVERY_VERIFIED_ENABLED`, not an automatic coordinator success.

The fix reads the immutable serving Revision identified by the reviewed observation before sending the existing conditional PATCH. It retains two separate baselines:

- Service.template compared with Service.template, allowing only the requested flag change and generated revision identifier.
- Revision containers, volumes and service account compared with the same fields of the baseline Revision, allowing only the requested flag change. Every container field, including its name, remains part of the exact comparison.

The disabled-state recovery monitor uses the same Revision baseline. It continues to require the exact operation to settle, verified compatible lifecycle=false, and the held database barrier. It does not accept an enabled state or perform an automatic recovery write.

The existing business contract, full-configuration hash, review/authorization/freshness checks, one-attempt policy, PATCH token binding and mutation scope are unchanged. This correction is operator tooling only; no application image, API, database schema or production configuration change is required by this PR.

## Regression specification and execution

Contract links: F-05A S2-A-DEPLOY-01; CP-AC-08; existing LG-07/LG-08 and RG-20/RG-22 verification boundaries.

| Test | Input / expected result | Actual file |
| --- | --- | --- |
| POSTCHECK-01 | Service has no container name; baseline/new Revisions have the same generated name. Activation verifies after one PATCH; the PATCH retains the original Service representation. | `deploy/tests/test_live_release_postcheck.py` |
| POSTCHECK-02 | Explicit container name remains identical. Activation verifies. | same file |
| POSTCHECK-03 | Changed/missing name, image, numeric secret version, identity, volumes, resources, port, probe, mount or extra container. Verification fails. | same file |
| POSTCHECK-04 | Service template drifts while Revision matches. Verification fails. | same file |
| POSTCHECK-05 | Missing/mismatched reviewed Revision, wrong resource, unready or enabled baseline. Reject before PATCH. | same file |
| POSTCHECK-06 | Settled operation and disabled Service/Revision matching their own baselines. Recovery monitor returns after rechecking locks; GETs only. | same file |
| POSTCHECK-07 | Disabled Revision container name changes. Recovery monitor keeps waiting; no write or barrier release. | same file |

Test-first commit: `85d7b63`. The unchanged coordinator failed the generated-name activation assertion and could not finish disabled recovery with the generated-name baseline. The RED log records all failures/subcases; none is treated as a live operation. GREEN and full Python regression logs are retained in `evidence/sprint-2/activation-postcheck/`.

| Executed command | Result |
| --- | --- |
| `python -m unittest discover -s deploy/tests -p test_live_release_postcheck.py -v` on RED commit | 7 tests; 7 assertion failures across tests/subcases and 1 monitored-recovery error, as retained in RED.txt |
| Same targeted command after correction | 7 passed, 0 failed, 0 skipped |
| `python -m unittest discover -s deploy/tests -p 'test_live_release*.py' -v` | 86 passed, 0 failed, 5 skipped (dedicated local PostgreSQL required) |
| `python -m unittest discover -s deploy/tests -p 'test_*.py' -v` | 125 passed, 0 failed, 5 skipped for the same local-DB reason; PyYAML 6.0.3 and Git Bash used in the operator test environment |

The broader local run initially encountered host dependency/shell selection failures. Installing the CI-pinned PyYAML in an isolated test folder and selecting Git Bash corrected the local environment; no repository test assertion was weakened. Hosted Linux CI, which supplies PostgreSQL, remains the required exact-head integration check.

The older transport/recovery test fixtures now provide the reviewed serving Revision and its separate baseline. Their original token, conditional-update, pending/missing-operation and barrier assertions remain intact.

## Targeted live acceptance already executed

Tested deployment: main `89d0d065dddfe015c74c001c76da47981ceb4bf1`, revision `gather-00017-6hd`, lifecycle=true. These are application acceptance results, not execution of this unmerged tooling fix.

Participant `participant@example.test` used synthetic event `844754ff-a174-4917-b70a-cb480013edee` and registration `12007d79-e2b6-43aa-9ab4-7bd1fb738434`.

| AC | Expected / actual result | Evidence |
| --- | --- | --- |
| S2-A-02 / S2-A-10 | Cancel before deadline: HTTP 200, CANCELLED after reload; available places 3→4 and active daily quota 1→0. Passed at 00:07:11. | UI dumps/screenshots, own-record API and revision-bound request log |
| S2-A-05 / S2-A-10 | Reactivate: HTTP 200; same ID/createdAt, ACTIVE after reload, cancelledAt=NULL, registeredAt updated. Passed at 00:08:02. | UI, own-record API and independent read-only SQL connection |
| S2-A-07 / S2-A-11 | Final capacity 4, active 1, available 3, active daily quota 1, exactly one participant/event row. Passed. | Independent read-only SQL snapshot and event UI |

Live evidence is retained on the existing evidence branch and [recorded in Issue #8](https://github.com/PhraewaS/event-system/issues/8#issuecomment-7390377845). Historical fence, full UAT and previously recorded access checks were not repeated. This round does not claim a new full UAT or a new production run of the corrected coordinator.

Next: teammate review and passing exact-head CI, then staging integration by a different person. Preserve the manual-recovery record and targeted live results when updating the Deliverable 2 completion/traceability tables. No repeat activation or deployment is needed merely to merge this operator-tool correction.
