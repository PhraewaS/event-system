"""Operator adapter around accepted core; imports never authenticate or mutate."""
import datetime,importlib.util,json,pathlib,subprocess,sys,time,urllib.error,urllib.request
from restore_policy import *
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
class OperatorClient(m.GoogleLiveReleaseClient):
    """Credential routing only; all proof/lock/PATCH/recovery checks remain core."""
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
            callback=kwargs.get('pre_send');require(callable(callback),'Missing pre-send callback')
            def recorded_send():
                callback()
                # Crash-safe marker before any possible network send; watchdog
                # cannot reopen the public service from a stale false snapshot.
                save('activation-send-intent.json',{'observedAt':NOW().isoformat(),'service':TARGET['service'],'outcome':'MAY_SEND_UNTIL_AUTHORITATIVELY_SETTLED','automaticPublicRestorationAllowed':False})
            kwargs['pre_send']=recorded_send
        return super().request(url,**kwargs)
    def record_activation_operation(self,target,op):
        super().record_activation_operation(target,op)
        save('activation-operation.json',{'name':self.activation_operation,'settled':self.activation_operation_settled,'errorCode':(op.get('error') or {}).get('code'),'observedAt':NOW().isoformat()})
def settle_ingress(operation):
    name=operation['name'];require(name.startswith('projects/cpe334-omega-3/locations/asia-southeast1/operations/') and len(name.split('/'))==6,'Wrong ingress operation')
    save('restoration-pending-operation.json',{'name':name,'settled':False})
    for _ in range(75):
        if operation.get('done'):
            require(not operation.get('error') and operation.get('response',{}).get('name')==SERVICE,'Ingress operation failed/unbound')
            save('restoration-pending-operation.json',{'name':name,'settled':True});return
        time.sleep(2);operation=m.get('https://run.googleapis.com/v2/'+name)
    raise ValueError('Ingress operation unsettled; no automatic PATCH retry')
def restore():
    window()
    require(not (OUT/'window-restored.json').exists(),'Already restored; no repeated action')
    before=load('service-baseline.json')
    if (OUT/'ingress-send-intent.json').exists() and load('ingress-send-intent.json').get('state')=='MAY_SEND':
        require((OUT/'pending-operation.json').exists(),'Entry PATCH may have started without receipt: no automatic restoration')
    if (OUT/'restoration-send-intent.json').exists() and load('restoration-send-intent.json').get('state')=='MAY_SEND':
        require((OUT/'restoration-pending-operation.json').exists(),'Restoration PATCH outcome unknown: no second PATCH')
    # Settle an exact outstanding entry/restoration operation before observing
    # a baseline. Never infer operation settlement from ingress alone.
    for filename in ('pending-operation.json','restoration-pending-operation.json'):
        if (OUT/filename).exists():
            op=load(filename)
            if op.get('settled') is False:settle_ingress(m.get('https://run.googleapis.com/v2/'+op['name']))
    current=get_service();intent=(OUT/'activation-send-intent.json').exists()
    result=load('activation-result.json')['result'] if (OUT/'activation-result.json').exists() else None
    operation=load('activation-operation.json') if (OUT/'activation-operation.json').exists() else None
    post=load('post-activation-service.json') if (OUT/'post-activation-service.json').exists() else None
    bound_signature=restoration_baseline(before,current,intent=intent,result=result,operation=operation,post_activation=post)
    if current['ingress']=='INGRESS_TRAFFIC_INTERNAL_ONLY':
        window()
        save('restoration-send-intent.json',{'state':'MAY_SEND','observedAt':NOW().isoformat()})
        r=m.api(m.URL+'?updateMask=ingress','PATCH',{'name':SERVICE,'etag':current['etag'],'ingress':'INGRESS_TRAFFIC_ALL'})
        require(r['http']==200,'Ingress restore outcome unknown; inspect exact operation')
        settle_ingress(r['data']);current=get_service();stable(current)
        save('restoration-send-intent.json',{'state':'SETTLED','observedAt':NOW().isoformat()})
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
