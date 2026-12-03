"""Execute accepted core only after actual bound user approval. No implicit approval."""
import json,pathlib,subprocess,sys
from operations import *
from live_release_gate import configuration_from_environment,evaluate_live_release
def execute():
    window()
    with stage_claim('execute') as token:
        try:
            result=_execute(token)
        except BaseException:
            state='UNKNOWN_REQUIRES_RECOVERY' if (OUT/'activation-send-intent.json').exists() else 'STOPPED_BEFORE_SEND'
            save('execution-stage.json',{'state':state,'stageClaimId':token,'observedAt':NOW().isoformat()})
            raise
        save('execution-stage.json',{'state':'SUCCEEDED','stageClaimId':token,'observedAt':NOW().isoformat()})
        return result
def _execute(stage_token):
    _,start,end=window()
    require(not (OUT/'activation-send-intent.json').exists(),'A send may already have started; no retry')
    require(not (OUT/'activation-attempt.json').exists(),'Execution already attempted; no automatic retry')
    require(not (OUT/'window-restored.json').exists(),'Window already restored')
    bundle=load('current-release-bundle.json');review=load('review.json');source=load('independent-current-review-source.json')
    require(bundle['currentProof']['windowStart']==start.isoformat() and bundle['currentProof']['windowEnd']==end.isoformat(),'Wrong current proof window')
    # Re-read actual independent approval before installing any trust context.
    r=subprocess.run(['C:/Program Files/GitHub CLI/gh.exe','api','repos/PhraewaS/event-system/issues/comments/'+str(source['id'])],capture_output=True,text=True,encoding='utf-8',timeout=40)
    require(r.returncode==0,'Independent approval unavailable')
    actual=json.loads(r.stdout)
    require(actual['user']['login']=='PhraewaS' and actual['body']==source['body'] and actual['updated_at']==source['updated_at'],'Independent review changed/revoked')
    require('APPROVED' in actual['body'] and 'NEEDS CHANGES' not in actual['body'],'Independent content approval missing')
    for v in (review['currentProofHash'],review['configReviewHash'],*review['historicalHashes'].values()):require(v in actual['body'],'Independent exact hash missing')
    private=BASE/'operator-context/activation-live';approval_path=private/'trusted-execution-approval.json';pins_path=private/'trusted-pins.json'
    require(approval_path.is_file() and pins_path.is_file(),'Actual private execution approval/pins not supplied')
    approval=json.loads(approval_path.read_text());pins=json.loads(pins_path.read_text())
    authorization_source=json.loads((private/'execution-approval-source.json').read_text(encoding='utf-8'))
    require(authorization_source.get('source')=='DIRECT_USER_CHAT' and authorization_source.get('actualUserText') and authorization_source.get('approvalRef')==approval.get('approvalRef'),'Actual user approval source missing')
    require(authorization_source.get('authorizationHash')==canonical_hash(approval),'User approval binding mismatch')
    require(pins=={'historicalHashes':review['historicalHashes'],'executionApprovers':['guluJa']},'Trusted context differs from independent review/authorized user')
    require(approval.get('state')=='APPROVED_EXECUTION','Execution not approved')
    # Fresh post-review readback has no effect on the reviewed currentProof hash.
    # Do this once at execution entry after actual permission, before core checks.
    s=get_service();m.verify(s,load('service-before.json')['signature'])
    require(s['ingress']=='INGRESS_TRAFFIC_INTERNAL_ONLY','Maintenance lost')
    readback={'observedAt':NOW().isoformat(),'writesEnabled':False,'target':TARGET}
    require(datetime.datetime.fromisoformat(review['reviewedAt'].replace('Z','+00:00'))<=datetime.datetime.fromisoformat(readback['observedAt']),'Readback precedes review')
    bundle['readback']=readback;save('readback.json',readback);save('current-release-bundle.json',bundle)
    env={'LIFECYCLE_DB_FENCE_METHOD':'CLOUDSQL_CREDENTIAL_RETIREMENT_V1','ROLLBACK':'true','ACTIVATE_LIFECYCLE':'true','CP_CHECK_ONLY':'false','CP_EXECUTE_APPROVED_ACTIVATION':'true','CP_FENCE_BUNDLE_PATH':str(OUT/'current-release-bundle.json'),'CP_APPROVED_PROOF_SHA256':review['currentProofHash'],'CP_ACCEPTED_IMPLEMENTATION_SHA':TARGET['image_sha'],'CP_APPROVED_REVIEWER':'PhraewaS','CP_ACTIVATION_APPROVED':'true','CP_ACCEPTED_RELEASE_GATE_SHA':TARGET['image_sha'],'CP_APPROVED_CONFIG_SHA256':review['configReviewHash'],'CP_V2_TRUST_PATH':str(pins_path),'CP_EXECUTION_APPROVAL_SHA256':canonical_hash(approval),'PROJECT_ID':'cpe334-omega-3','REGION':'asia-southeast1','SERVICE_NAME':'gather','MIGRATE_JOB_NAME':'gather-migrate','IMAGE_TAG':TARGET['image_sha'],'EXPECTED_IMAGE_DIGEST':TARGET['image_digest']}
    # An operator-local dict, never os.environ/GitHub variables/WIF changes.
    checked,trust,allow_execute=configuration_from_environment(env)
    require(allow_execute and checked==bundle,'Execution configuration mismatch')
    save('activation-attempt.json',{'startedAt':NOW().isoformat(),'stageClaimId':stage_token,'authorizationHash':canonical_hash(approval),'automaticRetryAllowed':False})
    with OperatorClient(approval_path=str(approval_path),approval_hash=canonical_hash(approval),operator='natthawadee.phukhamao@gmail.com',stage_claim_token=stage_token) as client:
        result=evaluate_live_release(bundle,trust,client,execute=True)
        require(result.get('decision')=='activation_verified' and result.get('activationExecuted') is True,'Activation not verified')
        current=get_service();operation=load('activation-operation.json')
        verify_activation_snapshot(load('service-baseline.json'),current,result,operation)
        save('post-activation-service.json',current)
        save('activation-result.json',{'completedAt':NOW().isoformat(),'result':result,'authorizationHash':canonical_hash(approval),'databaseDataOrSchemaMutations':False,'temporaryShareLocksUsed':True,'passwordOrSessionChanges':False})
    return load('activation-result.json')
if __name__=='__main__':
    try:print(json.dumps(execute()))
    except Exception as e:
        save('activation-stopped.json',{'observedAt':NOW().isoformat(),'errorType':type(e).__name__,'sendMayHaveStarted':(OUT/'activation-send-intent.json').exists(),'noAutomaticPatchRetry':True,'credentialsPrinted':False})
        print('ACTIVATION_STOPPED_INSPECT_PRIVATE_CONTEXT; do not automatically reopen ingress after possible send');sys.exit(1)
