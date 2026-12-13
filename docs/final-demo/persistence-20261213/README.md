# Cloud persistence - actual one-rollout PRE/POST evidence

PR128 Draft; #118/#127 OPEN; no merge. **OPERATOR_PASS_REVIEW_PENDING**: one explicitly authorized same-image Cloud Run rollout completed, actual PRE/POST matched within the targeted scope. This is not guluJa acceptance or whole Final sign-off. [Machine comparison](comparison.json), [Cloud/config/API/logs](cloud-readback.json), [complete DB PRE/POST](database-comparison.json), [validation](validation.json).

## What actually happened,13December2026 / Asia Bangkok

|Step|Actual time/outcome|
|---|---|
|Config PRE|22:38:50.239088; serviceUID/resourceVersion/generation35/spec/image/metadata and service/project IAMversion3 match accepted83f35ec; candidate absent|
|Authenticated PRE|22:38:53.361630 complete;4existing synthetic aliases;23identity/own/owner/anonymous/role/foreignaccess checks PASS|
|DB PRE|22:39:32.678426; existing authenticated gather-pg Studio/gather; one REPEATABLE READ READ ONLY transaction/ROLLBACK;16rows/1ACTIVEattendance/1CANCELLED/no truncation;4source-matching ledgerchecksums|
|Actual operation|PUT exact approvedbody once22:42:56.204991–22:42:56.910694; HTTP200; provideroperation78528163-1174-4606-b62d-7c553818edaf|
|New Ready/traffic|Observed22:43:07.344276; gather-fd02-20261213-132114 /UIDe46d8e81-2686-4565-89b1-08a0ef387edd /100%; oldrevisiongather-00017-6hd|
|Startup proof|New revisioncreated22:42:56.962035; providerDEPLOYMENT_ROLLOUT startup22:43:01.012910 and applicationlistening22:43:02.893708; additionalAUTOSCALING startup22:43:03.455278 is instanceactivity, not a second update|
|Config/API POST|22:43:29.423175 /22:43:31.120399; normalizedconfighash and policies/Secretinventory unchanged;23checks PASS; same saved4sessions work;records/events/rosters/attendance/list equal; test sessions signed out|
|DB POST|22:44:14.456533; same identity/ledger,all16rows everyfield and summary equal;SQLexecution6.8ms versusPRE8.2ms|

Full pinned image remains `asia-southeast1-docker.pkg.dev/cpe334-omega-3/gather/gather@sha256:37dd0a6285618c9ce0467ce6a0f5e85eae24ac29a587b71df9776e52824dee62`. Product main/tag d3911aa and docs head are distinct. ServiceUID remains cfc807f4-7b0e-4bc4-9f35-c1d5a3d3f39d; generation35→36/resourceVersionAAZhvbcdQfY→AAZihcfqu90 are expected update metadata. No merge/main/tag/workflowdeploy or CloudSQLrestart/migrate/seed/reset/restore occurred.

## Exact request and comparison scope

The [accepted request](../execution-20261213/cloud-request.json), LF SHA256 `ff7ad0cd5996fbdf46fa261682e603e6a24dfc6cd595ff594a5d9394304f7ba2`, was sent unchanged once, after all PRE gates, with resourceVersion concurrency guard and a finalserviceGET. Existing100%-latestpolicy moved traffic to the new Readyrevision; URL/image/appbehavior/IAM/DB/ledger/runtimeenv/flags/network/Secretreferences remain unchanged in the recorded checks. No image build/push or deploy/release/fence/activation helper/workflow was used. No retry/rollback. Provider operation ID is a new response annotation, not a fabricated long-runningOperationsAPI lookup.

Config comparison removes **only the approved new spec.template.metadata.name** before hashing. The rest of actualspec is preserved privately; the public complete canonical comparison object is included. Comparison hash stays `fa4b2380b2e6f2f2a22bc52b1df1ee0a979d9082102b8d4a73ea1fd1938e7d64`. DirectserviceIAM/projectIAMpolicyv3digests remain equal, not a complete effectiveIAMaudit. SESSION_SECRETdeclaredlatest still derives numeric1from unchanged complete metadata/creationordering; no sessionSecretpayloadread/pinning/rotation.

