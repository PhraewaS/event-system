"""Pure content verification only; not a release approval or check-only."""
import datetime,hashlib,json,pathlib,sys
P=pathlib.Path(__file__).resolve().parent
sys.path.insert(0,str(P/'accepted-source'))
from release_proof_v2 import CURRENT_CHECKS,exact,attachment,validate_fence,validate_workflow,validate_attestation,validate_maintenance_policy
from verify_credential_fence import canonical_hash
load=lambda n:json.loads((P/n).read_text(encoding='utf-8-sig'))
for n,h in load('FILE-SHA256.json').items():assert hashlib.sha256((P/n).read_bytes()).hexdigest()==h,n
p=load('currentProof.json');h=load('actual-hash-index.json');history=load('historicalEvidence.ACCEPTED.json')
exact(p,'author operator implementationSha verifiedAt windowStart windowEnd historicalHashes target configReviewHash checks inventoryEvidence continuityEvidence maintenancePolicy','Incomplete current proof')
assert canonical_hash(p)==h['currentProofHash']
assert canonical_hash(load('full-config.json'))==h['configReviewHash']==p['configReviewHash']
assert p['historicalHashes']==h['historicalHashes']==load('accepted-historicalHashes.json')
assert set(p['checks'])==CURRENT_CHECKS and all(v is True for v in p['checks'].values())
for k in ('fence','workflow'):attachment(history[k]);assert history[k]['hash']==p['historicalHashes'][k]
now=datetime.datetime.now(datetime.timezone.utc)
_,completed=validate_fence(history['fence']['body'],p['target'],now)
validate_workflow(history['workflow']['body'],p['target'],completed,now)
validate_attestation(p['inventoryEvidence'],p,completed);validate_attestation(p['continuityEvidence'],p,completed,continuity=True)
validate_maintenance_policy(p['maintenancePolicy'],p['target'])
assert p['inventoryEvidence']==load('inventoryEvidence.json') and p['continuityEvidence']==load('continuityEvidence.json')
assert not any((P/n).exists() for n in ('review.json','execution-approval.json','readback.json'))
assert h['reviewerApprovalCreated'] is False and h['checkOnlyRun'] is False
assert load('DELTA-ASSESSMENT.json')['auditDeltaHash']==canonical_hash(load('current-audit-delta.json'))
assert load('DELTA-ASSESSMENT.json')['inventoryHash']==canonical_hash(load('writer-channels-live.json'))
assert (P/'currentProof.canonical.json').read_text(encoding='utf-8')==json.dumps(p,sort_keys=True,separators=(',',':'),ensure_ascii=False,allow_nan=False)+'\n'
print(json.dumps({'contentHashesAndPureSchemasVerified':True,'proofAgeSeconds':(now-datetime.datetime.fromisoformat(p['verifiedAt'])).total_seconds(),'independentApprovalCreated':False,'gateCalled':False,'cloudCalls':0,'sqlConnections':0}))
