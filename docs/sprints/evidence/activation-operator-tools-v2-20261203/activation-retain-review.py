"""Retain direct independent review and authorized read-only post-review readback.
No trust installation, execution approval, coordinator, check-only or activation.
"""
import datetime,importlib.util,json,pathlib,subprocess,sys
B=pathlib.Path(__file__).resolve().parent;O=B/'activation-live-20261203'
read=lambda n:json.loads((O/n).read_text(encoding='utf-8'))
h=read('actual-hash-index.json');p=read('currentProof.json')
cid=sys.argv[1];assert cid.isdigit()
r=subprocess.run(['C:/Program Files/GitHub CLI/gh.exe','api','repos/PhraewaS/event-system/issues/comments/'+cid],capture_output=True,text=True,encoding='utf-8',timeout=60);assert r.returncode==0
reply=json.loads(r.stdout);assert reply['user']['login']=='PhraewaS'
def save(n,v):(O/n).write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
save('independent-current-review-source.json',{'id':reply['id'],'user':reply['user']['login'],'created_at':reply['created_at'],'updated_at':reply['updated_at'],'html_url':reply['html_url'],'body':reply['body']})
body=reply['body'];assert 'APPROVED' in body and 'NEEDS CHANGES' not in body
for value in (h['currentProofHash'],h['configReviewHash'],*h['historicalHashes'].values()):assert value in body,'EXACT_REVIEW_HASH_MISSING'
reviewed=datetime.datetime.fromisoformat(reply['updated_at'].replace('Z','+00:00'));verified=datetime.datetime.fromisoformat(p['verifiedAt']);now=datetime.datetime.now(datetime.timezone.utc)
assert verified<=reviewed<=now
review={'reviewer':'PhraewaS','state':'APPROVED','currentProofHash':h['currentProofHash'],'historicalHashes':h['historicalHashes'],'configReviewHash':h['configReviewHash'],'reviewedAt':reply['updated_at']}
save('review.json',review)
if (now-verified).total_seconds()>900:
 save('review-usability.json',{'independentContentReviewRetained':True,'operationallyUsable':False,'reason':'Current proof older than900s; no re-timing or new execution permission.','checkOnlyRun':False});print('CONTENT_REVIEW_RETAINED_PROOF_STALE_NO_CHECK_ONLY');raise SystemExit(0)
assert not (O/'window-restored.json').exists()
spec=importlib.util.spec_from_file_location('maintenance_reader',B/'activation-collect.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
assert m.START<=m.NOW()<m.END
baseline=read('service-before.json');s=m.get(m.URL);m.verify(s,baseline['signature']);assert s['ingress']=='INGRESS_TRAFFIC_INTERNAL_ONLY'
with m.ReadOnlyClient() as client:
 config=client.cloud_configuration(m.TARGET);assert config['cloudFieldsMatch'] and config['configReviewHash']==h['configReviewHash'] and config['releaseActivationAllowed'] is False
 observation=client.external_maintenance(m.TARGET,read('maintenance-policy.json'))
save('post-review-cloud-configuration.json',config);save('post-review-maintenance.json',observation)
readback={'observedAt':observation['observedAt'],'writesEnabled':False,'target':m.TARGET}
assert reviewed<=datetime.datetime.fromisoformat(readback['observedAt'])
save('readback.json',readback)
save('review-usability.json',{'independentContentReviewRetained':True,'postReviewReadbackCollected':True,'userExecutionApproval':False,'checkOnlyRun':False,'activationRun':False,'note':'Current proof/readback remain time-bound; no coordinator invoked and no automatic reuse after restoration or expiry.'})
print(json.dumps({'reviewRef':reply['html_url'],'reviewedAt':review['reviewedAt'],'readbackAt':readback['observedAt'],'proofAgeSeconds':(m.NOW()-verified).total_seconds(),'checkOnlyRun':False,'activationRun':False}))