DB fingerprint `f37bf4723fe35dafdb9fd6dabffa543e` is tied to the verified gather-pg Studio/project/database route and same CloudSQLconnection in config; it alone is not globally unique identity. Query source [fd02-baseline-readonly.sql](../fd02-baseline-readonly.sql) LF SHA256 `2a0eaf536c6dc16b2356317948f639bc1950f970ad7675615ca656e90988f2c0` was hash-bound to the executed fulltext before the first successful operationaltransaction; unchanged editor used for freshPRE/POST. Statementquery results exported separately from the same completedtransaction. Syntheticrows16/ledger4 were fully exported, not truncatedUIcells. Complete rowcanonicalSHA256 `ec66952f9d100ff5e9575a3a770268af0f2092754615740f85aa5e4872f6ac0e` is equalPRE/POST.

ACTIVE44a284b6 retains original O1 actor10000000-0000-4000-8000-000000000001 and checkedInAt2026-12-02T13:34:10.310712+00. CANCELLEDede84ec1 retains original IDs/status/cancelledAt2026-12-13T13:26:34.077606+00; excluded from ACTIVEroster/counts but available in ownrecords. Microsecondtruth comes from SQL; API millisecondserialization is compared PRE/POST separately, not treated as fullSQLtimestamp precision. Capacity/states/firstactor/times/activecounts/remaining/attendance aggregates all equal. No domain POST/checkin/re-registration/cancellation was sent in this round. Login/logout/CSRF/session/rate-limit sideeffects are the authorized authentication scope; expiring-session cleanup is normal app behavior, not domainpersistence evidence.

## Access, privacy and limitations

4synthetic aliases O1/O2/P1/P2 login via API with normalCSRF, each own credential privately selected from existing demoSecretJSONversion3. Separate savedcookiejars used; visitorcontext empty.23PRE and23POST checks coveridentity/ownlistpagination/ACTIVE+CANCELLEDdetail/ownerevents/roster/attendance/anonymous401/wrongrole403/foreignowner404/foreignparticipant404. Same saved sessions prove continuity without re-login after rollout; all4test sessions thenlogout204. No accountsecretvalues,cookies,tokens,CSRF,rawHAR,rawprivatepolicies,humanIAMemails or productionPII are published. This is operator API/SQL evidence, **not a new browserUI/manual/independenthumanUAT**. Previously accepted UI/localCompose/B3 scopes retain their existing limits; no unchangedsetsreplayed. Later homepage/health/readiness wereHTTP200; filteredrequestlogs shownewrevision. Long-termretention/disasterrecovery or CloudSQLrestart/backuprestore is outside this oneapp-revision test.

## Earlier stops and corrections - retained honestly

[Earlier attempt records](earlier-attempts.json) preserve each stop/re-authorization. First wrongserviceIAMroute404 and loggingRequest.methodAttributeError were recorded in their existing folders. Then projectpolicydefaultversion1omittedConditions and used_withcond_roles althoughetagmatchedversion3; request corrected to `{options:{requestedPolicyVersion:3}}` before user-authorizedfreshPRE, whose canonicalhash matched. Finally earlierauthharness incorrectlyused entirecredentialJSONaspassword:CSRF200/login401,0rollouts. User authorized freshPRE after per-aliascorrection; actualsuccessfulround above is separate. No credentialreset/IAMedit/APIenable was needed. Failedroundresponses never substitute for finalPRE. The inherited83f35ecreview and priorCI do not independently accept this newoutcome.

## Verification and review handoff

8Python helper/test sources are included for inspection. Tested18offline methods: readclient11, configcollector1withPRE+POSTsubcases, authharness2withfakeaccountvalues, one-rolloutguard4. These use mockedHTTP/fakecredentials and send no networkrequests. RealCloudresults are separate JSONreceipts. NormalPRCI does not run these extrahelpertests automatically. Readclient usesget_method,savesbeforerecording,version3metadataallowlist,no redirect/retry; rolloutguardrequiresfreshcompletePRE/exacthashandbody/oneexclusiveattemptmarker, noautomaticretry/rollback. **Do not execute helpers again merely for review**: inspectreceipts/source and rerun only offline `test_*.py` if desired. The one-rolloutallowance has been consumed; any furtherCloudmutation requires newauthorization.

One combined guluJa review should inspect this entire newoutcome/corrections/SQL/config/API/sourcevalidation and exact-headCI, reusing accepted83f35ec Config/fixture/defaultCompose/request scope. No B3/unchangedPDF/UAT/Compose repeat requested. Keep PR128Draft/#118/#127OPEN/no merge. Outcome is OPERATOR_PASS_REVIEW_PENDING until guluJa records scopedacceptance; not wholeFinalsign-off. Next: actualjointvideo/YouTube/access/duration/timestamps/version, consolidate realoutcomes/sourcepatch into oneFinalPDF/audit/bothhumansignoffs, then reviewedauthorizedintegration/delivery. No PDF/video/signature/submission is fabricated by this receipt.
