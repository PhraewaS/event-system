"""Assemble actual UNREVIEWED current content only, never approval or gate execution."""
import datetime,json,pathlib,shutil,sys
B=pathlib.Path(__file__).resolve().parent;O=B/'activation-live-20261203';H=B/'accepted-history-20261203'
sys.path.insert(0,str(H/'accepted-source'))
from verify_credential_fence import canonical_hash
from release_proof_v2 import CURRENT_CHECKS,exact,attachment,validate_fence,validate_workflow,validate_attestation,validate_maintenance_policy
def read(n):return json.loads((O/n).read_text(encoding='utf-8-sig'))
def save(n,v):(O/n).write_text(json.dumps(v,ensure_ascii=False,indent=2,allow_nan=False)+'\n',encoding='utf-8')
def wrap(body,name):return {'body':body,'hash':canonical_hash(body),'evidenceRef':name}
now=datetime.datetime.now(datetime.timezone.utc)
auth=read('user-authorization.json');ready=read('reviewer-readiness.json');target=read('expected-target.json')
assert datetime.datetime.fromisoformat(auth['windowStart'])<=now<datetime.datetime.fromisoformat(auth['windowEnd'])
assert auth['state']=='APPROVED_MAINTENANCE_ONLY' and auth['approvedIngressEntryAndRestoration']
assert auth['backupExposureAccepted'] and auth['recoveryOwner']=='guluJa'
assert ready['confirmedByUser'] and ready['reviewer']=='PhraewaS'
assert auth['checkOnlyAuthorization'] is False and auth['activationAuthorization'] is False
assert not (O/'window-restored.json').exists(),'MAINTENANCE_ALREADY_RESTORED'
history=json.loads((H/'historicalEvidence.ACCEPTED.json').read_text())
pins=json.loads((H/'accepted-historicalHashes.json').read_text())
for name in ('historical-fence.ACCEPTED.json','historical-workflow.json','historicalEvidence.ACCEPTED.json','accepted-historicalHashes.json','HISTORY-ACCEPTANCE-RECEIPT.json'):
    shutil.copyfile(H/name,O/name)
for key in ('fence','workflow'):attachment(history[key]);assert history[key]['hash']==pins[key]
_,completed=validate_fence(history['fence']['body'],target,now)
validate_workflow(history['workflow']['body'],target,completed,now)
assessment=read('DELTA-ASSESSMENT.json')
assert assessment['state']=='ASSESSED_WITHIN_ACCEPTED_NAMED_SCOPE' and assessment['unresolvedRelevantChanges']==[]
assert assessment['auditDeltaHash']==canonical_hash(read('current-audit-delta.json'))
assert assessment['inventoryHash']==canonical_hash(read('writer-channels-live.json'))
channels=read('writer-channels-live.json')['channels']
for key in ('service','jobs','revisions','runOperations','sqlOperations','schedulerApi','buildsGlobal','buildsRegional','triggersGlobal','triggersRegional'):
    assert channels[key]['http']==200 and channels[key]['paginationComplete'],key
