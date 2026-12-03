"""Scoped channel snapshot. GET only; no SQL, secrets, policy changes or run dispatch."""
import concurrent.futures, datetime, json, pathlib, subprocess, sys, urllib.error, urllib.parse, urllib.request
ROOT=pathlib.Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT.parent/'release107-candidate-20261202'))
from cloud_access import token,NoRedirect,PROJECT,REGION,NUMBER
_auth=json.loads((ROOT/'activation-live-20261203/user-authorization.json').read_text());assert _auth['state']=='APPROVED_MAINTENANCE_ONLY'
assert datetime.datetime.fromisoformat(_auth['windowStart'])<=datetime.datetime.now(datetime.timezone.utc)<datetime.datetime.fromisoformat(_auth['windowEnd'])
NOW=lambda:datetime.datetime.now(datetime.timezone.utc).isoformat()
try: ACCESS=token()
except Exception: ACCESS=None

def listing(url,key):
    rows=[]; page=None; statuses=[]; start=NOW()
    for _ in range(20):
        target=url+('&' if '?' in url else '?')+'pageToken='+urllib.parse.quote(page) if page else url
        if ACCESS is None:return {'http':None,'error':'OPERATOR_LOGIN_REQUIRED','observedAt':start,'paginationComplete':False,'items':[]}
        request=urllib.request.Request(target,headers={'Authorization':'Bearer '+ACCESS},method='GET')
        try:
            with urllib.request.build_opener(NoRedirect()).open(request,timeout=35) as response:
                data=json.load(response);statuses.append(response.status)
        except urllib.error.HTTPError as error:return {'http':error.code,'observedAt':start,'paginationComplete':False,'items':rows}
        except Exception as error:return {'http':None,'errorType':type(error).__name__,'observedAt':start,'paginationComplete':False,'items':rows}
        rows.extend(data.get(key,[]) if key else [data]);page=data.get('nextPageToken')
        if not page:break
    return {'http':statuses[-1] if statuses else None,'observedAt':start,'paginationComplete':not bool(page),'items':rows}

base=f'https://run.googleapis.com/v2/projects/{PROJECT}/locations/{REGION}'
queries={
 'service':(base+'/services/gather',None),
 'jobs':(base+'/jobs?pageSize=100','jobs'),
 'revisions':(base+'/services/gather/revisions?pageSize=100','revisions'),
 'runOperations':(base+'/operations?pageSize=100','operations'),
 'sqlOperations':(f'https://sqladmin.googleapis.com/sql/v1beta4/projects/{PROJECT}/operations?instance=gather-pg&maxResults=100','items'),
 'schedulerApi':(f'https://serviceusage.googleapis.com/v1/projects/{NUMBER}/services/cloudscheduler.googleapis.com',None),
 'buildsGlobal':(f'https://cloudbuild.googleapis.com/v1/projects/{PROJECT}/locations/global/builds?pageSize=100','builds'),
 'buildsRegional':(f'https://cloudbuild.googleapis.com/v1/projects/{PROJECT}/locations/{REGION}/builds?pageSize=100','builds'),
 'triggersGlobal':(f'https://cloudbuild.googleapis.com/v1/projects/{PROJECT}/locations/global/triggers?pageSize=100','triggers'),
 'triggersRegional':(f'https://cloudbuild.googleapis.com/v1/projects/{PROJECT}/locations/{REGION}/triggers?pageSize=100','triggers'),
}
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
    futures={pool.submit(listing,*args):name for name,args in queries.items()}
    raw={futures[f]:f.result() for f in concurrent.futures.as_completed(futures)}

def container(c):
    return {'image':c.get('image'),'secretReferences':[{'variable':x.get('name'),'reference':x['valueSource'].get('secretKeyRef')} for x in c.get('env',[]) if 'valueSource' in x],
      'lifecycleFlags':[{'name':x.get('name'),'value':x.get('value')} for x in c.get('env',[]) if 'LIFECYCLE' in x.get('name','').upper()]}

