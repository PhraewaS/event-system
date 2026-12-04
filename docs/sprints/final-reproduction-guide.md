# Reproduction guide — current Gather source

4 December2026 · [Issue #114](https://github.com/PhraewaS/event-system/issues/114) / PR3 · proposed, independent review/integration pending. Accepted input: `sprint3-staging` merge `3bc030a9cd0eba43edd031248ceec79746f90828` after #113/#112. This is a local reproduction source, not a newly selected assessed final tag or newly deployed version. Read [baseline](final-product-baseline.md), [coverage/results](final-coverage-results.md), [actual reproduction evidence](evidence/final-reproduction/reproduction-results.json) and [verification/limits](final-reproduction-review.md) together.

## Choose the environment and preserve source identity

Use a fresh full-history checkout (the upgrade tests extract old commit e2b9842; a shallow/export-only checkout may lack it). Run commands from the repository root. Do not copy node_modules/dist/private .env from another checkout. A clean Git worktree at the exact commit also works; this execution used a new worktree without dependencies/config/generated output.

```powershell
git clone https://github.com/PhraewaS/event-system.git gather-reproduction
Set-Location gather-reproduction
git checkout --detach origin/codex/final-reproduction-guide
git rev-parse HEAD
git status --short
node --version
npm --version
```

Requirements: Node24.x (`>=24 <25` in package.json), npm with lockfile support, Git, PostgreSQL17 server/client binaries for the host path; Docker Desktop Linux engine + Compose for the container path; Python3.9+ for documentation audits. Browser suite uses Playwright from the root lockfile and its matching Chromium download. Node/npm/Postgres/Docker versions actually used are recorded in evidence, not asserted to be the only acceptable patch versions. Windows examples use PowerShell7. Linux/WSL may use the same npm/Node commands after privately configuring the equivalent PostgreSQL service and environment.

The PR branch adds this guide/probe to the tested product source. For an immutable repeat, replace the branch reference with the full approved PR head recorded in the PR description and record `git rev-parse HEAD`. The runtime/lockfile/tests/configuration must still match accepted product source3bc030a; the read-only evidence checker verifies those inputs. Checking out3bc030a alone reproduces the product but does not contain this new guide/probe. After teammate integration use the actual accepted staging merge commit and record its CI separately.

## Host installation in a dedicated local cluster

Select unused ports: app3173, PostgreSQL55473, browser-managed app3100. Stop if a chosen port is already owned by another process; choose another isolated port/config instead. Tests require a disposable database ending `_test` on127.0.0.1/localhost and may create/drop isolated databases, roles or schemas. Give their local test admin the necessary local superuser capabilities in this private cluster only; never point TEST_DATABASE_URL at a shared database. The tests contain local synthetic role/fence fixtures and fake cloud adapters, not permission to run production fencing.

The following setup assumes PostgreSQL17 binaries are on PATH (on this machine: `C:/Program Files/PostgreSQL/17/bin`). It creates only `.local/pr3-reproduction/pgdata` and two new databases. If the folder/DB already exists, inspect it instead of overwriting or dropping it. Generated passwords remain in ignored `.local`/`.env`; never paste those files into issues or logs.

```powershell
New-Item -ItemType Directory -Path .local/pr3-reproduction
node -e "require('node:fs').writeFileSync('.local/pr3-reproduction/db-password.txt',require('node:crypto').randomBytes(24).toString('hex'),{flag:'wx'})"
initdb -D .local/pr3-reproduction/pgdata -U repro_local --auth=scram-sha-256 --pwfile=.local/pr3-reproduction/db-password.txt --encoding=UTF8 --locale=C
pg_ctl -D .local/pr3-reproduction/pgdata -l .local/pr3-reproduction/postgres.log -o '-h 127.0.0.1 -p 55473' -w start
$env:PGPASSWORD = (Get-Content .local/pr3-reproduction/db-password.txt -Raw).Trim()
createdb -h 127.0.0.1 -p 55473 -U repro_local pr3_reproduction_dev
createdb -h 127.0.0.1 -p 55473 -U repro_local pr3_reproduction_test
Remove-Item Env:PGPASSWORD
npm ci --no-audit --no-fund
```

`npm ci` uses package-lock.json and removes an existing node_modules in its target checkout; use this fresh checkout only. The recorded install downloaded213 packages. npm11 reported pending install-script notices for argon2/esbuild, but the subsequent build/real authentication succeeded. Do not blindly approve every script or substitute copied binaries to hide a failure; inspect an actual install/build error and record the necessary package-specific action if a different platform needs one.

Create a private ignored `.env` (do not overwrite an existing one):

```powershell
@'
const fs = require('node:fs'), crypto = require('node:crypto');
const password = fs.readFileSync('.local/pr3-reproduction/db-password.txt','utf8').trim();
const random = () => crypto.randomBytes(24).toString('hex');
fs.writeFileSync('.env', [
  `DATABASE_URL=postgresql://repro_local:${password}@127.0.0.1:55473/pr3_reproduction_dev`,
  `TEST_DATABASE_URL=postgresql://repro_local:${password}@127.0.0.1:55473/pr3_reproduction_test`,
  `SESSION_SECRET=${crypto.randomBytes(48).toString('hex')}`,
  `DEMO_PASSWORD=${random()}`,
  `POSTGRES_PASSWORD=${random()}`,
  'PORT=3173', 'NODE_ENV=development',
  'REGISTRATION_LIFECYCLE_WRITES_ENABLED=true', ''
].join('\n'), {flag:'wx'});
'@ | node
npm run db:migrate
npm run db:seed
npm run build
npm run start
```

The true lifecycle setting above is **only for this fresh isolated local DB**, after migration003/004. It demonstrates local cancellation/reactivation configuration; it is not an instruction to enable production lifecycle or bypass the accepted cutover runbook. Default example/Compose gate is false. Migrate applies all numbered/checksummed001–004 before app startup; seed is explicit and idempotent, never automatic during startup. Development over local HTTP deliberately uses non-Secure local cookies; hosted production requires HTTPS/Secure cookies and stable private session secret.

In another terminal, same repository root:

```powershell
curl.exe --fail http://127.0.0.1:3173/api/health
curl.exe --fail http://127.0.0.1:3173/api/ready
npm run smoke -- http://127.0.0.1:3173
```

Expected health200 `data.status=ok`, ready200 `status=ready,db=connected`; smoke checks readiness, built root UI and same-origin JavaScript asset. For manual UI login use the private generated DEMO_PASSWORD with organizer@example.test / organizer2@example.test / participant@example.test / participant2@example.test. No built-in account password is supplied. Publish a future valid event as organizer, register as Participant, reload personal saved registration and inspect owner roster; foreign Organizer/Participant must not read the private roster.

## Repeat migration/seed and prove actual restart persistence

The [local probe](evidence/final-reproduction/verify_local.mjs) requires explicit acknowledgement and a loopback `repro*_dev` DB; it refuses production, foreign DB hosts and foreign HTTP targets. `capture` creates **one synthetic event/registration via real HTTP**; `verify` uses read requests/SQL. It compares SHA256 of complete ordered users/events/registrations/migration ledger, including password hashes and timestamps, without publishing those rows. Private signed session cookies/CSRF are stored only in ignored `.local/reproduction-receipts`; never commit or share private receipts. Run only against the disposable local reproduction app.

```powershell
$env:REPRODUCTION_LOCAL_ACK = 'synthetic-isolated-db'
node docs/sprints/evidence/final-reproduction/verify_local.mjs capture
npm run db:migrate
npm run db:seed
node docs/sprints/evidence/final-reproduction/verify_local.mjs verify
```

Then stop the actual `npm run start` terminal with Ctrl+C and confirm that app3173 stops. Start `npm run start` again in the same checkout with the same DATABASE_URL/SESSION_SECRET, then rerun `verify`. A successful verification without an intervening actual process stop/start is not restart evidence. Recorded operator run identifies distinct old/new local app PIDs and the same full domain digest before/after; the existing Participant and Organizer sessions still read their saved registration/roster. This covers local host restart, not final Cloud Run restart or independent UAT.

## Run regression commands sequentially on the separate test DB

Stop if another suite is using the same `_test` DB; unit/API and browser suites truncate shared fixtures. Never run them concurrently. The app dev DB is separate and its saved records must remain unaffected.

Preload `.env` **before test-module evaluation**. Some operator tests read TEST_DATABASE_URL at import time without importing dotenv themselves; relying on another test to import dotenv can produce `Invalid URL: undefined`. Credential/fence fixtures require a nonempty password in the test admin URL and actual password authentication (SCRAM), not trust authentication. No production database permission is needed or used.

```powershell
node --env-file=.env node_modules/vitest/vitest.mjs run --reporter=verbose
# Wait for the complete process/cleanup to exit before starting the browser suite.
npx playwright install chromium
node --env-file=.env node_modules/@playwright/test/cli.js test
```

The first command runs the same Vitest suite as npm test, with early environment loading; it does not alter test selection/assertions/timeouts. Existing Playwright config uses a managed built server on3100, runs migration against TEST_DATABASE_URL, requires no existing server, lifecycle=true only in its isolated test server, and two viewports1440×1000/390×844. Do not run browser tests against3173 or compose3000; those are demonstration apps whose data should survive. Playwright emits artifacts/e2e-results.json and HTML/screenshots under ignored artifacts.

The browser command likewise invokes the same package/config as `npm run test:e2e` with explicit early environment loading. An initial browser launch was interrupted when it overlapped the API suite; that attempt is not a completed test result. The final recorded browser run begins only after the preceding API process/cleanup exited.

Use actual local results in the evidence record, including a nonzero exit even if all assertions passed and an afterAll cleanup hook failed. Windows upgrade cleanup/timeouts are a known execution limit, not a passing full suite. Hosted Linux CI is a separately version-bound result and does not erase local failure. Do not change product assertions or raise timeouts merely to make documentation claim success.

## Docker Compose path — separate project and volume

Requires a running Docker Linux engine; `docker version` must show both client and server. The recorded run initially had no engine and started installed Docker Desktop in the background, then verified engine29.9.3. No user container project was restarted/reconfigured. Compose uses a distinct project `gather-pr3-repro`; verify it is unused before starting. It publishes host3000; do not use it if another app owns that port. There is no host database port exposure in compose.yaml.

Use the generated `.env` above or another private `.env` with SESSION_SECRET and URL-safe POSTGRES_PASSWORD. Docker services use their own `db:5432/event_system_dev`, independent of the host DATABASE_URL. Compose's database volume retains its initial password: changing POSTGRES_PASSWORD later does not rotate the existing database login. Keep it stable for that project.

```powershell
docker compose -p gather-pr3-repro --env-file .env config --quiet
docker compose -p gather-pr3-repro --env-file .env up --build -d
docker compose -p gather-pr3-repro --env-file .env ps -a
curl.exe --fail http://127.0.0.1:3000/api/ready
npm run smoke -- http://127.0.0.1:3000
```

Expected db healthy, migrate exits0, app running; app serves built UI/API with a named persistent volume. Root Dockerfile builds Node24 multi-stage image and runs as node; no pushing/release/deploy occurs. Seed explicitly through a one-off process, sending only the local synthetic DEMO_PASSWORD through its environment (no password value in arguments/output):

**Observed local limit:** after build/up completed and3000 readiness/UI smoke succeeded, this Windows Docker CLI/Compose session stalled on status/inspect/one-off seed commands. The bounded45s seed attempt did not establish successful seed, and Participant login returned401. Therefore container authenticated journey, repeat-seed and restart persistence are **NOT VERIFIED** here. Do not treat host success or hosted Docker build as proof of those container steps. The commands below describe the intended route for a responsive Docker engine; execute/record them separately before claiming full container reproduction. Host installation/repeat/restart is the locally verified route for this PR.

```powershell
@'
const {execFileSync}=require('node:child_process');
execFileSync('docker',['compose','-p','gather-pr3-repro','--env-file','.env',
 'run','--rm','--no-deps','-T','-e','NODE_ENV=development','-e','DEMO_PASSWORD','migrate',
 'node','dist/server/seed.js'],{env:process.env,stdio:'inherit',timeout:120000});
