"""One approved ingress-only restoration after proven own barrier closure."""
import importlib.util,json,os,uuid,urllib.request,datetime,time
from pathlib import Path
B=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('readback',B/'manual-recovery-readback.py');r=importlib.util.module_from_spec(spec);spec.loader.exec_module(r)
p=r.p
from coordination import atomic_write,create_exclusive
r.approval()
stopped=p.load('manual-recovery-process-stop-result.json');assert stopped['processGone'] is True and stopped['processId']==45968
fresh=r.collect(False);assert fresh['conditionsPassed']
claims,journals=p.coordination();old=claims.validate('d44b792e2afe4ced84a9553ca40b3f1d','execute')
assert old['pid']==45968 and not journals.exists('restoration')
create_exclusive(p.OUT/'stage-claim.MANUAL-RECOVERY-ARCHIVE.json',{'oldClaim':old,'resolution':'EXPLICITLY_APPROVED_MANUAL_TAKEOVER_AFTER_EXECUTOR_AND_BACKEND_EXIT','planHash':r.PLAN,'observedAt':p.NOW().isoformat()})
claim={'claimId':uuid.uuid4().hex,'stage':'restore','windowKey':old['windowKey'],'pid':os.getpid(),'state':'ACTIVE','manualRecoveryPlanHash':r.PLAN}
assert claims.validate(old['claimId'],'execute')==old
atomic_write(claims.path,claim)
r.approval();claims.validate(claim['claimId'],'restore')
service=p.get_service();assert service==fresh['service'],'Service drift after verified barrier release'
assert (p.NOW()-datetime.datetime.fromisoformat(fresh['barrierObservedAt'])).total_seconds()<60
attempt=journals.begin('restoration')
response=p.m.api(p.m.URL+'?updateMask=ingress','PATCH',{'name':p.SERVICE,'etag':service['etag'],'ingress':'INGRESS_TRAFFIC_ALL'})
assert response['http']==200,'Unknown ingress outcome; no retry'
journals.receipt('restoration',attempt,response['data']['name'])
operation=p.settle_ingress('restoration',attempt)
current=p.get_service()
assert current['ingress']=='INGRESS_TRAFFIC_ALL' and current['uid']==p.UID
assert current['template']==service['template'] and current['traffic']==service['traffic'] and current['trafficStatuses']==service['trafficStatuses']
assert current['latestReadyRevision']==current['latestCreatedRevision']==service['latestReadyRevision'] and p.flag(current)=='true'
assert current['generation']==current['observedGeneration'] and not current.get('reconciling',False) and current['terminalCondition']['state']=='CONDITION_SUCCEEDED'
http=[]
for host in ('https://gather-75thi3dqbq-as.a.run.app','https://gather-297614851283.asia-southeast1.run.app'):
    for path in ('/events','/ready'):
        with urllib.request.urlopen(host+path,timeout=25) as resp:
            http.append({'url':host+path,'status':resp.status,'observedAt':p.NOW().isoformat()})
assert len(http)==4 and all(x['status']==200 for x in http)
result={'state':'MANUAL_RECOVERY_VERIFIED_ENABLED','observedAt':p.NOW().isoformat(),'planHash':r.PLAN,'manualRecovery':True,'coreAutomaticVerificationPassed':False,'coordinatorSuccessClaimed':False,'ownProcessStopped':45968,'ownBackendGone':841776,'sixTableShareLocksReleased':True,'lifecycle':'true','revision':current['latestReadyRevision'],'traffic':current['trafficStatuses'],'ingress':current['ingress'],'ingressOperation':operation,'http':http,'lifecyclePatchRetried':False,'sqlSessionTerminationUsed':False,'businessDataTestsRun':False,'service':current}
p.save('manual-recovery-outcome.json',result)
p.save('window-restored.json',{'state':'MANUAL_RECOVERY_VERIFIED_ENABLED','manualRecovery':True,'observedAt':result['observedAt'],'ingress':current['ingress'],'lifecycle':'true','operation':operation,'coreAutomaticVerificationPassed':False})
claims.finish(claim['claimId'],'restore')
print(json.dumps({k:v for k,v in result.items() if k!='service'}))
