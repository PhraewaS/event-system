"""Explicitly authorized ingress-only window + accepted SELECT-only observations.
No check-only/gate/activation/write-freeze/SQL-write capability is invoked here.
"""
import datetime,hashlib,json,logging,os,pathlib,subprocess,sys,time,urllib.error,urllib.parse,urllib.request
BASE=pathlib.Path(__file__).resolve().parent
OUT=BASE/'actual-window-2145-20261203';OUT.mkdir(exist_ok=True)
ROOT=BASE.parents[2]/'gather-release107-gate'
sys.path.insert(0,str(BASE.parent/'release107-candidate-20261202'))
from cloud_access import api,token,gcloud,NoRedirect
sys.path.insert(0,str(pathlib.Path(os.environ['LOCALAPPDATA'])/'GatherGcpPrep/connector-deps'))
sys.path.insert(0,str(ROOT/'deploy'))
from live_release_client import GoogleLiveReleaseClient
from verify_credential_fence import canonical_hash
logging.disable(logging.CRITICAL)
UTC=datetime.timezone.utc
START=datetime.datetime.fromisoformat('2026-12-03T21:45:00+07:00');END=datetime.datetime.fromisoformat('2026-12-03T22:30:00+07:00')
TARGET=json.loads((BASE.parent/'release107-activation-preparation-20261202/expected-target.json').read_text(encoding='utf-8'))
SERVICE=TARGET['service'];URL='https://run.googleapis.com/v2/'+SERVICE
UID='cfc807f4-7b0e-4bc4-9f35-c1d5a3d3f39d'
NOW=lambda:datetime.datetime.now(UTC)
def save(name,value):(OUT/name).write_text(json.dumps(value,ensure_ascii=False,indent=2,default=str)+'\n',encoding='utf-8')
def get(url):
 r=api(url);assert r['http']==200,'GET_REJECTED';return r['data']
def signature(s):return canonical_hash({k:s.get(k) for k in ('name','uid','template','traffic','trafficStatuses','latestCreatedRevision','latestReadyRevision','uri','urls')})
def project(s):return {k:s.get(k) for k in ('name','uid','ingress','etag','generation','observedGeneration','latestReadyRevision','traffic','trafficStatuses','uri','urls')}|{'templateHash':canonical_hash(s['template']),'signature':signature(s),'observedAt':NOW().isoformat()}
def verify(s,original_signature=None):
 assert s['name']==SERVICE and s['uid']==UID
 assert s['latestReadyRevision']==TARGET['pre_activation_revision'] and not s.get('reconciling',False)
 assert s['generation']==s['observedGeneration'] and s['terminalCondition']['state']=='CONDITION_SUCCEEDED'
 flags={x['name']:x for x in s['template']['containers'][0]['env']}
 assert flags['REGISTRATION_LIFECYCLE_WRITES_ENABLED']['value']=='false'
 assert s['template']['serviceAccount']==TARGET['runtime_service_account']
 for field in ('traffic','trafficStatuses'):
  assert len(s[field])==1 and s[field][0]['percent']==100 and not s[field][0].get('tag')
  assert s[field][0]['revision']=='gather-00016-wvx'
 if original_signature:assert signature(s)==original_signature,'UNRELATED_CONFIGURATION_DRIFT'
def settle(op):
 name=op['name'];assert name.startswith('projects/cpe334-omega-3/locations/asia-southeast1/operations/') and len(name.split('/'))==6
 save('pending-operation.json',{'name':name,'settled':False,'observedAt':NOW().isoformat()})
 for _ in range(75):
  if op.get('done'):
   assert not op.get('error'),'OPERATION_FAILED'
   assert op.get('response',{}).get('name')==SERVICE
   save('pending-operation.json',{'name':name,'settled':True,'observedAt':NOW().isoformat()})
   return {'name':name,'done':True,'observedAt':NOW().isoformat()}
  time.sleep(2);op=get('https://run.googleapis.com/v2/'+name)
 raise RuntimeError('EXACT_OPERATION_UNRESOLVED')
def ingress(value,original_signature):
 assert START<=NOW()<END,'OUTSIDE_APPROVED_WINDOW'
 s=get(URL);verify(s,original_signature)
 assert s['ingress'] in ('INGRESS_TRAFFIC_ALL','INGRESS_TRAFFIC_INTERNAL_ONLY')
 before=s['ingress']
 assert before!=value,'ALREADY_AT_TARGET_NO_REPEAT_PATCH'
 r=api(URL+'?updateMask=ingress','PATCH',{'name':SERVICE,'etag':s['etag'],'ingress':value})
 if r['http']!=200:raise RuntimeError('INGRESS_PATCH_REJECTED_OR_UNKNOWN')
 result=settle(r['data']);s=get(URL);verify(s,original_signature);assert s['ingress']==value
 result.update(before=before,after=value,service=project(s));save('ingress-enter.json' if value.endswith('INTERNAL_ONLY') else 'ingress-restored.json',result)
 return s