'@ | node --env-file=.env
```

The runtime image defaults to `NODE_ENV=production`; `migrate` does not override it. The explicit `-e NODE_ENV=development` above applies only to this one-off seed in the isolated local project. Host `.env`/Docker CLI environment alone does not override the container environment. Keep `DEMO_PASSWORD` as a name-only environment pass-through, never a password argument. Do not change the Dockerfile, production seed guard or enable `ALLOW_DEMO_SEED` to follow this local route. The command correction is not evidence of a successful container seed: the recorded authenticated/reseed/restart route remains NOT VERIFIED.

The default Compose service **does not pass REGISTRATION_LIFECYCLE_WRITES_ENABLED**; adding it only to host `.env` does not enable it inside the container. Record this as default false and expect active cancel/reactivation writes503; ordinary registration remains available. A fresh isolated lifecycle-enabled container demonstration would need an explicit reviewed local override setting on `app`; no existing/hosted environment should be enabled from this guide. The lifecycle-enabled browser suite is separate from this default Compose route.

To verify container restart manually, preserve the generated event/registration IDs and existing signed session from a real journey, run `docker compose -p gather-pr3-repro --env-file .env restart app`, then re-read saved records/roles and compare data before/after. Record an actual successful check rather than inferring persistence from a named volume alone. Keep local/container restart evidence separate from final deployed persistence.

## Shutdown and resource boundaries

Stop the host app using its terminal Ctrl+C, then stop **only the cluster created above** using `pg_ctl -D .local/pr3-reproduction/pgdata -m fast -w stop`. Confirm it is your reproduction cluster path before acting. For Compose use `docker compose -p gather-pr3-repro --env-file .env down` **without `-v`** to preserve the project data for reproduction. Do not delete database directories/volumes as part of normal rerun; tests may remove only isolated objects they created. Do not stop Docker Desktop or other projects merely to clean this task.

Recorded host app3173 and both newly created PostgreSQL clusters55473/55474 were stopped after verification; data folders were retained. The own-project Compose `down` call also timed out, so Docker project shutdown is **NOT CONFIRMED**. Stop only `gather-pr3-repro` using Docker Desktop controls or repeat its `down` command once engine control responds; do not infer shutdown from a command attempt or remove its volume. This local cleanup limitation is distinct from deployment.

## Deployment procedure reference — not executed by PR3

Local success/image build is not deployment or final assessed release. The [deployment guide](../labs/lab-05/deployment.md), [state-aware lifecycle runbook](../../deploy/lifecycle-release.md), [Cloud Run readiness](../cloud-run-readiness.md), [workflow](../../.github/workflows/deploy.yml) and accepted amendments govern a separately authorized operation. Confirm actual assessed immutable source/tag/image digest/revision, reviewed release approval, correct state-aware compatibility, DB/config/credential barriers, backup/change window and post-deploy journey/persistence/access evidence before that later operation. No downgrade/reset/production seeding or old incompatible image rollback is permitted by local instructions.

Deploy demo remains disabled_manually; do not enable/dispatch it here. No GCP/fence/activation/credential/reset/IAM mutation or main merge is performed. Existing cloud app89d0d06/gather-00017-6hd and MANUAL_RECOVERY_VERIFIED_ENABLED remain historical scoped evidence; this local reproduction does not prove a successful corrected coordinator live execution. G01/G02/G06/G07 and final assessed-version G03/G05 obligations remain open in the [gap register](final-coverage-results.md#remaining-measurements-and-acceptance-gaps); #9 remains open.