for key in ('runOperations','sqlOperations','buildsGlobal','buildsRegional'):assert channels[key]['active']==[],key
for key,value in channels['jobExecutions'].items():assert value['http']==200 and value['paginationComplete'] and value['active']==[],key
for key,value in channels['githubRuns'].items():assert value['ok'] and value['items']==[],key
assert channels['githubWorkflows']['ok']
assert all(x['state']=='disabled_manually' for x in channels['githubWorkflows']['items'] if x['path']=='.github/workflows/deploy.yml')
assert channels['schedulerApi']['items'][0]['state']=='DISABLED'
extra=read('current-extra-metadata.json')
assert extra['eventarcApi']['items'][0]['state']=='DISABLED'
assert extra['pubsubTopics']['items']==extra['pubsubSubscriptions']['items']==[]
assert all(extra[k]['items'][0]['state']=='ENABLED' for k in ('runtimeSecret','migratorSecret','sessionSecretLatest'))
profile=read('current-sql-profile.json')['profile'];profile_at=read('current-sql-profile.json')['observedAt']
assert profile['replacementProfilesVerified'] and profile['roles']==target['roles']
assert profile['oldRoleAttributes']=={'login':True,'createrole':False,'createdb':False}
assert profile['oldMemberships']==[] and profile['oldSessionCount']==0
assert profile['migrationProfile']=={'ownerRole':'gather','admin':False,'inherit':False,'set':True}
persistence=read('current-registration-persistence.json')
assert sorted(persistence['presentIds'])==sorted(history['workflow']['body']['registrationIdsAfter'])
invariants=read('current-sql-invariants.json')
assert invariants['readOnlyIdentity'][0]=='on'
assert all(invariants[k]==0 for k in ('overCapacityCount','duplicateActiveCount','invalidAttendanceCount'))
backup=read('current-backup.json')['metadata']
assert str(backup['id'])==auth['approvedBackupId']=='1796266800000' and backup['status']=='SUCCESSFUL' and backup['instance']=='gather-pg'
config=read('config-export-verification.json')
assert config['cloudFieldsMatch'] and config['exportMatchesAcceptedReader'] and config['literalCredentialScreenPassed']
assert canonical_hash(read('full-config.json'))==config['configReviewHash']=='sha256:b7f5691efc42d91ff1ae8b3653918af565b0fd9cf67184077a2807b72400ba5d'
assert read('image-digest.json')['digest']==target['image_digest']
terminal=read('terminal-maintenance-observation.json');verified=terminal['observedAt']
assert terminal['observedIngress']=='INGRESS_TRAFFIC_INTERNAL_ONLY'
assert 0<=(now-datetime.datetime.fromisoformat(verified)).total_seconds()<120
assert 0<=(now-datetime.datetime.fromisoformat(profile_at)).total_seconds()<600
policy=read('maintenance-policy.json');validate_maintenance_policy(policy,target)
resources=[target[k] for k in ('service','job','instance_connection_name')]+[target['runtime_secret_version'],target['migrator_secret_version']]
inventory_body={'schemaVersion':'CP_CURRENT_ATTESTATION_V2','collectedAt':verified,'intervalStart':auth['windowStart'],'intervalEnd':verified,'resources':resources,'operator':'natthawadee.phukhamao@gmail.com',
 'sources':['writer-channels-live.json','current-extra-metadata.json','DELTA-ASSESSMENT.json','current-sql-profile.json','full-config.json','user-authorization.json','reviewer-readiness.json','https://github.com/PhraewaS/event-system/issues/8#issuecomment-7378220944'],
 'statements':['Retain the independently accepted named human/admin/platform exceptions and controlled migrator SET owner path. This is not a claim every privileged path was removed.','Fresh scoped service/jobs/executions/actions/build metadata is complete with no active jobs at the recorded snapshots; accepted Scheduler/Eventarc APIs remain disabled, not proof of absent stored/in-flight triggers. Pub/Sub topics/subscriptions returned no items in project scope.','Operator executes only approved ingress/read-only collection; PhraewaS explicitly renewed restraint over their controlled channels for the exact approved activation window. Accepted prior personal/external-channel scope is reused with the assessed delta, not a fresh universal machine audit.','Pinned numeric DB secret versions authenticate through the accepted read-only profiles. SESSION_SECRET retains latest and its numeric resolution is recorded; no version changes are approved in this window.'], 'gaps':[]}
