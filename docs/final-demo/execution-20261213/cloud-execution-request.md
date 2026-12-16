# Cloud execution request - prepared and validated; NOT AUTHORIZED

Direct user instruction permits preparing request/diff/dry-run only. **Do not apply this file, deploy/restart Cloud or route traffic from this preparation approval.**

- Target: cpe334-omega-3 / asia-southeast1 / gather, UID cfc807f4-7b0e-4bc4-9f35-c1d5a3d3f39d. Base resourceVersion AAZhvbcdQfY / generation35 / serving gather-00017-6hd /100%.
- [Exact request](cloud-request.json), downloaded LF SHA256 `ff7ad0cd5996fbdf46fa261682e603e6a24dfc6cd595ff594a5d9394304f7ba2`; proposed revision `gather-fd02-20261213-132114`, absent from actual revisions in final readback. Only spec.template.metadata.name differs; [full diff](cloud-request-diff.json).
- Preserve image `asia-southeast1-docker.pkg.dev/cpe334-omega-3/gather/gather@sha256:37dd0a6285618c9ce0467ce6a0f5e85eae24ac29a587b71df9776e52824dee62`, all env/secretreferences, runtime identity, probes/limits/network/IAM, lifecycle=true, same DB and ledger. Existing100%-latest traffic policy is preserved in the request; actual future apply would direct it to a new Ready revision.
- Validation performed: `PUT https://asia-southeast1-run.googleapis.com/apis/serving.knative.dev/v1/namespaces/297614851283/services/gather?dryRun=all` with the exact JSON body, existing authorized Cloud Shell credentials held in memory only. HTTP200; no persisted resource change. [Validation/control-plane evidence](cloud-config-and-dryrun.json).
- Future apply would be the same method/resource/body with dryRun removed, **only after separate explicit execution authorization**. No executable apply helper or scheduled operation is included. Do not enable/dispatch Deploy demo or invoke deploy/release/migrate/fence/activation scripts.

## Required before any later apply

1. User confirms the execution window; operator/tester attribution remains Codex assistant-assisted for PhraewaS, reviewer guluJa. No human attendance/time/signature is invented.
2. Read service/config/IAM/Secret inventory and DB/ledger/records fresh. Require exact UID/resourceVersion/digest/config/DB/records match; preserve current Secret references/versions. If request body needs changing, prepare/revalidate/review the changed request rather than silently substituting it.
3. Require existing ACTIVE attendance record44a284b6 with original O1 actor/time and CANCELLED fixture ede84ec1. Coordinate no concurrent business writes to the selected records; do not change IAM/fence/config to enforce it. Run targeted auth/own/role/ownership checks under the existing protocol; setup/readbacks here are not that later operational PRE.
4. If separately authorized, one supported same-image rollout only. Record actual operation/time/new revision/Ready/traffic and then SQL/own/owner/role readbacks. Preserve IDs/timestamps/states/actor/capacity/aggregates/DB/ledger/config; expected revision UID/name/start times differ.
5. Any drift, missing fixture/privilege, concurrent write, non-Ready state or failed comparison: **STOP, read-only diagnose, retain evidence and report to PhraewaS**. No automatic retry, extra deployment, rollback/traffic restoration, DB restore/reset/reseed or credential/IAM/config mutation. Mutating recovery requires explicit additional authorization based on the actual failure. This stop/owner-escalation policy is the current recovery boundary.

Execution approval/window/actual operation/POST comparison and independent outcome acceptance are still pending. Request validation is not persistence PASS or whole Final acceptance.

Sources: [original targeted protocol](https://github.com/PhraewaS/event-system/issues/118#issuecomment-7651489182), [Cloud Run replaceService/resourceVersion/dryRun](https://docs.cloud.google.com/run/docs/reference/rest/v1/namespaces.services/replaceService), [revision/traffic semantics](https://docs.cloud.google.com/run/docs/managing/revisions).
