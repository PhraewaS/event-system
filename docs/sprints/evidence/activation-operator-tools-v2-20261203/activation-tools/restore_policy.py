"""Pure restoration policy. No authentication, network, SQL or side effects."""
import copy,hashlib,json
SERVICE='projects/cpe334-omega-3/locations/asia-southeast1/services/gather'
UID='cfc807f4-7b0e-4bc4-9f35-c1d5a3d3f39d'
FLAG='REGISTRATION_LIFECYCLE_WRITES_ENABLED'
def require(value,message):
    if not value:raise ValueError(message)
def canonical_hash(value):
    return 'sha256:'+hashlib.sha256(json.dumps(value,sort_keys=True,separators=(',',':'),ensure_ascii=False,allow_nan=False).encode()).hexdigest()
def signature(s):
    return canonical_hash({k:s.get(k) for k in ('name','uid','template','traffic','trafficStatuses','latestCreatedRevision','latestReadyRevision','uri','urls')})
def revision(value):
    return value if isinstance(value,str) and value.startswith(SERVICE+'/revisions/') else SERVICE+'/revisions/'+str(value)
def flag(s):
    rows=[e for e in s['template']['containers'][0].get('env',[]) if e.get('name')==FLAG]
    require(len(rows)==1 and 'valueSource' not in rows[0] and rows[0].get('value') in ('false','true'),'Invalid lifecycle flag')
    return rows[0]['value']
def stable(s):
    require(s.get('name')==SERVICE and s.get('uid')==UID,'Wrong service identity')
    require(not s.get('reconciling',False) and s.get('generation')==s.get('observedGeneration') and s.get('terminalCondition',{}).get('state')=='CONDITION_SUCCEEDED','Service not settled')
    require(revision(s.get('latestCreatedRevision'))==revision(s.get('latestReadyRevision')),'Revision not ready')
    for name in ('traffic','trafficStatuses'):
        rows=s.get(name,[])
        require(len(rows)==1 and rows[0].get('percent')==100 and not rows[0].get('tag'),'Traffic/tag drift')
    require(revision(s['trafficStatuses'][0].get('revision'))==revision(s.get('latestReadyRevision')),'Serving revision mismatch')
    require(s.get('ingress') in ('INGRESS_TRAFFIC_INTERNAL_ONLY','INGRESS_TRAFFIC_ALL'),'Unexpected ingress')
def same_template_except_lifecycle(before,after):
    expected=copy.deepcopy(before['template']);actual=copy.deepcopy(after['template'])
    expected.pop('revision',None);actual.pop('revision',None)
    rows=[e for e in expected['containers'][0]['env'] if e.get('name')==FLAG]
    require(len(rows)==1 and rows[0].get('value')=='false','Baseline not disabled')
    rows[0]['value']='true'
    require(expected==actual,'Unapproved template/image/identity/secret change')
def verify_activation_snapshot(before,current,result,operation):
    stable(before);stable(current)
    require(result.get('decision')=='activation_verified' and result.get('activationExecuted') is True,'Activation not verified')
    require(operation and operation.get('settled') is True and operation.get('errorCode') in (None,0),'Exact operation not successful/settled')
    require(isinstance(operation.get('name'),str) and operation['name'].startswith('projects/cpe334-omega-3/locations/asia-southeast1/operations/') and len(operation['name'].split('/'))==6,'Wrong operation scope')
    require(flag(current)=='true','Enabled revision not observed')
    require(revision(current.get('latestReadyRevision'))==result.get('revision') and result['revision']!=revision(before.get('latestReadyRevision')),'Unexpected new revision')
    require(current['traffic']==[{'type':'TRAFFIC_TARGET_ALLOCATION_TYPE_LATEST','percent':100}],'Unexpected traffic allocation')
    same_template_except_lifecycle(before,current)
    require(current.get('urls')==before.get('urls') and current.get('uri')==before.get('uri'),'Route inventory changed')
def restoration_baseline(before,current,*,intent=False,result=None,operation=None,post_activation=None):
    """Unknown send never permits public access, even if old flag still looks false."""
    stable(current)
    if not intent:
        require(flag(before)=='false' and flag(current)=='false' and signature(current)==signature(before),'Pre-send baseline drift')
        return signature(before)
    require(result is not None and post_activation is not None,'Possible send without verified result: retain maintenance')
    verify_activation_snapshot(before,post_activation,result,operation)
    require(signature(current)==signature(post_activation),'Post-activation configuration drift')
    return signature(post_activation)