audit=read('current-audit-delta.json');ends=[x['intervalEnd'] for x in audit['groups']]
continuity_body={'schemaVersion':'CP_CURRENT_ATTESTATION_V2','collectedAt':verified,'intervalStart':history['fence']['body']['completedAt'],'intervalEnd':verified,'resources':resources,'operator':'natthawadee.phukhamao@gmail.com',
 'sources':['historicalEvidence.ACCEPTED.json','HISTORY-ACCEPTANCE-RECEIPT.json','current-audit-delta.json','DELTA-ASSESSMENT.json','reviewer-readiness.json','user-authorization.json','terminal-maintenance-observation.json','https://github.com/PhraewaS/event-system/issues/8#issuecomment-7378443030'],
 'statements':['Accepted retained historical scope and audit intervals are reused through their actual cutoffs. New selected-service query groups begin at their retained cutoffs and end at '+str(ends)+'. Raw query times are not extended.','The short interval after the last raw audit cutoff through '+verified+' is supported by renewed named-channel controls, the operator no-change record and final authoritative maintenance observation. It is not fabricated log coverage or a guarantee against every unlogged SQL write/message/token/foreign project.','The assessed delta contains no unresolved relevant change outside the independently accepted named scope. Retired role flags/memberships and old-session count are freshly observed; old credentials are not replayed and the fence/UAT are not repeated.'], 'gaps':[]}
inv=wrap(inventory_body,'inventoryEvidence.json');cont=wrap(continuity_body,'continuityEvidence.json')
proof={'author':'guluJa','operator':'natthawadee.phukhamao@gmail.com','implementationSha':target['image_sha'],'verifiedAt':verified,'windowStart':auth['windowStart'],'windowEnd':auth['windowEnd'],'historicalHashes':pins,'target':target,'configReviewHash':config['configReviewHash'],
 'checks':{'contractAndImplementationAccepted':target['image_sha']=='89d0d065dddfe015c74c001c76da47981ceb4bf1','currentWindowApproved':auth['state']=='APPROVED_MAINTENANCE_ONLY','freezeAndRecoveryReady':terminal['observedIngress']=='INGRESS_TRAFFIC_INTERNAL_ONLY' and auth['backupExposureAccepted'],'backupAvailable':backup['status']=='SUCCESSFUL','inventoryComplete':assessment['unresolvedRelevantChanges']==[],'legacyPathsStillFenced':profile['oldMemberships']==[] and assessment['unresolvedRelevantChanges']==[],'replacementSecretIsolationVerified':assessment['unresolvedRelevantChanges']==[] and profile['replacementProfilesVerified'],'replacementAndMigrationProfilesVerified':profile['replacementProfilesVerified'],'oldSessionsZero':profile['oldSessionCount']==0,'historicalJourneyAndAccessAccepted':history['workflow']['body']['checks']=={'normalJourney':True,'persistence':True,'accessRestrictions':True} and sorted(persistence['presentIds'])==sorted(history['workflow']['body']['registrationIdsAfter']),'targetAndConfigurationMatch':config['cloudFieldsMatch'] and read('image-digest.json')['digest']==target['image_digest']},
 'inventoryEvidence':inv,'continuityEvidence':cont,'maintenancePolicy':policy}
exact(proof,'author operator implementationSha verifiedAt windowStart windowEnd historicalHashes target configReviewHash checks inventoryEvidence continuityEvidence maintenancePolicy','Current shape mismatch')
assert set(proof['checks'])==CURRENT_CHECKS and all(v is True for v in proof['checks'].values())
validate_attestation(inv,proof,completed);validate_attestation(cont,proof,completed,continuity=True)
save('inventoryEvidence.json',inv);save('continuityEvidence.json',cont);save('currentProof.json',proof)
(O/'currentProof.canonical.json').write_text(json.dumps(proof,sort_keys=True,separators=(',',':'),ensure_ascii=False,allow_nan=False)+'\n',encoding='utf-8')
save('actual-hash-index.json',{'currentProofHash':canonical_hash(proof),'configReviewHash':proof['configReviewHash'],'historicalHashes':pins,'inventoryBodyHash':inv['hash'],'continuityBodyHash':cont['hash'],'verifiedAt':verified,'state':'ACTUAL_CURRENT_CONTENT_PENDING_INDEPENDENT_REVIEW','reviewerApprovalCreated':False,'checkOnlyRun':False,'activationRun':False})
print(json.dumps(read('actual-hash-index.json')))
