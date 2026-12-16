# FD-02 runtime identity/configuration follow-up

Refs #118; PR128 remains Draft, #118/#127 OPEN. The [structured receipt](fd02-runtime-readback.json) records work after [SQL/access/metadata acceptance at9210925](https://github.com/PhraewaS/event-system/pull/128#pullrequestreview-6319221499). This is a **new partial runtime observation**, pending its own scoped acceptance; accepted SQL/PDF/readback/B3 material does not need repeat review or execution.

## What progressed without a password or operation

Cloud Run Console reported gather healthy, serving **gather-00017-6hd at100%**, image digest37dd0a…24dee62. The service YAML header supplied **service UID cfc807f4-7b0e-4bc4-9f35-c1d5a3d3f39d** (generation35); selected revision YAML supplied **revision UID e1aef3a5-2c82-4481-80e7-27ee8721a6bc** (generation1). These were missing from the earlier readback. YAML creation timestamps are actual displayed UTC values, not observation times. The receipt clock was captured after observation at13December2026 17:26:45+07; individual UI capture times were not recorded.

The serving revision's six environment rows now freshly confirm DATABASE_URL references **gather-runtime-database-url-v2:2**, SESSION_SECRET references gather-session-secret:latest, lifecycle writes=true, NODE_ENV=production, TZ=Asia/Bangkok and DB_POOL_MAX=3. Only references were read, never Secret/password values. Selected runtime limits/settings were also transcribed. Configured Cloud SQL connection remains cpe334-omega-3:asia-southeast1:gather-pg. No Edit/Redeploy/traffic/Secret action was taken.

The revision,traffic,digest,configuredSQL,DBSecretreference and lifecycle flag match the selected fields in the accepted5664391 receipt. **This is not a full configuration or persistence comparison.** Earlier UIDs were null, so historical UID equality cannot be inferred. The configurationSubsetSha256 hashes only the explicit observedConfigurationSubset in this new receipt using sorted compact UTF-8 JSON; it is not semanticConfigHash, database identity or a hash of all YAML/Secret contents. Full semanticConfigHash remains null because complete probe/network/security/IAM/template and resolved latest-version semantics were not captured.

## FD03/04 and remaining #118 work

At query-group start13December10:25:01.4518294UTC (17:25:01.4518294Asia/Bangkok), project-filtered container and volume reads both failed because dockerDesktopLinuxEngine's named pipe was absent. This does not prove resources are stopped, deleted or missing. Resource/retained-volume state and full Compose remain unverified; no engine was opened or container/volume operation performed.

| Remaining gate | Current evidence / next prerequisite |
| --- | --- |
| Fresh runtime identity | Service/revision UIDs and selected serving metadata now observed; supplement pending scoped review |
| Complete semantic configuration | Selected fields recorded only; do not substitute subset digest for full semanticConfigHash |
| Same-DB/raw-record/actor baseline | Corrected SQL prepared and reviewed; still PREPARED_NOT_EXECUTED. Needs an existing verified DB session/private connection without opening password values in this scope |
| Targeted persistence | No operation/pre-post result; later separate authorization and fresh full baseline required |
| Full Compose/resources | Engine read blocked; no start/restart/stop/delete permitted by this instruction |
| Actual demo and Final | Joint footage/YouTube/access/times/version, final PDF and human report sign-off still need actual evidence |

The original operation template, reviewed SQL/checker, access receipt, authenticated readback and PDF packet stay unchanged. Do not copy these dated observations into an operation before/after template or label FD02/Final PASS. No new login/UAT/fence/Secret read, DB access, business write, restart, merge or deploy occurred.
