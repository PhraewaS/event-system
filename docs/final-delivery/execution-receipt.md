# EXECUTION-RECEIPT - actual source-bound staging output

Actual push run48804189195 / d5d153b / artifact16531927353. Selected authentic stdout; the complete test identity catalog is embedded in APP appendices.

```text
test-and-docker	Check deployment scripts without accessing GCP	2026-12-11T14:37:03.1505758Z Ran 6 tests in 0.015s
test-and-docker	Check deployment scripts without accessing GCP	2026-12-11T14:37:04.3979296Z Ran 7 tests in 0.383s
test-and-docker	Check deployment scripts without accessing GCP	2026-12-11T14:37:04.9414427Z Ran 14 tests in 0.038s
test-and-docker	Check deployment scripts without accessing GCP	2026-12-11T14:37:08.0814331Z Ran 91 tests in 2.848s
test-and-docker	Check deployment scripts without accessing GCP	2026-12-11T14:37:08.3785793Z Ran 12 tests in 0.019s
test-and-docker	Run unit, API, PostgreSQL and client tests	2026-12-11T14:37:34.8482006Z  ✓ tests/daily-quota.test.ts > L7-Q-API-01 / Q01,Q02 primary domain RED: third same-day registration is rejected without writes 224ms
test-and-docker	Run unit, API, PostgreSQL and client tests	2026-12-11T14:37:38.4022230Z  ✓ tests/attendance.test.ts > F06-API04/07: backend enforces authentication, role, ownership and registration scope 233ms
test-and-docker	Run unit, API, PostgreSQL and client tests	2026-12-11T14:37:46.6210666Z  Test Files  26 passed (26)
test-and-docker	Run unit, API, PostgreSQL and client tests	2026-12-11T14:37:46.6218405Z       Tests  370 passed (370)
test-and-docker	Run desktop and mobile browser tests	2026-12-11T14:40:54.5247421Z   46 passed (1.1m)
test-and-docker	Record source and submitted commit	2026-12-11T14:41:11.4036069Z Source evidence recorded; commit d5d153b18f68353b301d760b1b8caa5fba6bbe65.
```

```json
{
  "result": "PASS",
  "runId": 48804189195,
  "attempt": 1,
  "head": "d5d153b18f68353b301d760b1b8caa5fba6bbe65",
  "base": "6132b2e2c972bee3da8662a572ba8fecfb2f4f95",
  "actualStagingCommit": "d5d153b18f68353b301d760b1b8caa5fba6bbe65",
  "approvedHead": "cf460a8e7f72a18582a7082810bcce6285c76cb4",
  "mergeParents": [
    "6132b2e2c972bee3da8662a572ba8fecfb2f4f95",
    "cf460a8e7f72a18582a7082810bcce6285c76cb4"
  ],
  "artifactId": 16531927353,
  "runtimeInputHashes": 113,
  "changedDocumentationAndImageHashes": 14,
  "python": 130,
  "application": 370,
  "applicationFiles": 26,
  "browser": 46,
  "skipped": 0,
  "unexpected": 0,
  "flaky": 0,
  "caseFingerprints": "application/browser match accepted source catalog",
  "acceptanceSnapshotsMatchLive": true,
  "originalHistoricalCommentsMatchLive": 10,
  "pr": 124,
  "mergedBy": "guluJa",
  "mergedAt": "2026-12-11T14:36:32Z",
  "event": "push",
  "approvedHeadBranch": "codex/final-release-evidence",
  "runHeadBranch": "sprint3-staging",
  "targetBranch": "sprint3-staging",
  "scope": "PR6 actual post-merge staging CI/source audit; current cloud/registry not rechecked, no product/UAT/cloud replay"
}
```
