"""Operator adapter around accepted core; imports never authenticate or mutate."""
import datetime,importlib.util,json,pathlib,subprocess,sys,time,urllib.error,urllib.request
from contextlib import contextmanager
from restore_policy import *
from coordination import StageClaims,IngressJournals
BASE=pathlib.Path(__file__).resolve().parents[1];OUT=BASE/'activation-live-20261203';OUT.mkdir(exist_ok=True)
spec=importlib.util.spec_from_file_location('accepted_operator_reads',BASE/'maintenance-current-2145-20261203.py')
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
ROOT=m.ROOT;TARGET=json.loads((BASE/'actual-window-2145-20261203/expected-target.json').read_text())
NOW=lambda:datetime.datetime.now(datetime.timezone.utc)
def load(name):return json.loads((OUT/name).read_text(encoding='utf-8-sig'))
def save(name,value):
    p=OUT/name;tmp=p.with_suffix(p.suffix+'.tmp');tmp.write_text(json.dumps(value,ensure_ascii=False,indent=2,default=str)+'\n',encoding='utf-8');tmp.replace(p)
def window():
    auth=load('user-authorization.json')
    require(auth.get('state')=='APPROVED_MAINTENANCE_ONLY' and auth.get('approvedIngressEntryAndRestoration') is True,'New window not approved')
    start=datetime.datetime.fromisoformat(auth['windowStart']);end=datetime.datetime.fromisoformat(auth['windowEnd'])
    require(start.tzinfo is not None and end.tzinfo is not None and start<=NOW()<end,'Outside approved window')
    require(auth.get('approvedBackupId')=='1796266800000' and auth.get('backupExposureAccepted') is True,'Recovery scope not accepted')
    return auth,start,end
def get_service():return m.get(m.URL)
def coordination():
    auth=load('user-authorization.json')
    key=canonical_hash({'start':auth['windowStart'],'end':auth['windowEnd'],'service':SERVICE,'uid':UID})
    return StageClaims(OUT,key),IngressJournals(OUT,key,SERVICE,UID)
def require_claim(token,stage):coordination()[0].validate(token,stage)
def unknown_stage(stage):
    _,journals=coordination()
    if stage=='execute':return (OUT/'activation-send-intent.json').exists() and not (OUT/'activation-result.json').exists()
    phase='entry' if stage=='collect' else 'restoration'
    return journals.exists(phase) and journals.load(phase)['state'] not in ('SETTLED','FAILED')
@contextmanager
def stage_claim(stage):
    claims,_=coordination();token=claims.acquire(stage)
    try:yield token
    except BaseException:
        try:retain=unknown_stage(stage)
        except Exception:retain=True
        claims.finish(token,stage,retain_unknown=retain);raise
    else:claims.finish(token,stage)
class OperatorClient(m.GoogleLiveReleaseClient):
    """Credential routing only; all proof/lock/PATCH/recovery checks remain core."""
    def __init__(self,*args,stage_claim_token=None,**kwargs):
        super().__init__(*args,**kwargs);self.stage_claim_token=stage_claim_token
    def token(self):return m.token()
    def command(self,args,*,stdin=None,timeout=30):
        if args in (['git','rev-parse','HEAD'],['git','status','--porcelain','--untracked-files=all']):
            p=subprocess.run(['git','-c','safe.directory='+str(ROOT),*args[1:]],cwd=ROOT,capture_output=True,text=True,encoding='utf-8',timeout=timeout)
        elif args[0] in ('gcloud','gcloud.cmd') and (args[1:5]==['artifacts','docker','images','describe'] or args[1:4]==['config','get-value','account']):
            p=m.gcloud(args[1:],timeout)
        else:
            require(args==['node',str(ROOT/'deploy/read-cloud-for-release.mjs')],'Command not allowed')
            p=subprocess.run(args,cwd=ROOT,input=stdin,capture_output=True,text=True,encoding='utf-8',timeout=timeout)
        require(p.returncode==0,'Operator read command unavailable');return p.stdout.strip()
    def request(self,url,**kwargs):
        if kwargs.get('method','GET')=='PATCH':
            require_claim(self.stage_claim_token,'execute')
            callback=kwargs.get('pre_send');require(callable(callback),'Missing pre-send callback')
            def recorded_send():
                callback()
                require_claim(self.stage_claim_token,'execute')
                # Crash-safe marker before any possible network send; watchdog
                # cannot reopen the public service from a stale false snapshot.
                save('activation-send-intent.json',{'observedAt':NOW().isoformat(),'service':TARGET['service'],'outcome':'MAY_SEND_UNTIL_AUTHORITATIVELY_SETTLED','automaticPublicRestorationAllowed':False})
            kwargs['pre_send']=recorded_send
        return super().request(url,**kwargs)
    def record_activation_operation(self,target,op):
        super().record_activation_operation(target,op)
        save('activation-operation.json',{'name':self.activation_operation,'settled':self.activation_operation_settled,'errorCode':(op.get('error') or {}).get('code'),'observedAt':NOW().isoformat()})
