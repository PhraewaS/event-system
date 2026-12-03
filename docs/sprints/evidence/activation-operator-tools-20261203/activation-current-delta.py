"""Bounded current-window metadata only. No payload, SQL or mutation."""
import datetime,json,pathlib,sys,urllib.parse
B=pathlib.Path(__file__).resolve().parent;O=B/'activation-live-20261203'
sys.path.insert(0,str(B.parent/'release107-candidate-20261202'))
from cloud_access import api
now=lambda:datetime.datetime.now(datetime.timezone.utc).isoformat()
_auth=json.loads((O/'user-authorization.json').read_text());assert _auth['state']=='APPROVED_MAINTENANCE_ONLY'
assert datetime.datetime.fromisoformat(_auth['windowStart'])<=datetime.datetime.now(datetime.timezone.utc)<datetime.datetime.fromisoformat(_auth['windowEnd'])
def save(n,v):(O/n).write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
cutoff=now();groups=[]
services=['run.googleapis.com','cloudsql.googleapis.com','secretmanager.googleapis.com','iam.googleapis.com','cloudresourcemanager.googleapis.com','serviceusage.googleapis.com','cloudscheduler.googleapis.com','cloudbuild.googleapis.com','artifactregistry.googleapis.com','iamcredentials.googleapis.com','sts.googleapis.com']
for label,start,selected in [('general','2026-12-03T14:46:40.586357+00:00',services),('pubsub-eventarc','2026-12-03T14:46:40.586357+00:00',['pubsub.googleapis.com','eventarc.googleapis.com'])]:
    condition=' OR '.join('protoPayload.serviceName='+json.dumps(s) for s in selected)
    filt='timestamp>='+json.dumps(start)+' AND timestamp<='+json.dumps(cutoff)+' AND (log_id("cloudaudit.googleapis.com/activity") OR log_id("cloudaudit.googleapis.com/data_access") OR log_id("cloudaudit.googleapis.com/system_event") OR log_id("cloudaudit.googleapis.com/policy")) AND ('+condition+')'
    entries=[];page=None;complete=False
    for _ in range(30):
        body={'resourceNames':['projects/cpe334-omega-3','organizations/757477937360'],'filter':filt,'orderBy':'timestamp asc','pageSize':200}
        if page:body['pageToken']=page
        r=api('https://logging.googleapis.com/v2/entries:list','POST',body)
        assert r['http']==200,'AUDIT_READ_FAILED'
        for e in r['data'].get('entries',[]):
            p=e.get('protoPayload',{});a=p.get('authenticationInfo',{})
            entries.append({'timestamp':e.get('timestamp'),'logName':e.get('logName'),'insertId':e.get('insertId'),'serviceName':p.get('serviceName'),'methodName':p.get('methodName'),'resourceName':p.get('resourceName'),'principalEmail':a.get('principalEmail'),'delegationPrincipals':[x.get('firstPartyPrincipal',{}).get('principalEmail') for x in a.get('serviceAccountDelegationInfo',[]) if x.get('firstPartyPrincipal',{}).get('principalEmail')],'statusCode':p.get('status',{}).get('code',0)})
        page=r['data'].get('nextPageToken')
        if not page:complete=True;break
    assert complete,'AUDIT_PAGINATION_INCOMPLETE'
    groups.append({'label':label,'intervalStart':start,'intervalEnd':cutoff,'collectedAt':now(),'filter':filt,'http':200,'paginationComplete':True,'resourceNames':body['resourceNames'],'entries':entries})
save('current-audit-delta.json',{'groups':groups,'scope':'Available selected-service project/organization metadata only. Retains actual query cutoffs; not every SQL write/message/token/foreign project. Combine accepted named exceptions and renewed operator/reviewer controls; no universal all-paths elimination claim.'})
meta={}
queries={
 'eventarcApi':('https://serviceusage.googleapis.com/v1/projects/297614851283/services/eventarc.googleapis.com',None),
 'sessionSecretLatest':('https://secretmanager.googleapis.com/v1/projects/cpe334-omega-3/secrets/gather-session-secret/versions/latest',None),
 'runtimeSecret':('https://secretmanager.googleapis.com/v1/projects/cpe334-omega-3/secrets/gather-runtime-database-url-v2/versions/2',None),
 'migratorSecret':('https://secretmanager.googleapis.com/v1/projects/cpe334-omega-3/secrets/gather-migrator-database-url-v2/versions/1',None),
 'pubsubTopics':('https://pubsub.googleapis.com/v1/projects/cpe334-omega-3/topics?pageSize=100','topics'),
 'pubsubSubscriptions':('https://pubsub.googleapis.com/v1/projects/cpe334-omega-3/subscriptions?pageSize=100','subscriptions')}
for label,(url,key) in queries.items():
    items=[];page=None;complete=False
    for _ in range(20):
        u=url+('&' if '?' in url else '?')+'pageToken='+urllib.parse.quote(page,safe='') if page else url
        r=api(u);assert r['http']==200,'CURRENT_METADATA_READ_FAILED_'+label
        items.extend(r['data'].get(key,[]) if key else [r['data']]);page=r['data'].get('nextPageToken')
        if not page:complete=True;break
    assert complete
    # Retain only metadata identifiers/state. No secret payload/API :access.
    meta[label]={'observedAt':now(),'http':200,'paginationComplete':complete,'items':[{k:x.get(k) for k in ('name','state','createTime','destroyTime') if k in x} for x in items]}
save('current-extra-metadata.json',meta)
print(json.dumps({'auditGroups':[{'label':g['label'],'events':len(g['entries']),'intervalEnd':g['intervalEnd']} for g in groups],'extraMetadataComplete':True,'cloudMutations':False}))
