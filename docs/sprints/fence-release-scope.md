# Historical DB fence scope across releases

1 December 2026 · Issue #8 · bounded release preparation correction

The completed credential fence is a database/identity event. The existing V2 validator also requires its historical image SHA/digest/revision to equal every later candidate, which blocks release103 from reusing the completed fence even when database resources and credentials are unchanged. Re-running or relabelling the old fence is not an acceptable repair.

Contract clarification, versioned with the regression before implementation: the immutable historical fence must match **all target fields except image_sha, image_digest and pre_activation_revision**. Project, instance, database, role names/OIDs, service/job, service accounts and numeric secret versions remain exact. The old event body/hash/time/image stay unchanged and independently pinned. This is narrower than authorizing a new candidate: current workflow evidence must still match the new candidate exactly, with fresh reviewed current/config/live SQL and image observations and existing execution approval/maintenance/barrier checks. V1 validation, freshness thresholds and execution permissions do not change.

STS: `deploy/tests/test_fence_release_scope.py` checks unchanged-fence/new-reviewed-candidate non-mutating decision; each non-image scope mismatch; old-workflow rejection; historical tamper and current digest drift. The positive case must fail on the old implementation, then pass after correction. Existing V2 and V1 policy suites remain enabled. All fixtures are synthetic and offline; no operational proof or approval is generated.

No schema or application behavior changes. Main release, deployment, SQL migration and lifecycle remain separate authorized steps; no new maintenance or fence is executed by this correction. Independent teammate review/CI is required before staging integration. The fix branch includes accepted main ancestry at creation, avoiding a separate history-only PR for this release.

Recorded sequence: contract/test design at `0b8fa1f` before the validator change. RED: both supported-new-candidate cases were rejected with `Historical fence target mismatch` (2 errors/3 passing); GREEN: 5/5 new regressions. Existing V2 policy 24/24 and V1 policy12/12 passed. These are offline synthetic checks, not live acceptance. [Outputs](evidence/fence-release-scope/) retain the actual commands/results; final PR CI covers the complete application and deployment tests.
