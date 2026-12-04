# PR3 reproduction verification and review gates

4 December2026 · [Issue #114](https://github.com/PhraewaS/event-system/issues/114) existed before implementation. `codex/final-reproduction-guide` starts from accepted sprint3-staging `3bc030a9cd0eba43edd031248ceec79746f90828`. Author PhraewaS, independent teammate guluJa requested after current-head CI. Author checks are not independent approval or UAT.

| Criterion | Recorded author-side evidence | Limit / gate |
| --- | --- | --- |
| REP-01 | [Guide](final-reproduction-guide.md) specifies Node24/npm/PG17/Git, fresh root lockfile installation, ignored generated credentials, separate repro dev/test DBs, full Git history and lifecycle scope | Synthetic local accounts only; no dependency/config copy from old checkout |
| REP-02 | Fresh npm ci213 packages, real migration001–004/seed/build/start; health/ready/built UI+asset smoke; publish201/register201/personal read/owner roster and401/403/404 denials | Runtime input source3bc030a; new documentation/probe lives on PR head; one selected host journey is not independent final UAT |
| REP-03 | Actual local migrate/seed rerun, whole ordered domain+ledger/password-hash digest unchanged; distinct old/new app PID, same database/SESSION_SECRET, existing sessions and saved records still readable | Local process restart only; no final Cloud Run persistence/availability claim |
| REP-04 | Same unedited product suites run sequentially with environment preload/password-auth test DB; browser matching Chromium installed; actual summaries and attempts in [results](evidence/final-reproduction/reproduction-results.json) | Initial failures/interruption and Windows cleanup timeout retained separately; no passing assertion count substitutes for a successful process exit |
| REP-05 | Real Compose config/build/up/readiness/UI smoke; explicit seed command, default lifecyclefalse, safe shutdown and accepted deployment/runbook references documented | Docker status/inspect/seed CLI stalled; container authenticated/reseed/restart checks NOT VERIFIED. No cloud/deploy/fence/activation/manual UAT execution |
| REP-06 | Compact source/environment/step/outcome/hash evidence, read-only verifier, current navigation; PR must contain full criteria/results/limits and new-head hosted CI | guluJa review/approval, teammate actual staging merge/post-merge scoped acceptance before Issue close/Done; #9 remains open |

## Actual execution distinctions and troubleshooting

- New checkout had no node_modules/.env/dist; npm ci installed from the unchanged root lockfile. npm pending install-script notices did not prevent build or real password login; no blanket install-script approval used.
- The first test attempt used `npm test` and a trust-authenticated test admin URL without password. One file read TEST_DATABASE_URL at module evaluation before dotenv and failed with Invalid URL; a credential-adapter test rejected empty admin password. Correct preconditions are explicit early env loading and an isolated password-authenticated local test cluster. No runtime/test/validation/assertion was edited.
- A first browser attempt was started before the second API process finished, then interrupted; it is INCOMPLETE. API and browser suites use the same disposable test fixtures and must be sequential. That API attempt had370 passing assertions but an afterAll upgrade cleanup hook timed out, so its process result is FAIL. The clean sequential API rerun passed26/26 files and370/370 assertions with unchanged30s hook timeout. Only completed sequential runs may supply final local suite totals.
- The first local probe mistakenly read registration detail eventId rather than event.id; corrected the new probe to the actual existing API response before acceptance. No application API changed. During local SCRAM setup, the existing host app's old passwordless pool could not reconnect and health returned503; restart loaded the new private local credentials, and the saved data/signed sessions survived. This setup recovery is local, not a cloud incident or production credential rotation.
- Main local cluster was initially provisioned with loopback trust, then its own role/HBA changed to password SCRAM before the successful final suites. The guide uses direct SCRAM from initialization; that initdb/start/createDB/authenticated connection/stop sequence was additionally executed in a second new isolated cluster on55474. Do not recommend trust auth as the final test configuration.
- Docker Linux engine was initially absent; installed Docker Desktop was started in the background. The new gather-pr3-repro build/up completed and localhost3000 health/readiness/UI/asset smoke succeeded. Subsequent status/inspect and explicit seed calls stalled (bounded15/45s timeouts); synthetic login returned401, so seed/authenticated container journey/reseed/restart remain NOT VERIFIED. No other Docker project was stopped or repurposed. These limits do not erase verified host reproduction; they also must not be relabeled container PASS from a CI build.
- The host app and both own PostgreSQL clusters were stopped after the final unchanged-dev-data check. Own Compose down timed out after20s; container project shutdown is NOT CONFIRMED and remains the named local cleanup follow-up in the guide. No data volume was removed or Docker Desktop/other projects stopped. Local probe guard checks rejected missing acknowledgement, foreign HTTP target and foreign DB target before connecting; the helper also refuses HTTP redirects.

## Read-only reviewer audit

From repository root, Python3.9+ and Git:

```sh
python docs/sprints/evidence/final-reproduction/check_reproduction.py
```

Checks compact step results/limits, exact original runtime/lockfile/test/config hashes against Git3bc030a and current checkout, local guide/reference existence,23-requirement source alignment and documentation-only diff. It does not run the application or product suites, restart anything or access external/cloud systems. Source hashes/results are derivative evidence, not signed attestations. Private .env, database files and session receipts are excluded from Git; do not upload them.

For fresh manual repetition use the guide's exact setup/test commands on an unused local cluster/project, record the full approved docs head, runtime input source and tool versions, capture actual outcomes (including failure/skip), and retain original private-local logs safely. Original staging CI47332674045/3bc030a is historical input evidence; this PR's CI must identify its own submitted head/test-merge. Hosted Docker build/tests do not complete local stalled container commands or final GCP/UAT evidence.

## Final work allocation

The [PR2 gap register](final-coverage-results.md#remaining-measurements-and-acceptance-gaps) remains a versioned snapshot. PR3 supplies actual local clean-install/repeat/restart results supporting G05/G03; it does not select the final assessed release. Final-version reproduction must rebind source and rerun affected checks after release selection. G01 final version, G02 independent UAT/retests, G04 final manual QA, G06 live binding/coordinator/persistence and G07 process/DoD/PDF/video remain separate planned work. Container CLI limitation has a concrete follow-up: rerun the bounded container seed/authenticated journey/repeat/restart route on a responsive engine before claiming that route fully reproduced. No product defect/fix PR is invented solely from the observed local tooling failure.