result={'observedAt':NOW(),'project':PROJECT,'region':REGION,'mode':'READ_ONLY_CHANNEL_INVENTORY_NOT_CURRENT_PROOF','channels':{},'limitations':['Point-in-time metadata only; not a freeze or proof of no future writes.','No secret payload, SQL session queries, inherited IAM re-evaluation or historical UAT/fence rerun.','Cloud Shell, human intent and external/other-machine writers require individual confirmation.']}
for name,res in raw.items():
    meta={k:v for k,v in res.items() if k!='items'};items=res['items']
    if name=='service':
        meta['items']=[{'name':x.get('name'),'uid':x.get('uid'),'reconciling':x.get('reconciling'),'ingress':x.get('ingress'),'traffic':x.get('traffic'),'trafficStatuses':x.get('trafficStatuses'),'serviceAccount':x.get('template',{}).get('serviceAccount'),'containers':[container(c) for c in x.get('template',{}).get('containers',[])]} for x in items]
    elif name=='jobs':
        meta['items']=[{'name':x.get('name'),'reconciling':x.get('reconciling'),'latestCreatedExecution':x.get('latestCreatedExecution'),'serviceAccount':x.get('template',{}).get('template',{}).get('serviceAccount'),'containers':[container(c) for c in x.get('template',{}).get('template',{}).get('containers',[])]} for x in items]
    elif name=='revisions':meta['items']=[{'name':x.get('name'),'createTime':x.get('createTime'),'serviceAccount':x.get('serviceAccount')} for x in items]
    elif name=='schedulerApi':meta['items']=[{'name':x.get('name'),'state':x.get('state')} for x in items]
    elif name=='runOperations':meta.update(totalObserved=len(items),active=[{'name':x.get('name'),'done':x.get('done',False),'metadataType':x.get('metadata',{}).get('@type')} for x in items if not x.get('done',False)])
    elif name=='sqlOperations':meta.update(totalObserved=len(items),active=[{k:x.get(k) for k in ('name','status','operationType','targetId','insertTime','startTime','user')} for x in items if x.get('status')!='DONE'])
    elif name.startswith('builds'):meta.update(totalObserved=len(items),active=[{k:x.get(k) for k in ('id','status','createTime','startTime','serviceAccount','buildTriggerId')} for x in items if x.get('status') in ('PENDING','QUEUED','WORKING','STATUS_UNKNOWN')])
    elif name.startswith('triggers'):meta['items']=[{k:x.get(k) for k in ('id','name','disabled','serviceAccount')} for x in items]
    result['channels'][name]=meta

# Enumerate executions independently, rather than assuming latest execution is the only one running.
jobs=raw['jobs']['items']; executions={}
with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
    pending={pool.submit(listing,'https://run.googleapis.com/v2/'+job['name']+'/executions?pageSize=100','executions'):job['name'] for job in jobs}
    for f in concurrent.futures.as_completed(pending):
        r=f.result();items=r.pop('items');r['totalObserved']=len(items)
        r['active']=[{k:x.get(k) for k in ('name','createTime','startTime','completionTime','runningCount','pendingCount','reconciling','conditions')} for x in items if not x.get('completionTime') or x.get('runningCount',0)>0]
        r['latest']= [{k:x.get(k) for k in ('name','startTime','completionTime')} for x in sorted(items,key=lambda x:x.get('createTime',''),reverse=True)[:1]]
        executions[pending[f]]=r
result['channels']['jobExecutions']=executions

GH='C:/Program Files/GitHub CLI/gh.exe'
def gh_json(args):
    p=subprocess.run([GH,*args],capture_output=True,text=True,encoding='utf-8',timeout=50)
    return {'ok':p.returncode==0,'data':json.loads(p.stdout) if p.returncode==0 else None}
statuses=('queued','in_progress','waiting','pending','requested')
actions={}
for status in statuses:
    r=gh_json(['api','--paginate','--slurp',f'repos/PhraewaS/event-system/actions/runs?status={status}&per_page=100'])
    actions[status]={'ok':r['ok'],'items':[{k:x.get(k) for k in ('id','name','path','status','conclusion','event','head_branch','head_sha','html_url','created_at','updated_at')} for page in r['data'] for x in page.get('workflow_runs',[])] if r['ok'] else []}
result['channels']['githubRuns']=actions
wf=gh_json(['api','repos/PhraewaS/event-system/actions/workflows?per_page=100'])
result['channels']['githubWorkflows']={'ok':wf['ok'],'items':[{k:x.get(k) for k in ('id','name','path','state')} for x in wf['data'].get('workflows',[])] if wf['ok'] else []}
(ROOT/'activation-live-20261203/writer-channels-live.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'observedAt':result['observedAt'],'cloudRequests':{k:{'http':v.get('http'),'complete':v.get('paginationComplete')} for k,v in result['channels'].items() if k not in ('jobExecutions','githubRuns','githubWorkflows')},'activeGithubCounts':{k:len(v['items']) if v['ok'] else None for k,v in actions.items()},'output':'writer-channels-live-20261203.json','mutations':False}))
