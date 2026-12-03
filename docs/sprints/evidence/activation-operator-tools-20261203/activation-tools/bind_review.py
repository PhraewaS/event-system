"""Prepare hash-bound request AFTER real review; never mint user approval."""
from operations import *
from release_proof_v2 import SCHEMA
def main():
    auth,start,end=window();proof=load('currentProof.json');review=load('review.json');readback=load('readback.json')
    require(proof['windowStart']==start.isoformat() and proof['windowEnd']==end.isoformat(),'Window mismatch')
    require(review['state']=='APPROVED' and review['reviewer']=='PhraewaS' and review['currentProofHash']==canonical_hash(proof),'Unreviewed proof')
    require((NOW()-datetime.datetime.fromisoformat(proof['verifiedAt'])).total_seconds()<600,'Not enough fresh execution budget')
    require((NOW()-datetime.datetime.fromisoformat(readback['observedAt'])).total_seconds()<180 and readback['writesEnabled'] is False,'Readback stale')
    bundle={'schemaVersion':SCHEMA,'historicalEvidence':load('historicalEvidence.ACCEPTED.json'),'currentProof':proof,'review':review,'readback':readback,'request':TARGET}
    save('current-release-bundle.json',bundle)
    pending={'approver':None,'state':'PENDING_EXECUTION_APPROVAL','approvalRef':None,'approvedAt':None,'operator':proof['operator'],'targetHash':canonical_hash(TARGET),'currentProofHash':review['currentProofHash'],'historicalHashes':review['historicalHashes'],'configReviewHash':review['configReviewHash'],'acceptedExecutionSha':TARGET['image_sha'],'windowStart':proof['windowStart'],'windowEnd':proof['windowEnd']}
    save('execution-approval.PENDING.json',pending)
    print(json.dumps({'state':'READY_TO_REQUEST_ACTUAL_USER_EXECUTION_APPROVAL','pending':pending,'approvalCreated':False}))
if __name__=='__main__':main()
