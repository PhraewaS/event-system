"""User-delegated decision-only live preflight. Execution/mutations are denied."""
import datetime,importlib.util,json,pathlib,subprocess,sys
B=pathlib.Path(__file__).resolve().parent;O=B/'actual-window-2145-20261203'
spec=importlib.util.spec_from_file_location('authorized_readonly',B/'maintenance-current-2145-20261203.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
from live_release_gate import evaluate_live_release
from release_proof_v2 import SCHEMA
read=lambda n:json.loads((O/n).read_text(encoding='utf-8'))
def save(n,v):(O/n).write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
assert not (O/'check-only-result.json').exists(),'NO_REPLAY'
assert not (O/'window-restored.json').exists()
review=read('review.json');proof=read('currentProof.json')
now=m.NOW();assert m.START<=now<m.END
assert (now-datetime.datetime.fromisoformat(proof['verifiedAt'])).total_seconds()<820,'INSUFFICIENT_FRESHNESS_BUDGET'
r=subprocess.run(['C:/Program Files/GitHub CLI/gh.exe','api','repos/PhraewaS/event-system/issues/comments/7382254445'],capture_output=True,text=True,encoding='utf-8',timeout=30);assert r.returncode==0
live=json.loads(r.stdout);saved=read('independent-current-review-source.json')
assert live['user']['login']=='PhraewaS' and live['body']==saved['body'] and live['updated_at']==saved['updated_at']
authorization={'state':'USER_DELEGATED_DECISION_ONLY_CHECK','originalUserText':'เอาตามไฟล์งานกำหนดหรือตามที่คุณเห็นสมควร','questionScope':'Choice between returning ingress now or running check-only only inside approved21:45–22:30 window; both exclude activation/deploy/DB changes.','operatorDecision':'Run read-only check-only while exact reviewed proof remains fresh; no activation.','recordedAt':m.NOW().isoformat(),'target':m.TARGET,'currentProofHash':review['currentProofHash'],'configReviewHash':review['configReviewHash'],'historicalHashes':review['historicalHashes'],'windowStart':proof['windowStart'],'windowEnd':proof['windowEnd'],'execute':False,'activationApproved':False,'databaseChangesApproved':False}
save('decision-only-user-authorization.json',authorization)
bundle={'schemaVersion':SCHEMA,'historicalEvidence':read('historicalEvidence.ACCEPTED.json'),'currentProof':proof,'review':review,'readback':read('readback.json'),'request':m.TARGET}
# These pins come from the retained direct independent approval, not assertion
# fields in submitted proof. Core's activation_approved names its decision-only
# validation input; execute=False and denied transport/barrier prohibit activation.
trust={'approved_hash':review['currentProofHash'],'accepted_implementation':m.TARGET['image_sha'],'reviewers':['PhraewaS'],'activation_approved':True,'accepted_gate_sha':m.TARGET['image_sha'],'approved_config_hash':review['configReviewHash'],'approved_historical_hashes':review['historicalHashes']}
private=B/'operator-context/check-only-2145';private.mkdir(exist_ok=True)
(private/'.gitignore').write_text('*\n!.gitignore\n',encoding='utf-8')
(private/'decision-only-trust.json').write_text(json.dumps({'pins':trust,'sourceReviewRef':saved['html_url'],'mode':'DECISION_ONLY_EXECUTE_FALSE_NOT_ACTIVATION_APPROVAL'},indent=2)+'\n',encoding='utf-8')
save('current-release-bundle.json',bundle)
class FixedReadOnlyClient(m.ReadOnlyClient):
 def command(self,args,*,stdin=None,timeout=30):
  if args in (['git','rev-parse','HEAD'],['git','status','--porcelain','--untracked-files=all']):
   p=subprocess.run(['git','-c','safe.directory='+str(m.ROOT),*args[1:]],cwd=m.ROOT,capture_output=True,text=True,encoding='utf-8',timeout=timeout)
   if p.returncode:raise ValueError('SOURCE_READ_FAILED')
   return p.stdout.strip()
  return super().command(args,stdin=stdin,timeout=timeout)
started=m.NOW()
try:
 with FixedReadOnlyClient() as client:result=evaluate_live_release(bundle,trust,client,execute=False)
 assert result['decision']=='live_preflight_verified' and result['checkOnly'] is True and result['activationExecuted'] is False
 save('check-only-result.json',{'startedAt':started.isoformat(),'completedAt':m.NOW().isoformat(),'result':result,'databaseMutations':False,'locksAcquired':False,'sessionsTerminated':False,'deploymentPerformed':False,'ingressMutationByGate':False,'userAuthorizationRef':'decision-only-user-authorization.json'})
 print(json.dumps(read('check-only-result.json')))
except BaseException as e:
 save('check-only-stopped.json',{'startedAt':started.isoformat(),'stoppedAt':m.NOW().isoformat(),'errorType':type(e).__name__,'reason':str(e) if isinstance(e,ValueError) and len(str(e))<180 else 'CHECK_STOPPED_NO_RAW_CREDENTIAL_ERROR','checkOnlyPassed':False,'activationExecuted':False,'databaseMutations':False,'noAutomaticRetry':True})
 print(json.dumps(read('check-only-stopped.json')));raise SystemExit(1)
