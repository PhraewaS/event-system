# Cloud persistence round - stopped during PRE, before rollout

Parent #118; demo #127; PR128 stays **Draft**, both issues **OPEN**. User explicitly authorized starting now on13December2026: one same-image rollout/100% traffic whenReady/PREPOST, with STOP/no retry/rollback on error and no merge. **That execution authorization was received; this round is blocked by a preflight error, not by missing initial rollout consent.** No actual rollout was attempted.

## Actual outcome

- **BLOCKED_PRE_SERVICE_IAM_HTTP404.** Existing Cloud Shell session was available. The approved request LF SHA256 `ff7ad0cd5996fbdf46fa261682e603e6a24dfc6cd595ff594a5d9394304f7ba2` was checked locally in Cloud Shell before the reads.
- The first Cloud Run service GET completed. The subsequent service-IAM GET used the wrong API route and returned **HTTP404 Not Found** at Python stdin line18. The full PRE script stopped there, before project IAM/Secret metadata/revision inventory, operational SQL/auth PRE, any update, and POST.
- The service result was only in process memory and was not saved before the exception. Therefore no fresh complete configuration/baseline equality, current revision/traffic equality or operational record preservation is established by this partial read. No failure-body or fresh raw Cloud response was retained. No earlier captured baseline is substituted for missing fresh PRE.
- Actual rollout attempts **0**, Cloud Run update requests **0**. No retry, rollback, additional Cloud API request after failure, business/SQL/fixture write, Secret payload read, API enable, IAM/credential/config/traffic change, deploy workflow, Docker operation, merge or issue closure. The downloaded evidence file is a sanitized operator stop record, not a provider-signed response or independent acceptance.
- [Exact exported stop record](stop-receipt.json), SHA256 `2effede8d76b967dde970ebff87cd78ba543ed7f064add0c099710a6f4724f00`,2032bytes. `recordedAt`13December **21:48:56.815087+07** is when the record was written after the error; it is not an invented precise request time. The initial assistant transcription403 was wrong; the original traceback was verified in full AX/screenshot as404 and the receipt corrected at **21:49:22.914627+07**, without repeating a Cloud request. The correction history is retained transparently.

## Prepared correction - not called against Cloud

Failed route:

```text
GET https://asia-southeast1-run.googleapis.com/apis/serving.knative.dev/v1/namespaces/297614851283/services/gather:getIamPolicy
```

The [Cloud Run IAM API reference](https://docs.cloud.google.com/run/docs/reference/rest/v1/projects.locations.services/getIamPolicy) documents `GET https://run.googleapis.com/v1/{resource}:getIamPolicy` with `resource=projects/{project}/locations/{location}/services/{service}` and an empty body. The next prepared read route is:

```text
GET https://run.googleapis.com/v1/projects/cpe334-omega-3/locations/asia-southeast1/services/gather:getIamPolicy
```

This is a correction to the read plan only, **not a tested Cloud fix or successful IAM read**. HTTP404 from the earlier route does not establish missing permissions, service disappearance, policy drift or persistence failure. Do not request Admin/IAM grants or enable APIs based only on it. The reviewed Cloud update request/body/diff are unchanged.

Before a later resumed PRE, persist each successful allowlisted observation immediately; on HTTP failure preserve sanitized status/error body, failing method/resource and time before STOP. Keep raw unmasked IAM policies/private error content separate from the public receipt. Do not print tokens, session material, credentials or payloads. This avoids losing earlier read evidence as happened in this attempt. No retry/automatic resume/apply helper is installed or scheduled by this document.

## Next decision and unchanged gates

The user required stopping on error/no retry. This attempt is **stopped**; continuation needs an explicit decision to start a fresh PRE using the corrected read plan, under the existing one-rollout scope. The earlier consent is recorded rather than relabeled NOT_GRANTED, but it is not used to silently restart this failed round. No rollout allowance has been consumed.

If resumed later: redo the complete fresh service/config/IAM/Secret-inventory/DB/ledger/selected-record/auth PRE; require the accepted request/target/resourceVersion/config/fixtures to match. For any request change/drift prepare/revalidate/review first. Only then one actual supported same-image rollout, record new revision/Ready/100%traffic, and compare POST. Expected allowed differences remain the approved revision name/UID/creation/start/provider status metadata; business/runtime config, IAM, DB/ledger/selected records/first attendance actor-time/capacity/aggregates must match their comparison scope. Session/time-derived changes must be recorded honestly. Any new failure means STOP/no retry/rollback/restore/reseed.

[Accepted83f35ec review6320363470](https://github.com/PhraewaS/event-system/pull/128#pullrequestreview-6320363470) remains valid for Config/fixture/DB/defaultCompose and request/diff/dry-run preparation. No unchanged UAT/local fixture/Compose/B3/PDF review or execution is requested. This failed fresh preflight is new evidence only; it does not invalidate earlier scoped results or establish Cloud persistence PASS. [Original prepared execution request](../execution-20261213/cloud-execution-request.md) keeps its capture-time NOT_AUTHORIZED status; this record and workflow supply the later authorization/stop decision without rewriting history.

Still pending: successful complete operational PRE, actual rollout, POST comparison/independent outcome acceptance, actual joint video, consolidated FinalPDF/both human whole-report sign-offs, and reviewed authorized integration/delivery. No video appointment or human attendance/signature is invented. Approved PDF, accepted preview, local prepared source-only report patch, operation template and prior immutable evidence stay untouched.