def settle_ingress(phase,attempt_id):
    _,journals=coordination();record=journals.require_receipt(phase,attempt_id);name=record['operationName']
    for _ in range(75):
        operation=m.get('https://run.googleapis.com/v2/'+name)
        if operation.get('done'):
            succeeded=not operation.get('error') and operation.get('response',{}).get('name')==SERVICE
            journals.settle(phase,attempt_id,succeeded=succeeded)
            require(succeeded,'Ingress operation failed/unbound')
            return {'name':name,'done':True,'phase':phase,'attemptId':attempt_id,'observedAt':NOW().isoformat()}
        time.sleep(2)
    raise ValueError('Ingress operation unsettled; no automatic PATCH retry')
def enter_from_collector(value,original_signature,stage_token):
    window();require_claim(stage_token,'collect');require(value=='INGRESS_TRAFFIC_INTERNAL_ONLY','Entry scope only')
    current=get_service();m.verify(current,original_signature);require(current['ingress']=='INGRESS_TRAFFIC_ALL','Entry baseline changed')
    _,journals=coordination();attempt=journals.begin('entry')
    require_claim(stage_token,'collect')
    r=m.api(m.URL+'?updateMask=ingress','PATCH',{'name':SERVICE,'etag':current['etag'],'ingress':value})
    require(r['http']==200,'Entry outcome unverified; no retry')
    journals.receipt('entry',attempt,r['data']['name']);result=settle_ingress('entry',attempt)
    current=get_service();m.verify(current,original_signature);require(current['ingress']==value,'Entry not observed')
    save('ingress-enter.json',dict(result,before='INGRESS_TRAFFIC_ALL',after=value,service=m.project(current)))
    return current
def restore():
    window()
    with stage_claim('restore') as token:return _restore(token)
def _restore(token):
    require_claim(token,'restore')
    require(not (OUT/'window-restored.json').exists(),'Already restored; no repeated action')
    before=load('service-baseline.json')
    if (OUT/'activation-attempt.json').exists():
        attempt=load('activation-attempt.json');state=load('execution-stage.json') if (OUT/'execution-stage.json').exists() else {}
        require(state.get('stageClaimId')==attempt.get('stageClaimId') and state.get('state') in ('SUCCEEDED','STOPPED_BEFORE_SEND'),'Execution active/unknown; no public restoration')
    _,journals=coordination()
    for phase in ('entry','restoration'):
        if journals.exists(phase):
            record=journals.require_receipt(phase)
            if record['state']!='SETTLED':settle_ingress(phase,record['attemptId'])
    current=get_service();intent=(OUT/'activation-send-intent.json').exists()
    result=load('activation-result.json')['result'] if (OUT/'activation-result.json').exists() else None
    operation=load('activation-operation.json') if (OUT/'activation-operation.json').exists() else None
    post=load('post-activation-service.json') if (OUT/'post-activation-service.json').exists() else None
    bound_signature=restoration_baseline(before,current,intent=intent,result=result,operation=operation,post_activation=post)
    if current['ingress']=='INGRESS_TRAFFIC_INTERNAL_ONLY':
        window();require_claim(token,'restore')
        require(not journals.exists('restoration'),'Existing restoration attempt cannot dispatch a second PATCH')
        attempt=journals.begin('restoration')
        r=m.api(m.URL+'?updateMask=ingress','PATCH',{'name':SERVICE,'etag':current['etag'],'ingress':'INGRESS_TRAFFIC_ALL'})
        require(r['http']==200,'Ingress restore outcome unknown; inspect exact operation')
        journals.receipt('restoration',attempt,r['data']['name']);settle_ingress('restoration',attempt)
        current=get_service();stable(current)
        require(signature(current)==bound_signature and current['ingress']=='INGRESS_TRAFFIC_ALL','Restoration drift')
    rows=[]
    for host in current.get('urls',[current['uri']]):
        for path in ('/events','/ready'):
            try:
                with urllib.request.build_opener(m.NoRedirect()).open(host+path,timeout=15) as response:status=response.status
            except urllib.error.HTTPError as e:status=e.code
            rows.append({'url':host+path,'status':status,'observedAt':NOW().isoformat()})
    save('http-restored.json',rows)
    require(all(r['status']==200 for r in rows),'Restored HTTP checks failed')
    save('window-restored.json',{'observedAt':NOW().isoformat(),'publicIngressRestored':True,'serviceUid':current['uid'],'revision':current['latestReadyRevision'],'traffic':current['trafficStatuses'],'configurationSignature':signature(current),'lifecycle':flag(current)=='true','activationExecuted':intent,'http200Checks':len(rows)})
    return load('window-restored.json')