def probe(service,blocked):
 rows=[]
 for host in service.get('urls',[service['uri']]):
  for path in ('/events','/ready'):
   try:
    with urllib.request.build_opener(NoRedirect()).open(host+path,timeout=15) as response:status=response.status
   except urllib.error.HTTPError as error:status=error.code
   rows.append({'url':host+path,'status':status,'observedAt':NOW().isoformat()})
 save('http-maintenance.json' if blocked else 'http-restored.json',rows)
 assert all(x['status'] in ((403,404) if blocked else (200,)) for x in rows),'PUBLIC_ROUTE_PROBE_MISMATCH'
def clean_source():
 cmd=['git','-c','safe.directory='+str(ROOT),'-C',str(ROOT)]
 assert subprocess.check_output(cmd+['rev-parse','HEAD'],text=True).strip()==TARGET['image_sha']
 assert not subprocess.check_output(cmd+['status','--porcelain'],text=True).strip()
class ReadOnlyClient(GoogleLiveReleaseClient):
 def token(self):return token()
 def command(self,args,*,stdin=None,timeout=30):
  if args[0] in ('gcloud','gcloud.cmd'):
   assert args[1:5]==['artifacts','docker','images','describe'];p=gcloud(args[1:],timeout)
  else:
   assert args==['node',str(ROOT/'deploy/read-cloud-for-release.mjs')]
   p=subprocess.run(args,cwd=ROOT,input=stdin,capture_output=True,text=True,encoding='utf-8',timeout=timeout)
  if p.returncode:raise ValueError('READ_ONLY_COMMAND_UNAVAILABLE')
  return p.stdout.strip()
 def request(self,url,**kwargs):
  assert kwargs.get('method','GET')=='GET','NO_CLIENT_MUTATION_ALLOWED'
  return super().request(url,**kwargs)
 def write_freeze(self,*a,**k):raise ValueError('NO_BARRIER_AUTHORIZED')
 def conditional_activate(self,*a,**k):raise ValueError('NO_ACTIVATION_AUTHORIZED')

def capture_full_config():
 script=(BASE.parent/'release107-promotion-20261202/capture-config.mjs').read_text(encoding='utf-8')
 # Keep accepted reader and canonicalization, but write today's observations separately.
 script=script.replace("const root=new URL('../../../gather-release107-gate/deploy/',import.meta.url);",'const root=new URL('+json.dumps((ROOT/'deploy').as_uri()+'/')+');')
 (OUT/'capture-config.mjs').write_text(script,encoding='utf-8')
 p=subprocess.run(['node',str(OUT/'capture-config.mjs')],input=json.dumps({'expected':TARGET,'accessToken':token()}),capture_output=True,text=True,encoding='utf-8',timeout=120)
 assert p.returncode==0,'ACCEPTED_CONFIG_EXPORT_UNAVAILABLE'

