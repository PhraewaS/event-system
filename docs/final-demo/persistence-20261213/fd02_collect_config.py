"""Collect configuration PRE/POST with the tested, read-only client. Never apply."""
import copy, datetime, hashlib, json, subprocess, sys
from pathlib import Path
from fd02_readonly_client import ReadClient, SERVICE, SERVICE_IAM, PROJECT_IAM, PROJECT_IAM_OPTIONS, SESSION, DB_VERSION, REVISIONS

BASE_HASH='fa4b2380b2e6f2f2a22bc52b1df1ee0a979d9082102b8d4a73ea1fd1938e7d64'
REQUEST_HASH='ff7ad0cd5996fbdf46fa261682e603e6a24dfc6cd595ff594a5d9394304f7ba2'
NEW_REVISION='gather-fd02-20261213-132114'
sha=lambda b:hashlib.sha256(b).hexdigest()
canonical=lambda v:json.dumps(v,sort_keys=True,separators=(',',':'),ensure_ascii=False).encode()
now=lambda:datetime.datetime.now(datetime.timezone.utc).isoformat()

def collect(client,accepted,request,mode):
    assert mode in ('pre','post')
    assert sha(request)==REQUEST_HASH
    service=client.get('service',SERVICE)
    iam=client.get('service-iam',SERVICE_IAM)
    project=client.get('project-iam',PROJECT_IAM,PROJECT_IAM_OPTIONS)
    secret=client.get('session-metadata',SESSION)
    versions=[]; page=''; seen=set()
    while True:
        from urllib.parse import urlencode
        query={'pageSize':100}
        if page:query['pageToken']=page
        data=client.get('session-versions-'+str(len(seen)+1),SESSION+'/versions?'+urlencode(query))
        versions.extend(data.get('versions',[]));page=data.get('nextPageToken','')
        if not page:break
        if page in seen:raise ValueError('Repeated metadata page token')
        seen.add(page)
    db_version=client.get('db-version2-metadata',DB_VERSION)
    revisions=[];page='';seen=set()
    while True:
        query={'limit':100}
        if page:query['continue']=page
        data=client.get('revisions-'+str(len(seen)+1),REVISIONS+'?'+urlencode(query))
        revisions.extend(data.get('items',[]));page=data.get('metadata',{}).get('continue','')
        if not page:break
        if page in seen:raise ValueError('Repeated revision page token')
        seen.add(page)
    raw_spec=copy.deepcopy(service['spec']);normalized_spec=copy.deepcopy(raw_spec)
    if mode=='post':normalized_spec['template']['metadata'].pop('name',None)
    component={'serviceAnnotations':{k:v for k,v in service['metadata'].get('annotations',{}).items() if k in ['run.googleapis.com/ingress','run.googleapis.com/maxScale']},'spec':normalized_spec,'serviceIamSha256':sha(canonical(iam)),'projectIamSha256':sha(canonical(project)),'sessionSecretResource':secret['name'],'sessionSecretCreatedAt':secret['createTime'],'resolvedSessionVersionFromCompleteMetadataInventory':1 if len(versions)==1 and versions[0]['name'].endswith('/1') and versions[0]['state']=='ENABLED' else None}
    expected_name='gather-00017-6hd' if mode=='pre' else NEW_REVISION
    revision=next((x for x in revisions if x['metadata']['name']==expected_name),None)
    status=service['status'];metadata=service['metadata'];req=json.loads(request)
    expected_spec=copy.deepcopy(req['spec']);expected_spec['template']['metadata'].pop('name')
    checks={'serviceUid':metadata['uid']=='cfc807f4-7b0e-4bc4-9f35-c1d5a3d3f39d','fullSpecWithOnlyApprovedNameDifference':normalized_spec==expected_spec,'configIamComparisonHash':sha(canonical(component))==accepted['semanticConfigHash'],'sessionInventory':versions==accepted['sessionSecretMetadata']['versions'],'dbVersion2Enabled':db_version['state']=='ENABLED','servingRevision':status['latestReadyRevisionName']==expected_name,'actualTraffic100':len(status['traffic'])==1 and status['traffic'][0]['revisionName']==expected_name and status['traffic'][0]['percent']==100,'ready':any(x['type']=='Ready' and x['status']=='True' for x in status['conditions']),'revisionObserved':revision is not None}
    if mode=='pre':checks.update({'resourceVersion':metadata['resourceVersion']=='AAZhvbcdQfY','generation':metadata['generation']==35,'revisionUid':revision is not None and revision['metadata']['uid']=='e1aef3a5-2c82-4481-80e7-27ee8721a6bc','candidateAbsent':not any(x['metadata']['name']==NEW_REVISION for x in revisions)})
    else:checks.update({'generation':metadata['generation']==36,'revisionNameOnlyAdded':raw_spec['template']['metadata'].get('name')==NEW_REVISION,'newRevisionUid':revision is not None and revision['metadata']['uid']!='e1aef3a5-2c82-4481-80e7-27ee8721a6bc'})
    result={'schemaVersion':1,'mode':mode,'observedAt':now(),'status':'CONFIG_PASS_DB_AUTH_PENDING' if all(checks.values()) else 'STOP_CONFIG_DRIFT','checks':checks,'componentMatches':{k:v==accepted['canonicalSemanticConfiguration'].get(k) for k,v in component.items()},'serviceUid':metadata['uid'],'resourceVersion':metadata['resourceVersion'],'generation':metadata['generation'],'revisionName':status['latestReadyRevisionName'],'revisionUid':revision['metadata']['uid'] if revision else None,'revisionCount':len(revisions),'comparisonConfigHash':sha(canonical(component)),'comparisonNormalization':'Remove only approved spec.template.metadata.name for POST; full actual spec preserved privately','requestSha256':sha(request),'calls':client.calls,'cloudUpdateRequestsByCollector':0,'sessionMetadata':{'resource':secret['name'],'createdAt':secret['createTime'],'versions':versions},'databaseVersionMetadata':db_version}
    if all(checks.values()):result['canonicalComparisonConfiguration']=component
    return result

def main():
    mode,output=sys.argv[1:]
    source=Path.home()/'fd02-pr128-review'
    accepted=json.loads((source/'config-and-dry-run.json').read_text())
    assert accepted['semanticConfigHash']==BASE_HASH and sha(canonical(accepted['canonicalSemanticConfiguration']))==BASE_HASH
    request=(source/'cloud-request.json').read_bytes();assert sha(request)==REQUEST_HASH
    token=subprocess.check_output(['gcloud','auth','print-access-token'],text=True,stderr=subprocess.PIPE).strip()
    client=ReadClient(output,token)
    try:
        result=collect(client,accepted,request,mode)
    except Exception as error:
        result={'status':'STOP_CONFIG_COLLECTION','errorType':type(error).__name__,'recordedAt':now(),'calls':client.calls,'cloudUpdateRequestsByCollector':0,'retry':False}
    finally:
        token=None;client._token=None
    result['collectorSha256']=sha(Path(__file__).read_bytes())
    result['readClientSha256']=sha((Path(__file__).parent/'fd02_readonly_client.py').read_bytes())
    (Path(output)/'configuration-public.json').write_text(json.dumps(result,indent=2))
    print(json.dumps({k:result.get(k) for k in ['status','observedAt','recordedAt','checks','componentMatches','errorType','comparisonConfigHash','revisionName','revisionUid','cloudUpdateRequestsByCollector']},separators=(',',':')))
    if result['status']!='CONFIG_PASS_DB_AUTH_PENDING':sys.exit(1)

if __name__=='__main__':main()
