"""Offline proposal/input integrity only; never a release gate or Cloud test."""
import hashlib, json, pathlib, sys
from datetime import datetime, timezone
P=pathlib.Path(__file__).resolve().parent
sys.path.insert(0,str(P/'accepted-source'))
from release_proof_v2 import attachment, validate_fence, validate_workflow, validate_maintenance_policy, CURRENT_CHECKS
def load(n): return json.loads((P/n).read_text(encoding='utf-8-sig'))
manifest=load('FILE-SHA256.json')
for name,digest in manifest.items():
    path=(P/name).resolve()
    assert path.is_relative_to(P.resolve()) and path.is_file()
    assert hashlib.sha256(path.read_bytes()).hexdigest()==digest, name
w=load('WINDOW-PROPOSAL.json'); state=load('PREPARATION-STATUS.json')
assert w['status']==state['state']=='PROPOSED_NOT_AUTHORIZED'
assert datetime.fromisoformat(w['windowEnd'])-datetime.fromisoformat(w['windowStart'])==__import__('datetime').timedelta(minutes=45)
for key in ('userApproved','reviewerAvailableForThisNewWindowConfirmed','backupExposureAccepted','maintenanceStarted','currentProofCollected','checkOnlyAuthorized','activationAuthorized'): assert w[key] is False
assert not any((P/n).exists() for n in ('currentProof.json','review.json','execution-approval.json'))
h=load('historicalEvidence.ACCEPTED.json'); pins=load('accepted-historicalHashes.json')
assert w['historicalHashes']==state['historicalHashes']==pins
for key in ('fence','workflow'): assert h[key]['hash']==pins[key]; attachment(h[key])
now=datetime.now(timezone.utc)
_,completed=validate_fence(h['fence']['body'],w['expectedTarget'],now)
validate_workflow(h['workflow']['body'],w['expectedTarget'],completed,now)
validate_maintenance_policy(load('maintenance-policy.json'),w['expectedTarget'])
m=load('CURRENT-PROOF-COLLECTION-MAP.json')
assert set(m['checks'])==CURRENT_CHECKS and len(m['currentProofFields'])==13
assert m['actualCurrentProofCreated'] is False and m['actualReviewRecordCreated'] is False
backup=load('backup-planning-readback.json')
assert backup['http']==200 and backup['paginationComplete'] and backup['latestSuccessful']==w['proposedBackupReference']
assert backup['backupCreated'] is False and backup['sqlConnections']==0
assert w['proposedBackupReference']['id']=='1796266800000'
assert w['proposedBackupReference']['status']=='SUCCESSFUL'
print(json.dumps({'proposalInputsVerified':True,'historicalHashesMatch':True,'currentProofApproved':False,'windowApproved':False,'checkOnlyRun':False,'cloudCalls':0,'sqlConnections':0}))