def collect():
 assert START<=NOW()<END-datetime.timedelta(minutes=12),'INSUFFICIENT_APPROVED_WINDOW'
 assert not (OUT/'service-before.json').exists(),'WINDOW_ALREADY_STARTED_NO_REPLAY'
 auth=json.loads((OUT/'user-authorization.json').read_text())
 assert auth['state']=='APPROVED_MAINTENANCE_ONLY'
 readiness=json.loads((OUT/'reviewer-readiness.json').read_text())
 assert readiness['confirmedByUser'] and readiness['reviewer']=='PhraewaS'
 assert auth['approvedBackupId']=='1796266800000' and auth['backupExposureAccepted'] is True
 assert auth['windowStart']==START.isoformat() and auth['windowEnd']==END.isoformat()
 assert auth['checkOnlyAuthorization'] is False and auth['activationAuthorization'] is False
 assert auth['approvedIngressEntryAndRestoration'] is True
 assert readiness['windowStart']==START.isoformat() and readiness['windowEnd']==END.isoformat()
 clean_source();baseline=get(URL);verify(baseline);assert baseline['ingress']=='INGRESS_TRAFFIC_ALL'
 with ReadOnlyClient() as client:
  before=client.cloud_configuration(TARGET);assert before['cloudFieldsMatch'] is True and before['releaseActivationAllowed'] is False
  save('config-before-maintenance.json',before)
 save('service-before.json',project(baseline));save('expected-target.json',TARGET);save('user-authorization.json',auth);save('reviewer-readiness.json',readiness)
 try:
  service=ingress('INGRESS_TRAFFIC_INTERNAL_ONLY',signature(baseline));probe(service,True)
  policy=json.loads((BASE/'maintenance-policy.PROPOSED.json').read_text());save('maintenance-policy.json',policy)
  with ReadOnlyClient() as client:
   save('maintenance-observation.json',client.external_maintenance(TARGET,policy))
   profile=client.sql_configuration(TARGET);save('current-sql-profile.json',{'observedAt':NOW().isoformat(),'profile':profile})
   assert profile['replacementProfilesVerified'] is True and profile['oldSessionCount']==0 and profile['oldMemberships']==[],'SQL_PROFILE_PREREQUISITE_FAILED'
   history=json.loads((BASE.parent/'release107-activation-preparation-20261202/workflow-history-v2.json').read_text())
   ids=history['body']['registrationIdsAfter'];persistence=client.registration_persistence(TARGET,ids)
   save('current-registration-persistence.json',{'observedAt':NOW().isoformat(),**persistence});assert set(ids)==set(persistence['presentIds'])
   save('image-digest.json',{'observedAt':NOW().isoformat(),'digest':client.image_digest(TARGET)})
   with client.connection(TARGET,'runtime') as cur:
    cur.execute('BEGIN READ ONLY')
    cur.execute("SELECT current_setting('transaction_read_only'),current_database(),session_user,current_user");identity=list(cur.fetchone());assert identity[0]=='on'
    cur.execute("SELECT count(*) FROM (SELECT r.event_id FROM public.registrations r JOIN public.events e ON e.id=r.event_id WHERE r.status='ACTIVE' GROUP BY r.event_id,e.capacity HAVING count(*)>e.capacity) x");capacity=cur.fetchone()[0]
    cur.execute("SELECT count(*) FROM (SELECT participant_id,event_id FROM public.registrations WHERE status='ACTIVE' GROUP BY participant_id,event_id HAVING count(*)>1) x");duplicates=cur.fetchone()[0]
    cur.execute("SELECT count(*) FROM public.registrations WHERE (checked_in_at IS NULL) <> (checked_in_by IS NULL) OR (status='CANCELLED' AND checked_in_at IS NOT NULL)");attendance=cur.fetchone()[0]
    cur.execute('ROLLBACK')
   save('current-sql-invariants.json',{'observedAt':NOW().isoformat(),'readOnlyIdentity':identity,'overCapacityCount':capacity,'duplicateActiveCount':duplicates,'invalidAttendanceCount':attendance});assert capacity==duplicates==attendance==0
   backup=get('https://sqladmin.googleapis.com/sql/v1beta4/projects/cpe334-omega-3/instances/gather-pg/backupRuns/1796266800000')
   save('current-backup.json',{'observedAt':NOW().isoformat(),'metadata':{k:backup.get(k) for k in ('id','instance','status','type','startTime','endTime','databaseVersion','location')},'restoreTested':False,'backupCreated':False,'scope':'Existing backup1796266800000; user accepted conservative post-backup exposure and untested restore; no restore approval.'});assert str(backup['id'])=='1796266800000' and backup['instance']=='gather-pg' and backup['status']=='SUCCESSFUL'
   capture_full_config()
   save('maintenance-final-observation.json',client.external_maintenance(TARGET,policy))
  save('collection-result.json',{'collectedAt':NOW().isoformat(),'status':'OBSERVATIONS_COLLECTED_PENDING_INDEPENDENT_ACTUAL_REVIEW','maintenanceActive':True,'lifecycle':False,'checkOnlyRun':False,'activationRun':False,'databaseMutations':False,'sessionsTerminated':False,'locksAcquired':False,'automaticPassChecksNotCreated':True,'windowEnd':END.isoformat()})
  print('CURRENT_OBSERVATIONS_COLLECTED_MAINTENANCE_ACTIVE_RESTORE_REQUIRED_BEFORE_2230',flush=True)
 except BaseException as error:
  save('collection-error.json',{'observedAt':NOW().isoformat(),'errorType':type(error).__name__,'credentialsPrinted':False})
  try:restore()
  except BaseException as cleanup:save('restore-required.json',{'observedAt':NOW().isoformat(),'errorType':type(cleanup).__name__,'action':'Inspect exact pending operation and baseline; do not retry PATCH blindly.'})
  raise
def restore():
 before=json.loads((OUT/'service-before.json').read_text())
 if (OUT/'pending-operation.json').exists():
  pending=json.loads((OUT/'pending-operation.json').read_text())
  if not pending['settled']:settle(get('https://run.googleapis.com/v2/'+pending['name']))
 service=get(URL);verify(service,before['signature'])
 if service['ingress']=='INGRESS_TRAFFIC_INTERNAL_ONLY':service=ingress('INGRESS_TRAFFIC_ALL',before['signature'])
 else:assert service['ingress']=='INGRESS_TRAFFIC_ALL'
 probe(service,False)
 save('window-restored.json',{'observedAt':NOW().isoformat(),'publicIngressRestored':True,'service':project(service),'lifecycle':False,'checkOnlyRun':(OUT/'check-only-result.json').exists(),'checkOnlyRunByRestoration':False,'activationRun':False})
 print('PUBLIC_INGRESS_RESTORED_LIFECYCLE_FALSE',flush=True)
if __name__=='__main__':
 try:
  assert sys.argv[1] in ('collect','restore')
  collect() if sys.argv[1]=='collect' else restore()
 except BaseException as error:
  print(json.dumps({'stopped':True,'errorType':type(error).__name__,'credentialsPrinted':False}),flush=True);sys.exit(1)
